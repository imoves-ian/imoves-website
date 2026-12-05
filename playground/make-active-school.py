#!/usr/bin/env python3
"""Build the Active School page in the Playground: /active-school/.

    python3 playground/make-active-school.py

From "Build handover: Active School (V2)" (30 Nov 2026) and its design canvas (MainV2 desktop,
MobileV2 phone), copy word for word, built on the shared components (shared.py) like the other
product pages. The final band and the phone trial bar are the new shared components final_band() and
trial_bar() (P0.55); the other pages move to them when they are next changed.

Title, meta description, social tags and the Organization data are copied unchanged from the live
page on `main`. BreadcrumbList and FAQPage data are built from this page's own FAQ (questions whose
answer still has a placeholder are left out).

Pictures: every photo on the canvas is already on the site (matched by file fingerprint): four from
the live site's images (copied into site/active-school/img, with WebP) and six video thumbnails
(video/thumbs). The hero video is still to be chosen, so the hero shows its still with the
placeholder and plays nothing. On phones the desktop wording is used throughout (handover rule).
"""
import html, json, os, re, subprocess
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site', 'active-school', 'index.html')

# ---- the live page's head: title, description, social tags and Organization data, unchanged ---------
live = subprocess.run(['git', '-C', HERE, 'show', 'main:active-school/index.html'], capture_output=True, text=True, check=True).stdout
head = live[:live.index('</head>')]
TITLE = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
DESC = html.unescape(re.search(r'<meta content="([^"]*)" name="description"', head).group(1)).strip()
META = ''.join(m for m in re.findall(r'<meta [^>]*>', head) if re.search(r'property="(og:|article:|fb:)|name="twitter:', m))
ORG = ''.join(s for s in re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S) if '"Organization"' in s)
CANONICAL = 'https://imoves.com/active-school'   # live address, no-slash form, as the other rebuilt pages
AS_TRIAL = S.trial_url('school')                    # the Active School trial code, as on the live page (nid=138)
IMG, DECO, BR = '/active-school/img/', '/active-school/deco/', '/shared/brush/'

def pic(name, alt='', w=800, h=450, cls='', ext='jpg', lazy=True):
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="{IMG}{name}.webp" type="image/webp"><img{c} src="{IMG}{name}.{ext}" alt="{esc(alt)}" '
            f'width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}></picture>')
def thumb(t, alt='', cls='', lazy=True):
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="/video/thumbs/{t}.webp" type="image/webp"><img{c} src="/video/thumbs/{t}.jpg" alt="{esc(alt)}" '
            f'width="1280" height="720"{" loading=\"lazy\"" if lazy else ""}></picture>')
def deco(src, cls):
    return f'<img class="{cls}" src="{src}" alt="" aria-hidden="true">'
def circle(colour, inner, cls='as-circle'):
    return f'<span class="{cls} c-{colour}"><img src="{BR}circle-{colour}.svg" alt="" aria-hidden="true"><span>{inner}</span></span>'
def icon(path, colour):
    return (f'<svg aria-hidden="true" viewBox="0 0 34 34" fill="none" stroke="var(--{colour})" stroke-width="3" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{path}"/></svg>')

# ---- 1. hero -----------------------------------------------------------------------------------------
hero = S.band('pink25', f'''
<div class="as-hero-grid">
  <div class="as-hero-copy">
    <h1 class="kicker"><span class="dot c-pink" aria-hidden="true"></span>Active School</h1>
    <p class="headline">A more active school, every part of the day.</p>
    {deco(DECO + 'line-purple.svg', 'as-underline')}
    <p class="lede">Primary PE, Dance, Active Learning, Active Blasts, and PSHE and wellbeing in one subscription, with the support to use them every day.</p>
    <div class="btn-row" id="hero-cta">{S.btn_trial(href=AS_TRIAL)}{S.btn_demo()}</div>
  </div>
  <div class="as-hero-visual">
    {deco(DECO + 'fly-pink.svg', 'as-hero-fly')}
    <figure class="as-hero-main">{pic('class-following-video', 'A class following an imoves movement video in their classroom', lazy=False)}
      <figcaption>{ph('[Hero video: an Active School day — to select]')}</figcaption></figure>
    <figure class="as-hero-small">{pic('dancing-ribbons', 'Children dancing with ribbons in the hall', 860, 658, lazy=False)}</figure>
  </div>
</div>''', cls='as-hero')

