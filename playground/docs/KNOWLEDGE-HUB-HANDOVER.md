# Knowledge Hub: handover record (paused)

11 December 2026. Development paused by Ian Pickles to focus on the new teacher platform. Do not restart without his explicit authorisation.

## Where the work is

| Item | Location |
| --- | --- |
| All Knowledge Hub code and pages | Branch `playground` of `imoves-ian/imoves-website`, commit `68c76dc` (P0.111) plus this record (P0.112). Folder `playground/` |
| Preview | https://imoves-playground.pages.dev/teacher-knowledge-hub/ (password-protected Playground project) |
| Live site | Unchanged. `main` and `production` both at `ce060df`. Nothing merged or published |
| Knowledge Centre | Repository `imoves-ian/imoves-knowledge-centre`, unchanged by this work (last read at `eb6bfef`) |
| This record | `playground/docs/KNOWLEDGE-HUB-HANDOVER.md` on `playground`; copy in the project files at `knowledge-hub/KNOWLEDGE-HUB-HANDOVER.md` |

Supporting records on the same branch: `playground/README.md` (version list P0.101 to P0.111), `playground/docs/DECISIONS.md`, `playground/docs/PAGES.md`. In the project files: `knowledge-hub/complete-hub-index.md`, `knowledge-hub/final-pilot-drafts.md`, `knowledge-hub/corrections-pack/`.

Claude Docs (in the imoves project):
- Knowledge Hub plan and Active School drafts: https://claude.ai/artifact/PvsiQgfgevcYEsFJ4izU9i (includes the Search Console research)
- Approval by exception: https://claude.ai/artifact/VnEfJPL7ohZzMn1NnMPC9f
- Approval pack 1, Imogen: https://claude.ai/artifact/NGzJ9MsSz1qwKL88qHi8Ts
- Approval pack 2, Ian: https://claude.ai/artifact/MNsd7VsL8wEGt5CJCvzAq5

## What is complete (Playground only)

- **The Hub**: 49 proposed final articles in six areas (Teaching PE, Leading PE, Dance, Active Classrooms, Active Schools, Wellbeing), the landing page with "Questions we often hear", and a preview index listing every page's decision and the 31 addresses proposed for retirement. Nothing redirected; no live URL changed.
- **New articles**: physical literacy; the proposed 2028 PE curriculum; assessing progress in primary PE; How active is our school?; Where should we start making our school more active?
- **Rewritten**: Creating an Active School; the head teacher and colleagues article; the pilot pages (six principles of dance, gymnastics, Sports Day); PE planning guide with the sample year.
- **Presentation**: short answer under each title, video beside it, teacher summaries, bold lead-ins, full transcripts folded away, one closing panel per page.
- **Corrections**: PE and sport premium funding content removed (P0.105); the wrong "Review's seven questions" note and the "review and action plan" promise removed (P0.109). Unsupported claims are highlighted with review codes, not removed.
- **Checks at P0.111**: no broken links or downloads; one h1 and an answer on every page; review codes unique.

How the Playground is built: `python3 playground/make-all.py`, then `python3 playground/check.py`. Generators: `make-kh-articles.py` (hand-written articles), `make-kh-hub.py` (the other pages, from `kh_pages.py` and `kh_video.py`), `make-knowledge-hub.py` (landing page). A push of `playground` deploys through `.github/workflows/deploy-playground.yml`.

## Awaiting approval

The two approval packs hold the detail.

- **Imogen (pack 1)**: 12 corrections the Knowledge Centre already settles; 9 educational decisions (illustrative examples in new articles, Skill Outcome terminology, physical literacy definition D2, gymnastics assessment wording, guiding principles D6, "cats and dogs" D8, classroom and wellbeing claims, two videos that conflict with approved teaching); educational sign-off of every provisional page.
- **Ian (pack 2)**: 16 decisions on product panels, the 28-day trial, the afPE claim, downloads, articles to keep or retire, redirects, not mentioning the Active School Review, Davies Sports references and search titles.

## Unresolved safeguarding, SEND, safety and educational issues

- **Safeguarding**: the reminder on the mental wellbeing, emotional wellbeing and sharing worries pages (B1, WB5), and the Worry Monster PDF, need a DSL or safeguarding adviser. These must not be published before that check.
- **Gymnastics safe practice** (G1 to G4, G6): mats, equipment rules, group size, cool-down, the teddy bear roll clip. Needs a gymnastics and safe-practice reviewer.
- **Sports Day** (S2, S3): wheelbarrow race, tug of war, throwing equipment; SEND adaptations. Needs specialists. The 2026 PDF has 10 corrections outstanding.
- **SEND**: no SEND guidance anywhere in the Hub (AS3, NC5, PA5); pages point to the school's SENCo.
- **Videos**: none of the 47 embedded videos has had its audio or demonstrations reviewed. Pack 1, part C orders them by risk.
- **Educational**: open Knowledge Centre decisions D2, D3, D6 and D8; unsupported claims still highlighted in original page text and transcripts.

## Steps to resume

1. Get Ian's explicit authorisation to restart.
2. Check out `playground`, confirm it is at `68c76dc` or later, and that `main` and `production` have not moved in a way that conflicts. Run `make-all.py` and `check.py`.
3. Re-check the Knowledge Centre for changes since `eb6bfef` that affect the Hub.
4. Collect Imogen's and Ian's answers to the two approval packs and apply them on the Playground as a new version.
5. Complete the safeguarding and gymnastics reviews, or agree to launch without those pages.
6. Build a staging version that strips the Playground-only parts (preview strip, review panels, markers) and moves the Hub into `main`, then follow the normal workflow in `CLAUDE.md`: development view, Ian's approval, fast-forward `production`.
7. Decide redirects for retired and folded pages as a separate step.
