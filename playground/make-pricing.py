#!/usr/bin/env python3
"""Build the Pricing page in the Playground: /pricing/.

    python3 playground/make-pricing.py

From "Build handover: Pricing (v3)" (30 Nov 2026) and its design canvas (Main desktop,
PricingMobileV3 phone), copy word for word, with Ian's answers of 2 Dec 2026:
  - comparison: online CPD is included in all five subscriptions; lesson plans and objectives are not
    in Active Blasts; progression and assessment are not in Active Learning; Dance keeps its
    progression tick. Nothing is "being confirmed" any more, so that key is gone;
  - Good to know: annual subscriptions only, with the renewal terms of the Terms and Conditions;
    the way to ask for an invoice comes with the payment pages, which Ian is doing separately;
  - a link to the Terms and Conditions under Good to know;
  - Buy now: today's checkout pages until the routes for each school type are settled (later).
Prices and checkout links come from content/facts.json ("pricing"); the Davies Sports lines from
member-benefits.json. Title, meta description, social tags and structured data are copied unchanged
from the live page on `main`. On phones the desktop wording is used (handover rule), with the phone
board's layout: price beside each name, "Compare two subscriptions" and a sticky school-type bar.
"""
import html, os, re, subprocess
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site', 'pricing', 'index.html')
PR = S.F['pricing']
TYPES = PR['school_types']
DEF = [t['key'] for t in TYPES].index(PR['default_type'])
T0 = TYPES[DEF]
PROD = {p['key']: p for p in PR['products']}
ORDER = ['school', 'pe', 'dance', 'learning', 'blasts']
PKG = S.F['packages']
TINT = {'pink': 'pink25', 'orange': 'peach', 'blue': 'blue25', 'purple': 'lilac', 'red': 'red25'}
CANONICAL = 'https://imoves.com/pricing'

# ---- the live page's head: title, description, social tags and schema, unchanged ------------------
live = subprocess.run(['git', '-C', HERE, 'show', 'main:pricing/index.html'], capture_output=True, text=True, check=True).stdout
head = live[:live.index('</head>')]
TITLE = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
DESC = html.unescape(re.search(r'<meta content="([^"]*)" name="description"', head).group(1))
META = ''.join(m for m in re.findall(r'<meta [^>]*>', head)
               if re.search(r'property="(og:|article:|fb:)|name="twitter:', m))
SCHEMA = ''.join(re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S))

# ---- pieces that change with the school type (pricing.js swaps them) -----------------------------
def price(k):
    p = PROD[k]['prices']
    data = ''.join(f' data-{t["key"]}="{v}"' for t, v in zip(TYPES, p))
    return f'<span class="amt" data-price{data}>£{p[DEF]}</span>'

def tword(field):
    """A word that follows the school type: name ("Primary"), lower ("primary") or phase."""
    vals = {t['key']: (t['name'].lower() if field == 'lower' else t[field]) for t in TYPES}
    data = ''.join(f' data-{k}="{esc(v)}"' for k, v in vals.items())
    return f'<span data-tword{data}>{esc(vals[T0["key"]])}</span>'

def buy(k, cls='btn buy'):
    p = PROD[k]
    labels = ''.join(f' data-label-{t["key"]}="Buy {esc(p["name"])} for {"an" if t["key"] == "infant" else "a"} {t["name"].lower()} school"' for t in TYPES)
    return (f'<a class="{cls}" href="{esc(p["checkout"])}" data-buy{labels} '
            f'aria-label="Buy {esc(p["name"])} for a {T0["name"].lower()} school">Buy now</a>')

def type_picker(name, cls, legend=None, small=False):
    """A school-type choice: real radio buttons, styled as tiles (hero) or a pill switch (table, phone bar)."""
    def sub(t):
        return '' if small else f'<small>{esc(t["phase"])}</small>'
    opts = ''.join(f'<label><input type="radio" name="{name}" value="{t["key"]}" data-type-pick{" checked" if i == DEF else ""}>'
                   f'<span><strong>{esc(t["name"])}</strong>{sub(t)}</span></label>'
                   for i, t in enumerate(TYPES))
    lg = f'<legend>{esc(legend)}</legend>' if legend else f'<legend class="sr-only">School type</legend>'
    return f'<fieldset class="{cls}">{lg}<div class="opts">{opts}</div></fieldset>'

