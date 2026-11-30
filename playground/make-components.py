#!/usr/bin/env python3
"""Build /components/: every shared component on one page, for Ian's review before any page is built.

    python3 playground/make-components.py

Writes playground/site/components/index.html. The components themselves are in shared.py,
site/shared/shared.css and site/shared/shared.js; member-benefit wording is in member-benefits.json.
"""
import os
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site', 'components', 'index.html')

# Questions for Ian: things the handover left open or that need a decision.
NOTES = [
    'Navigation targets: "Website structure and navigation: agreed 15 Nov 2026" was not in the bundle. Until it is, '
    '"What we offer" lists the five packages, Teacher training goes to /cpd-for-primary-school-teachers, '
    'Working across schools to /mats, Help and support to /help. Please check these.',
    'Member benefits: "Member benefits component - Davies Sports (26 Nov 2026)" was not in the bundle either. The settings '
    'follow the list in the shared-components handover; the wording is from the Active Blasts canvas. It hides itself '
    'after its expiry date (31 December 2026) and can be switched off in member-benefits.json.',
    'The wording for the pricing-page line, strip and table row (section 9) is the canvas offer line '
    '"20% off PE and sports equipment with Davies Sports". The pricing canvas may say something different.',
    'Brush edges: the bundle has no e-header2-white file, so a white section has a torn top edge and a straight bottom '
    'edge. Every brush shape is the supplied brand file, recoloured only by its fill.',
    'Green #05A445 and the 25% tints come from the handover. They are not in the colours used on the live site today, '
    'so I could not check them against the brand rules document.',
    'Footer: the live footer, with the same wording and links. Only the styling is new, plus a name on each social icon for screen readers.',
    'Header logo: the November white logo from the live site. If there is a December logo, send it over and it will go in.',
    'Links point at today\'s page addresses (for example /active-blasts/). Most pages are not in the Playground yet, so they will not open there.',
]

def section(title, inner, intro=''):
    i = f'<p>{intro}</p>' if intro else ''
    return f'<div class="wrap demo"><h2>{esc(title)}</h2>{i}{inner}</div>'

swatches = ''.join(
    f'<li><span style="background:{v}"></span><b>{n}</b> {v}</li>' for n, v in [
        ('Purple', '#702F8A'), ('Lilac', '#DBCBE2'), ('Red', '#E03C31'), ('Red tint', '#F7CECC'),
        ('Pink', '#F65275'), ('Pink tint', '#FDD4DD'), ('Orange', '#F68D2E'), ('Peach', '#FDE3CB'),
        ('Blue', '#0085CA'), ('Blue tint', '#BFE1F2'), ('Green', '#05A445'), ('Body text', '#231F20'), ('Pale purple', '#F3EEF5')])
type_ = ('<p style="font-weight:400">Baloo Primary Regular 400: sentence case everywhere, and imoves always in lower case.</p>'
         '<p style="font-weight:500">Baloo Primary Medium 500</p><p style="font-weight:600">Baloo Primary SemiBold 600</p>'
         '<p style="font-weight:700">Baloo Primary Bold 700</p>'
         '<h1>Heading 1, purple and bold</h1><h2>Heading 2</h2><h3>Heading 3</h3>')

bands = ''.join(
    S.band(c, f'<p class="eyebrow">Section · {c}</p><h2>A {c} section with torn brush edges</h2>'
              f'<p>Top edge: e-footer1-{c}.svg. Bottom edge: {"e-header2-" + c + ".svg" if c != "white" else "straight (no e-header2-white in the brand set)"}.</p>'
              + (S.btn_row(S.btn_trial(), S.btn_demo()) if c != 'white' else ''))
    for c in ('pink25', 'purple', 'peach', 'blue25', 'lilac', 'white'))

buttons = (S.btn_row(S.btn_trial(), S.btn_demo(), '<a href="/pricing/">A text link</a>')
           + '<div style="background:var(--purple);padding:24px;border-radius:16px;margin-top:16px" class="on-dark">'
           + S.btn_row(S.btn_trial(), S.btn_demo(on_dark=True)) + '</div>')

circles = ('<div class="row">' + ''.join(S.num(i + 1, c) for i, c in enumerate(S.CIRCLES)) + '</div>'
           '<div class="row" style="margin-top:16px">' + S.num('Label one', 'purple', True) + S.num('Label two', 'orange', True)
           + S.num('Label three', 'pink', True) + '</div>'
           '<div class="row" style="margin-top:28px;align-items:center;gap:40px">' + S.sticker('20%', 'off', 'pink', -2)
           + S.sticker('20%', 'off', 'orange', 2)
           + f'<div style="max-width:320px">{S.tilt_photo("/shared/img/davies-kit.jpg", "Colourful PE equipment from Davies Sports", -1.5, 800, 502)}</div></div>')

