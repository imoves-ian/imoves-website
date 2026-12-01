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

# ---- 1. hero ---------------------------------------------------------------------------------------
INCL = [('Active lessons across the curriculum', 'purple'), ('Every Active Blast', 'red'), ('Bonus: PSHE and wellbeing', 'green')]
incl = ''.join(f'<li><span class="dot c-{c}" aria-hidden="true"></span>{esc(t)}</li>' for t, c in INCL)
hero = S.band('lilac', f'''
<div class="hero">
  <div class="hero-copy">
    <h1 class="kicker"><span class="dot c-purple" aria-hidden="true"></span>Active Learning</h1>
    <p class="headline">Bring learning to life through movement.</p>
    <span class="underline" aria-hidden="true"></span>
    <p class="lede">Ready-to-teach active lessons, movement breaks and wellbeing resources that make everyday learning more engaging.</p>
    <ul class="incl">{incl}</ul>
    <div class="btn-row" id="hero-cta">{TRIAL_BTN}{S.btn_demo()}</div>
  </div>
  <div class="hero-visual">
    <img class="deco-fly" src="{B}fly-purple.svg" alt="" aria-hidden="true">
    <figure class="hero-main">{empty('[Classroom photo or video: children learning through movement — to supply]')}</figure>
    <div class="hero-mini m1">{standin('acee3gzot9', '[Lesson still to supply]')}<p class="mini-label">Data collection circuits</p></div>
    <div class="hero-mini m2">{standin('fx2zcrto77', '[Lesson still to supply]')}<p class="mini-label">Times tables</p></div>
  </div>
</div>''', cls='al-hero')

# ---- 2. the curriculum -------------------------------------------------------------------------------
# (kind, value, tag, title): kind 'play' = the real lesson video, 'standin' = canvas stand-in picture, 'empty' = to supply
SUBJECTS = [
    ('Maths', [('standin', 'acee3gzot9', 'Statistics', 'Data collection circuits'),
               ('standin', 'fx2zcrto77', 'Multiplication', 'Times tables song'),
               ('standin', 'fdbunpm01k', 'Number', '[Number lesson title]')]),
    ('English', [('play', 'prefixes', 'Spelling', 'Prefixes and suffixes'),
                 ('standin', 'oub54fxclj', 'Sentences [to confirm]', 'A crab took a picture…'),
                 ('empty', '', '[Topic]', '[English lesson title]')]),
    ('Science', [('play', 'beetroot', 'Healthy eating [subject to confirm]', 'Betty Beetroot'),
                 ('play', 'orange', 'Healthy bodies [subject to confirm]', 'Ozzy Orange'),
                 ('empty', '', '[Topic]', '[Science lesson title]')]),
    ('Humanities', [('empty', '', 'History', '[History lesson title]'),
                    ('empty', '', 'Geography', '[Geography lesson title]'),
                    ('empty', '', '[Topic]', '[Humanities lesson title]')]),
]
TILTS = [-1.2, 1, -0.8]
tabs, panels = [], []
for i, (name, items) in enumerate(SUBJECTS):
    k = name.lower()
    sel = i == 0
    tabs.append(f'<button type="button" role="tab" id="subj-{k}" class="subj-tab" aria-selected="{str(sel).lower()}" '
                f'aria-controls="lessons-{k}" tabindex="{0 if sel else -1}">{esc(name)}</button>')
    cards = []
    for j, (kind, val, tag, title) in enumerate(items):
        if kind == 'play':
            media = clip(val, re.sub(r'\[.*?\]', '', title).strip(), ['purple', 'blue', 'red'][j])
        elif kind == 'standin':
            media = standin(val, '[Lesson still to supply]')
        else:
            media = empty('[Lesson still to supply]')
        cards.append(f'<article class="lesson" style="--tilt:{TILTS[j]}deg"><div class="lmedia">{media}</div>'
                     f'<p class="ltag">{ph(tag)}</p><h3>{ph(title)}</h3></article>')
    panels.append(f'<div role="tabpanel" id="lessons-{k}" aria-labelledby="subj-{k}" class="lessons"{"" if sel else " hidden"}>{"".join(cards)}</div>')

