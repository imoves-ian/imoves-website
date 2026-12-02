#!/usr/bin/env python3
"""Build the About Us page in the Playground: /about-us/.

    python3 playground/make-about.py

From "About Us page v3 - brought up to date and ready to build (2 Dec 2026)" and its design canvas
(Desktop V3, Mobile V3), copy word for word, built on the shared components (shared.py) like the other
rebuilt pages. Ian, 2 Dec 2026: Imogen is the founder ("Founder", no placeholder); no Sheffield Hallam
evidence on this page (the rule stays Homepage, Active School, Active Learning, Working across schools
and the Research page).

Title, meta description, social tags and the Organization data are copied unchanged from the live
page on `main` (the address stays /about-us/). BreadcrumbList data is built for this page.

"Why primary schools trust imoves" uses the homepage's afPE wording (facts.json) and the homepage's
seven award badges (the same files and alt text as make-homepage.py). The final band is the shared
final_band(): Contact us and Book a call with Imogen, with links to Teacher training and Working across
schools. The phone bar is the shared trial bar, unchanged.

Pictures: team headshots come from the repository (images/400x400/0x0-0x0/team); Ryan's and Kirsty's
portraits, the hero workshop photo and the four stage photos come from the canvas (re-encoded there,
so none matched a repository file). All are in site/about-us/img with WebP. On phones the desktop
wording is used and the four stages stack (nothing hidden behind a swipe), as on Working across schools.
"""
import html, json, os, re, subprocess
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site', 'about-us', 'index.html')

# ---- the live page's head: title, description, social tags and Organization data, unchanged ---------
live = subprocess.run(['git', '-C', HERE, 'show', 'main:about-us/index.html'], capture_output=True, text=True, check=True).stdout
head = live[:live.index('</head>')]
TITLE = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
DESC = html.unescape(re.search(r'<meta content="([^"]*)" name="description"', head).group(1)).strip()
META = ''.join(m for m in re.findall(r'<meta [^>]*>', head) if re.search(r'property="(og:|article:|fb:)|name="twitter:', m))
ORG = ''.join(s for s in re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S) if '"Organization"' in s)
CANONICAL = 'https://imoves.com/about-us'   # live address, no-slash form, as the other rebuilt pages
IMG, DECO, BR = '/about-us/img/', '/about-us/deco/', '/shared/brush/'

def pic(name, alt='', w=400, h=400, cls='', lazy=True):
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="{IMG}{name}.webp" type="image/webp"><img{c} src="{IMG}{name}.jpg" alt="{esc(alt)}" '
            f'width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}></picture>')
def deco(src, cls):
    return f'<img class="{cls}" src="{src}" alt="" aria-hidden="true">'

# ---- 1. hero -----------------------------------------------------------------------------------------
FACES = [('imogen', 'Imogen'), ('ian', 'Ian'), ('ryan', 'Ryan'), ('rachel', 'Rachel'), ('chloe', 'Chloe'), ('kirsty', 'Kirsty')]
faces = ''.join(f'<li>{pic(n, a, cls="face", lazy=False)}</li>' for n, a in FACES)
hero = S.band('pink25', f'''
<div class="au-hero-grid">
  <div class="au-hero-copy">
    <h1 class="kicker"><span class="dot" aria-hidden="true"></span>About imoves</h1>
    <p class="headline">Built by people who believe every child deserves to move.</p>
    {deco(DECO + 'line-purple.svg', 'au-underline')}
    <p class="lede">We’re a family-owned team of educators, dancers and movement specialists based in Sheffield. Since 2010, we’ve been helping primary teachers bring more movement, confidence and enjoyment into everyday school life.</p>
    <div class="btn-row" id="hero-cta"><a class="btn btn-primary" href="#team">Meet the team</a><a class="btn btn-secondary" href="#story">Read our story</a></div>
  </div>
  <div class="au-hero-visual">
    {deco(DECO + 'fly-pink.svg', 'au-hero-fly')}
    <figure class="au-hero-main">{pic('team-workshop', 'imoves trainers and teachers laughing together at a workshop', 800, 450, lazy=False)}
      <figcaption>{ph('[Current team group photo to supply]')}</figcaption></figure>
    <ul class="au-faces" aria-label="Some of the imoves team">{faces}</ul>
  </div>
</div>''', cls='au-hero')

