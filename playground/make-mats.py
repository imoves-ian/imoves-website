#!/usr/bin/env python3
"""Build the Working Across Schools page in the Playground: /mats/.

    python3 playground/make-mats.py

From "Working Across Schools page v3 - brought up to date and ready to build (2 Dec 2026)" and its
design canvas (Desktop V3, Mobile V2), copy word for word, built on the shared components (shared.py)
like the other rebuilt pages. Ian, 2 Dec 2026: the Sheffield Hallam evidence appears on this page too;
the platform will provide usage reports for each school and across a group.

Title, meta description, social tags and the Organization data are copied unchanged from the live
page on `main` (the address stays /mats/). BreadcrumbList data is built for this page.

The page's main action is a conversation, not the trial: the hero and phone bar say "Discuss working
across schools" and go to the "Start a conversation" section; "Book a call" opens Imogen's booking
page (the link the live page uses). The phone bar is the shared trial bar with its action option.

Pictures: every photo on the canvas is already on the site (matched by file fingerprint) and is copied
into site/mats/img with WebP. On phones the desktop wording is used throughout (handover rule); the
three "why" ideas and the three ways of working stack instead of the canvas's phone tabs and accordion,
so nothing is hidden behind a tap.
"""
import html, json, os, re, subprocess
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site', 'mats', 'index.html')

# ---- the live page's head: title, description, social tags and Organization data, unchanged ---------
live = subprocess.run(['git', '-C', HERE, 'show', 'main:mats/index.html'], capture_output=True, text=True, check=True).stdout
head = live[:live.index('</head>')]
TITLE = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
DESC = html.unescape(re.search(r'<meta content="([^"]*)" name="description"', head).group(1)).strip()
META = ''.join(m for m in re.findall(r'<meta [^>]*>', head) if re.search(r'property="(og:|article:|fb:)|name="twitter:', m))
ORG = ''.join(s for s in re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S) if '"Organization"' in s)
CANONICAL = 'https://imoves.com/mats'   # live address, no-slash form, as the other rebuilt pages
IMG, DECO, BR = '/mats/img/', '/mats/deco/', '/shared/brush/'
TALK = '#talk'
C = S.COUNT

def pic(name, alt='', w=800, h=450, cls='', lazy=True):
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="{IMG}{name}.webp" type="image/webp"><img{c} src="{IMG}{name}.jpg" alt="{esc(alt)}" '
            f'width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}></picture>')
def deco(src, cls):
    return f'<img class="{cls}" src="{src}" alt="" aria-hidden="true">'
def circle(colour, inner, cls='mt-circle'):
    return f'<span class="{cls} c-{colour}"><img src="{BR}circle-{colour}.svg" alt="" aria-hidden="true"><span>{inner}</span></span>'
def icon(path):
    return (f'<svg aria-hidden="true" viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2.8" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{path}"/></svg>')

# ---- 1. hero -----------------------------------------------------------------------------------------
hero = S.band('lilac', f'''
<div class="mt-hero-grid">
  <div class="mt-hero-copy">
    <h1 class="kicker"><span class="dot" aria-hidden="true"></span>Working across schools</h1>
    <p class="headline">More schools moving. One shared purpose.</p>
    {deco(DECO + 'line-purple.svg', 'mt-underline')}
    <p class="lede">When schools work towards a shared goal, they build momentum, learn from each other and make movement part of everyday school life, together.</p>
    <p class="mt-for">For multi-academy trusts, local authorities, public health teams, Active Partnerships and school networks.</p>
    <div class="btn-row" id="hero-cta">{S.btn_trial('Discuss working across schools', href=TALK)}{S.btn_demo('Book a call')}</div>
  </div>
  <div class="mt-hero-visual">
    {deco(DECO + 'fly-pink.svg', 'mt-hero-fly')}
    <figure class="mt-hero-main">{pic('teachers-training', 'Teachers from different schools laughing and moving together in an imoves training session', 500, 281, lazy=False)}</figure>
    <figure class="mt-hero-small">{pic('class-following-video', 'A class following an imoves movement video', lazy=False)}</figure>
    <figure class="mt-hero-small2">{pic('dancing-ribbons', 'Children dancing with ribbons', 860, 658, lazy=False)}</figure>
  </div>
</div>''', cls='mt-hero')

# ---- 2. why work across schools -----------------------------------------------------------------------
PILLARS = [('A shared purpose', 'Every school working towards the same ambition for children’s movement, in a way that fits its own setting.',
            'purpose-dancing', 'Teachers from different schools practising a dance together at an imoves training day', 'purple', -1.5),
           ('Collective momentum', 'Schools see what others are doing, share ideas and spur each other on. Enthusiasm travels from school to school.',
            'momentum-laughing', 'Teachers laughing together during an imoves training session', 'pink', 1.5),
           ('Practical support to make it happen', 'Training and support for school leads and teachers, so a shared ambition becomes everyday practice.',
            'support-workshop', 'School staff taking part in an imoves workshop in a hall', 'orange', -1)]
