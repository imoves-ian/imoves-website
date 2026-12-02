#!/usr/bin/env python3
"""Build the Contact page in the Playground: /contact-us/.

    python3 playground/make-contact.py

From the Contact boards of the About Us and Contact canvas (Stage B v1, 15 Nov 2026: Contact desktop
and Contact mobile) and "About Us and Contact Stage B v1 - design, decisions and placeholders", brought
up to date with what has been decided since (Ian, 2 Dec 2026):
  - phone hours Monday to Friday, 9am to 5pm;
  - support@imoves.com for every kind of enquiry (no separate sales address);
  - one booking calendar: Imogen's (S.DEMO), as on every rebuilt page;
  - "See prices" goes to /pricing/, the Help centre to /help/ (the header's "Help and support"),
    training enquiries to the Teacher training form, groups of schools to Working across schools.
No form, and no trial or demo sales sections (the Stage A/B decision). The social links are in the
footer directly below, so the board's "Follow us" row is not repeated.

Title, meta description, social tags and the Organization data are copied unchanged from the live
page on `main` (the address stays /contact-us/; /contact already forwards here). BreadcrumbList data is
built for this page.
"""
import html, json, os, re, subprocess
import shared as S
from shared import esc

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site', 'contact-us', 'index.html')

live = subprocess.run(['git', '-C', HERE, 'show', 'main:contact-us/index.html'], capture_output=True, text=True, check=True).stdout
head = live[:live.index('</head>')]
TITLE = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
DESC = html.unescape(re.search(r'<meta content="([^"]*)" name="description"', head).group(1)).strip()
META = ''.join(m for m in re.findall(r'<meta [^>]*>', head) if re.search(r'property="(og:|article:|fb:)|name="twitter:', m))
ORG = ''.join(s for s in re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S) if '"Organization"' in s)
CANONICAL = 'https://imoves.com/contact-us'
DECO, BR = '/contact-us/deco/', '/shared/brush/'

PHONE, TEL = '0114 266 1061', 'tel:+441142661061'
EMAIL = 'support@imoves.com'
MAIL = f'mailto:{EMAIL}'
HOURS = 'Monday to Friday, 9am to 5pm'

def icon(path):
    return (f'<svg aria-hidden="true" viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2.8" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{path}"/></svg>')

# ---- 1. hero ------------------------------------------------------------------------------------------
hero = S.band('lilac', f'''
<h1 class="headline">Contact us</h1>
<img class="ct-underline" src="{DECO}line-purple.svg" alt="" aria-hidden="true">
<p class="lede">Tell us what you need and we’ll make sure the right person gets back to you.</p>
<div class="btn-row ct-quick"><a class="btn btn-primary" href="{TEL}">Call us</a><a class="btn btn-secondary" href="{MAIL}">Email us</a></div>''',
                cls='ct-hero')

# ---- 2. how can we help? four routes -------------------------------------------------------------------
ROUTES = [
    ('Buying for your school', 'Questions about subscriptions, prices or how to pay.', 'peach', 'orange',
     'M4 6 H8 L11 22 H27 L30 10 H9 M12 28 A2 2 0 1 0 16 28 A2 2 0 1 0 12 28 M22 28 A2 2 0 1 0 26 28 A2 2 0 1 0 22 28',
     [('See prices', S.PRICING), (f'Call {PHONE}', TEL), (EMAIL, MAIL)]),
    ('Existing customers', 'Help logging in, finding resources or managing your account.', 'blue25', 'blue',
     'M17 4 A13 13 0 1 0 17 30 A13 13 0 1 0 17 4 M13 13 A4 4 0 1 1 18 17 Q17 18 17 20 M17 24 V25',
     [(EMAIL, MAIL), ('Help centre', '/help/'), ('Log in', S.LOGIN)]),
    ('Training and organisations', 'Staff training, or imoves across a trust, local authority or network.', 'pink25', 'pink',
     'M7 10 A4 4 0 1 0 15 10 A4 4 0 1 0 7 10 M19 10 A4 4 0 1 0 27 10 A4 4 0 1 0 19 10 M3 28 Q3 18 11 18 Q19 18 19 28 M17 20 Q19 18 23 18 Q31 18 31 28',
     [('Enquire about training', '/cpd-for-primary-school-teachers/#enquire'), ('Working across schools', '/mats/')]),
    ('General enquiries', 'Anything else. We’ll pass it to the right person.', 'pale', 'purple',
     'M4 8 H30 V26 H4 Z M4 8 L17 18 L30 8',
     [(EMAIL, MAIL), (f'Call {PHONE}', TEL)]),
]
cards = ''.join(
    f'<li class="ct-route bg-{bg}"><span class="ct-icon c-{c}"><img src="{BR}circle-{c}.svg" alt="" aria-hidden="true">{icon(p)}</span>'
    f'<h3>{esc(t)}</h3><p>{esc(d)}</p><ul>' + ''.join(f'<li><a href="{esc(u)}">{esc(lt)}</a></li>' for lt, u in links) + '</ul></li>'
    for t, d, bg, c, p, links in ROUTES)
routes = f'''<section class="ct-routes wrap" aria-labelledby="routes-h">
<h2 id="routes-h">How can we help?</h2>
<ul class="ct-cards">{cards}</ul>
</section>'''

# ---- 3. contact details and "prefer to talk" ----------------------------------------------------------------
details = f'''<section class="ct-details wrap" aria-labelledby="details-h">
<div class="ct-grid">
  <div class="ct-box">
    <h2 id="details-h">Contact details</h2>
    <div class="ct-item"><h3>Phone</h3><a class="ct-big" href="{TEL}">{PHONE}</a><span>{HOURS}</span></div>
    <div class="ct-item"><h3>Email</h3><a class="ct-mail" href="{MAIL}">{EMAIL}</a><span>For every kind of enquiry</span></div>
    <div class="ct-item"><h3>Post</h3><address>imoves<br>109 Rustlings Road<br>Sheffield S11 7AB</address></div>
    <p class="ct-company">imoves active education ltd, trading as imoves. Registered in England and Wales, company number 07234665. VAT number 990 2257 12.</p>
  </div>
  <div class="ct-talk">
    <h2>Prefer to talk it through?</h2>
    <p>Book a short call with Imogen at a time that suits you.</p>
    {S.btn_trial('Book a call', href=S.DEMO)}
  </div>
</div>
</section>'''

BREAD = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://imoves.com/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'Contact us', 'item': CANONICAL}]}
SCHEMA = ORG + f'<script type="application/ld+json">{json.dumps(BREAD, ensure_ascii=False)}</script>'

body = hero + routes + details
extra = META + SCHEMA + f'<link rel="stylesheet" href="{S.bust("/contact-us/contact.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=extra))
print('wrote', os.path.relpath(OUT, HERE))
