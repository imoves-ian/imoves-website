#!/usr/bin/env python3
"""Build the Active Learning page in the Playground: /active-learning/.

    python3 playground/make-active-learning.py

From "Build handover: Active Learning (v2)" (30 Nov 2026) and its design canvas (MainV2 desktop,
MobileV2 phone), copy word for word. Built the same way as the Active Blasts pilot
(make-active-blasts.py) on the shared components (shared.py).

Title, meta description, social tags and the Organization data are copied unchanged from the live
page on `main`. BreadcrumbList and FAQPage data are built from this page's own FAQ, as on the
Active Blasts pilot (SEO Manager review M3), so they always match what visitors see.

Photos: every photo on the canvas is the thumbnail of a video already on the site (matched by file
fingerprint). Only lessons whose video really is that lesson play it (Prefixes and suffixes, Betty
Beetroot, Ozzy Orange). Where the canvas used another video's picture as a stand-in, the card shows
that picture with its placeholder and does not play anything, so no card plays the wrong video.
"""
import html, json, os, re, subprocess
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site', 'active-learning', 'index.html')

# ---- the live page's head: title, description, social tags and Organization data, unchanged --------
live = subprocess.run(['git', '-C', HERE, 'show', 'main:active-learning/index.html'], capture_output=True, text=True, check=True).stdout
head = live[:live.index('</head>')]
TITLE = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
DESC = html.unescape(re.search(r'<meta content="([^"]*)" name="description"', head).group(1))
META = ''.join(m for m in re.findall(r'<meta [^>]*>', head) if re.search(r'property="(og:|article:|fb:)|name="twitter:', m))
ORG = ''.join(s for s in re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S)
              if '"Organization"' in s)
CANONICAL = 'https://imoves.com/active-learning'   # live address, no-slash form, as on the pilot
AL_TRIAL = S.TRIAL + '?nid=136'                    # the Active Learning trial code, as on the live page
TRIAL_BTN = S.btn_trial(href=AL_TRIAL)
B = '/shared/brush/'

# ---- videos and pictures (tools/video-stream-map.json; thumbnail id in video/thumbs) ----------------
V = {  # key: (Stream uid, thumbnail id, the video's real name)
    'prefixes': ('150dd9b7b5abe135a00ff7532c782edf', 'jipdg46d4d', 'Applying knowledge of prefixes, Years 3 and 4'),
    'beetroot': ('345c392c9a904585e8000b511b80b112', 'sf4zgoipm2', 'Healthy eating part 2, vegetables (KS1)'),
    'orange': ('6d6f6e484809d410214a2b8435c5961d', 'v1jjs17spm', 'Healthy eating part 1, fruit (KS1)'),
}
def thumb(t): return f'/video/thumbs/{t}.jpg', f'/video/thumbs/{t}.webp'
def pic(t, alt='', cls='', w=1280, h=720, lazy=True):
    j, wb = thumb(t)
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="{wb}" type="image/webp"><img{c} src="{j}" alt="{esc(alt)}" '
            f'width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}></picture>')
def clip(key, title, colour='purple'):
    uid, t, _ = V[key]
    return S.video(uid, title, *thumb(t), colour=colour)
def standin(t, note):
    """A canvas stand-in picture with its placeholder shown on it. Plays nothing."""
    return f'<div class="standin">{pic(t)}<p class="standin-note">{ph(note)}</p></div>'
def empty(note):
    return f'<div class="ph-box"><p>{ph(note)}</p></div>'

# ---- 1. hero (Ian's document, 2 Dec 2026) ------------------------------------------------------------
IMG = '/active-learning/img/'
WELCOME = 'https://imoves.wistia.com/s/1w9qmkpzjlyj41n'
def ipic(name, alt='', cls='', w=800, h=450, lazy=True):
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="{IMG}{name}.webp" type="image/webp"><img{c} src="{IMG}{name}.jpg" alt="{esc(alt)}" '
            f'width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}></picture>')
