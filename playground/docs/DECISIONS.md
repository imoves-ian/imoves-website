# Decision log

One dated line per material decision, newest first, with who decided. Earlier page-level decisions are in the Claude Project's handover docs (30 Nov) and the PE decision log; the rules that apply everywhere are in "Build handover: index" and in `CLAUDE.md`.

## Decided

- **2 Dec 2026 (P0.56, Homepage):** the Playground's list of pages moves to `/playground-index/` so the new homepage can take `/` (the option in open point 1).
- **2 Dec 2026 (P0.56, Homepage):** the campaign slot shows the live homepage's real 15-door Active Advent calendar (HTML, `advent_doors.py`) instead of a picture of it; the canvas picture was not in the handover bundle, and the doors open as on the live site.
- **2 Dec 2026 (P0.56, Homepage):** the shared header, footer (the live footer, as on every rebuilt page) and phone trial bar are used, not the board's own footer and two-button phone bar; the board's footer links are noted for when the footer is redesigned.
- **2 Dec 2026 (P0.56, Homepage):** "With PSHE and wellbeing" (Be calm moment) is not a link, as there is no PSHE and wellbeing page yet (the same rule as Active School). "Join our free teacher community" is not a link until its offer and page are confirmed (it carries the [Offer to confirm] placeholder).
- **2 Dec 2026 (P0.55, Active School):** "Online CPD and guidance included" is shown without its "[to verify]" placeholder, because Ian confirmed on 2 Dec (P0.53, Pricing) that online CPD is included in all five subscriptions.
- **2 Dec 2026 (P0.55):** the final call-to-action band and the phone trial bar are shared components (`final_band()` and `trial_bar()` in `shared.py`, styles in `shared.css`, behaviour in `shared.js`). Active School uses them; the other pages keep their own until they are next changed, so no approved page moves.
- **2 Dec 2026 (P0.55, Active School):** the cost FAQ uses the shared wording (`cost_faq()`: "Prices depend on your school type…", with the member-benefit sentence), as every product page does, in place of the canvas wording "It depends on the size of your school."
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

1. **Sheffield Hallam on the homepage (P0.56).** The 30 Nov rule says the Sheffield Hallam evidence appears only on Active School, Active Learning and the Research page, but the approved homepage v6 design carries it in "Why primary schools trust imoves" (the +8 active minutes card). It is built as designed: keep it on the homepage (and update the rule), or replace that card?
2. **Pricing before staging (P0.53):** the Buy now route for each school type, checkout showing the v3 prices (Active Learning £347 / £377 / £497 are new), the same prices in Quickbase, and how a school asks for an invoice. The renewal line ("We'll send your renewal invoice about a month before, and you can cancel any time before the renewal date") is taken from the Terms: confirm it suits card payers too.
3. **Active School (P0.55): no hero video yet.** The hero shows its still and the "[Hero video: an Active School day — to select]" placeholder and plays nothing, the same rule as stand-in pictures on Active Learning. A PSHE and wellbeing page doesn't exist yet, so "Explore PSHE and wellbeing" (and "Explore Beyond lessons" in the Play and clubs moment) are not links until it does.
4. **Homepage campaign slot after 18 December (P0.56).** The slot shows Active Advent and does not change by itself. What replaces it on 19 December (the next campaign or the free teacher community, and its link), and should it switch automatically?
