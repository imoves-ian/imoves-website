# Page register

Every page of the new site and where it stands. Update this in the same commit as any change to a page's status. **Approved** means Ian has approved that page in the Playground at the commit shown; after that, `tools/visual-check.sh` must show the page unchanged unless Ian asks for a change.

Status: **Design** (canvas only) → **Built** (in the Playground, in review) → **Approved** (Ian, with commit) → **Staging** → **Live**.

## Rebuilt pages

| Page | Address | Design | Script | Status | Open placeholders (2 Dec, P0.62) |
|---|---|---|---|---|---|
| Active Blasts (pilot) | /active-blasts/ | v3 | make-active-blasts.py | Built: Ian to confirm approval | 0 |
| Active Learning | /active-learning/ | v2 | make-active-learning.py | Built | 17 |
| Dance | /dance/ | V4 | make-dance.py | Built | 10 |
| Primary PE | /primary-pe/ | v5 | make-pe.py | Built (P0.100) | 1 |
| Research evidence (Sheffield Hallam) | /active-learning-research/ | v1 | make-research.py | Built: awaiting SEO Manager sign-off (new address); two notes removed, P0.81 | 1 |
| Pricing | /pricing/ | v3 | make-pricing.py | Built (P0.53) | 2 |
| Active School | /active-school/ | V2 | make-active-school.py | Built (P0.55; strategic alignment P0.68) | 5 |
| Homepage | / | v6 | make-homepage.py | Built (P0.57; Active Advent removed, Start where you are, P0.68; showreel and play zones picture, P0.69; feedback, P0.70; six cards without links, P0.71; no placeholders, P0.72; one hero button, P0.73; card wording, P0.75; simpler training section, P0.80) | 0 |
| Working across schools | /mats/ | Desktop V3, Mobile V2 (2 Dec) | make-mats.py | Built (P0.58) | 2 |
| Teacher training | /cpd-for-primary-school-teachers/ | Ian's CPD review (9 Dec) | make-training.py | Built (P0.87) | 0 |
| About us | /about-us/ | Desktop V3, Mobile V3 (2 Dec) | make-about.py | Built (P0.60; Ryan's photo, P0.82) | 12 |
| Davies Sports partnership | /partnership-davies-sports/ | v1 canvas + 2027 offer (2 Dec) | make-davies.py | Built (P0.62); Christine Wheatcroft (Davies Sports) to approve before staging | 1 |
| Contact us | /contact-us/ | Contact v1 (15 Nov) brought up to date (2 Dec) | make-contact.py | Built (P0.63) | 0 |
| Privacy Policy | /privacy-policy/ | review 2 Dec | make-legal.py | Built (P0.52); draft notice removed, Ian (P0.83) | 0 |
| Terms and Conditions | /terms-and-conditions/ | review 2 Dec | make-legal.py | Built (P0.52); includes Schedule 1 (Article 28); draft notice removed, Ian (P0.83) | 0 |
| Knowledge Hub landing | /teacher-knowledge-hub/ | Ian's brief (11 Dec) | make-knowledge-hub.py | Built (P0.101) | 0 |
| KH pilot: Six principles of dance | /teacher-knowledge-hub/6-principles-of-dance/ | Final draft (11 Dec) | make-kh-articles.py | Built (P0.101): Imogen D1 to D4 | 10 |
| KH pilot: Gymnastics for primary schools | /gymnastics-for-primary-schools/ | Final draft (11 Dec) | make-kh-articles.py | Built (P0.101): G1 to G7 | 17 |
| KH pilot: Planning the perfect Sports Day | /resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day/ | Final draft (11 Dec) | make-kh-articles.py | Built (P0.101): S1 to S3, sponsor | 9 |
| KH example: Primary PE planning | /teacher-knowledge-hub/primary-pe-planning-guide/ | Provisional | make-kh-articles.py | Built (P0.101) | 7 |
| KH new article: What is physical literacy? | /teacher-knowledge-hub/what-is-physical-literacy/ | Draft for review | make-kh-articles.py | Built (P0.106) | 7 |
| KH new article: Proposed 2028 PE curriculum | /teacher-knowledge-hub/proposed-2028-primary-pe-curriculum/ | Draft for review | make-kh-articles.py | Built (P0.107) | 7 |
| KH example: Active learning methods | /what-teaching-methods-can-i-use-in-active-learning/ | Provisional | make-kh-articles.py | Built (P0.101) | 6 |
| KH Active Schools 1: Creating an Active School | /teacher-knowledge-hub/creating-an-active-school/ | Provisional | make-kh-articles.py | Built (P0.101), rewritten from draft 1 (P0.109); Imogen to review | 7 |
| KH Active Schools 2 (new): How active is our school? | /teacher-knowledge-hub/how-active-is-our-school/ | Draft for review | make-kh-articles.py | Built (P0.109) | 7 |
| KH Active Schools 3 (new): Where should we start? | /teacher-knowledge-hub/making-your-primary-school-more-active/ | Draft for review | make-kh-articles.py | Built (P0.109) | 7 |
| KH Active Schools 4: Head teacher and colleagues on board | /how-can-i-get-my-head-teacher-on-board-in-becoming-a-more-active-school/ | Provisional | make-kh-hub.py (kh_pages, kh_video) | Built (P0.102), improved from draft 4 (P0.109) | 7 |
| KH new article: Assessing progress in primary PE | /teacher-knowledge-hub/how-to-assess-primary-pe/ | Draft for review | make-kh-articles.py | Built (P0.109) | 7 |
| KH complete hub: 39 further pages (list in kh_pages.py) | at their existing addresses | Ian's brief (11 Dec, complete hub) | make-kh-hub.py | Built (P0.102): provisional, not approved | see check.py |
| KH review index | /teacher-knowledge-hub/preview-index/ | Playground only | make-knowledge-hub.py | Built (P0.102) | 1 |
| Shared components | /components/ | handover 30 Nov | make-components.py | Reference page, not published at staging | 5 |

Run `python3 playground/check.py` for the current placeholder list.

## Designed, not built yet (build order from the 30 Nov handover)

| Page | Address | Design | Notes |
|---|---|---|---|

## Need a design refresh before building

None. Contact was brought up to date and built at P0.63. About Us, Working Across Schools and Teacher Training were refreshed on 2 Dec and are built (P0.60, P0.58, P0.59).

## Not designed yet

Trial sign-up, thank-you, funding and SEND pages; Knowledge Hub (Dance prototype exists); the active school guide (rewrite of /teacher-knowledge-hub/creating-an-active-school/, review of 5 Dec 2026).

## Older pages

Every other page of the current site (blogs, guides, Knowledge Hub articles, landing and thank-you pages: 135 page files in all, less those rebuilt above) is published in the Playground as it is today, with the new header (P0.48). Decide page by page later whether each is kept as is, restyled or retired (forwarded).

## Experiments (not part of the new site)

/active-advent/, /active-advent-snowmen/ and /homepage/ are November suggestions for the live Active Advent and homepage, kept for reference. They have their own (old) header. Remove them before staging. The list of Playground pages is at /playground-index/ (Playground only; remove before staging).