ICON = {  # simple line icons, as the document's three pillars
    'book': '<path d="M4 6 C 8 4, 12 5, 16 7 C 20 5, 24 4, 28 6 V 25 C 24 23, 20 24, 16 26 C 12 24, 8 23, 4 25 Z M16 7 V 26" />',
    'globe': '<circle cx="16" cy="16" r="11"/><path d="M5 16 H27 M16 5 C 11 10, 11 22, 16 27 C 21 22, 21 10, 16 5"/>',
    'bolt': '<path d="M18 3 L7 18 H15 L13 29 L25 13 H17 Z"/>',
    'heart': '<path d="M16 27 C 7 21, 4 16, 4 11.5 C 4 8, 6.8 5.5 10 5.5 C 12.6 5.5 14.6 7 16 9.2 C 17.4 7 19.4 5.5 22 5.5 C 25.2 5.5 28 8 28 11.5 C 28 16 25 21 16 27 Z"/>',
}
PILLARS = [('book', 'Active curriculum learning', 'Movement activities to reinforce learning in Maths, English, Science and History.', 'purple'),
           ('heart', 'PSHE and wellbeing: a special bonus', 'A detailed PSHE and wellbeing programme, helping children build confidence and a growth mindset.', 'green'),
           ('bolt', 'Active movement breaks', 'Over 250 follow-along Active Blast videos to energise, refocus and reset.', 'red')]
pillars = ''.join(f'<li class="c-{c}"><svg class="pi" aria-hidden="true" viewBox="0 0 32 32" fill="none" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round">{ICON[i]}</svg>'
                  f'<strong>{esc(t)}</strong><span>{esc(d)}</span></li>' for i, t, d, c in PILLARS)
welcome = (f'<a class="w-card" href="{WELCOME}" target="_blank" rel="noopener" aria-label="Play the Active Learning welcome film (opens in a new tab)">'
           f'<span class="w-blank"><img src="/shared/img/header-logo-white.png" alt="" aria-hidden="true"><span>{ph("[Welcome film on Wistia only: add to Cloudflare Stream, with a thumbnail]")}</span></span>'
           f'<span class="w-play" aria-hidden="true"></span></a>')
hero = S.band('lilac', f'''
<div class="hero">
  <div class="hero-copy">
    <h1 class="kicker"><span class="dot c-purple" aria-hidden="true"></span>imoves Active Learning<span class="sr-only">: </span><span class="kicker-sub">Active lessons and movement-based learning for primary schools</span></h1>
    <p class="headline">Bring learning to life through movement</p>
    <span class="underline" aria-hidden="true"></span>
    <p class="lede">Help children learn, move and thrive throughout the school day with fun, ready-to-use activities that fit into your existing timetable.</p>
    <div class="btn-row" id="hero-cta">{TRIAL_BTN}{S.btn_demo()}</div>
  </div>
  <div class="hero-visual">
    <img class="deco-fly" src="{B}fly-purple.svg" alt="" aria-hidden="true">
    <figure class="hero-main">{welcome}<figcaption><strong>Welcome to imoves Active Learning</strong></figcaption></figure>
  </div>
</div>
<ul class="pillars">{pillars}</ul>''', cls='al-hero')

# ---- 2. the curriculum: a tab per subject, each with its cards and one lesson inside out ---------------
V.update({'times': ('6cb6e405e67cf97dc2a4b080754bab37', 'vjk9u7i8b2', 'Maths times tables (Jump Around)'),
          'comfort': ('177f1ed8453695293c63376e9b74b0a3', 'pgd1i938wz', 'Wellness Warrior: growth mindset (comfort zone)')})
