#!/usr/bin/env python3
"""Checks the public repository and website. Python 3 standard library only.

    python3 tools/check.py             files, links between files, website rules (no network)
    python3 tools/check.py --external  also open every external link
    python3 tools/check.py --live      check the published website instead
"""
import json, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = "https://abojklo.github.io/lith/"
REPO = "https://github.com/abojklo/lith"
PAGES = {"index.html": "", "privacy.html": "privacy.html", "terms.html": "terms.html", "support.html": "support.html"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "wbr"}
# Sites that refuse robots even when the page is fine. Open these by hand now and then.
BLOCKS_BOTS = ("linkedin.com", "instagram.com", "tiktok.com", "roblox.com", "dataprotection.gov.sk")
errors = []


def err(where, what):
    errors.append(f"{where}: {what}")


class Page(HTMLParser):
    def __init__(self, name):
        super().__init__(convert_charrefs=True)
        self.name, self.ids, self.links, self.assets, self.stack = name, [], [], [], []
        self.heads, self.meta, self.canonical, self.lang, self.title, self.main = [], {}, None, None, "", 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in VOID:
            self.stack.append(tag)
        if a.get("id"):
            if a["id"] in self.ids:
                err(self.name, f'id "{a["id"]}" is used twice')
            self.ids.append(a["id"])
        if tag == "html": self.lang = a.get("lang")
        if tag == "main": self.main += 1
        if tag == "meta": self.meta[a.get("name") or a.get("property") or a.get("http-equiv")] = a.get("content")
        if tag == "a" and a.get("href"): self.links.append(a["href"])
        if tag == "img":
            if "alt" not in a: err(self.name, f'image without alt text: {a.get("src")}')
            if not (a.get("width") and a.get("height")): err(self.name, f'image without width and height: {a.get("src")}')
        if tag in ("img", "script", "iframe", "source", "video", "audio", "link"):
            url = a.get("src") or a.get("srcset") or (a.get("href") if tag == "link" else None)
            if tag == "link" and a.get("rel") == "canonical": self.canonical = url
            elif url: self.assets.append(url)
        if tag == "script" and a.get("type") != "application/ld+json": err(self.name, "the website has no scripts, but this page has one")
        if "style" in a or any(k.startswith("on") for k in a): err(self.name, f"inline style or handler on <{tag}>")
        if re.fullmatch(r"h[1-6]", tag): self.heads.append(int(tag[1]))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack: self.stack.pop()

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1] != tag: err(self.name, f"</{tag}> closes the wrong element")
        else: self.stack.pop()

    def handle_data(self, data):
        if self.stack and self.stack[-1] == "title": self.title += data


def slug(h):
    h = re.sub(r"<[^>]+>|[*`]", "", h).strip().lower()
    return re.sub(r"[^\w\- ]", "", h).replace(" ", "-")


def check_site():
    pages = {}
    for f in sorted(DOCS.glob("*.html")):
        p = Page(f.name)
        p.feed(f.read_text())
        if p.stack: err(f.name, f"not closed: {p.stack}")
        pages[f.name] = p
    for name, p in pages.items():
        if p.lang != "en": err(name, "no lang")
        if p.main != 1: err(name, "needs exactly one <main>")
        if p.heads.count(1) != 1: err(name, "needs exactly one h1")
        if any(b - a > 1 for a, b in zip(p.heads, p.heads[1:])): err(name, "a heading level is skipped")
        if not 5 <= len(p.title) <= 65: err(name, "title length")
        if not p.meta.get("viewport"): err(name, "no viewport")
        if "default-src 'none'" not in (p.meta.get("Content-Security-Policy") or ""): err(name, "no content security policy")
        if name in PAGES:
            if not 50 <= len(p.meta.get("description") or "") <= 170: err(name, "description must be 50 to 170 characters")
            if p.canonical != SITE + PAGES[name]: err(name, f"canonical is {p.canonical}")
            for k in ("og:title", "og:description", "og:image", "og:url", "twitter:card"):
                if not p.meta.get(k): err(name, f"no {k}")
        for u in p.assets:
            if u.startswith("data:"): continue
            if urllib.parse.urlparse(u).scheme: err(name, f"loads something from another site: {u}")
            elif not (DOCS / u.replace("/lith/", "", 1)).is_file(): err(name, f"missing file {u}")
        for u in p.links:
            x = urllib.parse.urlparse(u)
            if x.scheme: continue
            target = x.path.replace("/lith/", "", 1).lstrip("./") or ("index.html" if x.path else name)
            if target not in pages: err(name, f"broken link {u}")
            elif x.fragment and x.fragment not in pages[target].ids: err(name, f"no such section: {u}")
    css = (DOCS / "style.css").read_text()
    for u in re.findall(r'url\("?([^")]+)"?\)', css):
        if ":" in u or not (DOCS / u).is_file(): err("style.css", f"missing or external file {u}")
    sm = (DOCS / "sitemap.xml").read_text()
    if set(re.findall(r"<loc>(.*?)</loc>", sm)) != {SITE + v for v in PAGES.values()}: err("sitemap.xml", "does not list the right pages")
    for f in DOCS.rglob("*"):
        if f.is_file() and f.stat().st_size > 800_000: err(str(f.relative_to(ROOT)), "bigger than 800 KB")
    for name in ("privacy.html", "terms.html"):
        if not re.search(r"Effective \d{1,2} [A-Z][a-z]+ 20\d\d", (DOCS / name).read_text()): err(name, "no effective date")
    return pages


