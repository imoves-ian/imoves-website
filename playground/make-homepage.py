#!/usr/bin/env python3
"""Build the homepage in the Playground: / (site/index.html).

    python3 playground/make-homepage.py

From "Build handover: Homepage (v6)" (30 Nov 2026) and its design canvas (HomeV6Desktop desktop,
HomeV6Mobile phone), copy word for word, built on the shared components (shared.py) like the product
pages. The header, footer, member benefits, final band and phone trial bar are the shared ones.

Title, meta description, social tags, canonical and structured data are copied unchanged from the
live homepage on `main` (changes wait for the SEO Manager).

Pictures: every photo on the canvas is already on the live site (matched by file name): they are
copied into site/home/img (with WebP) and site/video/thumbs. The Active Advent section was removed on
5 Dec 2026 (Ian: the new site launches after Active Advent ends); "Start where you are" takes its place.
Brush marks are the brand masters in brand/brush-graphics,
recoloured only by their fill, written to site/home/deco. The hero plays the imoves showreel
(Main_Showreel, on Cloudflare Stream) with the design's classroom still as its poster.
On phones the desktop wording is used throughout (handover rule); the phone board's layouts (the
comparison as one card with buttons, the moments and the quotes one at a time) are built in.

Before this page existed, / was the list of what is in the Playground; that list is now at
/playground-index/ (make-index.py).
"""
import html, os, re, shutil, subprocess
import shared as S
from PIL import Image
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = os.path.join(HERE, 'site')
OUT = os.path.join(SITE, 'index.html')
IMG, DECO, BR = '/home/img/', '/home/deco/', '/shared/brush/'
C = S.COUNT

# ---- the live homepage's head: title, description, social tags and structured data, unchanged --------
live = subprocess.run(['git', '-C', HERE, 'show', 'main:index.html'], capture_output=True, text=True, check=True).stdout
head = live[:live.index('</head>')]
TITLE = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
DESC = html.unescape(re.search(r'<meta content="([^"]*)" name="description"', head).group(1)).strip()
META = ''.join(m for m in re.findall(r'<meta [^>]*>', head) if re.search(r'property="(og:|article:|fb:)|name="twitter:', m))
SCHEMA = ''.join(re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S))
CANONICAL = 'https://imoves.com/'   # the live page's canonical is "./" (the home address)

# ---- pictures: copied from the live site (repository root) ----------------------------------------------
PICS = {   # name in site/home/img: source in the repository
    'class-following-video.png': 'images/800x450/0x0-0x0/webinars/webinar-active-school.png',
    'dance-ribbons.png': 'images/800x450/0x0-0x0/webinars/webinar-dance.png',
    'teacher-hall.jpg': 'images/800x450/0x0-0x0/gallery/teacher.jpg',
    'teacher-cpd.png': 'images/800x0/0x0-0x0/gallery/teacher-cpd.png',
    'cpd-laughing.png': 'images/800x450/0x0-0x0/new-images-only/cpd-2.png',
    'cpd-workshop.png': 'images/800x450/0x0-0x0/new-images-only/cpd-6.png',
    'be-calm.png': 'images/800x450/0x0-0x0/active-autumn-2026/be-calm-2.png',
    'bett-2019.png': 'images/0x100/0x0-0x0/logos/bett.png',
    'bett-2020.png': 'images/0x100/0x0-0x0/logos/bett-2020-highly-commended.png',
    'bett-2022.png': 'images/0x100/0x0-0x0/logos/bett-awards-2022-finalist.png',
    'era-2020.jpg': 'images/0x100/0x0-0x0/logos/era-2020-finalist.jpg',
    'era-2021.jpg': 'images/0x100/0x0-0x0/logos/era2021-finalist-logo-cmyk.jpg',
    'era-2022.jpg': 'images/0x100/0x0-0x0/logos/era2022-finalist-logo-cmyk.jpg',
    'hundred.png': 'images/0x100/0x0-0x0/logos/hundred-logo.png',
}
THUMBS = ['hnawuajewv', 'fx2zcrto77', 'jw2qkrlav0', '1zudrwq13p', '8a7j0ty1kx', 'w55rcc61to']

def _copy(src, dest):
    if not os.path.exists(dest) or open(dest, 'rb').read() != open(src, 'rb').read():
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(src, dest)