# The Knowledge Hub guide "Creating an active school" (strategic alignment review, 5 Dec 2026): the
# independent whole-school guide this subscription page links to. To be rewritten before staging.
GUIDE = '/teacher-knowledge-hub/creating-an-active-school/'

# ---- 2. why it matters --------------------------------------------------------------------------------
WHYS = [('More active minutes, no longer day', 'Movement fits moments you already have, from the first bell to home time.', 'pink', 'ink',
         'M17 4 A13 13 0 1 0 17.01 4 M17 10 V17 L22 21'),
        ('Ready to learn', 'The right activity can help a class settle, focus or re-energise when it needs it.', 'purple', 'white',
         'M3 17 A14 14 0 1 0 31 17 A14 14 0 1 0 3 17 M10 17 A7 7 0 1 0 24 17 A7 7 0 1 0 10 17 M16 17 L18 17'),
        ('Every child included', 'Not just the sporty ones. The least active children often gain the most.', 'orange', 'ink',
         'M7 10 A4 4 0 1 0 15 10 A4 4 0 1 0 7 10 M19 10 A4 4 0 1 0 27 10 A4 4 0 1 0 19 10 M3 28 Q3 18 11 18 Q19 18 19 28 M17 20 Q19 18 23 18 Q31 18 31 28')]
whys = ''.join(f'<li>{circle(c, icon(p, fg), "as-circle as-icon")}<span><strong>{esc(t)}</strong><span>{esc(d)}</span></span></li>' for t, d, c, fg, p in WHYS)
why = f'''<section class="as-why wrap" aria-labelledby="why-h">
<div class="why-top">
  <div class="why-text"><p class="eyebrow">Why it matters</p>
  <h2 id="why-h">Movement is a tool, not another task to fit in.</h2>
  <p class="intro">Children need to move, and school is where many of them get the chance. Used well, movement helps them learn, settle and enjoy being active, without adding to a busy timetable.</p></div>
  <div class="why-stat">{circle('purple', '1 in 4')}<p><strong>More than 1 in 4 children do less than 30 active minutes a day.</strong> Schools are asked to provide 30 every day. <span class="src">Sport England Active Lives 2024–25; government guidance</span></p></div>
</div>
<div class="whys-wrap">{deco(DECO + 'swipe2-pink25.svg', 'whys-swipe')}<ul class="whys">{whys}</ul></div>
<p class="why-guide">New to the idea of an active school? <a href="{GUIDE}">Read our guide →</a></p>
</section>'''

# ---- 3. different moments: six tabs (desktop) / a card with previous and next (phone) ------------------
MOMENTS = [  # short, type, colour, title, text, reason, picture (name or thumb id or None), alt, link text, link
    ('Start of the day', 'Energise', 'red', 'Start the day with an Active Blast',
     'A few minutes of fun, follow-along movement gets everyone going together before learning begins.',
     'Right reason: wake bodies up and start together.', ('img', 'class-following-video', 800, 450),
     'A class following an imoves movement video in their classroom', 'Active Blasts', '/active-blasts/'),
    ('A maths lesson', 'Learn', 'purple', 'Use movement to explore a maths objective',
     'Children move to practise and remember what they are learning. The learning stays the goal.',
     'Right reason: movement as a teaching tool.', ('img', 'class-active-maths', 800, 450),
     'A class watching an active maths video with their teacher', 'Active Learning', '/active-learning/'),
    ('PE', 'Build skills', 'orange', 'Progressive PE with the i-units',
     'Physical literacy lessons develop movement skills, confidence and teamwork together.',
     'Right reason: high-quality, dedicated physical education.', ('thumb', 'vsaalrj09l'),
     'Children practising a two-footed jump in the school hall', 'Primary PE', '/primary-pe/'),
    ('Dance', 'Create', 'blue', 'Creative dance any teacher can lead',
     'Demonstrations and original music help children create, perform and enjoy dance.',
     'Right reason: creativity, expression and musicality.', ('img', 'dancing-ribbons', 860, 658),
     'Children dancing with ribbons in the school hall', 'Dance', '/dance/'),
    ('A quieter moment', 'Calm', 'green', 'Settle the class with calm movement',
     'Gentle movement and breathing for after lunch, after a busy moment, or before a test.',
     'Right reason: a calmer class, ready for what comes next.', ('thumb', 'q738egcj8t'),
     'An imoves presenter leading a calm, seated activity', 'PSHE and wellbeing in Active Learning', '/active-learning/'),
    ('Play and clubs', 'Play', 'pink', 'More chances to play and move',
     'Simple zones, games and clubs give more children a reason to join in.',
     'Right reason: active play children choose.', None, '', 'ideas for active breaktimes and clubs', GUIDE),
]
def mpic(p, alt, cls='', lazy=True):
    if p is None:
        return ''
    return thumb(p[1], alt, cls, lazy) if p[0] == 'thumb' else pic(p[1], alt, p[2], p[3], cls, lazy=lazy)
