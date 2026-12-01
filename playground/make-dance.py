#!/usr/bin/env python3
"""Build the Dance page in the Playground: /dance/.

    python3 playground/make-dance.py

From "Build handover: Dance (V4)" (30 Nov 2026) and its design canvas (MainV4 desktop, MobileV4
phone), copy word for word. Built the same way as the Active Blasts pilot, on shared.py.

Title, meta description, social tags and the Organization data are copied unchanged from the live
page on `main`; BreadcrumbList and FAQPage data are built from this page's own FAQ.

Pictures: the canvas photos are saved in site/dance/img (WebP beside each JPEG). Video stills that
belong to a video already on the site play that video: the hero (Dance - Promo), the disco journey
step (Disco toolkit snippet), the disco, hip-hop and Romans cards, the CPD clip (Six principles of
dance, whose orange set matches the "point A to point B" still) and Pete Kerwood's testimonial (the
CPD success story film, which names him on screen). The other style cards have no video on the site
yet, so they show their still and play nothing.
"""
import html, json, os, re, subprocess
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site', 'dance', 'index.html')

live = subprocess.run(['git', '-C', HERE, 'show', 'main:dance/index.html'], capture_output=True, text=True, check=True).stdout
head = live[:live.index('</head>')]
TITLE = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
DESC = html.unescape(re.search(r'<meta content="([^"]*)" name="description"', head).group(1))
META = ''.join(m for m in re.findall(r'<meta [^>]*>', head) if re.search(r'property="(og:|article:|fb:)|name="twitter:', m))
ORG = ''.join(s for s in re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S) if '"Organization"' in s)
CANONICAL = 'https://imoves.com/dance'
DANCE_TRIAL = S.TRIAL + '?nid=132'      # the Dance trial code, as on the live page
TRIAL_BTN = S.btn_trial(href=DANCE_TRIAL)
B = '/shared/brush/'
IMG = '/dance/img/'

V = {  # key: (Stream uid, thumbnail id in video/thumbs)
    'promo': ('b497526b0c3bab860378d5e4b21b9227', '9w9beafj82'),       # Dance - Promo
    'disco': ('3d72620c3729f27532f1bc51b814c89c', '3y1xn2neqn'),       # Disco toolkit snippet
    'hiphop': ('1a373cd036f35942e413a2869ed4ef98', 'w8yxybhpiy'),      # Hip-hop dance, KS1
    'romans': ('cfc738890d75f6fd3b1380de552a1168', '1zudrwq13p'),      # Roman statues
    'principles': ('9778ed716f0946c57c3b181d8947c43f', 'oqmwkzdt3u'),  # Six principles of dance (CPD)
    'pete': ('1d77eb7c0aa03784d19cdf113db9010a', 'slu024lboe'),        # A CPD success story: Pete Kerwood
}
def thumb(t): return f'/video/thumbs/{t}.jpg', f'/video/thumbs/{t}.webp'
def img(name, alt='', cls='', w=878, h=493):
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="{IMG}{name}.webp" type="image/webp"><img{c} src="{IMG}{name}.jpg" alt="{esc(alt)}" '
            f'width="{w}" height="{h}" loading="lazy"></picture>')
def clip(key, title, colour='pink', still=None):
    """The site's video player. still: a canvas picture to show in place of the video's own thumbnail."""
    uid, t = V[key]
    jpg, webp = (IMG + still + '.jpg', IMG + still + '.webp') if still else thumb(t)
    return S.video(uid, title, jpg, webp, colour=colour)
def empty(note):
    return f'<div class="ph-box"><p>{ph(note)}</p></div>'

PAL = ['red', 'purple', 'blue', 'orange', 'pink', 'green', 'blue', 'purple']
def beats(cls=''):
    """Counted in 8s, with a big one on the 1."""
    dots = ''.join(f'<span class="beat c-{c}{" one" if n == 1 else ""}">{n}</span>' for n, c in enumerate(PAL, 1))
    return f'<p class="beats {cls}" aria-label="Counting the beat from 1 to 8, with the big one on 1">{dots}</p>'