def _assets():
    from PIL import Image
    sizes = {}
    for name, src in PICS.items():
        dest = os.path.join(SITE, 'home', 'img', name)
        _copy(os.path.join(ROOT, src), dest)
        webp = os.path.splitext(dest)[0] + '.webp'
        im = Image.open(dest)
        sizes[name] = im.size
        if not os.path.exists(webp):
            live_webp = os.path.splitext(os.path.join(ROOT, src))[0] + '.webp'
            if os.path.exists(live_webp):
                _copy(live_webp, webp)
            else:
                (im if im.mode in ('RGB', 'RGBA') else im.convert('RGBA')).save(webp, 'WEBP', quality=82)
    for t in THUMBS:
        for ext in ('jpg', 'webp'):
            _copy(os.path.join(ROOT, 'video', 'thumbs', f'{t}.{ext}'), os.path.join(SITE, 'video', 'thumbs', f'{t}.{ext}'))
    return sizes

SIZES = _assets()
for _n in ('play-zones.png',):   # supplied by Ian (9 Dec 2026), stored in site/home/img with its WebP
    SIZES[_n] = Image.open(os.path.join(SITE, 'home', 'img', _n)).size

# ---- brush marks: brand masters recoloured by their fill only ---------------------------------------------
HEX = {'purple': '#702F8A', 'red': '#E03C31', 'pink': '#F65275', 'orange': '#F68D2E', 'blue': '#0085CA', 'green': '#05A445',
       'lilac': '#DBCBE2', 'pink25': '#FDD4DD', 'blue25': '#BFE1F2', 'peach': '#FDE3CB'}
def brush(shape, colour):
    """site/home/deco/<shape>-<colour>.svg from 'imoves brushes_<Shape>.svg'; returns its address."""
    name = f'{shape.lower().replace(" ", "")}-{colour}.svg'
    dest = os.path.join(SITE, 'home', 'deco', name)
    svg = open(os.path.join(ROOT, 'brand', 'brush-graphics', 'SVG', f'imoves brushes_{shape}.svg'), encoding='utf-8').read()
    svg = re.sub(r'<\?xml.*?\?>|<!--.*?-->', '', svg, flags=re.S).strip()
    svg = svg.replace('<svg ', f'<svg fill="{HEX[colour]}" ', 1)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if not os.path.exists(dest) or open(dest, encoding='utf-8').read() != svg:
        open(dest, 'w', encoding='utf-8').write(svg)
    return DECO + name

def deco(src, cls):
    return f'<img class="{cls}" src="{src}" alt="" aria-hidden="true">'

def pic(name, alt='', cls='', lazy=True):
    w, h = SIZES[name]
    c = f' class="{cls}"' if cls else ''
    base = os.path.splitext(name)[0]
    return (f'<picture><source srcset="{IMG}{base}.webp" type="image/webp"><img{c} src="{IMG}{name}" alt="{esc(alt)}" '
            f'width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}></picture>')

def thumb(t, alt='', cls='', lazy=True):
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="/video/thumbs/{t}.webp" type="image/webp"><img{c} src="/video/thumbs/{t}.jpg" alt="{esc(alt)}" '
            f'width="1280" height="720"{" loading=\"lazy\"" if lazy else ""}></picture>')

def circle(colour, inner='', cls='hm-circle'):
    return f'<span class="{cls} c-{colour}"><img src="{BR}circle-{colour}.svg" alt="" aria-hidden="true"><span>{inner}</span></span>'

P = S.F['packages']
def page_of(k): return P[k]['page']

# ---- 1. hero ---------------------------------------------------------------------------------------------
# The hero plays the imoves showreel (Wistia awn6tkd1mu, "Main_Showreel", already on Cloudflare Stream; Ian,
# 9 Dec 2026). Its own thumbnail is a generic "Watch this short video" card, so the design's classroom still is
# the poster. It is above the fold, so the poster is not lazy-loaded.
import json as _json
VMAP = _json.load(open(os.path.join(ROOT, 'tools', 'video-stream-map.json'), encoding='utf-8'))
hero_video = S.video(VMAP['awn6tkd1mu']['uid'], 'see imoves in a real classroom',
                     IMG + 'class-following-video.png', IMG + 'class-following-video.webp', colour='orange').replace(' loading="lazy"', '', 1)