# card kinds: 'play' = the lesson's own video, 'img' = a picture from the lesson, 'standin' = canvas stand-in, 'empty' = to supply
SUBJECTS = [
  dict(key='maths', name='Maths', cards=[('standin', 'acee3gzot9', 'Statistics', 'Data collection circuits'),
                                         ('play', 'times', 'Multiplication', 'Times tables song'),
                                         ('standin', 'fdbunpm01k', 'Number', 'Number activity')],
       title='Friends Around the World: data collection', age='Ages 6–7', time='20 minutes',
       visual=('img', 'sofia-flashcard', 'A character flashcard: Sofia from Italy, 11 years old, who loves making pizza', 719, 508),
       plan=('plan-maths-friends', 'The Friends Around the World data collection lesson plan', 899, 638),
       steps=[('The learning objective', 'Collect, organise and interpret simple data using tally charts.'),
              ('How movement comes in', 'Children move around the classroom collecting information from character cards.'),
              ('What children do', 'Collect and record information about ages, countries, heights or favourite activities.'),
              ('What the teacher does', 'Introduces the task, guides the activity and uses the ready-made questions to check understanding.'),
              ('How it reinforces the learning', 'Children compare results, interpret their findings and answer questions using the data they have collected.')]),
  dict(key='english', name='English', cards=[('play', 'prefixes', 'Spelling', 'Prefixes and suffixes'),
                                             ('img', 'opposites-still', 'Vocabulary', 'Opposites'),
                                             ('standin', 'oub54fxclj', 'Sentences [to confirm]', 'A crab took a picture…')],
       title='Opposites', age='Ages 5–8', time='30 minutes',
       visual=('img', 'opposites-still', 'A still from the Opposites video: an imoves presenter between the words small, big, all and none', 791, 446),
       plan=('plan-english-opposites', 'The Opposites literacy lesson plan', 1122, 793),
       steps=[('The learning objective', 'Explore pairs of opposites in an engaging and dynamic way.'),
              ('How movement comes in', 'Children warm up with the video, then jump or jog on the spot if two words are not opposites, or balance on one leg if they are.'),
              ('What children do', 'Decide whether each pair of words on the slides are opposites, then suggest the right opposite together.'),
              ('What the teacher does', 'Plays the video, shows each slide set on the whiteboard and leads a short discussion of the answers.'),
              ('How it reinforces the learning', 'Children check their answers on the next slide and talk about why the words are opposites.')]),
  dict(key='science', name='Science', cards=[('play', 'beetroot', 'Healthy eating [subject to confirm]', 'Betty Beetroot'),
                                             ('play', 'orange', 'Healthy bodies [subject to confirm]', 'Ozzy Orange'),
                                             ('empty', '', 'Electricity', 'Electricity: human circuit')],
       title='Electricity: human circuit', age='Ages 8–9', time='20 minutes',
       visual=None,
       plan=('plan-science-circuit', 'The Electricity: Human Circuit science lesson plan', 1123, 793),
       steps=[('The learning objective', 'Understand and show the basic parts of a simple electrical circuit, using teamwork, movement and imagination.'),
              ('How movement comes in', 'Teams build a human circuit with a loop of string, with props as the components.'),
              ('What children do', 'Each child takes a part and acts it out as the circuit runs: buzzers jump and shake, lights stretch up tall, switches crouch for off and rise for on.'),
              ('What the teacher does', 'Sets up the teams and stations, and asks reflective questions such as “What happens if the switch is off?”'),
              ('How it reinforces the learning', 'Children identify the key components of a simple circuit and explain what each part does.')]),
  dict(key='humanities', name='Humanities', cards=[('img', 'thomas-the-baker', 'History', 'The Great Fire of London'),
                                                   ('empty', '', 'History', '[History lesson title]'),
                                                   ('empty', '', 'Geography', '[Geography lesson title]')],
       title='The Great Fire of London', age='Ages 6–7', time='45 minutes',
       visual=('img', 'thomas-the-baker', 'Flashcard: Thomas the Baker, scene 1, with a musical creative task', 1118, 790),
       plan=('plan-humanities-great-fire', 'The Great Fire of London dance lesson plan', 1123, 791),
       steps=[('The learning objective', 'Perform basic movements to music and build a simple themed dance about the Great Fire of London.'),
              ('How movement comes in', 'Children create movements for each scene of the story, from the bakers at work to the fire spreading through Pudding Lane.'),
              ('What children do', 'Move as Thomas the baker, a tiny spark and a growing fire, in pairs and small groups, to the Bakers and Fire Starter music.'),
              ('What the teacher does', 'Tells the story with the flashcards and asks key questions such as “Can you move in time to the music independently?”'),
              ('How it reinforces the learning', 'Children retell how the Great Fire started and spread, through a dance they have created.')]),
  dict(key='pshe', name='PSHE', bonus=True, cards=[('play', 'comfort', 'Growth mindset', 'Nothing ever grows in your comfort zone'),
                                                   ('img', 'ladder-of-success', 'Growth mindset', 'The Ladder of Success'),
                                                   ('empty', '', '[Topic]', '[PSHE lesson title]')],
       title='Nothing ever grows in your comfort zone', age='Ages 10–11', time='30–40 minutes',
       visual=('play', 'comfort'),
       plan=('plan-pshe-comfort-zone', 'The Nothing ever grows in your comfort zone wellbeing lesson plan, page 1', 594, 837),
       extra=('plan-pshe-comfort-zone-2', 'The lesson plan, page 2: the Comfort Zone Challenge', 594, 842),
       steps=[('The learning objective', 'Build the confidence and motivation to try something new outside their comfort zone, even if they feel nervous.'),
              ('How movement comes in', 'Children stand and follow along with the Comfort Zone movie with Jack and Morgan.'),
              ('What children do', 'Learn about three zones (comfort, learning and practising, and hard wiring), then set themselves a challenge on a Ladder of Success poster.'),
              ('What the teacher does', 'Plays the movie, uses the slides to explain the comfort zone and leads the discussion with the questions provided.'),
              ('How it reinforces the learning', 'Children work on their challenge over the next few weeks, climbing the ladder as their new skill grows.')]),
]
TILTS = [-1.2, 1, -0.8]
STEP_C = ['purple', 'orange', 'red', 'blue', 'pink']
tabs, panels = [], []
for i, SJ in enumerate(SUBJECTS):
    k, sel = SJ['key'], i == 0
    badge = ' <span class="bonus">Bonus</span>' if SJ.get('bonus') else ''
    tabs.append(f'<button type="button" role="tab" id="subj-{k}" class="subj-tab" aria-selected="{str(sel).lower()}" '
                f'aria-controls="lessons-{k}" tabindex="{0 if sel else -1}">{esc(SJ["name"])}{badge}</button>')
    cards = []
    for j, (kind, val, tag, title) in enumerate(SJ['cards']):
        if kind == 'play':
            media = clip(val, re.sub(r'\[.*?\]', '', title).strip(), ['purple', 'blue', 'red'][j])
        elif kind == 'img':
            media = ipic(val, '', 'lstill')
        elif kind == 'standin':
            media = standin(val, '[Lesson still to supply]')
        else:
            media = empty('[Lesson still to supply]')
        cards.append(f'<article class="lesson" style="--tilt:{TILTS[j]}deg"><div class="lmedia">{media}</div>'
                     f'<p class="ltag">{ph(tag)}</p><h3>{ph(title)}</h3></article>')
    # the lesson, inside out
    v = SJ['visual']
    if v is None:
        vis = ''
    elif v[0] == 'play':
        vis = f'<div class="wk-visual">{clip(v[1], SJ["title"], "purple")}</div>'
    else:
        vis = f'<div class="wk-visual">{ipic(v[1], v[2], "wk-img", v[3], v[4])}</div>'
    pn, palt, pw, phh = SJ['plan']
    zid = f'plan-{k}'
    zooms = [f'<figure class="zoom" id="{zid}" hidden><figcaption><strong>{esc(SJ["title"])}: lesson plan</strong><button type="button" class="zoom-close">Close</button></figcaption>'
             f'{ipic(pn, palt + ", at a readable size", "zoom-img", pw, phh)}'
             + (ipic(SJ['extra'][0], SJ['extra'][1] + ', at a readable size', 'zoom-img', SJ['extra'][2], SJ['extra'][3]) if SJ.get('extra') else '')
             + '</figure>']
    plan = (f'<button type="button" class="zoom-btn wk-plan" aria-expanded="false" aria-controls="{zid}">{ipic(pn, palt, "wk-plan-img", pw, phh)}'
            f'<span class="wk-plan-label">Lesson plan preview <span>(view at a readable size)</span></span></button>')
    steps = ''.join(f'<li>{S.num(n, STEP_C[n - 1])}<div><strong>{esc(t)}</strong><span>{esc(d)}</span></div></li>'
                    for n, (t, d) in enumerate(SJ['steps'], 1))
    bonus_note = ('<p class="bonus-note"><span class="bonus">Special bonus</span> A detailed PSHE and wellbeing programme in its own right, '
                  'included with Active Learning at no extra cost.</p>') if SJ.get('bonus') else ''
    panels.append(f'''<div role="tabpanel" id="lessons-{k}" aria-labelledby="subj-{k}" class="subj-panel"{"" if sel else " hidden"}>
  {bonus_note}<div class="lessons">{"".join(cards)}</div>
  <div class="worked">
    <div class="wk-head"><p class="small-eyebrow">Inside an active lesson · {esc(SJ["name"])}</p><h3>{esc(SJ["title"])}</h3></div>
    <div class="wk-media{' no-visual' if not vis else ''}">{vis}{plan}</div>
    <ol class="steps">{steps}</ol>
    <p class="wk-meta"><span>{esc(SJ["age"])}</span><span>{esc(SJ["time"])}</span></p>
    {"".join(zooms)}
  </div>
</div>''')
curriculum = f'''<section class="al-cur wrap" aria-labelledby="cur-h">
<div class="cur-head">
  <div><p class="eyebrow">Learning comes first</p>
  <h2 id="cur-h">Bring the curriculum to life</h2>
  <p class="intro">Movement helps children explore, practise and remember what you're already teaching. Over 2,000 active lessons and activities from EYFS to Year 6, including active maths, English and science lessons for KS1 and KS2.</p></div>
  <div class="subj-tabs" role="tablist" aria-label="Choose a subject">{"".join(tabs)}</div>
</div>
{"".join(panels)}
</section>'''