THUMB = ('/assets/awn6tkd1mu.jpg', '/assets/awn6tkd1mu.webp')
videos = ('<div class="two">' + S.video('876b53f66e1e95fa9b9ebb73a3c65b8d', 'imoves showreel', *THUMB)
          + S.video('876b53f66e1e95fa9b9ebb73a3c65b8d', 'imoves showreel (pink play button)', *THUMB, pink=True) + '</div>')

faq = S.faq([
    ('What are brain breaks?', '<p>Short breaks from learning that let children move, reset or change pace. Active Blasts are '
                               'ready-to-play brain breaks in three types: Get Energised, Get Focused and Be Calm.</p>'),
    ('How long are Active Blasts?', f'<p>{ph("Most last 2–10 minutes. [Range to confirm]")}</p>'),
    S.cost_faq(),
], heading='Example FAQs')

# Real quotes from the live homepage reviews (consent held for all, Ian 26 Nov 2026).
testimonials = S.testimonials(
    ('876b53f66e1e95fa9b9ebb73a3c65b8d', 'imoves showreel', *THUMB, 'Video testimonial card'),
    [("imoves is such an incredible resource because there's so many great videos on there that make it easy for the staff "
      'without having to spend lots of time preparing things.', 'Joe Chaplin', 'PE Lead, Windsor Community School'),
     ("We've seen a dramatic difference in children's attitudes to learning and concentration – it's been an amazing tool to "
      'upskill teachers.', 'Louise', 'Headteacher'),
     ('[Quote on morning engagement, wording to supply]', '[Name]', '[Role, school]')])

pricing = ('<div class="pricing-demo"><div class="card"><h3>Any package card</h3><p>…</p>' + S.member_pricing_line() + '</div></div>'
           + S.member_pricing_strip()
           + '<table class="matrix-demo"><tbody>' + S.member_table_row(5) + '</tbody></table>')

notes = ('<aside class="review-notes"><h2>For Ian: shared components, P0.12</h2>'
         '<p>Every rebuilt page will use these. Nothing here is on imoves.com or the development view. '
         'Things to check or decide:</p><ol>' + ''.join(f'<li>{esc(n)}</li>' for n in NOTES) + '</ol></aside>')

body = (f'<div class="wrap">{notes}<h1>Shared components</h1>'
        '<p>The building blocks from "Build handover: shared components" (30 Nov 2026), shown on their own. Resize the window or use a phone to see the phone layouts.</p></div>'
        + section('1. Brand foundations', f'<ul class="swatches">{swatches}</ul>{type_}')
        + section('2. Coloured sections and brush edges', '', 'Each coloured section starts and ends with a torn brush edge.')
        + bands
        + section('4. Buttons and links', buttons)
        + section('5. Painted circles, stickers and photos', circles)
        + section('6. Video player', videos, 'The site\'s own Cloudflare Stream player. Each play button is named for screen readers.')
        + section('7. FAQ accordion', faq, 'The first question starts open. The cost question goes on every product page.')
        + section('8. Testimonials', testimonials)
        + section('9. Member benefits (Davies Sports)', '', 'One component, one settings file. On product pages it sits after the testimonials and before the FAQs.')
        + S.member_benefits()
        + section('9b. Member benefits on the pricing page', pricing, 'A line on every card, a strip under the cards and a row in the comparison table.')
        + section('10. Placeholders', f'<p>{ph("Text in square brackets is a placeholder, for example [Offer to confirm]. It shows like this so it cannot be missed, and no page goes to staging while it has one.")}</p>'))

DEMO_CSS = '''<style>
.demo{padding-top:40px;padding-bottom:8px}.demo .row{display:flex;flex-wrap:wrap;gap:12px}
.swatches{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px;margin:0 0 24px}
.swatches li{display:flex;align-items:center;gap:8px;font-size:.95rem}.swatches span{width:36px;height:36px;border-radius:8px;border:1px solid #0001;flex:none}
.two{display:grid;grid-template-columns:1fr 1fr;gap:24px}@media(max-width:700px){.two{grid-template-columns:1fr}}
.review-notes{background:var(--pale);border-left:6px solid var(--orange);border-radius:12px;padding:20px 24px;margin:8px 0 32px}
.review-notes h2{font-size:1.4rem}.review-notes li{margin-bottom:6px}
.pricing-demo .card{max-width:320px;border:2px solid var(--lilac);border-radius:16px;padding:16px 20px;margin-bottom:16px}
.mb-line{font-weight:600;color:var(--blue);margin:0}.mb-strip{background:var(--blue25);border-radius:12px;padding:12px 18px;margin-bottom:16px}.mb-strip p{margin:0}
.matrix-demo{border-collapse:collapse}.matrix-demo td{border-bottom:1px solid var(--lilac);padding:8px 12px}.matrix-demo .y{color:var(--green);font-weight:700;text-align:center}
</style>'''

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(
    S.page('Shared components | imoves playground', 'Shared components for the rebuilt imoves pages.', body, extra_head=DEMO_CSS))
print('wrote', os.path.relpath(OUT, HERE))