hero = S.band('purple', f'''
<div class="hm-hero-grid">
  <p class="hm-kicker">Active schools. Richer school days.</p>
  <h1 class="hm-h1">Make every school day more active</h1>
  {deco(brush('Line', 'orange'), 'hm-line hm-hero-line')}
  <p class="hm-lede">PE, dance, active lessons and movement breaks for primary schools, with the teacher support to make movement part of everyday school life.</p>
  <div class="btn-row hm-hero-cta" id="hero-cta"><a class="btn btn-primary" href="#offer">Explore subscriptions</a>{S.btn_demo('Start a free 28-day trial', href=S.TRIAL, on_dark=True)}</div>
  <div class="hm-afpe">{S.afpe_badge()}{S.afpe_line()}</div>
  <div class="hm-hero-visual">
    {deco(brush('Swipe 2', 'pink'), 'hm-hero-splash')}{deco(brush('Fly', 'orange'), 'hm-hero-fly')}
    <figure class="hm-hero-video">{hero_video}
      <figcaption>See imoves in a real classroom</figcaption></figure>
  </div>
</div>''', cls='hm-hero', label='Make every school day more active')

# ---- 2. start where you are: six starting points by need ---------------------------------------------------
# Replaces the Active Advent slot (Ian, 5 Dec 2026: the new site launches after Active Advent ends). From the
# strategic alignment review (5 Dec 2026): schools can start anywhere, so the homepage routes by need as
# well as by product. The first four tiles go to the four product pages (Dance added by Ian, 9 Dec 2026); the
# last three go to three different guides (Ian, 9 Dec): wellbeing, teaching dance, and the Knowledge Hub guide
# "Creating an active school", which is to be rewritten as the independent whole-school guide before staging.
GUIDE = '/teacher-knowledge-hub/creating-an-active-school/'
WELLBEING = '/how-can-i-support-mental-wellbeing-within-my-primary-school/'
DANCE_GUIDE = '/teacher-knowledge-hub/teaching-dance-in-primary-schools-guide/'
PLAY_GUIDE = '/structured-active-play/'
STARTS = [  # what the visitor wants, one line, link, link text, colour
    ('More movement in my classroom', 'Short breaks to energise, refocus or settle your class, ready in seconds.', page_of('blasts'), 'Active Blasts', 'red'),
    ('Make a lesson active', 'Bring movement into maths, English, science and PSHE, with learning still the goal.', page_of('learning'), 'Active Learning', 'purple'),
    ('Better PE and more confident staff', "A progressive curriculum, and support for teachers who aren't PE specialists.", page_of('pe'), 'Primary PE', 'orange'),
    ('Confident, creative dance', 'Lessons, original music and demonstrations any teacher can lead, from EYFS to Year 6.', page_of('dance'), 'Dance', 'blue'),
    ('Help with a school priority', 'Behaviour, engagement or wellbeing: where movement can help, and what else it needs.', WELLBEING, 'Our wellbeing guide', 'green'),
    ('A richer enrichment offer', 'Dance, clubs and memorable experiences that more children want to join.', DANCE_GUIDE, 'Our guide to teaching dance', 'blue'),
    ('A whole-school approach', "Movement across the school day, led by your school's priorities.", GUIDE, 'Our active school guide', 'pink'),
]
tiles = ''.join(f'''<li class="hm-tile" style="--c:var(--{c})"><a href="{href}"><h3><span class="dot" style="background:var(--{c})" aria-hidden="true"></span>{esc(t)}</h3>
  <p>{esc(line)}</p><span class="hm-go">{esc(go)} →</span></a></li>''' for t, line, href, go, c in STARTS)
start = f'''<section class="hm-start wrap" id="start" aria-labelledby="start-h">
<p class="eyebrow">Start where you are</p>
<h2 id="start-h">What would you like to change?</h2>
{deco(brush('Line', 'orange'), 'hm-line')}
<p class="intro">Every school starts somewhere different. Choose what matters to you now. You can build from there.</p>
<ul class="hm-tiles">{tiles}</ul>
</section>'''