# ---- 3. more movement through the day: Active Blasts only (Ian's document) -------------------------------
BLASTS = [('erf0zwq9kx', 'Energise', 'Fun dance and fitness blasts', 'Get children moving, boost energy and bring some fun into the school day.', 'peach'),
          ('qkj093r7lg', 'Focus', 'Movement with a learning focus', 'Reinforce Maths, English, Science and PSHE topics while getting children moving.', 'lilac'),
          ('3siq9xkodj', 'Be Calm', 'Yoga, Pilates and wellbeing', 'Gentle movement and calming activities to help children settle, relax and reset.', 'blue25')]
blasts = ''.join(f'<li class="bl" style="--bg:var(--{bg})"><div class="bl-img">{pic(t)}</div><span class="bl-tag">{esc(n)}</span>'
                 f'<strong>{esc(h)}</strong><p>{esc(d)}</p></li>' for t, n, h, d, bg in BLASTS)
FACTS = ['Just a few minutes', 'No extra planning', 'EYFS to Year 6']
BEYOND = [('Lessons and transitions', 'Active lessons and Blasts in the classroom.', 'Included now', 'now'),
          ('Breakfast club', 'Ideas to start the day moving.', 'In development', 'dev'),
          ('Lunchtime and active play', 'Breaktime games and supervisor support.', '[Status to confirm]', 'dev'),
          ('After school', 'Clubs and enrichment.', 'In development', 'dev')]
