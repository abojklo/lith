#!/usr/bin/env python3
"""Writes versions, numbers and the FAQ from data/lith.json into every page that shows them.

    python3 tools/sync.py            update the files
    python3 tools/sync.py --check    only report files that are out of date (used by CI)
    python3 tools/sync.py --add 1.9.0 --title "..." --summary "..." [--date "1 Jan 2027"]

Only the text between <!-- gen:name --> and <!-- /gen --> is replaced. Python 3 standard library only.
"""
import argparse, datetime, html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "lith.json"
REPO = "https://github.com/abojklo/lith"
SITE = "https://abojklo.github.io/lith/"
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def to_html(text):
    out, last = "", 0
    for m in LINK.finditer(text):
        out += html.escape(text[last:m.start()], quote=False)
        out += f'<a href="{html.escape(m[2].replace(SITE, ""))}">{html.escape(m[1], quote=False)}</a>'
        last = m.end()
    return out + html.escape(text[last:], quote=False)


def blocks(d):
    rel, faq, facts = d["releases"], d["faq"], d["facts"]
    new = rel[0]
    v = new["version"]

    def row(r):
        return f'| [{r["version"]}](updates/v{r["version"]}.md) | {r["date"]} | **{r["title"].replace("|", "/")}.** {r["summary"].replace("|", "/")} |'

    def li(r):
        return (f'<li><a href="{REPO}/blob/main/updates/v{r["version"]}.md">{r["version"]}</a>'
                f'<span>{r["date"]} · {to_html(r["summary"])}</span></li>')

    def details(items):
        return "\n".join(f"<details><summary>{to_html(q)}</summary><p>{to_html(a)}</p></details>" for q, a in items)

    head = "| Version | Released | What changed |\n|---|---|---|\n"
    ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Lith", "url": SITE,
          "description": "A gym tracker that gives every muscle a medal.", "operatingSystem": "iOS, Android",
          "applicationCategory": "HealthApplication", "softwareVersion": v, "image": SITE + "assets/social-preview.png",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
          "author": {"@type": "Organization", "name": "ORVC Studios"}}
    return {
        "latest": f"[v{v}](updates/v{v}.md)",
        "numbers": '<img src="assets/numbers.png" width="100%" alt="' + ", ".join(f"{n} {l}" for n, l in facts) + '">',
        "versions-md": head + "\n".join(row(r) for r in rel[:5]),
        "all-versions-md": head + "\n".join(row(r) for r in rel),
        "faq-md": "\n\n".join(f"### {q}\n\n{a}" for q, a in faq),
        "whatsnew": f'<a class="btn ghost" href="{REPO}/blob/main/updates/v{v}.md">What\'s new in {v}</a>',
        "numbers-html": "".join(f"<div><b>{n}</b><span>{l}</span></div>" for n, l in facts),
        "versions-html": ('<ul class="vlist">' + "".join(map(li, rel[:4])) + "</ul>\n"
                          '<details class="more"><summary>Earlier versions</summary><ul class="vlist">'
                          + "".join(map(li, rel[4:])) + "</ul></details>"),
        "faq-short-html": details(faq[:6]),
        "faq-html": details(faq),
        "jsonld": '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>",
    }


FILES = ["README.md", "CHANGELOG.md", "SUPPORT.md", "docs/index.html", "docs/support.html"]


def render(d):
    b, out = blocks(d), {}
    for name in FILES:
        text = (ROOT / name).read_text()

        def put(m):
            if m[1] not in b:
                raise SystemExit(f"{name}: unknown block {m[1]}")
            inline = "\n" not in m[0]
            nl = "" if inline else ("\n\n" if name.endswith(".md") else "\n")
            return f"<!-- gen:{m[1]} -->{nl}{b[m[1]]}{nl}<!-- /gen -->"
        out[name] = re.sub(r"<!-- gen:([\w-]+) -->.*?<!-- /gen -->", put, text, flags=re.S)
    bug = ".github/ISSUE_TEMPLATE/bug_report.yml"
    out[bug] = re.sub(r'(placeholder: ")[\d.]+(")', rf'\g<1>{d["releases"][0]["version"]}\g<2>', (ROOT / bug).read_text())
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument("--add")
    p.add_argument("--title", default="Update")
    p.add_argument("--summary", default="")
    p.add_argument("--date")
    a = p.parse_args()
    d = json.loads(DATA.read_text())
    if a.add:
        if not re.fullmatch(r"\d+(\.\d+){1,2}", a.add):
            raise SystemExit("The version must look like 1.9.0")
        t = datetime.date.today()
        entry = {"version": a.add, "date": a.date or f"{t.day} {t:%b %Y}", "title": a.title.strip().rstrip("."), "summary": a.summary.strip()}
        rel = [r for r in d["releases"] if r["version"] != a.add] + [entry]
        rel.sort(key=lambda r: [int(x) for x in (r["version"] + ".0.0").split(".")[:3]], reverse=True)
        d["releases"] = rel
        rows = lambda items: ",\n".join("    " + json.dumps(i, ensure_ascii=False) for i in items)
        DATA.write_text('{\n' + ",\n".join(f'  "{k}": [\n{rows(d[k])}\n  ]' for k in d) + "\n}\n")
    stale = []
    for name, text in render(d).items():
        if (ROOT / name).read_text() != text:
            stale.append(name)
            if not a.check:
                (ROOT / name).write_text(text)
    if a.check and stale:
        print("Out of date, run python3 tools/sync.py:", ", ".join(stale))
        sys.exit(1)
    print("Up to date" if not stale else "Updated " + ", ".join(stale))


if __name__ == "__main__":
    main()