STEPS = [('The objective', '[Curriculum objective and year group, from the lesson plan]', 'purple'),
         ('How movement comes in', 'Children move round short activity stations. [Exact activities — to confirm]', 'orange'),
         ('What children do', 'They count and record their own results as they go. [To confirm]', 'blue'),
         ('What the teacher does', 'Plays the video, groups the class and keeps time. [Teaching points — to confirm]', 'red'),
         ('How it reinforces the learning', 'Children use the data they created to [present, compare or interpret — to confirm].', 'pink')]
steps = ''.join(f'<li>{S.num(n, c)}<div><strong>{esc(t)}</strong><span>{ph(d)}</span></div></li>'
                for n, (t, d, c) in enumerate(STEPS, 1))
curriculum = f'''<section class="al-cur wrap" aria-labelledby="cur-h">
<div class="cur-head">
  <div><p class="eyebrow">Learning comes first</p>
  <h2 id="cur-h">Bring the curriculum to life</h2>
  <p class="intro">Movement helps children explore, practise and remember what you're already teaching. 2,000+ active lessons and activities, EYFS to Year 6.</p></div>
  <div class="subj-tabs" role="tablist" aria-label="Choose a subject">{"".join(tabs)}</div>
</div>
{"".join(panels)}
<div class="worked">
  <div class="worked-media">
    <p class="small-eyebrow">Inside an active lesson · Maths</p>
    <h3>Data collection circuits</h3>
    <div class="worked-frame">{standin('acee3gzot9', '[Lesson still to supply]')}</div>
    <p class="worked-note">{ph('[Year group, plan and slides to confirm]')}</p>
  </div>
  <ol class="steps">{steps}</ol>
</div>
</section>'''

# ---- 3. more movement through the day ----------------------------------------------------------------
BLASTS = [('erf0zwq9kx', 'Get Energised', 'Energetic and fun', 'red25'),
          ('qkj093r7lg', 'Get Focused', 'Reset for learning', 'lilac'),
          ('3siq9xkodj', 'Be Calm', 'Gentle and quiet', 'blue25')]
blasts = ''.join(f'<li class="bl" style="--bg:var(--{bg})"><div class="bl-img">{pic(t)}<span>{esc(n)}</span></div><p>{esc(d)}</p></li>'
                 for t, n, d, bg in BLASTS)
BEYOND = [('Lessons and transitions', 'Active lessons and Blasts in the classroom.', 'Included now', 'now'),
          ('Breakfast club', 'Ideas to start the day moving.', 'In development', 'dev'),
          ('Lunchtime and active play', 'Breaktime games and supervisor support.', '[Status to confirm]', 'dev'),
          ('After school', 'Clubs and enrichment.', 'In development', 'dev')]
beyond = ''.join(f'<li class="by by-{k}"><span class="by-status">{ph(s)}</span><strong>{esc(t)}</strong><span>{esc(d)}</span></li>'
                 for t, d, s, k in BEYOND)
day = S.band('lilac', f'''
<div class="day-head"><p class="eyebrow">Also in your subscription</p>
<h2 id="day-h">More movement throughout the day</h2>
<p class="intro">Different moments. Different movement. Use them in the routines you already have, with no extra planning.</p></div>
<div class="day-cards">
  <div class="day-card">
    <div class="dc-head"><h3>Every Active Blast</h3>{S.sticker('250+', '', 'orange', 2)}</div>
    <p>Short follow-along videos for whatever your class needs right now.</p>
    <ul class="blasts">{blasts}</ul>
    <a class="arrow-link" href="/active-blasts/">Explore Active Blasts</a>
  </div>
  <div class="day-card">
    <h3>PSHE and wellbeing <span class="bonus">Bonus</span></h3>
    <p>Included with Active Learning at no extra cost.</p>
    <div class="pshe">{pic('2dfstucm6n')}<p><strong>PSHE lessons</strong>{ph('Personal development topics such as friendship and growth mindset. [Topics to confirm]')}</p></div>
    <div class="pshe">{pic('q738egcj8t')}<p><strong>Calm and wellbeing moments</strong>Gentle movement and breathing for quieter times in the day.</p></div>
  </div>
</div>
<p class="small-eyebrow beyond-h">Beyond the classroom</p>
<ul class="beyond">{beyond}</ul>''', cls='al-day', label='More movement throughout the day')