beyond = ''.join(f'<li class="by by-{k}"><span class="by-status">{ph(st)}</span><strong>{esc(t)}</strong><span>{esc(d)}</span></li>'
                 for t, d, st, k in BEYOND)
day = S.band('lilac', f'''
<div class="day-head"><p class="eyebrow">Also in your subscription</p>
<h2 id="day-h">More movement throughout the day</h2>
<p class="intro">Different moments. Different movement. Use them in the routines you already have, with no extra planning.</p></div>
<div class="day-card">
  <div class="dc-head"><h3>Every Active Blast</h3><span class="dc-count">250+</span></div>
  <p class="dc-intro">Short, follow-along brain breaks and movement breaks for whatever your class needs right now. Simply choose a Blast, press play and get moving.</p>
  <ul class="blasts">{blasts}</ul>
  <ul class="dc-facts">{"".join(f'<li><span class="dot c-purple" aria-hidden="true"></span>{f}</li>' for f in FACTS)}</ul>
</div>
<p class="small-eyebrow beyond-h">Beyond the classroom</p>
<ul class="beyond">{beyond}</ul>''', cls='al-day', label='More movement throughout the day')

# ---- 4. research -----------------------------------------------------------------------------------
research = f'''<section class="al-res wrap" aria-labelledby="res-h">
<div class="res-stat"><p class="res-big">+8</p><p>more minutes of moderate-to-vigorous activity for the least active children</p></div>
<div class="res-text">
  <p class="eyebrow">Independent research · Sheffield Hallam University, 2018</p>
  <h2 id="res-h">The least active children gained the most</h2>
  <p>In a study of imoves active lessons, the least active third of pupils gained almost 8 more minutes of moderate-to-vigorous activity on the measured school day, and in lessons became as active as the most active third.</p>
  <ul class="ticks"><li>Teachers rated imoves classes higher for listening, completing work on time and working neatly.</li>
  <li>Teachers said it increased their confidence to bring activity into lessons.</li></ul>
  <p><a class="arrow-link" href="/active-learning-research/">Read the research</a></p>
</div>
</section>'''

