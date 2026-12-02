#!/usr/bin/env python3
"""Build the Davies Sports partnership page in the Playground: /partnership-davies-sports/.

    python3 playground/make-davies.py

From "Build handover - Davies Sports partnership (30 Nov 2026)" and its design canvas (Main and
Mobile boards), with the copy updated by "Build handover - Davies Sports 2027 offer, page v2 and
member benefits (2 Dec 2026)": Christine Wheatcroft's (Davies Sports) copy, category links and terms of
1 Dec 2026, and Ian's decisions of 2 Dec 2026:
  - the 2027 offer only: 15% off orders of £75 or more (ex VAT), 4 January to 31 December 2027;
  - the code is never shown (the terms say "your imoves member code");
  - savings recalculated at 15%; no new product photos (Ian, 2 Dec).
The offer figures come from member-benefits.json, so this page and every other page agree.

Title, meta description, social tags and the Organization data are copied unchanged from the live
page on `main` (the address stays /partnership-davies-sports/). BreadcrumbList data is built here.
Links to the Davies Sports site open in a new tab.
"""
import html, json, os, re, subprocess
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site', 'partnership-davies-sports', 'index.html')
MB = S.MB

# ---- the live page's head: title, description, social tags and Organization data, unchanged ---------
live = subprocess.run(['git', '-C', HERE, 'show', 'main:partnership-davies-sports/index.html'],
                      capture_output=True, text=True, check=True).stdout
head = live[:live.index('</head>')]
TITLE = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
DESC = html.unescape(re.search(r'<meta content="([^"]*)" name="description"', head).group(1)).strip()
META = ''.join(m for m in re.findall(r'<meta [^>]*>', head) if re.search(r'property="(og:|article:|fb:)|name="twitter:', m))
ORG = ''.join(s for s in re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S) if '"Organization"' in s)
CANONICAL = 'https://imoves.com/partnership-davies-sports'
SHIMG, DECO = '/shared/img/', '/partnership-davies-sports/deco/'
NEW_TAB = '<span class="sr-only"> (opens in a new tab)</span>'