# ---- 1. hero --------------------------------------------------------------------------------------------
hero = S.band('blue25', f'''
<div class="hero">
  <div class="hero-copy">
    <h1 class="kicker"><span class="dot c-blue" aria-hidden="true"></span>Dance</h1>
    <p class="headline">You don't need to be a dancer to deliver high-quality primary dance</p>
    <span class="underline" aria-hidden="true"></span>
    <p class="lede">Teaching dance can feel daunting. imoves makes it easier with ready-to-teach lessons, bespoke music, video demonstrations and practical support.</p>
    <div class="btn-row" id="hero-cta">{TRIAL_BTN}{S.btn_demo()}</div>
    <div class="afpe"><img src="{IMG}afpe-white.png" alt="afPE Approved Curriculum Resource 2026 to 2028" width="142" height="100">
      <p><strong>afPE Approved PE Curriculum</strong><span>Our Primary PE curriculum, including dance</span></p></div>
  </div>
  <div class="hero-visual">
    <div class="hero-clip">{clip('promo', 'imoves Dance introduction', 'pink')}
      <p class="clip-note">Watch a short introduction {ph('[featured dance video — to be selected]')}</p></div>
    <div class="hero-styles">{S.sticker('60+', 'styles and topics', 'orange', -2)}
      <figure class="hs hs1">{img('double-jump-turn', 'An imoves presenter demonstrating the double jump turn')}</figure>
      <figure class="hs hs2">{img('the-sword', 'An imoves presenter demonstrating the sword move')}</figure></div>
  </div>
</div>''', cls='d-hero')

# ---- 2. why imoves Dance, and a typical journey -----------------------------------------------------------
BARRIERS = [('Not keen to demonstrate?', 'The videos model every movement, so you can coach and encourage.', 'red'),
            ('Less sure about the music?', 'Bespoke music, with the beat counted in for you.', 'purple'),
            ('Stuck for creative ideas?', 'Creative prompts and clear teaching points in every lesson.', 'orange'),
            ('Never had any training?', 'Short online CPD sits beside the lessons, ready when you are.', 'pink')]
barriers = ''.join(f'<li class="c-{c}"><p class="bq"><span class="dot" aria-hidden="true"></span>{esc(q)}</p><p>{esc(a)}</p></li>'
                   for q, a, c in BARRIERS)
JOURNEYS = [
    ('style', 'Teach a style', 'Disco', [
        ('Find the beat', 'Hear and feel the beat, and the big one at the start of every 8 counts, through our specially created music.', ('beats',)),
        ('Explore movements', 'Introduce and explore movements using the inspiration videos and the six movement principles.', ('clip', 'disco', 'The disco video demonstrating a movement')),
        ('Create and combine', 'Develop original movement ideas and combine them into sequences.', ('ph', '[Photo: children creating their own sequence — to supply]')),
        ('Perform and reflect', 'Share, refine and reflect on their dances.', ('img', 'two-girls', 'Two girls performing a dance in the school hall'))]),
    ('topic', 'Teach a topic', 'Fairytales', [
        ('Set the scene', 'Build interest in the story. Listen to the music and unveil part one of the story.', ('img', 'elf-letter', 'A letter from the elf asking the children for help, beside a wizard and a castle')),
        ('Explore the moves', 'Use the videos for inspiration. The music leads each part of the story, with sound effects prompting the next stage.', ('img', 'enchanted-forest', 'An imoves presenter demonstrating a move in the enchanted forest')),
        ('Build the story', 'Develop the moves and link them together into a sequence that tells the story.', ('img', 'ribbons-hall', 'Children dancing with ribbons in the school hall')),
        ('Perform and enjoy', 'Perform the finished dance and enjoy telling the story together.', ('img', 'ribbons-perform', 'Children performing their dance with ribbons'))]),
]
STEP_COL = ['purple', 'blue', 'pink', 'orange']
TILT = [-1.5, 1.2, -1, 1.5]
tabs, panels = [], []
for i, (k, label, eg, steps) in enumerate(JOURNEYS):
    sel = i == 0
    tabs.append(f'<button type="button" role="tab" id="jt-{k}" class="j-tab" aria-selected="{str(sel).lower()}" aria-controls="jp-{k}" '
                f'tabindex="{0 if sel else -1}">{esc(label)}<span> · {esc(eg)}</span></button>')
    items = []
    for n, (title, text, media) in enumerate(steps):
        kind = media[0]
        if kind == 'beats':
            m = f'<div class="beat-card">{beats()}<p>Counted in 8s, with a big one on the 1</p></div>'
        elif kind == 'clip':
            m = clip(media[1], media[2], 'purple')
        elif kind == 'ph':
            m = empty(media[1])
        else:
            w, h = (1400, 933) if media[1].startswith('ribbons') else (388, 291) if media[1] == 'two-girls' else (419, 236) if media[1] == 'elf-letter' else (876, 492)
            m = img(media[1], media[2], w=w, h=h)
        items.append(f'<li><div class="j-media" style="--tilt:{TILT[n]}deg">{m}{S.num(n + 1, STEP_COL[n])}</div>'
                     f'<h3>{esc(title)}</h3><p>{esc(text)}</p></li>')
    panels.append(f'<ol role="tabpanel" id="jp-{k}" aria-labelledby="jt-{k}" class="journey"{"" if sel else " hidden"}>{"".join(items)}</ol>')
