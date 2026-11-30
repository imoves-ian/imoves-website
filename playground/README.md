# imoves playground

A private, password-protected experiment: the imoves.com sales site rebuilt as **one single page**. It is for trying ideas out. It is not the live site and not the development view, and it never feeds into either.

| | Live | Development | Playground |
| --- | --- | --- | --- |
| Branch | `production` | `main` | `playground` |
| Cloudflare Pages project | `imoves-site` / `imoves-website` | `imoves-site` | `imoves-playground` |
| Address | imoves.com | main.imoves-site.pages.dev | https://imoves-playground.pages.dev |
| Password | no | no | yes |

**Never merge the `playground` branch into `main`.** It starts from `main` at v0.27 but only adds files (`playground/` and `.github/workflows/deploy-playground.yml`); the live site's files are untouched.

## Signing in

Open any playground address and an imoves sign-in page asks for the password (it works in every browser, including the built-in browser in the Claude app). You then stay signed in on that browser for 30 days. The old pop-up sign-in (username `imoves`) still works too. The password is not stored in this repository (it is public); only a salted hash is, in `functions/_middleware.js`. Ian has the password.

Every response also carries `noindex, nofollow`, and `robots.txt` blocks all crawlers.

To change the password: `python3 playground/set-password.py "new-password"`, then commit and push `playground`. Or set an environment variable `PLAYGROUND_PASSWORD` on the `imoves-playground` Pages project in Cloudflare, which is accepted as well.

## What is on the playground

The front page (`/`) lists what is here; `make-index.py` builds it and `404.html`, which answers any address that has no Playground page yet with a link to the same address on imoves.com. The website rebuild (from the 30 November 2026 build handover) starts with the shared components at `/components/` (`shared.py`, `make-components.py`). The original one-page mock-up that used to be the front page was removed in P0.14 at Ian's request; it is still in the git history (P0.1 to P0.2). `build.py` now does nothing unless a page carries the `GEN:packages` markers, so the deploy workflow's packages step still passes.

## Suggested page changes

`/active-advent/` on the playground is a suggested version of the live Active Advent page, built by `make-advent.py` from the page as it is on `main`, with each change numbered and a review panel listing them. Rerun the script and push to refresh it. Nothing on imoves.com changes until Ian approves a change and it goes through the normal workflow on `main`.

## Publishing

Push the `playground` branch. `.github/workflows/deploy-playground.yml` rebuilds the packages block and deploys `site/` plus `functions/` to `imoves-playground` with wrangler, using the repo's existing Cloudflare secrets. It creates the Pages project on its first run.

## Versions

