# Maintaining this repository

## What is where

| Path | What |
|---|---|
| `data/lith.json` | The one source for versions, numbers and the FAQ |
| `updates/` | The full notes of each version |
| `docs/` | The website, plain HTML and CSS without scripts |
| `tools/sync.py` | Copies `data/lith.json` into the README, changelog, support page and website |
| `tools/check.py` | Checks links, website rules and that nothing private slipped in |

Text between `<!-- gen:... -->` and `<!-- /gen -->` is generated. Change `data/lith.json` instead.

## A new version

The release script of the apps does this. By hand:

1. Write `updates/vX.Y.Z.md`. Use the last one as a template: one line of summary, then New, Changes and Fixes. Write for people who train, not for developers.
2. Run `python3 tools/sync.py --add X.Y.Z --title "Short title" --summary "One sentence."`
3. Run `python3 tools/check.py`, then commit and push.

Do not create GitHub releases here. GitHub adds a "Source code" download to each one, which is confusing for a private app.

## Any other change

Run `python3 tools/sync.py` and `python3 tools/check.py --external` before you push. To look at the website: `python3 -m http.server -d docs`.

## Privacy policy and terms

The website has the full text and both apps have a shorter one. Change all three together, with the same date. Say in "What changed" what is different, and tell people in the app before it applies.

## What runs by itself

| Workflow | When | What |
|---|---|---|
| Check | Every push and pull request | Sync, links, website rules, secret scan |
| Website | Push to `main` | The same checks, then publishes `docs/` |
| Health | Every Monday | Opens every link and compares the live website with this repository |

GitHub emails the owner when one fails. Dependabot opens a pull request when an action has an update.

## Every three months

- Compare the feature descriptions, the FAQ and `THIRD_PARTY.md` with the apps.
- Replace screenshots that no longer look like the app. Use the demo lifter only, never real people's data.
- Read `SECURITY.md` and check that its contacts still work.
- Answer or close old issues.

## Never put here

App or server code, app files, keys, server addresses, user data, or details about how the servers are run.