tabs, panels = [], []
for i, (short, typ, col, t, d, why_, p, alt, ltext, href) in enumerate(MOMENTS):
    on = i == 0
    face = (f'<span class="m-thumb">{mpic(p, "")}</span>' if p else '<span class="m-thumb m-empty"></span>')
    tabs.append(f'<button type="button" role="tab" class="m-tab" id="m-tab{i}" aria-controls="m-panel{i}" aria-selected="{str(on).lower()}"'
                f'{"" if on else " tabindex=\"-1\""} style="--dot:var(--{col})">{face}<span class="m-name">{esc(short)}</span></button>')
    media = (f'<div class="m-media">{deco(DECO + "fly-pink.svg", "m-fly")}{mpic(p, alt, "m-img")}</div>' if p else
             f'<div class="m-media m-none"><p>{ph("[Photo: children playing actively at breaktime or in a club — to supply]")}</p></div>')
    link = (f'<a class="m-link" href="{href}">Explore {esc(ltext)}</a>' if href else
            f'<span class="m-link">Explore {esc(ltext)} {ph("[page to confirm]")}</span>')
    prev_, next_ = MOMENTS[i - 1][0], MOMENTS[(i + 1) % len(MOMENTS)][0]
    panels.append(f'''<div class="m-panel" role="tabpanel" id="m-panel{i}" aria-labelledby="m-tab{i}"{"" if on else " hidden"}>
  {media}
  <div class="m-text">
    <p class="m-meta"><span class="m-type"><span class="dot" style="background:var(--{col})" aria-hidden="true"></span>{esc(typ)}</span><span class="m-n">{i + 1} of 6<span class="m-short"> · {esc(short)}</span></span></p>
    <h3>{esc(t)}</h3><p>{ph(d)}</p><p class="m-why">{esc(why_)}</p>{link}
    <div class="m-step"><button type="button" class="m-prev" data-go="{(i - 1) % 6}">‹ {esc(prev_)}</button><button type="button" class="m-next" data-go="{(i + 1) % 6}">{esc(next_)} ›</button></div>
  </div>
</div>''')
dots = ''.join(f'<span{" class=\"on\"" if i == 0 else ""}></span>' for i in range(6))
moments = S.band('pink25', f'''
<div class="m-head"><div><h2 id="day-h">Right moment. Right movement.</h2>
<p class="m-sub">The right movement, at the right moment, for the right reason.</p></div>
<p class="m-hint">Choose a moment to see how movement helps.</p></div>
<div class="m-tabs" role="tablist" aria-label="Moments in a school day">{deco(DECO + 'swipe1-pink.svg', 'm-tabs-swipe')}{"".join(tabs)}</div>
<div class="m-panels">{"".join(panels)}</div>
<p class="m-dots" aria-hidden="true">{dots}</p>
<p class="m-swipe-hint">Swipe the card or tap a button to see another moment</p>''', cls='as-moments', label='Right moment. Right movement.')