# ---- 3. what we offer ------------------------------------------------------------------------------------------
PRODUCTS = [  # key, picture, alt, short description, line, tilt, splash
    ('pe', ('thumb', 'hnawuajewv'), 'Children demonstrating a stretch shape jump in an imoves PE video', 'Physical literacy for every child',
     'A progressive PE curriculum that builds physical, personal and social skills.', -1.2, 'Swipe 1'),
    ('dance', ('img', 'dance-ribbons.png'), 'A teacher leading children in a dance lesson with ribbons', 'Creative, progressive dance',
     'Lessons, original music and demonstrations any teacher can lead.', 1.2, 'Swipe 4'),
    ('learning', ('thumb', 'fx2zcrto77'), 'imoves presenters teaching times tables through movement', 'Learning through movement',
     'Curriculum-based active lessons for Maths, English and more.', -1, 'Swipe 5'),
    ('blasts', ('thumb', 'jw2qkrlav0'), 'imoves presenters leading a colourful Active Blast', 'Movement breaks',
     'Short, fun activities to get energised, focused or calm, ready in seconds.', 1, 'Swipe 2'),
]
NAMES = {'pe': 'Primary PE'}   # facts.json names the PE package "PE"; the homepage cards say "Primary PE"
def pname(k): return NAMES.get(k, P[k]['name'])
def media(p, alt, cls='', lazy=True):
    return thumb(p[1], alt, cls, lazy) if p[0] == 'thumb' else pic(p[1], alt, cls, lazy)
cards = ''.join(f'''<article class="hm-card" style="--dot:var(--{P[k]['colour']})">
  <div class="hm-card-media">{deco(brush(sw, P[k]['colour']), 'hm-card-splash')}<span class="hm-card-img" style="--tilt:{tl}deg">{media(p, alt)}</span>{deco(BR + f"circle-{P[k]['colour']}.svg", 'hm-card-circle')}</div>
  <h3><span class="dot" aria-hidden="true"></span>{esc(pname(k))}</h3>
  <p class="hm-card-desc">{esc(d)}</p><p>{esc(line)}</p><a href="{page_of(k)}">Explore {esc(pname(k))}</a></article>'''
                for k, p, alt, d, line, tl, sw in PRODUCTS)
offer = f'''<section class="hm-offer wrap" id="offer" aria-labelledby="offer-h">
<p class="eyebrow">What we offer</p>
<h2 id="offer-h">More than PE. Everything to get your school moving.</h2>
{deco(brush('Line', 'orange'), 'hm-line')}
<p class="intro">Choose the subscription that fits your school, or bring them all together with Active School.</p>
<div class="hm-cards">{cards}</div>
<div class="hm-bars" aria-hidden="true">{''.join(f'<span style="background:var(--{P[k]["colour"]})"></span>' for k, *_ in PRODUCTS)}</div>
<div class="hm-school">
  <div class="hm-school-copy">
    <p class="hm-school-label"><span class="dot" aria-hidden="true"></span>Active School</p>
    <h3>All together, for the whole school</h3>
    <p>Our complete approach to movement across the school day, with everything in one subscription.</p>
    <p class="hm-dev">Play and after-school ideas are in development.</p>
    <div class="btn-row"><a class="btn hm-btn-purple" href="{page_of('school')}">Explore Active School</a><a class="hm-daylink" href="#day">See a school day with imoves</a></div>
  </div>
  <div class="hm-school-visual">{deco(brush('Swipe 2', 'pink'), 'hm-school-splash')}{pic('teacher-hall.jpg', 'A teacher leading a group of children in the school hall', 'hm-school-img')}{deco(BR + 'circle-purple.svg', 'hm-school-circle')}</div>
</div>
</section>'''

