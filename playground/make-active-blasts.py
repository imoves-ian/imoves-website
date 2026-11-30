#!/usr/bin/env python3
"""Build the Active Blasts pilot page in the Playground: /active-blasts/.

    python3 playground/make-active-blasts.py

From "Build handover: Active Blasts (v3)" (30 Nov 2026) and its design canvas (MainV3 desktop,
MobileV3 phone). Copy is word for word from the boards, except the SEO Manager's P0.20 fixes (main
heading and opening line carry "brain breaks and movement breaks"). Title, meta description and social
tags are copied unchanged from the live page on `main`; the Organization data too. BreadcrumbList and
FAQPage data are built here from this page's own FAQ, so they always match what visitors see. Every photo on the canvas is a thumbnail of a video already on the site, so each sample
clip plays that video through the site's own Cloudflare Stream player.
"""
import html, json, os, re, subprocess
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site', 'active-blasts', 'index.html')

# ---- the live page's head: title, description, social tags and schema, unchanged ------------------
live = subprocess.run(['git', '-C', HERE, 'show', 'main:active-blasts/index.html'], capture_output=True, text=True, check=True).stdout
head = live[:live.index('</head>')]
TITLE = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
DESC = html.unescape(re.search(r'<meta content="([^"]*)" name="description"', head).group(1))
META = ''.join(m for m in re.findall(r'<meta [^>]*>', head)
               if re.search(r'property="(og:|article:|fb:)|name="twitter:', m))
SCHEMA = ''.join(re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S))  # in the live page's body

# ---- videos: canvas thumbnail -> the site video it belongs to (tools/video-stream-map.json) ---------
V = {  # key: (Stream uid, thumbnail id in video/thumbs)
    'jump': ('adc819a9f747e10b41f030e507d53a03', 'erf0zwq9kx'),
    'energy': ('c1e82a3f61712810197283b8ace417cd', 'z2rwkhuq6a'),
    'fastfeet': ('34d8ea1efa1414edcddeab28f1ee2e23', 'jgsl8x17nd'),
    'friend': ('9ed0c4b8e9bf51beccfca83c30973bc6', 'qkj093r7lg'),
    'crocodile': ('bd9a1b393752136cf25f81469a0a9303', 'yn0jiijefg'),
    'chair': ('65ed4bc1b465fdc50ec349b27aeec5fd', 'hbdb6p8rxs'),
    'pilates': ('a73bd36f2254902586783cf0d97ea41c', 'iperb8mmnk'),
    'calm': ('1bae35b104200621c1549efb82b88c6a', 'xd55xtbr7o'),
    'comfort': ('177f1ed8453695293c63376e9b74b0a3', 'pgd1i938wz'),
    'promo': ('cc825e8053779783114b9a5b8397d88d', 'arzuzwdkie'),  # Active Blasts - Promo, the live page's video
    'love': ('1f76e81062d1df7f023f6f8a191392ef', '0uu3p3yf6f'),
}
def thumb(t): return f'/video/thumbs/{t}.jpg', f'/video/thumbs/{t}.webp'
def pic(t, alt, cls='', w=1280, h=720):
    j, wb = thumb(t)
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="{wb}" type="image/webp"><img{c} src="{j}" alt="{esc(alt)}" '
            f'width="{w}" height="{h}" loading="lazy"></picture>')
def clip(key, title, colour, tag='Sample clip'):
    uid, t = V[key]
    return S.video(uid, title, *thumb(t), colour=colour, tag=tag)

B = '/shared/brush/'
AB_TRIAL = S.TRIAL + '?nid=135'   # the Active Blasts trial code, as on the live page (SEO Manager review M2)
CANONICAL = 'https://imoves.com/active-blasts'   # live address, in the no-slash form Google indexes (M4)
TRIAL_BTN = S.btn_trial(href=AB_TRIAL)
DEMO_BTN = S.btn_demo()

# ---- 1. hero ------------------------------------------------------------------------------------
facts = ''.join(f'<li>{esc(f)}</li>' for f in ['3–6 minutes', 'Ages 4–11', '250+ Blasts'])
tiles = [('erf0zwq9kx', 'Presenter leading Jump, reach and wiggle', 'Get Energised', 'red', -2),
         ('qkj093r7lg', 'Two presenters leading Be an awesome friend', 'Get Focused', 'purple', 2),
         ('3siq9xkodj', 'Presenter leading a Pilates move', 'Be Calm', 'blue', 1.5),
         ('dlb5og39mp', 'Two presenters leading the seasonal Ho-ho-ho Blast', 'Seasonal', 'pink', -1.5)]