# ---- 1. hero ------------------------------------------------------------------------------------
hero = S.band('lilac', f'''<div class="pr-hero-grid">
  <div class="pr-hero-copy">
    <h1 class="kicker"><span class="dot" aria-hidden="true"></span>imoves prices and subscriptions</h1>
    <p class="headline">Find the right subscription for your school.</p>
    <span class="underline" aria-hidden="true"></span>
    <p class="lede">Five whole-school subscriptions. Choose your school type to see prices.</p>
  </div>
  <div class="pr-hero-pick" id="hero-pick">
    {type_picker('type-hero', 'type-tiles', legend='Your school type')}
    <p class="vat">Prices are per school, per year, excluding VAT.</p>
  </div>
</div>''', cls='pr-hero', label='imoves prices and subscriptions')

# ---- 2. prices: Active School panel, four cards, Davies Sports strip -----------------------------
CARD = {
    'pe': ('The complete PE curriculum', 'A progressive Primary PE curriculum for every year group, from EYFS to Year 6.', 'Includes dance'),
    'dance': ('A dedicated dance curriculum', f'{S.COUNT["dance_styles"]} styles and topics, with child-facing demonstrations and bespoke music.', 'Also included in Primary PE'),
    'learning': ('Learning through movement', f'{S.COUNT["active_lessons"]} active lessons across the curriculum, plus PSHE and wellbeing as a bonus.', 'Includes every Active Blast'),
    'blasts': ('Movement breaks', f'{S.COUNT["blasts"]} short Active Blasts to energise, focus and calm.', 'Also included in Active Learning'),
}
school = PROD['school']
school_card = f'''<article class="as-card">
  <div class="as-copy">
    <p class="pill">The complete package</p>
    <h3>Active School <span class="m-price">{price('school')}</span></h3>
    <p>Everything in Primary PE and Active Learning, in one subscription: the PE curriculum (including dance), active lessons, every Active Blast, and PSHE and wellbeing as a bonus.</p>
    {S.member_pricing_line(full=True)}
    <a class="about d-only" href="{PKG['school']['page']}">About Active School</a>
  </div>
  <div class="as-buy">
    <p class="price-line">{price('school')}<span>per year + VAT</span></p>
    <p class="for">{tword('name')} school</p>
    {buy('school')}
    <a class="about m-only" href="{PKG['school']['page']}">About Active School</a>
  </div>
</article>'''

def card(k):
    tag, d, rel = CARD[k]
    p, c = PKG[k], PKG[k]['colour']
    return f'''<article class="p-card c-{c}">
  <div class="p-head t-{TINT[c]}"><h3>{esc(PROD[k]['name'])}</h3><span class="m-price">{price(k)}</span><p>{esc(tag)}</p></div>
  <div class="p-body">
    <p>{esc(d)}</p>
    <p class="rel">{esc(rel)}</p>
    {S.member_pricing_line()}
    <p class="price-line">{price(k)}<span>per year + VAT</span></p>
    {buy(k)}
    <a class="about" href="{p['page']}">About {esc(PROD[k]['name'])}</a>
  </div>
</article>'''

prices = f'''<section class="pr-prices wrap" aria-labelledby="prices-h">
  <div class="sec-head">
    <h2 id="prices-h">Prices for {tword('lower')} schools</h2>
    <p class="d-only"><strong>{tword('name')}: {tword('phase')}</strong></p>
  </div>
  {school_card}
  <div class="p-cards">{''.join(card(k) for k in ORDER[1:])}</div>
  <p class="checkout-note">{ph('[Buy now goes to today’s checkout pages: the route for each school type, and checkout showing these prices, to confirm before staging]')}</p>
  {S.member_pricing_strip()}
</section>'''