# ---- 4. which is right for your school? ----------------------------------------------------------------------
COLS = [  # key, header tint, best if you want, what you get, teacher support
    ('pe', 'peach', 'A complete PE curriculum', 'The fundamentals of building physical literacy, applied through dance, gymnastics, OAA and much more',
     'Fully progressive lesson plans, with supporting videos, materials and CPD'),
    ('dance', 'blue25', 'Confident, creative dance', f'{C["dance_styles"]} styles and topics, EYFS to Year 6',
     'Includes lesson plans, demonstration videos, bespoke music and CPD'),
    ('learning', 'lilac', 'More active lessons', f'{C["active_lessons"]} active lessons for Maths, English and more, and every Active Blast, plus PSHE and wellbeing as a bonus',
     'Lesson guides, flashcards, child-facing videos and online CPD'),
    ('blasts', 'red25', 'Quick movement breaks', f'{C["blasts"]} movement breaks to get your class energised, focused or calm',
     'Short no-prep videos to just press play'),
    ('school', 'pink25', 'A whole-school approach', 'All four together, plus PSHE and wellbeing',
     'Videos, planning and teacher guidance for PE, dance, active lessons, movement breaks, and PSHE and wellbeing'),
]
ROWS = [('Best if you want', 2), ('What you get', 3), ('Teacher support', 4)]
thead = ''.join(f'<th scope="col" style="--head:var(--{c[1]})"><span class="dot" style="background:var(--{P[c[0]]["colour"]})" aria-hidden="true"></span>{esc(pname(c[0]))}</th>' for c in COLS)
tbody = ''.join(f'<tr><th scope="row">{esc(label)}</th>' + ''.join(f'<td{" class=\"hm-as\"" if c[0] == "school" else ""}>{esc(c[i])}</td>' for c in COLS) + '</tr>'
                for label, i in ROWS)
tlinks = '<tr class="hm-links"><td></td>' + ''.join(f'<td{" class=\"hm-as\"" if c[0] == "school" else ""}><a href="{page_of(c[0])}">Explore {esc(pname(c[0]))}</a></td>' for c in COLS) + '</tr>'
chips = ''.join(f'<button type="button" role="tab" class="hm-chip" id="cmp-tab{i}" aria-controls="cmp-panel{i}" aria-selected="{str(i == 0).lower()}"'
                f'{"" if i == 0 else " tabindex=\"-1\""}>{esc(pname(c[0]))}</button>' for i, c in enumerate(COLS))
cpanels = ''.join(f'''<div class="hm-cpanel" role="tabpanel" id="cmp-panel{i}" aria-labelledby="cmp-tab{i}" style="--dot:var(--{P[c[0]]['colour']})"{"" if i == 0 else " hidden"}>
<p class="hm-k">Best if you want</p><p class="hm-v hm-need">{esc(c[2])}</p><p class="hm-k">What you get</p><p class="hm-v">{esc(c[3])}</p>
<p class="hm-k">Teacher support</p><p class="hm-v">{esc(c[4])}</p><a href="{page_of(c[0])}">Explore {esc(pname(c[0]))}</a></div>''' for i, c in enumerate(COLS))
compare = S.band('lilac', f'''
<h2 id="compare-h">Which is right for your school?</h2>
<div class="hm-table-wrap"><table class="hm-table"><thead><tr><td></td>{thead}</tr></thead><tbody>{tbody}{tlinks}</tbody></table></div>
<div class="hm-cmp-phone"><div class="hm-chips" role="tablist" aria-label="Subscriptions">{chips}</div>{cpanels}</div>
<p class="hm-every">Every subscription includes unlimited staff accounts, online CPD and teaching videos, and a 28-day free trial.</p>''',
                 cls='hm-compare', id='compare', label='Which is right for your school?')