tile_html = ''.join(f'<figure class="tile t{i}" style="--tilt:{tilt}deg">{pic(t, alt)}<figcaption class="tag c-{c}">{esc(tag)}</figcaption></figure>'
                    for i, (t, alt, tag, c, tilt) in enumerate(tiles))
hero = S.band('red25', f'''
<img class="deco-swirl" src="{B}swirl-pink.svg" alt="" aria-hidden="true">
<div class="hero">
  <div class="hero-copy">
    <h1 class="kicker"><span class="dot c-red" aria-hidden="true"></span>Active Blasts<span class="sr-only">: </span><span class="kicker-sub">Brain breaks and movement breaks for the classroom</span></h1>
    <p class="headline"><span>Choose. Press play.</span> <span>Get moving.</span></p>
    <img class="underline" src="{B}swipe1-red.svg" alt="" aria-hidden="true">
    <p class="lede">Short, ready-to-play movement break videos for any moment of the school day, in any classroom.</p>
    <ul class="pills">{facts}</ul>
    <div class="btn-row" id="hero-cta">{TRIAL_BTN}{DEMO_BTN}</div>
  </div>
  <div class="hero-visual">
    <img class="deco-fly" src="{B}fly-red.svg" alt="" aria-hidden="true">
    {tile_html}
    <div class="hero-clip">{clip('promo', 'Active Blasts promo', 'purple', tag='')}</div>
  </div>
</div>''', cls='ab-hero')

# ---- 2. three types --------------------------------------------------------------------------------
ICON = {'red': 'M19 3 L9 18 H17 L15 31 L25 14 H17 Z', 'purple': 'M17 4 A13 13 0 1 0 17.01 4 M17 11 A6 6 0 1 0 17.01 11',
        'blue': 'M4 20 C 9 13, 13 13, 17 20 S 25 27, 30 20'}
TYPES = [('energised', 'Get Energised', 'Energetic, fun movement to get everyone going.', 'red',
          [('jump', 'Jump, reach and wiggle'), ('energy', 'Use lots of energy'), ('fastfeet', 'Fast feet')]),
         ('focused', 'Get Focused', 'Change the pace and reset for what comes next.', 'purple',
          [('friend', 'Be an awesome friend'), ('crocodile', 'Crocodile'), ('chair', 'Run around chair')]),
         ('calm', 'Be Calm', 'Gentler movement and breathing for quieter moments.', 'blue',
          [('pilates', 'Pilates stretch'), ('calm', 'Chair-based calm'), ('comfort', 'My comfort zone')])]
tabs, panels = [], []
for i, (k, name, desc, c, items) in enumerate(TYPES):
    sel = i == 0
    tabs.append(f'<button type="button" role="tab" id="tab-{k}" class="type-tab c-{c}" aria-selected="{str(sel).lower()}" '
                f'aria-controls="panel-{k}" tabindex="{0 if sel else -1}">'
                f'<span class="ticon"><img src="{B}circle-{c}.svg" alt="" aria-hidden="true">'
                f'<svg aria-hidden="true" viewBox="0 0 34 34"><path d="{ICON[c]}"/></svg></span>'
                f'<span class="tname">{esc(name)}</span><span class="tdesc">{esc(desc)}</span></button>')
    feats = ''.join(f'<div class="feat"{"" if j == 0 else " hidden"} data-item="{j}">{clip(key, t, c)}</div>' for j, (key, t) in enumerate(items))
    titles = ''.join(f'<h3 class="feat-title"{"" if j == 0 else " hidden"} data-item="{j}">{esc(t)}</h3>' for j, (key, t) in enumerate(items))
    more = ''.join(f'<button type="button" class="more-btn" data-item="{j}"{" hidden" if j == 0 else ""} aria-label="Show sample: {esc(t)}">'
                   f'{pic(V[key][1], "")}<span>{esc(t)}</span></button>' for j, (key, t) in enumerate(items))
    panels.append(f'''<div role="tabpanel" id="panel-{k}" aria-labelledby="tab-{k}" class="type-panel c-{c}"{"" if sel else " hidden"}>
  <div class="feat-wrap">{feats}</div>
  <div class="feat-info">
    <p class="small-eyebrow">{esc(name)} · sample clip</p>{titles}
    <p class="chips"><span>3–6 minutes</span><span>No equipment</span><span>In the classroom</span></p>
    <p class="small-eyebrow">More {esc(name)} ideas</p>
    <div class="more">{more}</div>
    <p class="note">Sample clips are short extracts. The full Active Blasts, 250+ across all three types, come with the subscription.</p>
  </div>
</div>''')
types = f'''<section class="ab-types wrap" aria-labelledby="choose-h">
<p class="eyebrow">Three types of Active Blast</p>
<h2 id="choose-h">What does your class need right now?</h2>
<div class="type-tabs" role="tablist" aria-label="Choose a type of Active Blast">{"".join(tabs)}</div>
{"".join(panels)}
</section>'''