def ext(href, text, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{esc(href)}" target="_blank" rel="noopener">{text}{NEW_TAB}</a>'

DISC, SPEND = MB['discount'], MB['min_spend']
LOGO = (f'<img src="{SHIMG}{esc(MB["partner_logo"])}" alt="Davies Sports: play, learn, compete" width="640" height="276"')

# ---- 1. hero ------------------------------------------------------------------------------------------
hero = S.band('blue25', f'''
<div class="dv-hero-grid">
  <div class="dv-hero-copy">
    <h1 class="kicker"><span class="dot" aria-hidden="true"></span>Partnership · Davies Sports</h1>
    <p class="headline">Our equipment and kit partner for everything imoves</p>
    <img class="dv-underline" src="{DECO}line-blue.svg" alt="" aria-hidden="true">
    <p class="lede">imoves schools get <strong>{esc(DISC)} off PE and sports equipment</strong> from Davies Sports when they spend {esc(SPEND)} or more (ex VAT), so your school budget goes further.</p>
    <div class="btn-row" id="hero-cta">{S.btn_trial('How members claim it', href='#claim')}{S.btn_demo('Become an imoves school', href='#join')}</div>
  </div>
  <div class="dv-hero-visual">
    <div class="dv-photo"><img src="{SHIMG}{esc(MB["image"])}" alt="Colourful PE equipment from Davies Sports, including beanbags, balls, catching sets, scarves and pool noodles" width="800" height="502"></div>
    <span class="dv-disc" aria-hidden="true"><img src="/shared/brush/circle-pink.svg" alt=""><span>{esc(DISC)}<small>off</small></span></span>
    <p class="dv-logo">{LOGO}></p>
  </div>
</div>''', cls='dv-hero')

# ---- 2. about Davies Sports (Christine's copy, 1 Dec 2026) ----------------------------------------------
FACTS = [('Made for schools', 'Every product from Davies Sports has been designed, curated and manufactured specifically for education.', 'blue'),
         ('Trusted by teachers', 'With a UK-based customer service team and a commitment to product quality, Davies Sports is rated ‘Excellent’ on Trustpilot.', 'orange'),
         ('Easy to order', 'Free next-day delivery on orders over £40*', 'purple'),
         ('Greener buying', 'Buy more sustainably for your school. Davies Sports is part of a carbon neutral company and committed to achieving Net Zero by 2040.', 'green')]
facts = ''.join(f'<li class="c-{c}"><strong>{esc(t)}</strong><span>{esc(d)}</span></li>' for t, d, c in FACTS)
about = f'''<section class="dv-about wrap" aria-labelledby="about-h">
<div class="dv-about-head">
  <div><p class="eyebrow">About Davies Sports</p><h2 id="about-h">A leading supplier of PE equipment that’s made for education</h2></div>
  <p class="intro">Davies Sports is more than an equipment supplier. By understanding the challenges and requirements of schools, its team sources high-quality PE products designed to support safe, engaging and effective physical activity for children of all ages and abilities.</p>
</div>
<ul class="dv-facts">{facts}</ul>
<p class="dv-small">*Ex VAT, on orders placed before 2pm on a weekday. Orders under £40 ex VAT have a £3.95 + VAT delivery charge.</p>
</section>'''

# ---- 3. everything in one place (Christine's eight categories and links, 1 Dec 2026) ---------------------
RANGE = [('PE essentials', 'https://www.daviessports.co.uk/products/pe-essentials', 'blue'),
         ('Gymnastics', 'https://www.daviessports.co.uk/products/all-sports/gymnastics', 'red'),
         ('Dance', 'https://www.daviessports.co.uk/products/all-sports/dance', 'purple'),
         ('PE packs and bundles', 'https://www.daviessports.co.uk/products/pe-essentials/pe-and-playtime-packs', 'orange'),
         ('Inclusive sports', 'https://www.daviessports.co.uk/products/send', 'pink'),
         ('Basketball', 'https://www.daviessports.co.uk/products/all-sports/basketball', 'green'),
         ('Football', 'https://www.daviessports.co.uk/products/all-sports/football?af_size=131539&af_size=131515&af_size=164247&af_size=192365&af_size=192294', 'blue'),
         ('Outdoor and playground', 'https://www.daviessports.co.uk/products/outdoor-and-playground?sort=price%2Brev', 'purple')]
rng = ''.join(f'<li>{ext(u, f"<span class=\"chip-dot c-{c}\" aria-hidden=\"true\"></span>{esc(t)}")}</li>' for t, u, c in RANGE)
range_ = S.band('peach', f'''
<p class="eyebrow">Everything in one place</p>
<h2 id="range-h">Refresh your PE cupboard, and much more</h2>
<p class="intro">From PE essentials to inclusive sports, the range covers what primary schools need for PE, sport, play and wellbeing.</p>
<ul class="dv-range">{rng}</ul>
<p class="dv-browse">{ext('https://www.daviessports.co.uk/primary', 'Browse the Davies Sports range')}</p>''', cls='dv-range-band', label='The Davies Sports range')

# ---- 4. member benefits: what 15% could mean ----------------------------------------------------------
cols = ['orange', 'pink', 'purple']
tiles = ''.join(f'<li style="--c:var(--{cols[i % 3]})"><span>Spend {esc(s["spend"])}</span><strong>Save {esc(s["save"])}</strong></li>'
                for i, s in enumerate(MB['savings']))
save = f'''<section class="dv-save wrap" aria-labelledby="save-h">
<div class="dv-save-copy">
  <p class="eyebrow">{esc(MB["eyebrow"])}</p>
  <h2 id="save-h">{esc(MB["headline"])}</h2>
  <p class="intro">Whether you’re replacing worn-out kit or buying for a new unit, {esc(DISC)} off adds up.</p>
  <p class="dv-offer">Spend {esc(SPEND)} for {esc(DISC)} off*</p>
</div>
<div class="dv-save-tiles">
  <h3>{esc(MB["savings_heading"])}</h3>
  <ul class="dv-tiles">{tiles}</ul>
  <p class="dv-small">*Illustrative savings based on eligible orders of {esc(SPEND)} or more (ex VAT) at the full {esc(DISC)} discount. Terms, conditions and product exclusions apply.</p>
</div>
</section>'''

# ---- 5. how to claim ------------------------------------------------------------------------------------
STEPS = [('Be an imoves school', 'The discount is for schools with a paid imoves subscription.', 'orange'),
         ('Get your member code', 'We share the code with members directly, so it stays exclusive to imoves schools.', 'purple'),
         ('Order online or by phone', f'Spend {SPEND} or more (ex VAT), then enter the code at checkout on the Davies Sports website, or quote it when you order by phone.', 'green')]
steps = ''.join(f'<li>{S.num(i + 1, c)}<h3>{esc(t)}</h3><p>{esc(d)}</p></li>' for i, (t, d, c) in enumerate(STEPS))
TERMS = (f'Quote your imoves member code for {DISC} off your order with Davies Sports. The code can be used on more than one order and '
         f'applies when the basket value reaches {SPEND} ex VAT. Valid from 4 January 2027 until 31 December 2027. If your school is already '
         'in a Findel price group, that arrangement replaces the imoves offer: two offers can’t be used at the same time. Product exclusions '
         'apply, including items marked “no further discount”, clearance items and some third-party lines. Every item in the basket must '
         'qualify for the discount to be applied. Davies Sports reserves the right to withdraw this offer at any time without prior notice. '
         'Free next-day delivery on orders of £40 or more ex VAT placed before 2pm on a weekday. Orders under £40 ex VAT are charged £3.95 + VAT for delivery.')
claim = S.band('lilac', f'''
<p class="eyebrow">For imoves members</p>
<h2 id="claim-h">How to claim your {esc(DISC)} discount</h2>
<ol class="dv-steps">{steps}</ol>
<div class="dv-panel">
  <p><strong>Already an imoves school?</strong>
    <span>Log in to find your member code. {ph('[Where members find the code: platform, welcome email or newsletter. To confirm]')}</span>
    <span>We sometimes share the discount at special events too, such as Active Advent.</span></p>
  <a class="btn dv-btn-purple" href="{S.LOGIN}">Log in for your code</a>
</div>
<p class="dv-existing"><strong>Already buy from Davies Sports with your own discount?</strong> If your school is in a Findel price group, your existing pricing stays in place, and the imoves offer can’t be added on top.</p>
<p class="dv-small dv-terms"><strong>Terms:</strong> {esc(TERMS)}</p>''', cls='dv-claim', id='claim', label='How to claim your discount')

# ---- 6. final band: not an imoves school yet? -------------------------------------------------------------
contact = (f'<div class="dv-contact">{LOGO.replace("Davies Sports: play, learn, compete", "Davies Sports")} loading="lazy">'
           '<p>Questions about an order? Contact Davies Sports on <a href="tel:+443451204515">0345 120 4515</a> or '
           '<a href="mailto:enquiries@daviessports.co.uk">enquiries@daviessports.co.uk</a>.</p></div>')
final = S.final_band('Not an imoves school yet?',
                     'Get high-quality PE, dance, active learning and Active Blasts for your whole school, plus member benefits like this one.',
                     [S.btn_trial(), S.btn_demo(on_dark=True), f'<a class="dv-prices" href="{S.PRICING}">See prices</a>'],
                     visual=contact, id='join',
                     note='The Davies Sports discount is for schools with a paid subscription. It isn’t included in the free trial.')
final = final.replace('class="band band--purple final-band', 'class="band band--purple dv-final final-band', 1)

# ---- structured data built for this page ----------------------------------------------------------------
BREAD = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://imoves.com/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'Davies Sports partnership', 'item': CANONICAL}]}
SCHEMA = ORG + f'<script type="application/ld+json">{json.dumps(BREAD, ensure_ascii=False)}</script>'

body = hero + about + range_ + save + claim + final
extra = META + SCHEMA + f'<link rel="stylesheet" href="{S.bust("/partnership-davies-sports/davies.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=extra, footer_joined=True,
                                              extra_end=S.trial_bar('imoves', S.TRIAL)))
print('wrote', os.path.relpath(OUT, HERE))