# ---- 5. supporting every teacher (Ian's document) --------------------------------------------------------
SUPPORT = [('Learn', 'Build your confidence', 'Practical CPD, guidance and ideas to help you understand how movement can support curriculum learning and everyday classroom practice.',
            ipic('support-learn-cpd', 'An imoves presenter introducing a CPD video on team games', 'sp-img', 1200, 644), 'purple', -1.2),
           ('Prepare', 'Find what you need', "Curriculum-linked lesson plans, teaching resources and ready-to-use activities that fit into what you're already teaching.",
            ipic('support-prepare-plan', 'An imoves Active Learning maths lesson plan: telling and writing the time', 'sp-img sp-top', 1120, 790), 'orange', 1),
           ('Deliver', 'Teach with confidence', 'Follow-along videos, clear teaching instructions and in-the-moment support to make active learning easy to deliver.',
            ipic('support-deliver-slide', 'A classroom slide: What time is it? Children choose 3 o’clock or 12 o’clock', 'sp-img', 787, 441), 'blue', -0.8)]
support = ''.join(f'<li class="c-{c}"><div class="sp-media" style="--tilt:{t}deg">{im}</div><p class="sp-tag">{esc(tag)}</p>'
                  f'<h3>{esc(h)}</h3><p>{esc(d)}</p></li>' for tag, h, d, im, c, t in SUPPORT)
HELP = ('<svg aria-hidden="true" viewBox="0 0 32 32" fill="none" stroke="#702F8A" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M6 18 V15 C6 9.5 10.5 5 16 5 S26 9.5 26 15 V18"/><rect x="4" y="17" width="5" height="8" rx="2"/><rect x="23" y="17" width="5" height="8" rx="2"/><path d="M26 25 C26 27.5 23 28 19 28"/></svg>')
ready = f'''<section class="al-ready" aria-labelledby="sup-h"><div class="wrap">
<p class="eyebrow">Supporting every teacher</p>
<h2 id="sup-h">More than resources. We're with you all the way.</h2>
<p class="intro">Whether you're just getting started or developing a more active school, we give you the tools, guidance and confidence to make movement part of everyday learning.</p>
<ul class="support">{support}</ul>
<div class="help">{HELP}<p><strong>Real people, here to help</strong>Our experienced imoves team is on hand to help you get started, find the right resources and make the most of your subscription.</p></div>
</div></section>'''

# ---- 6. which subscription -----------------------------------------------------------------------------
CMP = [('Active Blasts', 'red', 'Best for quick movement in any moment.',
        ['Short follow-along movement videos', 'Get Energised, Get Focused, Be Calm', 'A standalone subscription'], 'Explore Active Blasts', '/active-blasts/', ''),
       ('Active Learning', 'purple', 'Best for movement across the curriculum and the day.',
        ['Active lessons across the curriculum', 'Every Active Blast', 'Special bonus: PSHE and wellbeing'], 'Start a free trial', AL_TRIAL, ' featured'),
       ('Active School', 'pink', 'Best for the complete whole-school approach.',
        ['Everything in Active Learning', 'Primary PE that builds physical literacy', 'Dance made easy for every teacher'], 'Explore Active School', '/active-school/', '')]