# ---- 3. moments and the subscription --------------------------------------------------------------
MOMENTS = [('qouxxul2uc', 'Two presenters dancing', 'Get Energised', 'red', -2, 'Start of the day',
            'Wake bodies up and start together, before the register or first lesson.'),
           ('jgsl8x17nd', 'Presenter leading Fast feet', 'Get Focused', 'purple', 1.5, 'Between lessons',
            'A quick change of pace, so the class arrives ready for the next subject.'),
           ('q738egcj8t', 'Presenter seated beside a cartoon caterpillar', 'Be Calm', 'blue', -1, 'After lunch',
            'Settle a lively class and bring the focus back to learning.'),
           ('unmt7t4nsk', 'Two presenters moving in front of gold stars', 'Any of the three', 'pink', 2, 'When attention drops',
            'Mid-lesson, before a test or on a wet-play day: a few minutes, then back to work.')]
moments = ''.join(f'<article class="moment"><div class="mimg" style="--tilt:{tilt}deg">{pic(t, alt, w=1280, h=720)}'
                  f'<p class="tag c-{c}">{esc(tag)}</p></div><h3>{esc(h)}</h3><p>{esc(d)}</p></article>'
                  for t, alt, tag, c, tilt, h, d in MOMENTS)
SUB = [('What', '250+ ready-to-play Active Blasts: Get Energised, Get Focused and Be Calm'), ('Ages', '4–11, Reception to Year 6'),
       ('Length', 'Mostly 3–6 minutes'), ('Setting up', 'None. Little or no equipment, in a normal classroom'),
       ('Who', 'Every teacher in your school logs in, chooses and presses play')]
sub = ''.join(f'<dt>{esc(k)}</dt><dd>{ph(v)}</dd>' for k, v in SUB)
VARIETY = [('w8yxybhpiy', 'Dance and music'), ('z2rwkhuq6a', 'Fitness and movement'), ('3siq9xkodj', 'Yoga and Pilates'),
           ('pgd1i938wz', 'Calm and wellbeing'), ('yn0jiijefg', 'Themed challenges'), ('9337dervz2', 'Seasonal')]
variety = ''.join(f'<li>{pic(t, "")}<span>{esc(n)}</span></li>' for t, n in VARIETY)
moments_sec = S.band('red25', f'''
<p class="eyebrow red">More movement throughout the school day, without more planning.</p>
<h2 id="moments-h">Different moments. Different movement.</h2>
<p class="intro">Short, ready-to-play activities help teachers bring movement into everyday classroom routines, whether children need energy, focus or a calmer moment. No extra lesson, no setting up.</p>
<div class="moments">{moments}</div>
<div class="sub-box">
  <div class="sub-text">
    <h3>Your Active Blasts subscription</h3>
    <p>A standalone school subscription. You don't need Primary PE or Active School.</p>
    <dl>{sub}</dl>
  </div>
  <div class="variety"><p class="small-eyebrow">A mix of themes, from real Active Blasts</p><ul>{variety}</ul></div>
</div>''', cls='ab-moments', label='Different moments. Different movement.')

# ---- 4. why teachers love Active Blasts -----------------------------------------------------------
uid, t = V['love']
love = f'''<section class="ab-love wrap" aria-labelledby="love-h">
<h2 id="love-h">Why teachers love Active Blasts</h2>
{S.testimonials((uid, 'why do teachers love imoves?', *thumb(t), ''), [
    ('“This is an absolutely brilliant way to start the day!”', 'Denise McClean', 'Facebook review'),
    ('“The activities are accessible and enjoyable for all (even us teachers!)”', 'Cath Palmer', 'Trustpilot review'),
])}
<div class="help-row">
  <p class="help-h">Help when you want it</p>
  <ul>{"".join(f"<li>{esc(x)}</li>" for x in ["When to use each type", "Introducing a Blast confidently", "Adapting for your class", "Building a daily routine"])}</ul>
  <p class="read-more">Read more: <a href="/unlock-the-power-of-brain-breaks/">Unlock the power of brain breaks</a> on the Knowledge Hub.</p>
</div>
</section>'''