# ---- 2. why we started imoves ------------------------------------------------------------------------
story = f'''<section class="au-story wrap" id="story" aria-labelledby="story-h">
<p class="eyebrow">Our story</p>
<h2 id="story-h">Why we started imoves</h2>
<div class="founders">
  <article class="founder founder-imogen">
    <div class="founder-who">{pic('imogen', 'Imogen Buxton-Pickles', 222, 222, 'founder-img')}
      <p class="founder-name"><strong>Imogen Buxton-Pickles</strong>Founder</p></div>
    <div class="founder-text">
      <p class="founder-k">Where the idea came from</p>
      <blockquote><p>“Teachers kept telling me they couldn’t teach dance. I knew they could, with the right help.”</p></blockquote>
      <p>My background is in dance, movement and fitness, and I spent years working alongside primary teachers. So many wanted their children to move and enjoy it, but felt they didn’t have the confidence, the time or the know-how.</p>
      <p>In 2010 I started making dance lessons where the music, the moves and the modelling were already there. The teacher didn’t have to be the dancer. They just had to teach. That’s still how we think about everything we make.</p>
      <p class="founder-note">{ph("[Draft in Imogen's voice: Imogen to rewrite and approve]")}</p>
    </div>
  </article>
  <article class="founder founder-ian">
    <div class="founder-who">{pic('ian', 'Ian Pickles', 222, 222, 'founder-img')}
      <p class="founder-name"><strong>Ian Pickles</strong>{ph("[Ian's title to confirm]")}</p></div>
    <p class="founder-k">How it grew</p>
    <blockquote><p>“Schools kept asking for more. My job was to build an organisation that could say yes.”</p></blockquote>
    <p>Imogen’s lessons spread from school to school. Teachers asked for PE, then for ways to get children moving in other lessons. I helped turn that into a company: a platform, a team, training, and one test for everything we make: will this actually work on a Wednesday morning in a busy primary classroom?</p>
    <p class="founder-note">{ph("[Draft in Ian's voice: Ian to rewrite and approve]")}</p>
  </article>
</div>
</section>'''

# ---- 3. from one dance lesson to every school day ----------------------------------------------------
STAGES = [('2010', 'Where it began', 'Online dance lessons for teachers who said they ‘don’t do dance’.',
           'stage-began', 'imoves presenters modelling a dance on screen', 900, 564, 'purple', '[Archive image to supply: an early imoves Dance lesson]'),
          ('Listening', 'What teachers taught us', 'Make it practical. Build confidence. Make learning reach the lesson.',
           'stage-listening', 'Teachers practising movements together at an imoves workshop', 800, 450, 'orange', ''),
          ('Growing', 'How imoves grew', 'Each step answered a question schools asked us, from the hall into the classroom.',
           'stage-grew', 'A primary class moving together in their classroom', 800, 450, 'pink', ''),
          ('Next', 'What we’re working towards', 'Every child moving more, led by teachers who feel confident.',
           'stage-next', 'A teacher and her class dancing with ribbons in the school hall', 800, 800, 'blue', '')]
stages = ''.join(f'<li class="stage" style="--tilt:{-1 if i % 2 == 0 else 1}deg"><div class="stage-media">{pic(img, alt, w, h, "stage-img")}'
                 f'{f"<p class=\"stage-ph\">{ph(todo)}</p>" if todo else ""}</div>{S.num(i + 1, c)}'
                 f'<p class="stage-k">{esc(k)}</p><h3>{esc(t)}</h3><p>{esc(d)}</p></li>'
                 for i, (k, t, d, img, alt, w, h, c, todo) in enumerate(STAGES))
journey = f'''<section class="au-journey" aria-labelledby="journey-h"><div class="wrap">
<h2 id="journey-h">From one dance lesson to every school day</h2>
<ol class="stages">{stages}</ol>
<div class="purpose"><p class="purpose-big">Make every school day more active.</p><p>Movement is a tool, not another task to fit in.</p></div>
</div></section>'''

# ---- 4. meet the team ---------------------------------------------------------------------------------
CORE = [('imogen', 'Imogen Buxton-Pickles', 'Founder', 'Leads our educational content and teacher training.', 'Office nickname: ‘boss lady’.', '', 'pink25'),
        ('ian', 'Ian Pickles', "[Ian's title to confirm]", 'Leads the business, operations and work with schools.', 'Calls himself the ‘tea boy’.', '', 'pale'),
        ('ryan', 'Ryan Smith', 'Senior presenter', 'Qualified primary teacher and PE coordinator.', 'Former CBBC presenter.', '[Photo and bio to confirm]', 'peach'),
        ('rachel', 'Rachel [surname to confirm]', 'Dance presenter', 'Trained in dance and theatre performance at Bird College.', 'Known on screen as ‘Twinkle Toes’.', '', 'blue25'),
        ('chloe', 'Chloe [surname to confirm]', 'Active Learning presenter', 'Experienced classroom teacher.', 'Has presented on BBC Teach.', '', 'lilac'),
        ('kirsty', 'Kirsty Davis', 'Platform Manager', 'Makes sure every resource is where teachers expect it.', 'Taught swimming for nine years.', '', 'red25')]
core = ''.join(f'<li class="member" style="--bg:var(--{bg})">{pic(img, re.sub(r" \[.*\]", "", name), cls="member-img")}'
               f'<div><h3>{ph(name)}</h3><p class="role">{ph(role)}</p><p>{esc(bio)}</p><p class="fun">{esc(fun)}</p>'
               f'{f"<p class=\"todo\">{ph(todo)}</p>" if todo else ""}</div></li>'
               for img, name, role, bio, fun, todo, bg in CORE)