KIT = ['Lesson plans and slides', 'Inspiration videos', 'Bespoke music', 'Knowledge organisers']
kit = ''.join(f'<li><span class="dot c-{c}" aria-hidden="true"></span>{esc(k)}</li>' for k, c in zip(KIT, ['red', 'purple', 'blue', 'orange']))
why = f'''<section class="d-why wrap" aria-labelledby="how-h">
<p class="eyebrow">Why imoves Dance exists</p>
<h2 id="how-h">Teachers guide the learning. Children do the dancing.</h2>
<p class="intro">Dance is part of the primary PE curriculum, and a brilliant way for children to be creative, musical and confident. It can be hard to teach without a dance background, so imoves Dance takes care of the tricky parts.</p>
<ul class="barriers">{barriers}</ul>
<div class="j-head"><div><h3>A typical journey through a unit</h3><p>Two ways in: teach a dance style, or tell a story through a topic.</p></div>
<div class="j-tabs" role="tablist" aria-label="Choose an example journey">{"".join(tabs)}</div></div>
{"".join(panels)}
<div class="kit"><p>Every unit comes with</p><ul>{kit}</ul></div>
</section>'''

# ---- 3. the dance theory, done for you ------------------------------------------------------------------
PRINCIPLES = [('Travel', 'red'), ('Turn', 'purple'), ('Jump', 'orange'), ('Stillness', 'blue'), ('Level', 'pink'), ('Gesture', 'green')]
princ = ''.join(f'<li class="pr pr-{n.lower()} c-{c}"><span>{esc(n)}</span></li>' for n, c in PRINCIPLES)
ELEMENTS = [('Actions', 'What we do', 'blue', -1.5), ('Space', 'Where we move', 'purple', 1.2),
            ('Dynamics', 'How we move', 'orange', 1), ('Relationships', 'Who or what we move with', 'pink', -1.2)]
elems = ''.join(f'<li class="el c-{c}" style="--tilt:{t}deg"><strong>{esc(n)}</strong><span>{esc(d)}</span></li>' for n, d, c, t in ELEMENTS)
theory = S.band('blue25', f'''
<p class="eyebrow">Teach the right things, without being an expert</p>
<h2 id="skills-h">You don't need to be a dance expert to teach great dance</h2>
<p class="intro">We've done the dance theory for you. Every scheme is built around three foundations: musicality, movement vocabulary and the four elements of dance.</p>
<div class="frame">
  <article class="fw fw-music"><div class="fw-panel">{img('disco-lasso', 'An imoves presenter demonstrating the disco lasso')}{beats('on-photo')}</div>
    <div class="fw-text"><h3>Musicality</h3><p class="fw-sub">Learning to move to music</p><p>Beat, rhythm, timing and phrasing, so children move confidently to music.</p></div></article>
  <article class="fw fw-princ"><div class="fw-panel">{img('double-jump-turn', 'An imoves presenter demonstrating the double jump turn')}
    <ul class="princ" aria-label="The six movement principles: travel, turn, jump, stillness, level and gesture">{princ}</ul></div>
    <div class="fw-text"><h3>Six movement principles</h3><p class="fw-sub">Building a vocabulary of movement</p><p>The moves children explore, so they can create their own dances.</p></div></article>
  <article class="fw fw-elem"><div class="fw-panel">{img('ribbons-perform', 'Children performing a dance with ribbons', w=1400, h=933)}
    <ul class="elems" aria-label="The four elements of dance">{elems}</ul></div>
    <div class="fw-text"><h3>Four elements of dance</h3><p class="fw-sub">Developing creative and expressive dancers</p><p>Exploring, adapting and combining moves into expressive dances.</p></div></article>
</div>
<div class="built"><p class="built-h">All built into your lessons. Nothing extra to plan.</p>
<p>Curriculum requirements and progression of skills are taken care of too. From EYFS to Year 6, children progressively develop their dance skills while enjoying a wide variety of dance styles and themes.</p></div>
<div class="afpe-strip"><img src="{IMG}afpe-white.png" alt="afPE Approved Curriculum Resource 2026 to 2028" width="142" height="100">
<p><strong>Enjoyable lessons. Real learning. Curriculum confidence.</strong> imoves Dance is part of our afPE Approved PE Curriculum. It's designed to meet National Curriculum requirements, with structured progression and clear learning objectives.</p></div>
''', cls='d-theory', label="You don't need to be a dance expert to teach great dance")