# ---- 5. different moments, different movement --------------------------------------------------------------
MOMENTS = [  # purpose, when, colour, outcome, how, product label, link, picture, alt
    ('Get active', 'Start of the day', 'red', 'A class that is awake and ready to learn',
     'A three-minute Active Blast gets everyone moving together before the first lesson.', 'Active Blasts', page_of('blasts'),
     ('thumb', 'jw2qkrlav0'), 'imoves presenters leading a colourful Active Blast'),
    ('Get focused', 'A Maths lesson', 'purple', 'Number facts that stick',
     'Children practise times tables by moving, so practice feels like a game and the learning stays the goal.', 'Active Learning', page_of('learning'),
     ('thumb', 'fx2zcrto77'), 'imoves presenters teaching times tables through movement'),
    ('Learn to move', 'PE', 'orange', 'PE you can teach with confidence',
     'Progressive lessons build physical literacy, with child-facing demonstrations that do the demonstrating for you.', 'Primary PE', page_of('pe'),
     ('thumb', 'hnawuajewv'), 'Children demonstrating a stretch shape jump in an imoves PE video'),
    ('Get creative', 'A history topic', 'blue', 'The Romans, brought to life',
     'A curriculum-linked dance unit turns the topic into movement, music and performance.', 'Dance', page_of('dance'),
     ('thumb', '1zudrwq13p'), 'imoves dancers performing a Roman god pose in a Romans dance video'),
    ('Be calm', 'After lunch', 'green', 'A calmer, more settled class',
     'A short breathing, yoga or wellbeing activity changes the pace when the class needs it.', 'PSHE and wellbeing in Active Learning', page_of('learning'),
     ('img', 'be-calm.png'), 'imoves Be Calm resources: breathing, yoga and managing emotions'),
    ('Play', 'Breaktime', 'pink', 'More children joining in at play',
     'Simple zones and games give children who usually hang back an easy way to join in.', 'Ideas for active breaktimes', PLAY_GUIDE,
     ('img', 'play-zones.png'), 'An imoves play zones plan for the playground: ball sports, dance, circuits and themed games zones inside a running track, with the Sharks and Sailors and Rock Paper Scissors game cards'),
]
SPLASH = {'red': 'Swipe 2', 'purple': 'Swipe 5', 'orange': 'Swipe 1', 'blue': 'Swipe 4', 'green': 'Swipe 3', 'pink': 'Swipe 3'}
mtabs, mpanels = [], []
for i, (purpose, when, col, outcome, how, prod, href, p, alt) in enumerate(MOMENTS):
    on = i == 0
    mtabs.append(f'<button type="button" role="tab" class="hm-mtab" id="mt-tab{i}" aria-controls="mt-panel{i}" aria-selected="{str(on).lower()}"'
                 f'{"" if on else " tabindex=\"-1\""} style="--ring:var(--{col})"><img src="{BR}circle-{col}.svg" alt="" aria-hidden="true">'
                 f'<span class="hm-purpose">{esc(purpose)}</span><span class="hm-when">{esc(when)}</span></button>')
    pict = (f'<span class="hm-m-img">{media(p, alt)}</span>' if p else
            f'<div class="hm-m-none"><p>{ph("[Real imoves breaktime photo, to supply]")}</p></div>')
    label = prod if href in (GUIDE, PLAY_GUIDE) else f'With {prod}'   # the play moment links to advice, not a product
    link = f'<a href="{href}">{esc(label)}</a>' if href else f'<span class="hm-nolink">With {esc(prod)}</span>'
    mpanels.append(f'''<div class="hm-mpanel" role="tabpanel" id="mt-panel{i}" aria-labelledby="mt-tab{i}"{"" if on else " hidden"}>
  <div class="hm-m-media">{deco(brush(SPLASH[col], col), 'hm-m-splash')}{pict}</div>
  <div class="hm-m-text"><p class="hm-m-meta"><span class="dot" style="background:var(--{col})" aria-hidden="true"></span>{esc(purpose)} · {esc(when)}</p>
  <h3>{esc(outcome)}</h3><p>{ph(how)}</p>
  <div class="hm-m-foot">{link}<span class="hm-m-step"><button type="button" class="hm-prev" data-go="{(i - 1) % 6}" aria-label="Previous moment">‹</button><button type="button" class="hm-next" data-go="{(i + 1) % 6}" aria-label="Next moment">›</button></span></div></div>
</div>''')
moments = S.band('pink25', f'''
<div class="hm-m-head">
  <div class="hm-m-title"><p class="eyebrow">Use the moments already there</p><h2 id="day-h">Right moment.<br>Right movement.</h2>{deco(brush('Line', 'pink'), 'hm-line')}</div>
  <div class="hm-stat">{circle('purple', '1 in 4')}<p><strong>More than 1 in 4 children do less than 30 active minutes a day.</strong> Schools are asked to provide 30 every day. <span class="src">Sport England Active Lives 2024–25; government guidance</span></p></div>
</div>
<div class="hm-mtabs" role="tablist" aria-label="Moments in the school day">{"".join(mtabs)}</div>
<div class="hm-mpanels">{"".join(mpanels)}</div>
<p class="hm-tool">Movement is a tool, not another task to fit in.</p>''', cls='hm-moments', id='day', label='Right moment. Right movement.')