pillars = ''.join(f'<li class="pl"><div class="pl-media" style="--tilt:{t}deg">{pic(img, alt, cls="pl-img")}{S.num(i + 1, c, large=True)}</div>'
                  f'<h3>{esc(title)}</h3><p>{esc(d)}</p></li>' for i, (title, d, img, alt, c, t) in enumerate(PILLARS))
ALSO = [('Greater reach across your schools', 'blue'), ('Fair access for every school', 'green'),
        ('A clear view of engagement, so you know where to help', 'red')]
also = ''.join(f'<li><span class="chip-dot c-{c}" aria-hidden="true"></span>{esc(t)}</li>' for t, c in ALSO)
why = f'''<section class="mt-why wrap" aria-labelledby="why-h">
<h2 id="why-h">Why work across schools?</h2>
<p class="intro">When schools share an ambition, change no longer depends on one enthusiastic teacher. Ideas spread, confidence grows and movement becomes part of everyday school life, across every school.</p>
<ol class="pillars">{pillars}</ol>
<div class="also"><strong>Also:</strong><ul>{also}</ul></div>
<p class="mt-closing">Bigger isn't automatically better. Collective action, with practical support, is what makes the difference.</p>
</section>'''

# ---- 3. what imoves brings ----------------------------------------------------------------------------
BRINGS = [('Educational resources',
           f'{C["active_lessons"]} active lessons, {C["blasts"]} Active Blasts and {C["dance_styles"]} dance styles and topics across Primary PE, Dance, Active Learning and Active Blasts, with PSHE and wellbeing.',
           'purple', 'M4 7 H14 Q17 7 17 10 V29 Q17 26 14 26 H4 Z M30 7 H20 Q17 7 17 10 V29 Q17 26 20 26 H30 Z'),
          ('Teacher development', 'Online CPD included with every subscription, plus live and face-to-face training where agreed.',
           'pink', 'M4 5 H30 V21 H4 Z M11 29 L17 21 L23 29 M10 15 L15 11 L19 14 L24 9'),
          ('Practical implementation', 'Onboarding, support for school leads and champions, rollout materials and follow-up.',
           'orange', 'M5 8 L8 11 L13 5 M17 8 H29 M5 18 L8 21 L13 15 M17 18 H29 M5 28 H13 M17 28 H29')]
brings_html = ''.join(f'<li>{circle(c, icon(p), "mt-circle mt-icon")}<h3>{esc(t)}</h3><p>{esc(d)}</p></li>' for t, d, c, p in BRINGS)
brings = S.band('lilac', f'''
<h2 id="brings-h">What imoves brings</h2>
<p class="intro">We can provide our complete Active School programme or focus on particular areas, such as PE, Dance or Active Learning, depending on what your schools need.</p>
<ul class="brings">{brings_html}</ul>
<div class="brings-foot"><p><strong>Usage reports for each school and across your group</strong> show how imoves is being used and where schools may need more help. They show engagement, not measured activity levels.</p>
<p>For school leads and champions: <a href="/teacher-knowledge-hub/creating-an-active-school/">our free guide to creating an active school →</a></p>
<p class="mt-tool">Movement is a tool, not another task to fit in.</p></div>''', cls='mt-brings', label='What imoves brings')

# ---- 4. trusted by schools ----------------------------------------------------------------------------
proof = f'''<section class="mt-proof wrap" aria-labelledby="proof-h">
<h2 id="proof-h">Trusted by schools</h2>
<div class="proof-grid">
  <div class="tq">
    {pic('class-following-video', 'A class following an imoves movement video in their classroom', cls='tq-img')}
    <span class="tq-mark" aria-hidden="true">“</span>
    <figure class="tq-main"><blockquote><p>Our school has been using imoves for 8 years now and we love it. It is very accessible for people who aren’t confident in teaching dance.</p></blockquote>
      <figcaption><strong>Pete Kerwood</strong>, PE Lead, Applegarth Academy</figcaption></figure>
    <figure class="tq-small"><blockquote><p>“Fantastic planning resources, adaptable to any setting. Flexible curriculum paths.”</p></blockquote>
      <figcaption><strong>T Jackson</strong>, Head Teacher, Captain Shaws Primary School</figcaption></figure>
  </div>
  <ul class="tiles">
    <li class="tile tile-afpe">{S.afpe_badge()}<p><strong>{esc(S.F["afpe"]["title"])}</strong>{esc(S.F["afpe"]["caption"])}</p></li>
    <li class="tile tile-research">{circle('blue', '<b>+8</b><small>active mins<br>a day</small>', 'mt-circle mt-stat')}
      <p><strong>The least active children gained the most</strong>With imoves active lessons and movement breaks, they gained almost 8 more minutes of moderate to vigorous activity across the school day. Sheffield Hallam University, 2018. <a href="/active-learning-research/">Read the research</a></p></li>
    <li class="tile tile-groups">{circle('orange', icon('M4 30 V16 L10 11 L16 16 V30 M18 30 V12 L24 7 L30 12 V30 M2 30 H32'), 'mt-circle mt-stat')}
      <p><strong>Experience with groups of schools</strong>{ph('[Verified example, for instance training staff from a trust or local network of schools — to supply]')}</p></li>
  </ul>
</div>
</section>'''