# ---- 4. styles and themes ---------------------------------------------------------------------------------
STYLES = [('Flamenco', '[Key stage to confirm]', 'flamenco', None, -1.5, 'red'),
          ('Disco', '[Key stage to confirm]', 'disco-lasso', 'disco', 1.2, 'purple'),
          ('Salsa', '[Key stage to confirm]', 'salsa-mambo-cha-cha', None, -1, 'orange'),
          ('Jive', '[Key stage to confirm]', 'jive-clap-combo', None, 1.5, 'blue'),
          ('Bollywood', '[Key stage to confirm]', 'bollywood-chop', None, -1.2, 'pink'),
          ('Hip-hop', 'KS1', 'hip-hop', 'hiphop', 1, 'green')]
styles = ''.join(
    f'<article class="style c-{c}" style="--tilt:{t}deg"><div class="s-media">'
    + (clip(v, f'{n} preview', 'pink', still=i) if v else img(i, f'{n}: an imoves presenter demonstrating a move'))
    + f'</div><p class="s-tag">{ph(tag)}</p><h3>{esc(n)}</h3></article>'
    for n, tag, i, v, t, c in STYLES)
THEMES = [('Romans', 'KS2 · History', 'roman-statues', 'romans', 'imoves dancers posing as Roman statues'),
          ('Space', '[Key stage] · Science', 'moon-dance', None, 'An imoves presenter performing the moon dance'),
          ('Under the sea', '[Key stage] · Science and imagination', 'bob-the-fish', None, 'Bob the fish, from the under the sea unit')]
themes = ''.join(
    f'<article class="theme"><div class="t-media">' + (clip(v, f'{n}: {alt}', 'purple', still=i) if v else img(i, alt)) + '</div>'
    f'<div class="t-text"><h3>{esc(n)}</h3><p>{ph(tag)}</p></div></article>'
    for n, tag, i, v, alt in THEMES)
styles_sec = f'''<section class="d-styles wrap" aria-labelledby="styles-h">
<h2 id="styles-h">Dance styles and themes children love</h2>
<span class="underline" aria-hidden="true"></span>
<p class="intro">60+ styles and topics: recognisable styles, plus imaginative themes that link to the rest of the curriculum.</p>
<p class="small-eyebrow">Styles</p>
<div class="styles">{styles}</div>
<p class="small-eyebrow">Creative themes across the curriculum</p>
<div class="themes">{themes}</div>
<p class="sample"><a class="arrow-link" href="#">Download a free sample lesson</a> {ph('[Monster Mash lesson plan: link to confirm]')}</p>
</section>'''

# ---- 5. teacher confidence ----------------------------------------------------------------------------------
INCL = ['Lesson plans with clear teaching points', 'Inspiration videos for every move', 'Bespoke music, counted in for you', 'Short CPD tutorials beside the lessons']
cpd = S.band('lilac', f'''<div class="cpd">
  <div class="cpd-media"><img class="deco-fly" src="{B}fly-purple.svg" alt="" aria-hidden="true">{clip('principles', 'Dance CPD: point A to point B', 'pink', still='cpd-point-a-to-b')}</div>
  <div class="cpd-text">
    <p class="eyebrow">Teacher confidence</p>
    <h2 id="cpd-h">The resources, and the know-how to use them</h2>
    <p class="small-eyebrow">Included in your Dance subscription</p>
    <ul class="ticks">{"".join(f"<li>{esc(x)}</li>" for x in INCL)}</ul>
    <p>{ph('[Online dance CPD inclusions — to verify]')}</p>
    <div class="cpd-links">
      <a href="/teaching-primary-dance-with-confidence/"><span class="cl-tag">Online course, purchased separately</span><span>Want to go deeper? The Primary Dance CPD course</span></a>
      <a href="/cpd-for-primary-school-teachers/"><span class="cl-tag">In-school workshop: enquire</span><span>Training for your whole staff</span></a>
    </div>
  </div>
</div>''', cls='d-cpd', label='The resources, and the know-how to use them')