- P0.1 - 12 November 2026 - first playground: single-page site, password gate, own Pages project and workflow.
- P0.2 - 12 November 2026 - "How it works": heading now sits above the four blocks, and the showreel is centred vertically on the blocks rather than on the whole column. Phone layout unchanged.
- P0.3 - 12 November 2026 - suggested Active Advent page at `/active-advent/`, with six numbered suggestions and a review panel. Adds `make-advent.py` and copies of the site's CSS, fonts and scripts (`site/default`, `site/video`).
- P0.4 - 12 November 2026 - sign-in page in place of the browser pop-up, which the Claude app's built-in browser never shows. Password form, 30-day cookie; same password.
- P0.5 - 12 November 2026 - fix to P0.3: the copied site styles, fonts and scripts were never uploaded, because the root `.gitignore` skips every `dist` folder, so the suggested Active Advent page showed unstyled. `playground/.gitignore` makes an exception for `site/default/dist`.
- P0.6 - 12 November 2026 - suggestion 6 on the Active Advent page: the Active Advent logo (from Ian's "Active Advent 2022 Logos" pack) replaces the imoves November logo in the header, on this page only. A deliberate brand exception, confirmed by Ian. New files `site/assets/active-advent-logo.png` and `.webp` (289 x 112, shown 58px high). The Google review card becomes suggestion 7.
- P0.7 - 12 November 2026 - Active Advent suggestions 8 to 11, at Ian's request: a 15-door advent calendar (dated doors, three peeking open, tap to open); "How it works" in three steps; the two near-identical "what you get" sections and the purple strip between them merged into one section with four cards; section headings on the Swipe brush, step numbers on the Circle brush (copied into `site/assets/brush`). Says that anyone with an account or a past free trial just logs in (under the banner button and under the How it works button).
- P0.8 - 12 November 2026 - Active Advent calendar doors made more Christmassy, at Ian's request: snow along the top of every door and a decoration on each, matched to the door colour (wreath on red, star on purple, snowflake on blue, bauble on green). Simple flat drawings in brand colours, defined once in the page.
- P0.9 - 12 November 2026 - advent calendar doors, at Ian's request: six decorations (wreath, stocking, star, present, holly, bauble; the snowflake dropped because it clashed with the snow), each larger and on a white badge so it stands out on any door colour; neighbouring doors never share a decoration. The snow is now a lumpy drift with a soft blue shadow and the odd short drip (three variations), in place of the even scallops. Doors slightly taller (5:4) so the date always fits.
- P0.10 - 12 November 2026 - suggested homepage at `/homepage/`, at Ian's request, promoting Active Advent: a strip under the header with a live countdown, an Active Advent section after the banner with a small version of the calendar, Active Advent at the top of the "What we offer" drop-down and the phone menu, and a free route under the first "Book a Demo" bar. Everything Active Advent hides itself after Friday 18 December. Built by `make-home.py`; the calendar doors and the review panel now live in `advent_doors.py`, shared with `make-advent.py`.
- P0.11 - 12 November 2026 - option for the Active Advent banner, at Ian's request: `/active-advent-snowmen/` is the v0.33 page (from `main`) with a line-up of dancing festive characters at the bottom of the banner (four snowmen, two gingerbread people, a penguin), like the dancing children on the homepage banner. Built by `make-snowmen.py`.
- P0.12 - 30 November 2026 - shared components for the page rebuild, from "Build handover: shared components" (30 Nov 2026), ahead of the Active Blasts pilot. `shared.py` builds the header (top bar, purple header with the November white logo, "What we offer" drop-down, Log in, Start free trial, phone menu), the live footer (`live-footer.html`, taken from the homepage on `main`), coloured sections with torn brush edges (purple, lilac, peach, blue25, pink25, white), buttons, painted number circles, stickers, tilted photos, the painted video play button on the existing Cloudflare Stream player, the FAQ accordion with the cost question, testimonials, the Davies Sports member-benefits component (one settings file, `member-benefits.json`, with an on/off switch and an expiry date; also a pricing line, strip and table row), and visible placeholders. Styles and scripts are in `site/shared/`, with the Baloo Primary fonts and the brand brush files. The brush shapes are the brand masters, recoloured only by their fill. `make-components.py` builds `/components/`, a review page showing every component plus Ian's open questions. `check-placeholders.py` lists any [placeholders] left on a page, which blocks it from staging. No existing playground page changes.
- P0.13 - 30 November 2026 - fixes to the P0.12 shared components, found checking `/components/` at phone width: the Menu button now opens the phone menu (the rule hiding the desktop menu was also hiding it), and the five packages now show under "What we offer" in that menu. On desktop, the video testimonial card now lines up with the quote cards.
- P0.14 - 30 November 2026 - the one-page mock-up at `/` is removed, at Ian's request: Cloudflare Pages was showing it for every address without its own page (for example /active-learning/, from the new menu), with broken images. The front page now lists what is in the Playground (`make-index.py`), and a new `404.html` says a page isn't in the Playground yet and links to the same address on imoves.com. The mock-up's own images are removed (14 files, kept in git history); `build.py` now skips when no page carries the packages block, so the deploy step does not fail. No other page changes.
- P0.15 - 30 November 2026 - Active Blasts pilot page at `/active-blasts/`, built by `make-active-blasts.py` from "Build handover: Active Blasts (v3)" and its design canvas (MainV3 desktop, MobileV3 phone), with the copy word for word. Title, meta description, social tags and structured data are copied unchanged from the live page on `main`. Every photo on the canvas turned out to be a thumbnail of a video already on the site, so each sample clip, the hero clip and the testimonial video play the real video through the site's own Cloudflare Stream player; the thumbnails (with WebP) are copied into `site/video/thumbs`. Type tabs (Get Energised, Get Focused, Be Calm) switch the featured clip, and "More ... ideas" swaps it; on phones a slim sticky trial bar appears once the hero button has scrolled away, and hides while a clip plays and from the final section down. Ten placeholders show, highlighted. Shared components gain the 25% red tint section (brush edges from the canvas, checked against the brand masters), play buttons in any brand circle colour, a "See prices" link in the cost FAQ (as on the canvas), a purple final section that runs into the footer, and more space between the footer's legal links. Also: the Active Blasts page is listed on the Playground front page.