# ---- 5. ways to work together -------------------------------------------------------------------------
WAYS = [('Central Licensing', 'You arrange access to imoves for your schools.',
         'Schools use the resources with our standard online support and guidance. Your organisation leads the rollout.',
         'groups that already have people in place to lead and support schools.', 'orange',
         'M5 14 A7 7 0 1 0 19 14 A7 7 0 1 0 5 14 M17 19 L30 30 M26 26 L29 23 M23 23 L26 20'),
        ('Supported Implementation', 'We help your schools get started and keep going.',
         'Alongside access: agreed training, support for school leads and champions, and follow-up.',
         'groups who want help introducing imoves consistently across their schools.', 'pink',
         'M7 10 A4 4 0 1 0 15 10 A4 4 0 1 0 7 10 M19 10 A4 4 0 1 0 27 10 A4 4 0 1 0 19 10 M3 28 Q3 18 11 18 Q19 18 19 28 M17 20 Q19 18 23 18 Q31 18 31 28'),
        ('Commissioned Programme', 'A programme designed around a specific goal.',
         'Built with you around defined objectives and schools, with delivery, support and reporting agreed together.',
         'commissioners working towards a particular local priority or group of schools.', 'blue',
         'M3 17 A14 14 0 1 0 31 17 A14 14 0 1 0 3 17 M9 17 A8 8 0 1 0 25 17 A8 8 0 1 0 9 17 M15 17 A2 2 0 1 0 19 17 A2 2 0 1 0 15 17')]
ways_html = ''.join(f'<li class="way c-{c}"><div class="way-head">{circle(c, icon(p), "mt-circle mt-way-icon")}<h3>{esc(t)}</h3></div>'
                    f'<p class="way-q">{esc(q)}</p><p>{esc(d)}</p><p class="suits"><strong>Often suits:</strong> {esc(s)}</p></li>'
                    for t, q, d, s, c, p in WAYS)
JOURNEY = ['Understand your schools and goals', 'Agree the approach', 'Help schools get started', 'Follow up together']
journey = ''.join(f'<li><span>{esc(j)}</span></li>' for j in JOURNEY)
ways = f'''<section class="mt-ways" aria-labelledby="ways-h"><div class="wrap">
<h2 id="ways-h">Ways to work together</h2>
<p class="intro">Three flexible approaches, not fixed tiers. Many organisations combine elements, and we agree what fits through conversation.</p>
<ul class="ways">{ways_html}</ul>
<div class="journey"><strong>Whichever approach:</strong><ol>{journey}</ol></div>
</div></section>'''

# ---- 6. start a conversation: the final band, straight into the footer ------------------------------------
FIELDS = [('name', 'Name', 'text', 'name', ''), ('org', 'Organisation', 'text', 'organization', 'For example, a trust, local authority or network'),
          ('email', 'Email', 'email', 'email', ''), ('schools', 'Number of schools (optional)', 'text', 'off', 'Roughly how many?')]
fields = ''.join(f'<label for="mt-{i}">{esc(l)}<input id="mt-{i}" name="{i}" type="{t}" autocomplete="{a}"'
                 f'{f" placeholder=\"{esc(p)}\"" if p else ""}></label>' for i, l, t, a, p in FIELDS)
form = (f'<form class="mt-form" id="talk" aria-label="Start a conversation">{fields}'
        f'<label for="mt-message">Message<textarea id="mt-message" name="message" rows="4" placeholder="What would you like to achieve?"></textarea></label>'
        f'<button type="button" class="btn btn-primary">Discuss working across schools</button>'
        f'<p class="mt-form-note">{ph("[Where the form goes: who receives it, and the thank-you page]")}</p></form>')
talk_left = (f'<div class="talk-pic">{deco(DECO + "fly-orange.svg", "talk-fly")}{pic("dancing-ribbons", "Children dancing with ribbons in the school hall", 860, 658, "talk-img")}</div>'
             f'<p class="talk-call"><span><strong>Prefer to talk?</strong> Book a call with Imogen.</span>{S.btn_demo("Book a call")}</p>')
final = S.band('purple', f'''<div class="talk-grid">
  <div class="talk-copy"><h2 id="talk-h">Start a conversation</h2>
    <p class="fb-line">Tell us about the schools you support and what you'd like to achieve. We'll explore how imoves could help.</p>
    <div id="final-cta">{talk_left}</div></div>
  {form}
</div>''', cls='final-band into-footer mt-talk', label='Start a conversation')

# ---- structured data built for this page ----------------------------------------------------------------
BREAD = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://imoves.com/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'Working across schools', 'item': CANONICAL}]}
SCHEMA = ORG + f'<script type="application/ld+json">{json.dumps(BREAD, ensure_ascii=False)}</script>'

body = hero + why + brings + proof + ways + final
head = META + SCHEMA + f'<link rel="stylesheet" href="{S.bust("/mats/mats.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=head, footer_joined=True,
                                              extra_end=S.trial_bar(None, TALK, button='Discuss working across schools')))
print('wrote', os.path.relpath(OUT, HERE))