# ---- 4. research -----------------------------------------------------------------------------------
research = f'''<section class="al-res wrap" aria-labelledby="res-h">
<div class="res-stat"><p class="res-big">+8</p><p>active minutes a day for the least active children</p></div>
<div class="res-text">
  <p class="eyebrow">Independent research · Sheffield Hallam University, 2018</p>
  <h2 id="res-h">The least active children gained the most</h2>
  <p>In a study of imoves active lessons, the least active children gained almost 8 more active minutes across the school day, and were as active as the most active children in lessons.</p>
  <ul class="ticks"><li>Teachers rated imoves classes higher for listening, completing work on time and working neatly.</li>
  <li>Teachers said it increased their confidence to bring activity into lessons.</li></ul>
  <p><a class="arrow-link" href="#">Read the research</a> {ph('[link to Knowledge Hub page]')}</p>
</div>
</section>'''

# ---- 5. ready to teach -------------------------------------------------------------------------------
SUPPORT = [(None, '[Lesson plan page — to supply]', 'Curriculum objectives', 'Every lesson starts from what children need to learn.', -1.5),
           ('vhx8t1cdq5', '', 'Plans, slides and resources', 'Flashcards, worksheets and music ready to go.', 1.2),
           ('fx2zcrto77', '', 'Child-facing demonstrations', 'Children follow the video; you teach and observe.', -1),
           ('5oip23e1uw', '', 'Online CPD and guidance', 'Short videos on bringing movement into lessons. [Inclusions to verify]', 1.5)]
support = ''.join(f'<li><div class="sp-img" style="--tilt:{tilt}deg">{pic(t) if t else empty(p)}</div>'
                  f'<strong>{esc(h)}</strong><span>{ph(d)}</span></li>' for t, p, h, d, tilt in SUPPORT)
quotes = S.testimonials(None, [('“[Head teacher quote on attitudes to learning — approved wording]”', 'Louise', 'Head Teacher [school to confirm]'),
                               ('“[Teacher quote on quick preparation — approved wording]”', 'Laura', 'Teacher [school to confirm]')])
ready = f'''<section class="al-ready" aria-labelledby="sup-h"><div class="wrap">
<p class="eyebrow">Everything teachers need</p>
<h2 id="sup-h">Ready to teach, alongside the lessons you already plan</h2>
<p class="intro">Teachers in the research found active lessons took more planning at first than movement breaks. So every imoves lesson arrives ready to teach. You don't rewrite your curriculum or invent activities from scratch.</p>
<ul class="support">{support}</ul>
{quotes}
</div></section>'''

# ---- 6. which subscription -----------------------------------------------------------------------------
CMP = [('Active Blasts', 'red', 'Best for quick movement in any moment.',
        ['Short follow-along movement videos', 'Get Energised, Get Focused, Be Calm', 'A standalone subscription'], 'Explore Active Blasts', '/active-blasts/', ''),
       ('Active Learning', 'purple', 'Best for movement across the curriculum and the day.',
        ['Active lessons across the curriculum', 'Every Active Blast', 'Bonus: PSHE and wellbeing'], 'Start a free trial', AL_TRIAL, ' featured'),
       ('Active School', 'pink', 'Best for the complete whole-school approach.',
        ['Everything in Active Learning', 'The imoves Primary PE curriculum, including dance'], 'Explore Active School', '/active-school/', '')]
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
    ("What's included in Active Learning?", f'<p>{ph("Active lessons across the curriculum and the full Active Blasts collection, for EYFS to Year 6, with PSHE and wellbeing resources included as a bonus. [Breaktime and wider school-day resources — status to confirm]")}</p>'),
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

body = hero + curriculum + day + research + ready + compare + S.member_benefits() + faqs + final
head = META + SCHEMA + f'<link rel="stylesheet" href="{S.bust("/active-learning/active-learning.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=head, footer_joined=True,
                                              extra_end=sticky + f'<script src="{S.bust("/active-learning/active-learning.js")}" defer></script>'))
print('wrote', os.path.relpath(OUT, HERE))