# ---- 6. teacher support ------------------------------------------------------------------------------------
# Imogen (9 Dec 2026): two kinds of support, general (active learning across the school day) and subject
# specific (dance), shown as two examples. "Before you teach / During the lesson" and the online dance CPD
# link are gone (Ian), so the section says one thing and has one link.
SUPPORT = [
    ('al', 'Active learning', "For example, in active learning you'll be able to:", 'purple', [
        'Build a mindset and culture where movement is part of learning',
        'Set up your classroom so moving is safe and easy',
        'Roll out in phases, from movement breaks to active lessons',
        'Use tried and tested active learning methods',
        'Use the moments already there to find 30 extra active minutes']),
    ('dance', 'Dance', "For example, in dance you'll be able to:", 'orange', [
        'Lead a whole-class dance lesson', 'Understand how to teach effectively using music',
        'Build themed sequences, from the Romans to the Jive!', 'Create a performance children are proud of']),
]
stabs = ''.join(f'<button type="button" role="tab" class="hm-stab" id="sp-tab{i}" aria-controls="sp-panel{i}" aria-selected="{str(i == 0).lower()}"'
                f'{"" if i == 0 else " tabindex=\"-1\""}>{esc(name)}</button>' for i, (k, name, h, c, items) in enumerate(SUPPORT))
spanels = ''.join(f'''<div class="hm-spanel" role="tabpanel" id="sp-panel{i}" aria-labelledby="sp-tab{i}"{"" if i == 0 else " hidden"}>
<p class="hm-dance-h">{esc(h)}</p><ol>{''.join(f'<li>{S.num(n, c)}<span>{esc(t)}</span></li>' for n, t in enumerate(items, 1))}</ol></div>'''
                  for i, (k, name, h, c, items) in enumerate(SUPPORT))
import json as _json
VMAP = _json.load(open(os.path.join(ROOT, 'tools', 'video-stream-map.json'), encoding='utf-8'))
cpd_video = S.video(VMAP['8a7j0ty1kx']['uid'], 'a short CPD video for teachers',
                    '/video/thumbs/8a7j0ty1kx.jpg', '/video/thumbs/8a7j0ty1kx.webp', colour='purple')
teach = f'''<section class="hm-teach wrap" aria-labelledby="teach-h">
<div class="hm-teach-visual">{deco(brush('Swipe 1', 'blue25'), 'hm-teach-splash')}
  <span class="hm-teach-photo">{pic('teacher-cpd.png', 'Teachers moving together and laughing at an imoves training session')}</span>
  <div class="hm-teach-video">{cpd_video}</div>{deco(brush('Swirl', 'orange'), 'hm-teach-swirl')}</div>
<div class="hm-teach-copy">
  <p class="eyebrow">Teacher support</p>
  <h2 id="teach-h">Teach with confidence, even outside your specialism</h2>
  <p class="intro">You get more than resources. We support you before and during every lesson, from people who teach this every day.</p>
  <p class="hm-two">Support comes in two kinds: help to bring movement into the whole school day, and help to teach a subject well.</p>
  <div class="hm-dance-box"><div class="hm-stabs" role="tablist" aria-label="Examples of teacher support">{stabs}</div>{spanels}</div>
  <div class="btn-row"><a class="btn btn-secondary" href="/cpd-for-primary-school-teachers/">Explore teacher training</a></div>
</div>
</section>'''

# ---- 7. why primary schools trust imoves --------------------------------------------------------------------
AWARDS = [('bett-2019.png', 'Bett Awards winner 2019'), ('bett-2020.png', 'Bett Awards 2020, highly commended'),
          ('bett-2022.png', 'Bett Awards 2022 finalist'), ('era-2020.jpg', 'Education Resources Awards 2020 finalist'),
          ('era-2021.jpg', 'Education Resources Awards 2021 finalist'), ('era-2022.jpg', 'Education Resources Awards 2022 finalist'),
          ('hundred.png', 'Selected for the HundrED Global Collection 2024')]
QUOTES = [('So many great videos that make it easy for the staff without having to spend lots of time preparing.', 'Joe Chaplin', 'PE Lead, Windsor Community School', 'Trustpilot', 'orange'),
          ('Fantastic planning resources, adaptable to any setting. Flexible curriculum paths.', 'T Jackson', 'Head Teacher, Captain Shaws Primary School', 'Trustpilot', 'pink'),
          ('It is very accessible for people who aren’t confident in teaching dance.', 'Pete Kerwood', 'PE Lead, Applegarth Academy', '', 'blue')]