# ---- 4. what your school receives --------------------------------------------------------------------
SMALL = [('Across the curriculum', 'Active Learning', 'Movement as a teaching tool in Maths, English, Science and more.',
          'acee3gzot9', -1.5, 'fly-purple', 'Explore Active Learning', '/active-learning/'),
         ('Any moment of the day', 'Active Blasts', 'Every Active Blast to energise, focus or calm, whenever your class needs it.',
          'erf0zwq9kx', 1.5, 'fly-pink', 'Explore Active Blasts', '/active-blasts/'),
         ('Personal development', 'PSHE and wellbeing', 'PSHE lessons, plus calm and wellbeing activities for quieter moments. [Topics to confirm]',
          '2dfstucm6n', -1, 'fly-orange', 'Explore PSHE and wellbeing', None)]
def fly(name): return (BR if name == 'fly-purple' else DECO) + name + '.svg'
small = ''.join(f'''<article class="rc-small"><span class="rc-media" style="--tilt:{tl}deg">{deco(fly(fl), "rc-fly")}{thumb(t, "", "rc-img")}</span>
<div><p class="rc-eyebrow">{esc(eb)}</p><h3>{esc(h)}</h3><p>{ph(d)}</p>{f'<a href="{href}">{esc(lt)}</a>' if href else f'<span class="rc-link">{esc(lt)} {ph("[page to confirm]")}</span>'}</div></article>'''
                for eb, h, d, t, tl, fl, lt, href in SMALL)
receives = f'''<section class="as-get wrap" aria-labelledby="get-h">
<p class="eyebrow">Everything working together</p>
<h2 id="get-h">What your school receives</h2>
<p class="intro">One whole-school subscription for curriculum PE and dance, active lessons across the curriculum, movement breaks, and PSHE and wellbeing, with videos, planning and teacher guidance throughout.</p>
<div class="rc-grid">
  <article class="rc-big">
    <p class="rc-eyebrow">Curriculum time</p><h3>Primary PE and Dance</h3>
    <div class="rc-pair">{deco(DECO + 'fly-orange.svg', 'rc-pair-fly')}{thumb('vsaalrj09l', 'Children jumping in a PE lesson', 'rc-p1')}{pic('dancing-ribbons', 'Children dancing with ribbons', 860, 658, 'rc-p2')}</div>
    <p>A progressive EYFS to Year 6 PE curriculum, with progression and assessment, built on the i-units: physical, personal and social learning together, then applied across gymnastics, athletics, OAA, sport and more. Plus creative dance from EYFS to Year 6, with demonstrations and original music.</p>
    <div class="rc-afpe">{S.afpe_badge()}<p><strong>{esc(S.F['afpe']['title'])}</strong></p></div>
    <p class="rc-links"><a href="/primary-pe/">Explore Primary PE</a><a href="/dance/">Explore Dance</a></p>
  </article>
  {small}
</div>
<p class="rc-dev">Play, clubs and breakfast-time ideas are in development.</p>
</section>'''

# ---- 5. supporting every teacher: Prepare. Teach. Review. ------------------------------------------------
STEPS = [(1, 'Prepare', 'Plans, progression and short online CPD, ready when you need them.', 'purple',
          pic('prepare-planning', '', 800, 793, 'st-img st-pos30'), 1.2),
         (2, 'Teach', 'The videos lead. You coach and encourage.', 'pink', thumb('w8yxybhpiy', '', 'st-img'), -1),
         (3, 'Review', 'Check progress with the assessment resources in PE, and see what works for your class.', 'orange',
          pic('pe-performance-tracker', '', 458, 648, 'st-img st-top', ext='png'), -1.5)]
arrow = f'<li class="st-arrow" aria-hidden="true">{deco(DECO + "arrow1-purple.svg", "")}</li>'
steps = arrow.join(f'<li class="st"><div class="st-media" style="--tilt:{tl}deg">{im}{S.num(n, c)}</div><strong>{esc(t)}</strong><span>{esc(d)}</span></li>'
                   for n, t, d, c, im, tl in STEPS)
ROLES = [('Class teachers', 'Ready-to-teach lessons and videos for every year group.'),
         ('PE leads', 'A progressive, afPE-approved curriculum the whole staff can follow.'),
         ('Senior leaders', 'One consistent approach across year groups, not reliant on one person.')]
