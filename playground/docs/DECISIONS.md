# Decision log

One dated line per material decision, newest first, with who decided. Earlier page-level decisions are in the Claude Project's handover docs (30 Nov) and the PE decision log; the rules that apply everywhere are in "Build handover: index" and in `CLAUDE.md`.

## Decided

- **2 Dec 2026, Ian:** the whole website is built in the Playground first, then staging (`main`) for security checks and final tweaks, then live.
- **2 Dec 2026, Ian:** Claude tells Ian in so many words before anything could go live, and waits for his yes.
- **2 Dec 2026, Ian:** the new header goes on every page, including the older blog, guide and Knowledge Hub pages.
- **2 Dec 2026, Ian:** the improvements from the 2 Dec review go ahead (shared components, product facts, monthly logo from one place, checks, visual comparison, documentation).
- **2 Dec 2026 (P0.44):** one member-benefits layout on every page (the V4 layout already on Active Learning, Dance and PE); Active Blasts moved to it. *Ian to confirm on the Active Blasts page.*
- **30 Nov 2026, Ian:** build handover approved; rules that apply everywhere as listed in "Build handover: index" (prices only on /pricing; afPE wording; counts; Prepare → Teach → Review; Sheffield Hallam only on Active School, Active Learning and Research; no Every Child Active CIC; testimonials have consent; placeholders block staging).
- **26 Nov 2026, Ian:** consent is held for every testimonial.

## For Ian to settle

1. **Subscription card wording differs between pages.** The default (from Active Learning) is in `content/facts.json`. Active Blasts overrides three things:
   - Active Blasts card: "250+ short follow-along movement videos" (default: "Short follow-along movement videos");
   - Active Learning card: "2,000+ active lessons across the curriculum" and "Bonus: PSHE and wellbeing" (default: "Active lessons across the curriculum", "Special bonus: PSHE and wellbeing");
   - Active School card: "Best for movement across the whole school." (default: "Best for the complete whole-school approach.").
   Choose one wording for each, and the overrides in `make-active-blasts.py` can go.
2. **Colours not in the brand rules.** The pages use 50% tints of purple (#B997C5), orange (#FBC697) and red (#EF9A94) for dividing lines and borders, and a darker orange (#C55F00) for small orange text so it passes contrast. They are now named tokens in `shared.css`. Confirm they're acceptable, or say which brand colour to use instead.
3. **Resource counts** (250+, 2,000+, 60+, 200+) are working assumptions; confirm before staging.
4. **The Playground's front page.** It lists what is in the Playground. When the new homepage is built it takes `/`; the list could move to `/playground-index/`.