# ---- 6. what teachers say ---------------------------------------------------------------------------------
uid, t = V['pete']
voices = f'''<section class="d-voices wrap" aria-labelledby="voices-h">
<h2 id="voices-h">What teachers say about imoves Dance</h2>
{S.testimonials((uid, 'Pete Kerwood, PE Lead, on dance training', *thumb(t), "“It is very accessible for people who aren't confident in teaching dance.” Pete Kerwood, PE Lead, Applegarth Academy"), [
    ('“It supported a primary teacher like me without the secure subject knowledge (or rhythm) needed to teach dance.”', 'James Little', 'PE Lead'),
    ('“The engagement and enthusiasm shown in lessons is positive. Furthermore, children believe that they can achieve in dance and enjoy it.”', 'Royd Nursery Infant School', 'an imoves school for over 10 years'),
])}
</section>'''

# ---- 8. FAQs ----------------------------------------------------------------------------------------------
cost = (f'<p>Prices depend on your school type and are listed on our pricing page. <a href="{S.PRICING}">See our pricing page</a>.'
        + (f' {S.member_faq_sentence()}' if S.MB['enabled'] else '') + '</p>')
FAQS = [
    ("I've never taught dance. Will this work for me?", '<p>Yes. The inspiration videos model the movements and each lesson comes with a plan and music, so you guide the learning and the children do the dancing.</p>'),
    ('Which year groups does it cover?', '<p>EYFS to Year 6, with progression planned across EYFS, KS1, Lower KS2 and Upper KS2.</p>'),
    ('Is it per teacher or per school?', '<p>Per school. Every teacher gets every lesson.</p>'),
    ('What space and equipment do we need?', '<p>A screen for the videos and a hall or cleared classroom. Any extra resources are listed in the lesson.</p>'),
    ('Is dance included in Primary PE?', '<p>Yes. Dance is part of imoves Primary PE and Active School. If you only want dance, you can subscribe to Dance on its own.</p>'),
    ('How much does imoves Dance cost?', cost),
]
faqs = S.band('peach', S.faq(FAQS, heading='Primary dance FAQs').replace('<h2>', '<h2 id="faq-h">', 1), cls='d-faq', label='Primary dance FAQs')

def plain(h): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip().replace(' ,', ',').replace(' .', '.')
BREAD = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://imoves.com/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'Dance', 'item': CANONICAL}]}
FAQ_LD = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a).replace(' See our pricing page.', '')}}
    for q, a in FAQS if not S.PH.search(plain(a))]}
SCHEMA = ORG + ''.join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in (BREAD, FAQ_LD))

# ---- 9. final band ----------------------------------------------------------------------------------------
final = S.band('purple', f'''<div class="final">
  <div class="final-copy">
    <h2>Try imoves Dance with your class</h2>
    <p class="big">Free for 28 days, for every teacher in your school.</p>
    <p>Dance is included in imoves Primary PE and Active School, or you can subscribe to Dance on its own.</p>
    <div class="btn-row" id="final-cta">{TRIAL_BTN}{S.btn_demo(on_dark=True)}</div>
  </div>
  <div class="final-visual"><img class="deco-fly" src="{B}fly-red.svg" alt="" aria-hidden="true">
    {img('platform-dance-unit', 'The imoves teacher platform showing a dance unit', 'tilt-img', 1225, 758)}</div>
</div>''', cls='d-final into-footer', label='Try imoves Dance with your class')

sticky = (f'<div class="sticky-trial" id="sticky-trial" hidden><span><strong>imoves Dance</strong> Free for 28 days</span>'
          f'<a class="btn btn-primary" href="{DANCE_TRIAL}">Start free trial</a></div>')

body = hero + why + theory + styles_sec + cpd + voices + S.member_benefits() + faqs + final
head_ = META + SCHEMA + f'<link rel="stylesheet" href="{S.bust("/dance/dance.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=head_, footer_joined=True,
                                              extra_end=sticky + f'<script src="{S.bust("/dance/dance.js")}" defer></script>'))
print('wrote', os.path.relpath(OUT, HERE))