cards = ''.join(f'<div class="cmp-card{f}"><p class="cname"><span class="dot c-{c}" aria-hidden="true"></span><strong>{esc(n)}</strong></p>'
                f'<p class="best">{esc(best)}</p><ul>{"".join(f"<li>{esc(i)}</li>" for i in items)}</ul>'
                f'<a href="{href}">{esc(link)}</a></div>' for n, c, best, items, link, href, f in CMP)
compare = f'''<section class="al-cmp wrap" aria-labelledby="cmp-h">
<h2 id="cmp-h">Which subscription is right for you?</h2>
<p class="intro">Already have a PE scheme? Active Learning works alongside it.</p>
<div class="cmp">{cards}</div>
</section>'''

# ---- 8. FAQs ---------------------------------------------------------------------------------------
FAQS = [
    ("What's included in Active Learning?", f'<p>{ph("Active lessons across the curriculum and the full Active Blasts collection, for EYFS to Year 6, with a detailed PSHE and wellbeing programme included as a special bonus. [Breaktime and wider school-day resources — status to confirm]")}</p>'),
    ('Is Active Learning the same as PE?', '<p>No. PE teaches physical skills. Active Learning uses movement within classroom learning and the wider school day, so it works alongside your PE curriculum.</p>'),
    ("What's the difference between Active Learning and Active School?", '<p>Active School includes everything in Active Learning, plus the imoves Primary PE curriculum, including dance.</p>'),
    ('How does it fit into our existing planning?', '<p>Activities support the lessons you already teach, so you do not need to rewrite your plans.</p>'),
    ('What space and equipment do we need?', '<p>Many activities need little or none. Any extra requirements are listed in each resource.</p>'),
    S.cost_faq(),
]
faqs = S.band('lilac', S.faq(FAQS, heading='Active learning FAQs').replace('<h2>', '<h2 id="faq-h">', 1), cls='al-faq', label='Active learning FAQs')

# ---- structured data built from this page --------------------------------------------------------------
def plain(h): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip().replace(' ,', ',').replace(' .', '.')
BREAD = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://imoves.com/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'Active Learning', 'item': CANONICAL}]}
FAQ_LD = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a).replace(' See prices', '')}}
    for q, a in FAQS if not S.PH.search(plain(a))]}   # a question whose answer still has a placeholder is left out
SCHEMA = ORG + ''.join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in (BREAD, FAQ_LD))

# ---- 9. final band, straight into the footer ---------------------------------------------------------
final = S.band('purple', f'''<div class="final">
  <div class="final-copy">
    <h2>Make learning active this term</h2>
    <p class="big">Try Active Learning free for 28 days, for every teacher in your school.</p>
    <div class="btn-row" id="final-cta">{TRIAL_BTN}{S.btn_demo(on_dark=True)}</div>
  </div>
  <div class="final-visual"><img class="deco-fly" src="{B}fly-red.svg" alt="" aria-hidden="true">
    {pic('jipdg46d4d', 'An imoves presenter leading an active literacy activity on prefixes and suffixes', 'tilt-img')}</div>
</div>''', cls='al-final into-footer', label='Make learning active this term')

sticky = (f'<div class="sticky-trial" id="sticky-trial" hidden><span><strong>imoves Active Learning</strong> Free for 28 days</span>'
          f'<a class="btn btn-primary" href="{AL_TRIAL}">Start free trial</a></div>')

body = hero + curriculum + day + research + ready + compare + S.member_benefits_v4() + faqs + final
head = META + SCHEMA + f'<link rel="stylesheet" href="{S.bust("/active-learning/active-learning.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=head, footer_joined=True,
                                              extra_end=sticky + f'<script src="{S.bust("/active-learning/active-learning.js")}" defer></script>'))
print('wrote', os.path.relpath(OUT, HERE))