# ---- 3. comparison: one table; on phones it shows two chosen subscriptions ------------------------
Y, N = 'Y', 'N'
GROUPS = [
    ('Curriculum', 'orange', [
        ('Primary PE curriculum', 'Progressive PE for every year group', [Y, Y, N, N, N]),
        ('Dance curriculum', f'{S.COUNT["dance_styles"]} styles and topics, EYFS to Year 6', [Y, Y, Y, N, N]),
        ('Active lessons', f'{S.COUNT["active_lessons"]} active lessons across the curriculum', [Y, N, N, Y, N])]),
    ('Movement breaks and wellbeing', 'red', [
        ('Every Active Blast', f'{S.COUNT["blasts"]} short movement breaks', [Y, N, N, Y, Y]),
        ('PSHE and wellbeing', 'A bonus with Active Learning and Active School', [Y, N, N, Y, N])]),
    ('Planning, progression and assessment', 'blue', [
        ('Curriculum Planner', 'Plan PE and dance across the year', [Y, Y, Y, N, N]),
        ('Lesson plans and objectives', 'Ready-to-teach structure for each lesson', [Y, Y, Y, Y, N]),   # Ian 2 Dec: not in Active Blasts
        ('Progression', 'How learning builds through the year groups', [Y, Y, Y, N, N]),                # Ian 2 Dec: not in Active Learning; Dance kept
        ('Assessment', 'Assessment Snapshots for PE', [Y, Y, N, N, N])]),                                # Ian 2 Dec: not in Active Learning
    ('Teacher support', 'purple', [
        ('Child-facing demonstration videos', 'Children follow the movement on screen', [Y] * 5),
        ('Teaching guidance', 'Tips and instructions within each activity', [Y] * 5),
        ('Online CPD', 'Short professional learning videos for staff', [Y] * 5)]),                       # Ian 2 Dec: in all five
] + ([('Member benefits', 'blue', [(S.MB['offer_short'], 'PE and sports equipment for your school', [Y] * 5)])] if S.MB['enabled'] else []) + [
    ('School access', 'pink', [
        ('Whole-school access', 'Every teacher in your school', [Y] * 5),
        ('Annual subscription', 'Twelve months, renewed each year', [Y] * 5)]),
]
TICK = ('<svg class="ico" role="img" aria-label="Included" viewBox="0 0 22 22"><circle class="bg" cx="11" cy="11" r="10"/>'
        '<path class="mk" d="M6 11 L9.5 14.5 L16 7.5"/></svg>')
DASH = ('<svg class="ico" role="img" aria-label="Not included" viewBox="0 0 22 22"><path class="no" d="M6 11 H16"/></svg>')
def _decor(svg):
    return re.sub(r'role="img" aria-label="[^"]*"', 'aria-hidden="true"', svg)
KEY = f'<ul class="key" aria-label="Key"><li>{_decor(TICK)}Included</li><li>{_decor(DASH)}Not included</li></ul>'

cols = ''.join(f'<th scope="col" class="col c{i} c-{PKG[k]["colour"]}{" as" if k == "school" else ""}"><span class="bar" aria-hidden="true"></span>'
               f'<span class="n">{esc(PROD[k]["name"])}</span><span class="pp">{price(k)}</span>{buy(k, "btn buy sm")}</th>'
               for i, k in enumerate(ORDER))
rows = []
for gi, (g, c, items) in enumerate(GROUPS):
    rows.append(f'<tbody><tr class="grp"><th scope="colgroup" colspan="6"><span class="dot c-{c}" aria-hidden="true"></span>{esc(g)}</th></tr>')
    for t, d, v in items:
        cells = ''.join(f'<td class="c{i}">{TICK if x == Y else DASH}</td>' for i, x in enumerate(v))
        rows.append(f'<tr><th scope="row"><strong>{esc(t)}</strong><span>{esc(d)}</span></th>{cells}</tr>')
    rows.append('</tbody>')

