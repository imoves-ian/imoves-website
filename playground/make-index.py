#!/usr/bin/env python3
"""Build the list of what is in the Playground (/playground-index/) and the "not built yet" 404 page.

    python3 playground/make-index.py

Writes playground/site/playground-index/index.html and playground/site/404.html. The list was the
Playground's front page until the new homepage took / (make-homepage.py). Cloudflare Pages serves 404.html for
any address that has no page, so a link to a page that has not been rebuilt yet says so (with a link
to the same address on imoves.com) instead of showing the front page.
"""
import os
import shared as S
from shared import esc

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, 'site')

# What is in the Playground. Add each rebuilt page here as it is built.
PAGES = [
    ('/teacher-knowledge-hub/', 'Knowledge Hub (landing page)', 'P0.101', 'One Knowledge Hub in six areas (Teaching PE, Leading PE, Dance, Active Classrooms, Active Schools, Wellbeing), bringing in the Resource Hub\'s guides and downloads. Existing articles at their current addresses.'),
    ('/teacher-knowledge-hub/6-principles-of-dance/', 'Knowledge Hub pilot: Six principles of dance', 'P0.101', 'Final draft of 11 Dec, video unchanged. Imogen\'s review points D1 to D4 are highlighted.'),
    ('/gymnastics-for-primary-schools/', 'Knowledge Hub pilot: Gymnastics for primary schools', 'P0.101', 'Final draft of 11 Dec. Unapproved safety, equipment and assessment points (G1 to G7) are highlighted.'),
    ('/resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day/', 'Knowledge Hub pilot: Planning the perfect Sports Day', 'P0.101', 'Final draft of 11 Dec. Current PDF unchanged; safe-practice, inclusion and sponsor decisions (S1 to S3) are highlighted.'),
    ('/teacher-knowledge-hub/primary-pe-planning-guide/', 'Knowledge Hub example: Primary PE planning (Leading PE)', 'P0.101', 'Provisional editorial preview from the existing page, with a short section on choosing a scheme of work.'),
    ('/what-teaching-methods-can-i-use-in-active-learning/', 'Knowledge Hub example: Active learning methods (Active Classrooms)', 'P0.101', 'Provisional editorial preview from the existing page and the approved Active Learning document. Video unchanged.'),
    ('/teacher-knowledge-hub/creating-an-active-school/', 'Knowledge Hub example: Creating an Active School (Active Schools)', 'P0.101', 'Provisional editorial preview rewritten from the approved Active School document.'),
    ('/teacher-knowledge-hub/preview-index/', 'Knowledge Hub: review index of the complete proposed hub (36 more pages)', 'P0.102', 'Every proposed final page in the six areas with its decision (retained, improved, consolidated, under review), the existing pages it is built from, and the pages proposed for retirement later. Nothing redirected.'),
    ('/contact-us/', 'Contact us', 'P0.63', 'From the Contact v1 design (15 Nov), brought up to date with the decisions since. No form.'),
    ('/partnership-davies-sports/', 'Davies Sports partnership', 'P0.62', 'From the Davies Sports v1 design, with Davies Sports\' 2027 offer and copy (Christine Wheatcroft, 1 Dec). Placeholders are highlighted.'),
    ('/mats/', 'Working across schools', 'P0.58', 'From the Working Across Schools v3 design (Desktop V3, Mobile V2). Placeholders are highlighted.'),
    ('/cpd-for-primary-school-teachers/', 'Teacher training', 'P0.87', 'Rebuilt to Ian’s CPD review (9 Dec): four workshops, trainers, online course, support beyond the workshop.'),
    ('/about-us/', 'About us', 'P0.82', 'From the About Us v3 design (Desktop V3, Mobile V3). Placeholders are highlighted.'),
    ('/', 'Homepage', 'P0.84', 'From the Homepage v6 design (desktop and phone boards). Placeholders are highlighted.'),
    ('/active-school/', 'Active School', 'P0.55', 'From the Active School V2 design (desktop and phone boards). Placeholders are highlighted.'),
    ('/pricing/', 'Pricing', 'P0.53', 'From the Pricing v3 design, with Ian\'s answers of 2 Dec. Choose Infant, Junior or Primary to switch every price. Placeholders are highlighted.'),
    ('/privacy-policy/', 'Privacy Policy', 'P0.83', 'New policy written for imoves on Cloudflare and Supabase. Clean draft for Ian\'s approval; open decisions are in the Project doc.'),
    ('/terms-and-conditions/', 'Terms and Conditions', 'P0.83', 'New terms for schools, trusts and teachers, with the data processing terms built in as Schedule 1. Clean draft for Ian\'s approval.'),
    ('/active-learning-research/', 'Research evidence (Sheffield Hallam)', 'P0.81', 'A new Knowledge Hub page from the research evidence v1 design. Address, title and description are drafts for the SEO Manager. Placeholders are highlighted.'),
    ('/primary-pe/', 'Primary PE', 'P0.28', 'Laid out as the Primary PE v5 boards, with Imogen\'s recommendations (1 Dec). Placeholders are highlighted.'),
    ('/dance/', 'Dance', 'P0.26', 'Laid out as the Dance V4 boards. Placeholders are highlighted.'),
    ('/active-learning/', 'Active Learning', 'P0.35', 'From the Active Learning v2 design and Ian\'s changes (2 Dec). Placeholders are highlighted.'),
    ('/active-blasts/', 'Active Blasts (pilot page)', 'P0.15', 'The first rebuilt page, from the Active Blasts v3 design. Placeholders are highlighted.'),
    ('/components/', 'Shared components', 'P0.12', 'Header, footer, brush-edged sections, buttons, circles, video, FAQs, testimonials, member benefits and placeholders. Every rebuilt page uses these.'),
]
SUGGESTIONS = [
    ('/homepage/', 'Suggested homepage promoting Active Advent', 'P0.10'),
    ('/active-advent/', 'Suggested Active Advent page', 'P0.3 to P0.9'),
    ('/active-advent-snowmen/', 'Active Advent banner with dancing snowmen', 'P0.11'),
]