quotes = ''.join(f'<figure class="hm-quote" id="hm-q{i}" style="--q:var(--{c})"><blockquote><p>“{esc(q)}”</p></blockquote>'
                 f'<figcaption><strong>{esc(n)}</strong>, {esc(r)}{f" <span class=\"hm-src\">{esc(s)}</span>" if s else ""}</figcaption></figure>'
                 for i, (q, n, r, s, c) in enumerate(QUOTES))
trust = S.band('lilac', f'''
<h2 id="trust-h">Why primary schools trust imoves</h2>
<div class="hm-trust-grid">
  <div class="hm-research">{circle('blue', '<b>+8</b><small>active minutes<br>a day</small>', 'hm-circle hm-big')}
    <div><p class="hm-src-line">Independent research · Sheffield Hallam University, 2018</p>
    <p class="hm-lead">The least active children gained the most.</p>
    <p>With imoves active lessons and movement breaks, the least active children gained almost 8 more minutes of moderate to vigorous activity across the school day. In the lessons themselves, they became as active as the most active children.</p>
    <p class="hm-small"><strong>Teachers noticed the difference too:</strong> they rated pupils higher for listening attentively, completing work on time and working neatly.</p>
    <a href="/active-learning-research/">Read the research</a></div></div>
  <div class="hm-afpe-card">{S.afpe_badge()}<p><strong>{esc(S.F['afpe']['title'])}</strong>Our Primary PE curriculum, including dance, is approved by the Association for Physical Education.</p></div>
</div>
<div class="hm-awards"><p>Recognised for<br>innovation</p><div>{''.join(pic(n, a) for n, a in AWARDS)}</div></div>
<div class="hm-quotes">{quotes}</div>
<div class="hm-q-step" hidden><span class="hm-qn" aria-live="polite">1 of 3</span><span><button type="button" class="hm-qprev" aria-label="Previous review">‹</button><button type="button" class="hm-qnext" aria-label="Next review">›</button></span></div>''',
                cls='hm-trust', label='Why primary schools trust imoves')

# ---- 9. more from imoves -------------------------------------------------------------------------------------
more = f'''<section class="hm-more wrap" aria-label="More from imoves">
<a class="hm-more-card" href="/mats/">{pic('cpd-workshop.png', 'School staff practising movements together at an imoves workshop')}
  <span><span class="hm-more-k">Working across schools</span><span class="hm-more-h">Supporting a trust or group of schools?</span>
  <span class="hm-more-p">Shared purpose, momentum and consistent practice. <strong>Find out how →</strong></span></span></a>
<a class="hm-more-card hm-peach" href="/about-us/">{thumb('w55rcc61to', 'Imogen, founder of imoves, introducing a dance CPD video')}
  <span><span class="hm-more-k">About us</span><span class="hm-more-h">The teachers and specialists behind imoves</span>
  <span class="hm-more-p">Our story, our people and our expertise. <strong>Meet the team →</strong></span></span></a>
</section>'''

# ---- 10. final band (shared), straight into the footer, and the phone trial bar (shared) ----------------------
final = S.final_band('Try imoves free for 28 days', 'Every resource, for every teacher in your school. No card needed [confirm trial terms].',
                     [S.btn_trial('Start your free trial'), S.btn_demo(on_dark=True)],
                     note='<a href="/teacher-knowledge-hub/"><strong>Explore free guidance in our Knowledge Hub</strong></a>',
                     visual=deco(brush('Swipe 3', 'pink'), 'fb-deco') + pic('cpd-laughing.png', 'Teachers laughing together at an imoves training day', 'fb-img')
                     + deco(BR + 'circle-pink.svg', 'hm-fb-circle'))

body = hero + start + offer + moments + compare + teach + trust + S.member_benefits() + more + final
head_extra = META + SCHEMA + f'<link rel="stylesheet" href="{S.bust("/home/home.css")}">'
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=head_extra, footer_joined=True,
                                              extra_end=S.trial_bar('imoves', S.TRIAL)
                                              + f'<script src="{S.bust("/home/home.js")}" defer></script>'))
print('wrote', os.path.relpath(OUT, HERE))