# ---- 5. which subscription ------------------------------------------------------------------------
CMP = [('Active Blasts', 'red', 'This page', 'Best for quick movement in any moment.',
        ['250+ short follow-along movement videos', 'Get Energised, Get Focused, Be Calm', 'A standalone subscription'], 'Start a free trial', AB_TRIAL, ''),
       ('Active Learning', 'purple', 'Includes every Active Blast', 'Best for movement across the curriculum and the day.',
        ['2,000+ active lessons across the curriculum', 'Every Active Blast', 'Bonus: PSHE and wellbeing'], 'Explore Active Learning', '/active-learning/', ''),
       ('Active School', 'pink', 'The complete approach', 'Best for movement across the whole school.',
        ['Everything in Active Learning', 'The imoves Primary PE curriculum, including dance', 'One subscription for the whole school'], 'Explore Active School', '/active-school/', ' featured')]
cards = ''.join(f'<div class="cmp-card{f}">' + (f'<span class="ctag">{esc(tag)}</span>' if tag else '')
                + f'<p class="cname"><span class="dot c-{c}" aria-hidden="true"></span><strong>{esc(n)}</strong></p>'
                f'<p class="best">{esc(best)}</p><ul>{"".join(f"<li>{esc(i)}</li>" for i in items)}</ul>'
                f'<a href="{href}">{esc(link)}</a></div>'
                for n, c, tag, best, items, link, href, f in CMP)
compare = S.band('red25', f'''<h2 id="cmp-h">Which subscription is right for you?</h2>
<p class="intro">Start with Active Blasts, or bring movement into every part of the school day.</p>
<div class="cmp">{cards}</div>''', cls='ab-compare', label='Which subscription is right for you?')

# ---- 7. FAQs --------------------------------------------------------------------------------------
FAQS = [
    ('What are brain breaks?', '<p>Short breaks from learning that let children move, reset or change pace. Active Blasts are ready-to-play brain breaks in three types: Get Energised, Get Focused and Be Calm.</p>'),
    ('How long are Active Blasts?', '<p>Most last 3–6 minutes.</p>'),
    ('Do I need equipment or lots of space?', '<p>They are designed for normal classrooms and need little or no equipment. Any extra requirements are shown with the Blast.</p>'),
    ('What age groups are they for?', '<p>Ages 4–11, from Reception to Year 6.</p>'),
    ('How do teachers use them?', '<p>Teachers log in, choose a Blast and press play on the classroom screen. No planning or setting up.</p>'),
    ('Does the whole school get access?', '<p>Yes. One school subscription covers every teacher.</p>'),
    ('Do we need Primary PE or Active School to use Active Blasts?', '<p>No. Active Blasts is its own school subscription. Every Active Blast is also included in imoves Active Learning and Active School.</p>'),
    S.cost_faq(),
]
faqs = f'''<section class="ab-faq wrap" aria-labelledby="faq-h">{S.faq(FAQS, heading='Brain break FAQs').replace('<h2>', '<h2 id="faq-h">', 1)}</section>'''

# ---- structured data built from this page (SEO Manager review M3) --------------------------------------
def plain(h): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip().replace(' ,', ',').replace(' .', '.')
BREAD = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://imoves.com/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'Active Blasts', 'item': CANONICAL}]}
FAQ_LD = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a).replace(' See prices', '')}} for q, a in FAQS]}
SCHEMA += ''.join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in (BREAD, FAQ_LD))

# ---- 8. final band, straight into the footer ------------------------------------------------------
final = S.band('purple', f'''<div class="final">
  <div class="final-copy">
    <h2>Get your class moving this week</h2>
    <p class="big">Try Active Blasts free for 28 days, for every teacher in your school.</p>
    <p>A standalone subscription for your whole school. Also included in imoves Active Learning and Active School.</p>
    <div class="btn-row" id="final-cta">{TRIAL_BTN}{S.btn_demo(on_dark=True)}</div>
  </div>
  <div class="final-visual"><img class="deco-fly" src="{B}fly-red.svg" alt="" aria-hidden="true">
    {pic("qouxxul2uc", "Two imoves presenters dancing in front of a wall of colourful dots", "tilt-img")}</div>
</div>''', cls='ab-final into-footer', label='Get your class moving this week')

sticky = (f'<div class="sticky-trial" id="sticky-trial" hidden><span>Free for 28 days</span>'
          f'<a class="btn btn-primary" href="{AB_TRIAL}">Start free trial</a></div>')

body = hero + types + moments_sec + love + compare + S.member_benefits() + faqs + final
head = (META + SCHEMA + f'<link rel="stylesheet" href="{S.bust("/active-blasts/active-blasts.css")}">')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=head, footer_joined=True,
                                              extra_end=sticky + f'<script src="{S.bust("/active-blasts/active-blasts.js")}" defer></script>'))
print('wrote', os.path.relpath(OUT, HERE))
