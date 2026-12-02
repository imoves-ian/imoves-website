# imoves website rebuild: architecture

How the new imoves.com is built in the Playground, for any Claude session or developer picking it up. Keep this short and up to date; detail belongs in the code.

## Route to live (Ian, 2 December 2026)

| Stage | Branch | Address | Who can see it |
|---|---|---|---|
| Playground: build and review every page | `playground` | imoves-playground.pages.dev | password |
| Staging: security checks and final tweaks | `main` | main.imoves-site.pages.dev | Cloudflare Access (Ian, David) |
| Live | `production` | imoves.com | everyone |

- Nothing goes live without Ian being told in so many words first (`CLAUDE.md`, "Start here").
- Until staging begins, `main` and `production` stay the current live site. Live fixes are made on `main` as usual, then `main` is merged into `playground`. Never the other way round until Ian asks for staging.

## What gets published from the Playground

`assemble.py` builds the site into one folder, and the deploy workflow publishes it:

1. **Older pages.** Every page the live build publishes, copied from the repository root. Their old header (between the `site header` markers) is swapped for the new header from `shared.py`, and they get `shared/header.css` (made from `shared.css`) and `shared/shared.js`. Nothing else in them changes.
2. **Rebuilt pages.** `site/` is copied over the top, so a rebuilt page replaces its older version at the same address.
3. **Password gate.** `functions/_middleware.js` covers every address. Every page carries `noindex`.

## Source files

| What | Where | Notes |
|---|---|---|
| Shared components | `shared.py` | header, footer, buttons, coloured bands, number circles, video, FAQ, testimonials, member benefits, subscription cards, page shell |
| Shared styles | `site/shared/shared.css` | colour tokens (`:root`), fonts, every shared component |
| Shared behaviour | `site/shared/shared.js` | menus, FAQ, member-benefit expiry |
| Product facts | `content/facts.json` | counts, afPE badge and wording, packages (name, page, colour, trial code), default subscription-card wording |
| Member benefits (Davies Sports) | `member-benefits.json` | one switch (`enabled`), wording, expiry |
| Monthly logo | `../partials/header.html` | set once for the live site; `shared.py` reads it from there |
| Prices | `content/facts.json` (`pricing`) | Playground prices and checkout links, only on /pricing; the live site's are in `../tools/versiond-compare.py`; both must match Quickbase |
| Page scripts | `make-<page>.py` | one per rebuilt page; page-only sections and wording |
| Page styles | `site/<page>/<page>.css` | only what is unique to that page |
| Rebuild everything | `make-all.py` | then `check.py` |
| Checks | `check.py` | alt text, one h1, heading order, duplicate ids, one header, no hand edits, placeholders (`STAGING=1` makes them fail) |
| Visual comparison | `tools/visual-check.sh [commit]` | screenshots of every rebuilt page at 1440px and 390px compared with an earlier commit |

## Rules of thumb

- Never edit `site/<page>/index.html` by hand: change its script and rebuild. `check.py` catches hand edits.
- If a section is on two pages, it is a component in `shared.py` and its styles go in `shared.css`.
- Facts used on more than one page go in `content/facts.json`.
- Titles, descriptions, canonicals and structured data come from the live page on `main` until the SEO Manager signs off a change.
- `ROBOTS` in `shared.py` switches noindex off at staging, and only then.

## Known gaps (planned work)

- The final call-to-action band and the phone trial bar are shared components since P0.55 (`final_band()`, `trial_bar()`), used by Active School and the homepage. Active Blasts, Active Learning, Dance and PE still build their own and move over when next changed (check with `tools/visual-check.sh`). Heroes and tab sets differ too much between pages to share yet.
- The older pages use the old footer and the old page styles, and are not yet rebuilt.
- Staging needs: `tools/build-dist.py` on `main` to learn the Playground layout (it would currently publish the `playground/` sources and check the old header), `ROBOTS` switched, the placeholders cleared, and a security review (the repository is public; the Playground password gate is a stop-gap).