pickers = ''.join(
    f'<fieldset class="two-pick" data-slot="{slot}"><legend>{label}</legend><div class="opts">'
    + ''.join(f'<label class="c-{PKG[k]["colour"]}"><input type="radio" name="cmp-{slot}" value="{i}"{" checked" if i == dflt else ""}>'
              f'<span><span class="dot" aria-hidden="true"></span>{esc(PROD[k]["name"])}</span></label>' for i, k in enumerate(ORDER))
    + '</div></fieldset>'
    for slot, label, dflt in (('a', 'Compare', 0), ('b', 'with', 3)))

compare = f'''<section class="pr-compare" id="compare" aria-labelledby="cmp-h"><div class="wrap"><div class="sec-head">
  <div>
    <h2 id="cmp-h"><span class="d-only">Compare what’s included</span><span class="m-only">Compare two subscriptions</span></h2>
    <p class="d-only">What each subscription gives your school.</p><p class="m-only">Choose any two to see what each one includes.</p>
  </div>
  {KEY}
</div>
<div class="m-only two-pickers">{pickers}</div>
<div class="tbl-box">
<table class="cmp-table" id="cmp-table" data-a="0" data-b="3" aria-labelledby="cmp-h">
  <thead><tr><th scope="col" class="lead">
    <span class="lbl">Showing prices for</span>
    {type_picker('type-table', 'type-pill', small=True)}
    <span class="sub">{tword('phase')} · per year, excluding VAT</span>
  </th>{cols}</tr></thead>
  {''.join(rows)}
</table>
</div></div></section>'''

# ---- 4. good to know -----------------------------------------------------------------------------
FACTS = [
    ('Annual subscription', 'Twelve months of access, renewed each year. We’ll send your renewal invoice about a month before, and you can cancel any time before the renewal date.', 'purple'),
    ('Prices exclude VAT', 'VAT is added at checkout.', 'orange'),
    ('Whole-school access', 'Every teacher in your school can use it.', 'pink'),
    ('Paying by invoice', 'Payment is due within 14 days of the invoice date. [How to ask for an invoice: to add with the payment pages]', 'green'),
    ('Training is separate', 'Online courses and workshops are booked separately.', 'blue'),
]
gtk = f'''<section class="pr-gtk wrap" aria-labelledby="gtk-h">
  <h2 id="gtk-h">Good to know</h2>
  <ul class="gtk">{''.join(f'<li class="c-{c}"><strong>{esc(t)}</strong><span>{ph(d)}</span></li>' for t, d, c in FACTS)}</ul>
  <p class="terms">Full details are in our <a href="/terms-and-conditions/">terms and conditions</a>.</p>
  <p class="try">Prefer to try imoves first? <a href="{S.TRIAL}">Start a free {S.F["trial_days"]}-day trial</a></p>
</section>'''

# ---- 5. questions, straight into the footer --------------------------------------------------------
help_ = S.band('purple', f'''<div class="pr-help">
  <div>
    <h2>Questions before you buy?</h2>
    <p class="big">Call <a href="tel:+441142661061">0114 266 1061</a>, <a href="/contact-us/">contact us</a> or <a href="{S.DEMO}">book a demo</a>, and we’ll help you choose.</p>
  </div>
  <div class="several">
    <p class="t">Buying for several schools?</p>
    <p>Trusts, local authorities and school networks can arrange access and support across their schools.</p>
    <a href="/mats/">Working across schools</a>
  </div>
</div>''', cls='into-footer pr-help-band', label='Questions before you buy?')

sticky = (f'<div class="type-bar" id="type-bar" hidden><span>Prices<br>for</span>'
          f'{type_picker("type-bar", "type-pill", small=True)}</div>')

body = hero + prices + compare + gtk + help_
head = META + SCHEMA + f'<link rel="stylesheet" href="{S.bust("/pricing/pricing.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=head, footer_joined=True,
                                              extra_end=sticky + f'<script src="{S.bust("/pricing/pricing.js")}" defer></script>'))
print('wrote', os.path.relpath(OUT, HERE))