TRAINERS = [('caroline', 'Caroline Newman', 'Dance CPD, South West'), ('elise', 'Elise Blake', 'Gymnastics and Dance CPD, North'),
            ('gary', 'Gary Kirby', 'Gymnastics CPD')]
trainers = ''.join(f'<li>{pic(img, n, cls="mini-img")}<span><strong>{esc(n)}</strong>{esc(r)}</span></li>' for img, n, r in TRAINERS)
MORE = [('matt', 'Matt [surname to confirm]', 'Presenter'), ('jack', 'Jack Bruce', 'Dance presenter'), ('amy', 'Amy [surname to confirm]', 'Yoga presenter'),
        ('julie', 'Julie Mosley', 'Marketing'), ('', 'Rich Jepson', 'Design and animation')]
more = ''.join(f'<li>{pic(img, re.sub(r" \[.*\]", "", n), cls="mini-img") if img else "<span class=\"mini-ph\" aria-hidden=\"true\">photo</span>"}'
               f'<span><strong>{ph(n)}</strong>{esc(r)}</span></li>' for img, n, r in MORE)
team = f'''<section class="au-team wrap" id="team" aria-labelledby="team-h">
<div class="team-head"><div><p class="eyebrow">The people behind imoves</p><h2 id="team-h">Meet the team</h2></div>
  <p>A small team of teachers, dancers, presenters and specialists. You’ll recognise many of us from the videos your class already follows.</p></div>
<ul class="core">{core}</ul>
<div class="team-more">
  <div class="panel panel-trainers"><h3>Our trainers</h3><ul class="minis">{trainers}</ul>
    <p><a href="/cpd-for-primary-school-teachers/">About our teacher training →</a></p></div>
  <div class="panel"><h3>On screen and behind the scenes</h3><ul class="minis minis-row">{more}</ul></div>
</div>
<p class="team-foot">{ph('[Current team, names, roles, photos and personal details to confirm]')} <a href="/team/">See everyone on our team page →</a></p>
</section>'''

# ---- 5. why primary schools trust imoves ----------------------------------------------------------------
AWARDS = [('bett-2019.png', 'Bett Awards winner 2019'), ('bett-2020.png', 'Bett Awards 2020, highly commended'),
          ('bett-2022.png', 'Bett Awards 2022 finalist'), ('era-2020.jpg', 'Education Resources Awards 2020 finalist'),
          ('era-2021.jpg', 'Education Resources Awards 2021 finalist'), ('era-2022.jpg', 'Education Resources Awards 2022 finalist'),
          ('hundred.png', 'Selected for the HundrED Global Collection 2024')]   # as make-homepage.py
awards = ''.join(f'<li><img src="/home/img/{f}" alt="{esc(a)}" width="100" height="92" loading="lazy"></li>' for f, a in AWARDS)
trust = f'''<section class="au-trust wrap" aria-labelledby="trust-h">
<h2 id="trust-h">Why primary schools trust imoves</h2>
<div class="trust-grid">
  <div class="tr tr-afpe">{S.afpe_badge()}<p><strong>{esc(S.F["afpe"]["title"])}</strong>Our Primary PE curriculum, including dance, is approved by the Association for Physical Education.</p></div>
  <div class="tr tr-awards"><h3>Recognised for innovation</h3><ul aria-label="Awards">{awards}</ul></div>
  <figure class="tr tr-quote"><span class="q-mark" aria-hidden="true">“</span><blockquote><p>It is very accessible for people who aren’t confident in teaching dance.</p></blockquote>
    <figcaption><strong>Pete Kerwood</strong>, PE Lead, Applegarth Academy</figcaption></figure>
</div>
</section>'''

# ---- 6. final band (shared), straight into the footer ------------------------------------------------------
final = S.final_band('We’d love to hear from you',
                     'Whether you’re a teacher, a school leader or just curious, get in touch. We’re at 109 Rustlings Road, Sheffield.',
                     [S.btn_trial('Contact us', href='/contact-us/'), S.btn_demo('Book a call with Imogen', on_dark=True)],
                     note='Looking for <a href="/cpd-for-primary-school-teachers/">teacher training</a> or '
                          '<a href="/mats/">working across schools</a>?',
                     label='We’d love to hear from you')

# ---- structured data built for this page ----------------------------------------------------------------
BREAD = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://imoves.com/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'About us', 'item': CANONICAL}]}
SCHEMA = ORG + f'<script type="application/ld+json">{json.dumps(BREAD, ensure_ascii=False)}</script>'

body = hero + story + journey + team + trust + final
head = META + SCHEMA + f'<link rel="stylesheet" href="{S.bust("/about-us/about.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=head, footer_joined=True,
                                              extra_end=S.trial_bar('imoves', S.TRIAL)))
print('wrote', os.path.relpath(OUT, HERE))