roles = ''.join(f'<li><strong>{esc(w)}</strong><span>{esc(d)}</span></li>' for w, d in ROLES)
support = S.band('pink25', f'''
<p class="eyebrow">Supporting every teacher</p>
<h2 id="sup-h">Prepare. Teach. Review.</h2>
<p class="intro">You don't need to be a specialist.</p>
<ol class="steps">{steps}</ol>
<p class="st-cpd">Online CPD and guidance included. <a href="/cpd-for-primary-school-teachers/">Online courses and in-school workshops</a></p>
<div class="roles"><h3>From one enthusiastic PE lead to a whole-school approach</h3><ul>{roles}</ul></div>''', cls='as-support', label='Prepare. Teach. Review.')

# ---- 6. evidence and quotes ------------------------------------------------------------------------------
QUOTES = [('“We\'ve seen a dramatic difference in children\'s attitudes to learning and concentration.”', 'Louise', 'Headteacher [school and permission to confirm]'),
          ('“Fantastic planning resources; adaptable to any setting.”', 'T Jackson', "Head Teacher, Captain Shaw's Primary School")]
quotes = ''.join(f'<figure class="pq" style="--q:var(--{c})"><blockquote><p>{esc(q)}</p></blockquote><figcaption><strong>{esc(n)}</strong>, {ph(r)}</figcaption></figure>'
                 for (q, n, r), c in zip(QUOTES, ('pink', 'orange')))
proof = f'''<section class="as-proof wrap" aria-labelledby="proof-h">
<div class="pr-card-wrap">{deco(BR + 'fly-purple.svg', 'pr-fly')}<div class="pr-card">{circle('purple', '<b>+8</b><small>active minutes<br>a day</small>', 'as-circle pr-circle')}
<div><h2 id="proof-h">The least active children gained the most.</h2><p>In a study of imoves active lessons, they gained almost 8 more active minutes across the school day, and were as active as the most active children in lessons. <strong>Sheffield Hallam University, 2018.</strong> <a href="/active-learning-research/">Read the research</a></p></div></div></div>
{quotes}
</section>'''

# ---- 8. FAQs ---------------------------------------------------------------------------------------------
FAQS = [
    ('What is imoves Active School?', '<p>Our whole-school subscription, bringing together PE, dance, active learning, movement breaks, and PSHE and wellbeing, with guidance and online CPD to help every teacher use them.</p>'),
    ('Do staff need PE experience?', '<p>No. Lessons come with plans, demonstrations and guidance designed for non-specialist teachers.</p>'),
    ('How do schools usually get started?', '<p>Wherever suits your school. Some begin with movement breaks in a few classes. Others start with PE, a curriculum subject or a whole-school priority. You get everything from day one, so start with what matters most and build from there.</p>'),
    S.cost_faq(),
]
faqs = f'<section class="as-faq wrap" aria-labelledby="faq-h">{S.faq(FAQS, heading="Active School FAQs").replace("<h2>", "<h2 id=\"faq-h\">", 1)}</section>'

# ---- structured data built from this page --------------------------------------------------------------
def plain(h): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip().replace(' ,', ',').replace(' .', '.')
BREAD = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://imoves.com/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'Active School', 'item': CANONICAL}]}
FAQ_LD = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a).replace(' See prices', '')}}
    for q, a in FAQS if not S.PH.search(plain(a))]}
SCHEMA = ORG + ''.join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in (BREAD, FAQ_LD))

# ---- 9. final band (shared), straight into the footer, and the phone trial bar (shared) ----------------
final = S.final_band('See what an Active School could look like in yours',
                     'Try everything free for 28 days, for every teacher in your school.',
                     [S.btn_trial(href=AS_TRIAL), S.btn_demo('See prices and buy', href=S.PRICING, on_dark=True)],
                     visual=deco(DECO + 'fly-pink.svg', 'fb-deco') + pic('class-active-maths', 'A teacher and class taking part in an active lesson', cls='fb-img'))

body = hero + why + moments + receives + support + proof + S.member_benefits() + faqs + final
head = META + SCHEMA + f'<link rel="stylesheet" href="{S.bust("/active-school/active-school.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=head, footer_joined=True,
                                              extra_end=S.trial_bar('imoves Active School', AS_TRIAL)
                                              + f'<script src="{S.bust("/active-school/active-school.js")}" defer></script>'))
print('wrote', os.path.relpath(OUT, HERE))