def check_markdown():
    ext = set()
    files = [ROOT / f for f in subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "*.md"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n") if f]
    for f in files:
        rel, text = str(f.relative_to(ROOT)), f.read_text()
        for img in re.findall(r"<img\b[^>]*>", text):
            if "alt=" not in img: err(rel, f"image without alt text: {img[:80]}")
        for u in re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:href|src|srcset)="([^"]+)"', text):
            x = urllib.parse.urlparse(u)
            if x.scheme:
                if x.scheme.startswith("http"): ext.add(u)
                continue
            t = (f.parent / urllib.parse.unquote(x.path)).resolve() if x.path else f
            if not t.exists(): err(rel, f"broken link {u}")
            elif x.fragment and t.suffix == ".md":
                body = t.read_text()
                have = {slug(h) for h in re.findall(r"^#{1,6} (.+)$", body, re.M)} | set(re.findall(r'id="([^"]+)"', body))
                if x.fragment not in have: err(rel, f"no such section: {u}")
    return ext


def check_releases():
    rel = json.loads((ROOT / "data/lith.json").read_text())["releases"]
    listed, there = {f'v{r["version"]}.md' for r in rel}, {f.name for f in (ROOT / "updates").glob("*.md")}
    if listed != there: err("data/lith.json", f"does not match updates/: {sorted(listed ^ there)}")


def check_private():
    """The app code and the server are private. Nothing that looks like them, or like a key, belongs here."""
    bad = {r"\bsb_(secret|publishable)_\w+": "Supabase key", r"\b\w{20}\.supabase\.co": "server address", r"\beyJ[\w-]{20,}\.": "token",
           r"-----BEGIN [A-Z ]*PRIVATE KEY": "private key", r"\bgh[pousr]_\w{20,}": "GitHub token", r"/Users/\w+": "path on a Mac",
           r"\b(?:192\.168|10\.\d+|100\.\d+)\.\d+\.\d+\b": "private address"}
    kinds = (".swift", ".kt", ".sql", ".jks", ".keystore", ".p12", ".mobileprovision", ".apk", ".ipa", ".env", ".dump")
    for name in subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n"):
        f = ROOT / name
        if not name or not f.is_file(): continue
        if f.suffix in kinds or f.name.startswith(".env"): err(name, "this kind of file must not be public")
        if f.suffix in (".md", ".html", ".css", ".json", ".yml", ".txt", ".xml", ".svg"):
            for rx, what in bad.items():
                if re.search(rx, f.read_text(errors="ignore")): err(name, f"looks like a {what}")


def get(url, tries=3):
    for i in range(tries):
        try:
            q = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (link check)"})
            with urllib.request.urlopen(q, timeout=20) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429: return e.code, b""
            code = e.code
        except Exception as e:
            code = str(e)
        time.sleep(3 * (i + 1))
    return code, b""


def check_external(urls):
    for u in sorted(urls):
        host = urllib.parse.urlparse(u).netloc
        if any(host.endswith(b) for b in BLOCKS_BOTS): print("skipped (blocks robots):", u); continue
        if u.startswith(REPO + "/blob/main/"):
            if not (ROOT / u.removeprefix(REPO + "/blob/main/").split("#")[0]).exists(): err("link", f"broken {u}")
            continue
        code, _ = get(u)
        if code in (401, 403, 429): print(f"not checked, the site answers {code}:", u)
        elif code != 200: err("link", f"{code} {u}")


def check_live():
    want = {SITE + v: DOCS / k for k, v in PAGES.items()} | {SITE + f: DOCS / f for f in ("style.css", "sitemap.xml", "assets/social-preview.png")}
    for url, f in want.items():
        t = time.time()
        code, body = get(url)
        took = time.time() - t
        if code != 200: err(url, f"answers {code}")
        elif body != f.read_bytes(): err(url, "is different from the repository, the last deployment may have failed")
        elif took > 5: err(url, f"took {took:.1f} s")
    if get(SITE + "no-such-page", 1)[0] != 404: err(SITE, "a missing page should answer 404")


if __name__ == "__main__":
    if "--live" in sys.argv:
        check_live()
    else:
        pages, ext = check_site(), check_markdown()
        check_releases()
        check_private()
        if "--external" in sys.argv:
            check_external(ext | {u for p in pages.values() for u in p.links if u.startswith("http")})
    print("\n".join(errors) if errors else "All checks passed")
    sys.exit(bool(errors))