CSS = '''<style>
.contents{padding:24px 0 40px}.contents ul{list-style:none;padding:0;display:grid;gap:14px;max-width:820px}
.contents li a{display:block;border:2px solid var(--lilac);border-radius:16px;padding:16px 20px;text-decoration:none}
.contents li a:hover{border-color:var(--purple)}.contents li b{display:block;font-size:1.2rem}
.contents li span{color:var(--ink)}.contents small{color:var(--ink);opacity:.7}
</style>'''

def item(href, title, ver, desc=''):
    d = f'<span>{esc(desc)}</span> ' if desc else ''
    return f'<li><a href="{href}"><b>{esc(title)}</b>{d}<small>{esc(ver)}</small></a></li>'

body = ('<div class="wrap contents"><p class="eyebrow">imoves playground</p><h1>Pages in the Playground</h1>'
        '<p>Private work in progress. Nothing here is on imoves.com or the development view.</p>'
        '<h2>Website rebuild</h2><ul>' + ''.join(item(*p) for p in PAGES) + '</ul>'
        '<h2>Earlier suggestions</h2><ul>' + ''.join(item(*p) for p in SUGGESTIONS) + '</ul></div>')
os.makedirs(os.path.join(SITE, 'playground-index'), exist_ok=True)
open(os.path.join(SITE, 'playground-index', 'index.html'), 'w', encoding='utf-8').write(
    S.page('imoves playground', 'Pages in the imoves playground.', body, extra_head=CSS))

missing = ('<div class="wrap contents"><p class="eyebrow">imoves playground</p><h1>This page isn\'t in the Playground yet</h1>'
           '<p>It hasn\'t been rebuilt here. You can see the current version on the live site:</p>'
           '<p><a id="live" class="btn btn-secondary" href="https://imoves.com/">Open it on imoves.com</a></p>'
           '<p><a href="/playground-index/">See what is in the Playground</a></p></div>'
           '<script>document.getElementById("live").href="https://imoves.com"+location.pathname;</script>')
open(os.path.join(SITE, '404.html'), 'w', encoding='utf-8').write(
    S.page('Not in the Playground yet | imoves playground', 'This page has not been rebuilt in the Playground yet.', missing))
print('wrote site/playground-index/index.html and site/404.html')
