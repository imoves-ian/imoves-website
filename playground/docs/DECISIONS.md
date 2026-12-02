# Decision log

One dated line per material decision, newest first, with who decided. Earlier page-level decisions are in the Claude Project's handover docs (30 Nov) and the PE decision log; the rules that apply everywhere are in "Build handover: index" and in `CLAUDE.md`.

## Decided

- **2 Dec 2026, Ian (P0.53, Pricing):** online CPD is included in all five subscriptions; lesson plans and objectives are not in Active Blasts; progression and assessment are not in Active Learning; Dance keeps its progression tick.
- **2 Dec 2026, Ian (P0.53, Pricing):** annual subscriptions only on the pricing page; renewal wording follows the Terms. The pricing page links to the Terms and Conditions. The payment pages (including how to ask for an invoice) are Ian's, separately; checkout routes for each school type come later.
- **2 Dec 2026 (P0.53):** Playground prices live in `content/facts.json` (`pricing`), not `tools/versiond-compare.py`, which still feeds the live site and is not edited on this branch. Before staging, facts.json, the live script and Quickbase must hold the same prices.
- **2 Dec 2026, Ian (P0.50):** the subscription cards are worded the same on every page, with the counts: "250+ short follow-along movement videos" and "2,000+ active lessons across the curriculum". The rest of the wording is Active Learning's (2 Dec): "Special bonus: PSHE and wellbeing"; Active School "Best for the complete whole-school approach."
- **2 Dec 2026, Ian:** the few colours outside the brand table may stay, but kept to a minimum: 50% tints of purple, orange and red for lines and borders, and the darker orange for small text. No new colours without Ian; `check.py` fails on any colour that isn't a token. Black text on red, blue and green (Active Blasts tags, Dance principle words) is now the brand's dark text colour, and the footer's dividing line uses the 50% purple tint.
- **2 Dec 2026, Ian:** resource counts confirmed (250+ Active Blasts, 2,000+ active lessons, 60+ dance styles and topics, 200+ dance lessons). Ian changes them in the Playground if they change.
- **2 Dec 2026, Ian:** the shared member-benefits layout is confirmed on Active Blasts.
- **2 Dec 2026, Ian:** the whole website is built in the Playground first, then staging (`main`) for security checks and final tweaks, then live.
- **2 Dec 2026, Ian:** Claude tells Ian in so many words before anything could go live, and waits for his yes.
- **2 Dec 2026, Ian:** the new header goes on every page, including the older blog, guide and Knowledge Hub pages.
- **2 Dec 2026, Ian:** the improvements from the 2 Dec review go ahead (shared components, product facts, monthly logo from one place, checks, visual comparison, documentation).
- **2 Dec 2026 (P0.44):** one member-benefits layout on every page (the V4 layout already on Active Learning, Dance and PE); Active Blasts moved to it.
- **30 Nov 2026, Ian:** build handover approved; rules that apply everywhere as listed in "Build handover: index" (prices only on /pricing; afPE wording; counts; Prepare → Teach → Review; Sheffield Hallam only on Active School, Active Learning and Research; no Every Child Active CIC; testimonials have consent; placeholders block staging).
- **26 Nov 2026, Ian:** consent is held for every testimonial.

## For Ian to settle

1. **The Playground's front page.** It lists what is in the Playground. When the new homepage is built it takes `/`; the list could move to `/playground-index/`.
2. **Pricing before staging (P0.53):** the Buy now route for each school type, checkout showing the v3 prices (Active Learning £347 / £377 / £497 are new), the same prices in Quickbase, and how a school asks for an invoice. The renewal line ("We'll send your renewal invoice about a month before, and you can cancel any time before the renewal date") is taken from the Terms: confirm it suits card payers too.
