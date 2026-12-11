#!/usr/bin/env python3
"""Build the Primary PE page in the Playground: /primary-pe/.

    python3 playground/make-pe.py

From "Build handover: Primary PE (v5)" (30 Nov 2026) and its design canvas (MainV5 desktop, MobileV5
phone), copy word for word, laid out as the boards. On top of v5, Imogen's "Primary PE page: initial
recommendations" (the version Ian sent on 1 Dec 2026, with her pictures and lesson links):
  - the hero plays the PE Main 2025 film (on Cloudflare Stream);
  - Ryan's "How to teach" thumbnail is her screenshot; the film and the CPD showreel are still on
    Wistia only, so their cards open the Wistia share page until they are added to Cloudflare Stream;
  - the lesson panel has three tabs, one per lesson she chose (EYFS dance: Under the sea, KS1
    gymnastics: travelling skills, KS2 i-unit: imove lesson 3), each with its lesson plan page;
  - her pictures for Dance, Games and sport, Athletics, Pilates and yoga, and Outdoor and adventurous;
  - her i-unit photo in the "One activity. Both strands at work." panel.
Imogen's review of 11 Dec 2026 (P0.90): the 1 in 4 line removed, both pages of each sample lesson plan,
the new CPD showreel still and CPD wording, her eight subscription resources, and the four trial steps.

Title, meta description, social tags and the Organization data are copied unchanged from the live
page on `main`; BreadcrumbList and FAQPage data are built from this page's own FAQ.
"""
import html, json, os, re, subprocess
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'site', 'primary-pe', 'index.html')

live = subprocess.run(['git', '-C', HERE, 'show', 'main:primary-pe/index.html'], capture_output=True, text=True, check=True).stdout
head = live[:live.index('</head>')]
TITLE = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
DESC = html.unescape(re.search(r'<meta content="([^"]*)" name="description"', head).group(1))
META = ''.join(m for m in re.findall(r'<meta [^>]*>', head) if re.search(r'property="(og:|article:|fb:)|name="twitter:', m))
ORG = ''.join(s for s in re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S) if '"Organization"' in s)
CANONICAL = 'https://imoves.com/primary-pe'
PE_TRIAL = S.trial_url('pe')      # the PE trial code, as on the live page
TRIAL_BTN = S.btn_trial(href=PE_TRIAL)
B = '/shared/brush/'
DD = '/dance/deco/'                  # board brush marks already saved for the Dance page
IMG = '/primary-pe/img/'
FILES = 'https://imoves.com/files/'  # the sample lesson PDFs live on the main site

V = {  # key: (Stream uid, thumbnail id in video/thumbs)
    'pemain': ('68c240827a45abf4f10cae1a16bbd9d6', '7meotlaqbi'),   # PE Main 2025 (1 min 43 sec)
    'leaps': ('1339d5affef3aabcb589a94c3de2cbda', 'ug9tuo3ul6'),    # 103 Leaps: the scissor leap still on the board
    'jump': ('03dc01fc7eef3d035a7d9c7d04986da2', 'vsaalrj09l'),     # 42 Jumping: 2 to 2 jump
}
WISTIA = {  # films that are on Wistia only so far (share pages Imogen gave)
    'ryan': 'https://imoves.wistia.com/s/5o7pt509gle0l7k',
    'cpd': 'https://imoves.wistia.com/s/1b6qfnec2xssuik',
}

def thumb(t): return f'/video/thumbs/{t}.jpg', f'/video/thumbs/{t}.webp'
def pic(src_base, alt='', cls='', w=800, h=450, ext='jpg', lazy=True):
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="{src_base}.webp" type="image/webp"><img{c} src="{src_base}.{ext}" alt="{esc(alt)}" '
            f'width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}></picture>')
def img(name, alt='', cls='', w=800, h=450, ext='jpg', lazy=True):
    return pic(IMG + name, alt, cls, w, h, ext, lazy)
def clip(key, title, colour='purple'):
    uid, t = V[key]
    return S.video(uid, title, *thumb(t), colour=colour)
def wistia_card(key, label, inner, note):
    """A film that is not on Cloudflare Stream yet: the card opens its Wistia share page in a new tab."""
    return (f'<a class="w-card" href="{WISTIA[key]}" target="_blank" rel="noopener" aria-label="{esc(label)} (opens in a new tab)">'
            f'{inner}<span class="w-play" aria-hidden="true"></span><span class="w-note">{ph(note)}</span></a>')
def num(n, colour, cls=''):
    return f'<span class="pnum c-{colour}{(" " + cls) if cls else ""}" aria-hidden="true">{esc(str(n))}</span>'

# ---- 1. hero -------------------------------------------------------------------------------------------
AFPE = S.afpe_badge()
hero = S.band('peach', f'''
<img class="hero-swirl" src="{B}swirl-pink.svg" alt="" aria-hidden="true">
<div class="hero">
  <div class="hero-copy">
    <p class="kicker"><span class="dot c-orange" aria-hidden="true"></span>Primary PE curriculum · EYFS to Year 6</p>
    <h1>A progressive PE curriculum every teacher can deliver with confidence.</h1>
    <span class="underline purple" aria-hidden="true"></span>
    <p class="lede">Planned, sequenced lessons with child-facing demonstrations and support for every teacher, building physical literacy, confidence and a love of movement.</p>
    <div class="btn-row" id="hero-cta">{TRIAL_BTN}{S.btn_demo()}</div>
    <div class="afpe">{AFPE}{S.afpe_line()}</div>
  </div>
  <div class="hero-visual"><img class="deco-fly" src="{DD}fly-orange.svg" alt="" aria-hidden="true">
    <div class="hero-clip">{clip('pemain', 'the imoves PE film (1 minute 43 seconds)', 'purple')}</div>
    <figure class="hero-small">{img('apply-athletics', 'Children running a relay in a sports hall', '', 800, 450, lazy=False)}</figure>
  </div>
</div>''', cls='p-hero')

# ---- 2. included -----------------------------------------------------------------------------------------
INCLUDED = [('EYFS to Year 6', 'One progressive curriculum, every year group', 'orange'),
            ('Planned, sequenced lessons', 'Objectives, equipment, teaching points and key questions', 'green'),
            ('Child-facing demonstrations', 'Videos that show children what good looks like', 'blue'),
            ('Progression and assessment', 'Curriculum maps, progression of skills, Assessment Snapshots', 'red'),
            ('CPD and practical support', 'Online CPD, knowledge organisers and teaching posters', 'purple')]
included = f'''<section class="p-inc wrap" aria-labelledby="inc-h">
<h2 id="inc-h">Included in Primary PE</h2>
<ul>{"".join(f'<li><span class="dot c-{c}" aria-hidden="true"></span><span><strong>{esc(t)}</strong><span>{esc(d)}</span></span></li>' for t, d, c in INCLUDED)}</ul>
</section>'''

# ---- 3. what makes imoves PE different ---------------------------------------------------------------------
BENEFITS = [('Develop the whole child', 'Build physical skills alongside confidence, teamwork, creativity and communication.', 'orange'),
            ('Build skills year on year', 'Follow a structured curriculum from Early Years to Year 6.', 'purple'),
            ('Support every teacher', 'Ready-to-teach lessons, child-facing demonstrations and practical teaching guidance.', 'green')]
ryan = wistia_card('ryan', 'Play video: imoves PE, how to teach (4 minutes 38 seconds)',
                   img('ryan-how-to-teach', '', 'w-img', 971, 542),
                   '[Film on Wistia only: add to Cloudflare Stream so it plays on the page]')
diff = S.band('peach', f'''
<p class="eyebrow">The imoves approach</p>
<h2 id="diff-h">What makes imoves PE different?</h2>
<p class="intro">Discover how our progressive primary PE curriculum develops physical, personal and social skills, whilst giving every teacher the practical support they need to deliver high-quality PE.</p>
<div class="diff">
  <div class="diff-media"><img class="deco-fly" src="{DD}fly-orange.svg" alt="" aria-hidden="true">{ryan}
    <p class="clip-note"><strong>imoves PE: how to teach, with Ryan</strong> · 4 min 38 sec</p></div>
  <ul class="benefits">{"".join(f'<li>{num(i + 1, c)}<span><strong>{esc(t)}</strong><span>{esc(d)}</span></span></li>' for i, (t, d, c) in enumerate(BENEFITS))}</ul>
</div>''', cls='p-diff', label='What makes imoves PE different?')

# ---- 4. physical, personal and social skills ---------------------------------------------------------------
PHYS = ['Running', 'Jumping', 'Throwing', 'Catching', 'Balance', 'Coordination']
SOC = ['Teamwork', 'Communication', 'Cooperation', 'Creativity', 'Decision-making', 'Problem-solving']
STRANDS = ('<svg class="strands" role="img" aria-label="Two strands, physical skills and personal and social skills, woven together through the i-units" viewBox="0 0 900 220">'
           '<path d="M10 60 C 120 60, 150 160, 240 160 S 380 60, 470 60 S 610 160, 700 160 S 820 110, 890 110" fill="none" stroke="#702F8A" stroke-width="30" stroke-linecap="round"/>'
           '<path d="M10 160 C 120 160, 150 60, 240 60 S 380 160, 470 160 S 610 60, 700 60 S 820 110, 890 110" fill="none" stroke="#FFFFFF" stroke-width="42" stroke-linecap="round"/>'
           '<path d="M10 160 C 120 160, 150 60, 240 60 S 380 160, 470 160 S 610 60, 700 60 S 820 110, 890 110" fill="none" stroke="#F68D2E" stroke-width="30" stroke-linecap="round"/>'
           '<path d="M250 160 C 330 160, 380 60, 460 60" fill="none" stroke="#FFFFFF" stroke-width="42"/>'
           '<path d="M240 160 C 330 160, 380 60, 470 60" fill="none" stroke="#702F8A" stroke-width="30" stroke-linecap="round"/>'
           '<circle cx="890" cy="110" r="10" fill="#FFFFFF"/></svg>')
chips = lambda xs, c: ''.join(f'<li><span class="dot c-{c}" aria-hidden="true"></span>{esc(x)}</li>' for x in xs)
skills = f'''<section class="p-skills wrap" aria-labelledby="lit-h">
<p class="eyebrow">Developing the whole child</p>
<h2 id="lit-h">Physical, personal and social skills, woven together</h2>
<p class="intro">Children develop movement competence alongside the confidence, enjoyment, and personal and social skills that help them use it. Together, these build physical literacy: the competence, confidence and motivation to be active for life.</p>
<p class="intro four">Lessons develop children physically, cognitively, socially and emotionally. Every lesson plan sets outcomes across four areas: physical literacy, cognitive thinking, wellness and engagement.</p>
<div class="weave">
  <div class="weave-main">
    <div class="chips phys"><p>Fundamental movement skills</p><ul>{chips(PHYS, 'orange')}</ul></div>
    {STRANDS}
    <div class="chips soc"><p>Personal and social skills</p><ul>{chips(SOC, 'purple')}</ul></div>
  </div>
  <p class="pl-circle"><span>Together building</span><strong>physical literacy</strong></p>
</div>
<div class="iunit">
  <div class="iunit-media"><img class="deco-fly" src="{B}fly-purple.svg" alt="" aria-hidden="true">
    {img('iunit-children', 'Children passing a ball to each other in a sports hall', 'iunit-img', 1400, 934)}</div>
  <div class="iunit-text">
    <p class="small-eyebrow">Inside an i-unit</p>
    <h3>One activity. Both strands at work.</h3>
    <p>In each i-unit, children practise movement skills while working on a personal or social outcome. For example, icommunicate for ages 8–9:</p>
    <p class="focus"><span class="dot c-orange" aria-hidden="true"></span><span><strong>Physical focus:</strong> accurate sending, passing with the right power, and catching</span></p>
    <p class="focus"><span class="dot c-purple" aria-hidden="true"></span><span><strong>Personal and social focus:</strong> patience, feedback and leadership</span></p>
    <p><a href="{FILES}i-practice-y6.pdf">Download the KS2 physical literacy i-unit sample</a></p>
  </div>
</div>
<div class="health"><span class="dot c-green" aria-hidden="true"></span><p><strong>Health and wellbeing, built in.</strong> Children learn how being active helps their body and mind: from linking effort to a healthy body in the iexercise unit, to stretching, breathing and core strength in Pilates and yoga.</p></div>
</section>'''

# ---- 5. a curriculum that builds -------------------------------------------------------------------------
STOPS = [('Learn', 'i-units: the foundations', 'Each i-unit develops physical, personal and social skills together.', 'orange'),
         ('Apply', 'Use them everywhere', 'Children apply the same foundations across dance, gymnastics, games, athletics and more.', 'purple'),
         ('Develop', 'Progress year on year', 'Skills build in a planned sequence from EYFS to Year 6.', 'green')]
WAVE = ('<svg class="wave" aria-hidden="true" viewBox="0 0 1200 60" preserveAspectRatio="none">'
        '<path d="M60 20 C 300 50, 500 -10, 700 25 S 1000 50, 1160 25" fill="none" stroke="#702F8A" stroke-width="10" stroke-linecap="round"/>'
        '<path d="M60 40 C 300 0, 500 60, 700 35 S 1000 5, 1160 35" fill="none" stroke="#F68D2E" stroke-width="10" stroke-linecap="round"/></svg>')
YEAR = [('imove', 'Autumn 1', 'Evasion', 'Control and consistent movements', 'blue'),
        ('ipractise', 'Autumn 2', 'Slalom', 'Perseverance through adversity', 'red'),
        ('icommunicate', 'Spring 1', 'Cone stars', 'Patience, feedback and leadership', 'pink'),
        ('icreate', 'Spring 2', 'Challenge circuit', 'Creativity, compare and challenge', 'green'),
        ('ithink', 'Summer 1', 'Treasure chest', 'Exploring, prioritising and evaluating', 'orange'),
        ('iexercise', 'Summer 2', 'Running, jumping and throwing', 'Linking effort to maintaining a healthy body', 'purple')]
APPLY = [('Dance', 'apply-dance', 'Two imoves presenters dancing the salsa mambo cha-cha', -2, B + 'fly-red.svg'),
         ('Gymnastics', None, 'Children jumping in gymnastics', 1.5, DD + 'fly-orange.svg'),
         ('Games and sport', 'apply-games', 'An imoves presenter demonstrating a badminton skill', -1, DD + 'fly-blue.svg'),
         ('Athletics', 'apply-athletics', 'Children running a relay in a sports hall', 2, DD + 'fly-pink.svg'),
         ('Outdoor and adventurous', 'apply-oaa', 'Children exploring plants outdoors', -1.5, DD + 'fly-orange.svg'),
         ('Pilates and yoga', 'apply-pilates-yoga', 'An imoves presenter demonstrating a pilates stretch on a mat', 1, B + 'fly-purple.svg')]
def apply_img(key, alt):
    if key is None:   # the board's own gymnastics still (2 to 2 jump)
        return pic('/video/thumbs/vsaalrj09l', alt, 'ap-img', 1280, 720)
    return img(key, alt, 'ap-img', 800, 450)
path = S.band('peach', f'''
<p class="eyebrow">The curriculum</p>
<h2 id="path-h">A curriculum that builds, year on year</h2>
<p class="intro">Children learn the foundations in the i-units, apply them across every area of PE, and develop them year on year from EYFS to Year 6.</p>
<div class="stops">{WAVE}<ol>{"".join(f'<li><span class="stop c-{c}" aria-hidden="true">{n}</span><h3><span class="sr-only">{n}: </span>{esc(t)}</h3><p>{esc(d)}</p></li>' for n, t, d, c in STOPS)}</ol></div>
<div class="tier">
  <h3><span class="tag c-orange">Learn</span>The i-units</h3>
  <p>Six i-units across the year, each with an assessed physical skill and a personal learning outcome. Here's one year, for ages 8–9:</p>
  <ol class="year">{"".join(f'<li class="c-{c}"><span class="u">{u}</span><span class="term">{term}</span><strong>{esc(sk)}</strong><span class="plo">{esc(plo)}</span></li>' for u, term, sk, plo, c in YEAR)}</ol>
</div>
<div class="tier">
  <h3><span class="tag c-purple">Apply</span>Across the wider PE curriculum</h3>
  <div class="apply">{"".join(f'<article><span class="ap-media" style="--tilt:{t}deg"><img class="ap-fly" src="{fly}" alt="" aria-hidden="true">{apply_img(k, alt)}</span><h4>{esc(n)}</h4></article>' for n, k, alt, t, fly in APPLY)}</div>
  <div class="apply-notes"><p><span class="soon">Coming soon</span><span><strong>Swimming and water safety</strong></span></p></div>
</div>
<div class="tier tier-row">
  <h3><span class="tag c-green">Develop</span>Year on year</h3>
  <p>Curriculum maps and progression documents show how skills build from EYFS to Year 6.</p>
</div>''', cls='p-path', label='A curriculum that builds, year on year')

# ---- 6. prepare, teach, review, with the lesson tabs -------------------------------------------------------
FLOW = [('Prepare', 'Clear lesson plans, learning outcomes, equipment lists, teaching points and questions, with extra guidance when needed.',
         img('prepare-platform', '', 'fl-img', 600, 900), 'orange'),
        ('Teach', 'Child-facing demonstrations show children what good looks like, freeing the teacher to coach, encourage and support.',
         pic('/video/thumbs/muytf3y88c', '', 'fl-img', 1280, 720), 'purple'),
        ('Review', 'Simple assessment tools help teachers understand how children are progressing and plan what comes next.',
         img('assessment-snapshot', '', 'fl-img fl-top', 458, 648, 'png'), 'red')]
LESSONS = [  # Imogen's three lessons (1 Dec 2026), facts as printed on each plan
    dict(key='eyfs', tab='EYFS dance', sub='Under the sea', title='EYFS dance: Under the sea, lesson 1',
         img='lesson-eyfs-under-the-sea', w=720, h=507, p2=('lesson-eyfs-under-the-sea-p2', 1122, 792),
         alt='The first page of the imoves Under the Sea dance lesson plan for 4 to 5 year olds',
         rows=[('Age and time', '4–5 years, 40 minutes'),
               ('What children learn', 'Create travelling movements inspired by sea creatures, exploring direction, level and safe use of space'),
               ('Musical learning', 'Listen for the regular beat and respond to the Under the Sea music with claps, bobs and waves'),
               ('Keywords', 'Travel, level, beat, swim, bob, dive, trot, crab, gesture, stillness'),
               ('Resources', 'Under the Sea 10-minute teaching movie, music mix, coloured spots or hoops'),
               ('Key questions', 'Such as “Can you clap or bob to the beat?”')],
         film='[Lesson film: add the Under the sea film (Wistia wq88ei5f4d) to Cloudflare Stream]'),
    dict(key='ks1', tab='KS1 gymnastics', sub='Travelling skills', title='KS1 gymnastics: travelling skills',
         img='lesson-ks1-gym-travelling', w=1120, h=793, p2=('lesson-ks1-gym-travelling-p2', 1121, 790),
         alt='The first page of the imoves KS1 gymnastics lesson plan: travelling skills',
         rows=[('Age and time', '6–7 years, 45 minutes'),
               ('Lesson aim', 'Learn and perform the basic stepping actions'),
               ('Learning outcomes', 'Travelling in different ways with control; encouraging others to participate'),
               ('Keywords', 'Pathways, levels, speed, stepping, straight leg, bent leg'),
               ('Equipment', 'A large indoor space, mats, ribbons (optional)'),
               ('Key questions', 'Such as “Which body parts would be best to travel on?”')],
         film='[Lesson film: add the KS1 gymnastics film (Wistia 303c2ottwf) to Cloudflare Stream]'),
    dict(key='ks2', tab='KS2 i-unit', sub='imove, lesson 3', title='KS2 i-unit: imove, lesson 3, effective movement',
         img='lesson-ks2-imove-3', w=594, h=838, p2=('lesson-ks2-imove-3-p2', 594, 837),
         alt='The imoves i-unit lesson plan for imove lesson 3, effective movement, ages 8 to 9',
         rows=[('Age and term', 'Ages 8–9, Autumn 1'),
               ('Personal learning objective', 'Choose and use a range of appropriate skills with good control and consistency'),
               ('Skill outcome', 'To move effectively with the correct technique, whilst using equipment'),
               ('Activities', 'Cat and mouse tag, then S-C-O-R-E, each with a video to play'),
               ('Equipment', 'Bibs, hoops, mixed balls, spots'),
               ('Links to sport', 'Rugby, football, gymnastics, canoeing')],
         film='[Lesson film: add the imove lesson 3 film (Wistia ktd1rwqfhh) to Cloudflare Stream]'),
]
lt, lp = [], []
for i, L in enumerate(LESSONS):
    sel = i == 0
    lt.append(f'<button type="button" role="tab" id="lt-{L["key"]}" class="l-tab" aria-selected="{str(sel).lower()}" aria-controls="lp-{L["key"]}" '
              f'tabindex="{0 if sel else -1}">{esc(L["tab"])}<span>{esc(L["sub"])}</span></button>')
    rows = ''.join(f'<dt>{esc(a)}</dt><dd>{esc(b)}</dd>' for a, b in L['rows'])
    p2, w2, h2 = L['p2']
    alt2 = 'The second page of the same lesson plan'
    big = (f'<div class="zoom-page"><p>Page 1 of 2</p>{img(L["img"], L["alt"] + ", shown at a readable size", "zoom-img" + (" land" if L["w"] > L["h"] else ""), L["w"], L["h"])}</div>'
           f'<div class="zoom-page"><p>Page 2 of 2</p>{img(p2, alt2 + ", shown at a readable size", "zoom-img" + (" land" if w2 > h2 else ""), w2, h2)}</div>')
    stack = (f'<span class="l-stack">{img(p2, "", "l-img l-back", w2, h2)}{img(L["img"], L["alt"], "l-img", L["w"], L["h"])}</span>'
             f'<span class="l-pages" aria-hidden="true">2 pages</span>')
    lp.append(f'''<div class="l-panel" role="tabpanel" id="lp-{L["key"]}" aria-labelledby="lt-{L["key"]}"{"" if sel else " hidden"}>
  <div class="l-plan"><button type="button" class="zoom-btn" aria-expanded="false" aria-controls="lz-{L["key"]}">{stack}<span class="sr-only">View both pages of the lesson plan at a readable size</span></button>
    <button type="button" class="zoom-link" aria-expanded="false" aria-controls="lz-{L["key"]}">View both pages at full size</button></div>
  <div class="l-facts"><p class="small-eyebrow">Inside a lesson plan</p><h3>{esc(L["title"])}</h3><dl>{rows}</dl>
    <p class="l-film">{ph(L["film"])}</p></div>
  <figure class="zoom" id="lz-{L["key"]}" hidden><figcaption><strong>{esc(L["title"])}</strong><button type="button" class="zoom-close">Close</button></figcaption>{big}</figure>
</div>''')
lesson = f'''<section class="p-lesson wrap" id="lesson" aria-labelledby="lesson-h">
<p class="eyebrow">Prepare, teach, review</p>
<h2 id="lesson-h">From planning to teaching, we're with you every step of the way</h2>
<p class="intro">Here's what a class teacher, specialist or not, actually does in a lesson.</p>
<div class="ptr">
  <div class="ptr-media"><img class="deco-fly" src="{DD}fly-orange.svg" alt="" aria-hidden="true">{clip('leaps', 'the scissor leap demonstration', 'purple')}
    <p class="clip-note"><strong>Child-facing demonstration: the scissor leap</strong></p></div>
  <ol class="flow">{"".join(f'<li>{im}<span><strong class="c-{c}">{t}</strong><span>{esc(d)}</span></span></li>' for t, d, im, c in FLOW)}</ol>
</div>
<div class="lessons">
  <div class="l-head"><p class="small-eyebrow">See inside a lesson</p><div class="l-tabs" role="tablist" aria-label="Choose a sample lesson">{"".join(lt)}</div></div>
  {"".join(lp)}
</div>
</section>'''

# ---- 7. teacher confidence and CPD ----------------------------------------------------------------------------
CHEV = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 18 18"><path d="M6 3 L12 9 L6 15" stroke="#702F8A" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
cpdcard = wistia_card('cpd', 'Play video: the imoves online CPD showreel (1 minute 38 seconds)',
                      img('cpd-showreel', '', 'w-img', 972, 543),
                      '[Film on Wistia only: add to Cloudflare Stream so it plays on the page]')
cpd = S.band('lilac', f'''<div class="cpd">
  <div class="cpd-text">
    <p class="eyebrow">Teacher confidence</p>
    <h2 id="cpd-h">Confident PE, whatever your background</h2>
    <p class="big">Your teachers don't need to be PE specialists. Clear lesson plans, child-facing demonstrations and practical guidance help them prepare and deliver PE with confidence.</p>
    <p>Each subject has a series of short, bite-sized online videos to watch, with tips on delivery, planning and assessment. Nobody has to complete training before they start.</p>
    <div class="cpd-links"><a href="/cpd-for-primary-school-teachers/"><span><span class="cl-tag">Arranged separately: enquire</span><span class="cl-t">Face-to-face training for your staff</span></span>{CHEV}</a></div>
    <figure class="vq c-orange"><span class="dot" aria-hidden="true"></span><blockquote>“imoves has been a life-line for teachers who need support with their P.E lessons.”</blockquote><figcaption><strong>Declan French</strong>, PE Lead</figcaption></figure>
  </div>
  <div class="cpd-media"><img class="deco-fly" src="{DD}fly-orange.svg" alt="" aria-hidden="true">{cpdcard}
    <p class="clip-note"><strong>Online CPD showreel</strong> · 1 min 38 sec</p></div>
</div>''', cls='p-cpd', label='Confident PE, whatever your background')

# ---- 8. leading PE across your school -------------------------------------------------------------------------
EXTRAS = [  # Imogen's eight (11 Dec 2026): name, image, width, height, ext, alt at a readable size, note
    ('Knowledge organisers', 'res-knowledge-organiser', 1120, 790, 'jpg', 'An imoves knowledge organiser for Year 1 dance, at a readable size', ''),
    ('Learning journeys', 'res-learning-journey', 1131, 806, 'jpg', 'The imoves PE learning journey for ages 8 to 9, showing the six i-units, at a readable size', ''),
    ('Wall displays', 'res-wall-display', 1121, 789, 'jpg', 'An imoves dance vocabulary wall display, at a readable size', ''),
    ('Vocabulary pyramids', 'res-vocab-pyramid', 1120, 789, 'jpg', 'The imoves icommunicate vocabulary pyramid, from EYFS to Year 6, at a readable size', ''),
    ('Progression of skills', 'res-progression', 1123, 791, 'jpg', 'The imoves PE progression of skills for KS1, at a readable size', ''),
    ('Curriculum maps', 'res-curriculum-map', 881, 569, 'jpg', 'An imoves PE curriculum map showing the units for each term and age group, at a readable size', ''),
    ('Staff training resources', 'res-staff-training', 1400, 755, 'jpg', 'A still from an imoves staff training video on the logical and sequential progression of skills', ''),
    ('Useful templates', None, 0, 0, '', '', '[Useful templates: preview image to supply]')]
ex_items, ex_zooms = [], []
for i, (n, key, w, h, ext, alt, note) in enumerate(EXTRAS):
    if key:
        zid = f'xz-{i}'
        ex_items.append(f'<li><button type="button" class="zoom-btn x-thumb" aria-expanded="false" aria-controls="{zid}" aria-label="View: {esc(n)}">'
                        f'{img(key, "", "x-img", w, h, ext)}</button><strong>{esc(n)}</strong></li>')
        ex_zooms.append(f'<figure class="zoom" id="{zid}" hidden><figcaption><strong>{esc(n)}</strong><button type="button" class="zoom-close">Close</button>'
                        f'{"<span>" + ph(note) + "</span>" if note else ""}</figcaption>{img(key, alt, "zoom-img", w, h, ext)}</figure>')
    else:
        ex_items.append(f'<li><span class="x-ph">{ph(note)}</span><strong>{esc(n)}</strong></li>')
snap_zoom = (f'<figure class="zoom" id="xz-snap" hidden><figcaption><strong>Assessment Snapshots, ages 8–9</strong><button type="button" class="zoom-close">Close</button>'
             f'<span>{ph("[Needs a clean, high-resolution file]")}</span></figcaption>'
             f'<div class="zoom-page"><p>Autumn and spring</p>{img("assessment-snapshot", "The imoves Assessment Snapshots sheet for ages 8 to 9, autumn and spring units, at a readable size", "zoom-img snap-big", 458, 648, "png")}</div>'
             f'<div class="zoom-page"><p>Summer and the end-of-year snapshot</p>{img("assessment-snapshot-p2", "The imoves Assessment Snapshots sheet for ages 8 to 9, summer units and end-of-year snapshot, at a readable size", "zoom-img snap-big", 394, 554, "png")}</div></figure>')
plan_zoom = (f'<figure class="zoom" id="xz-plan" hidden><figcaption><strong>The Curriculum Planner</strong><button type="button" class="zoom-close">Close</button></figcaption>'
             f'{img("curriculum-planner-2", "The imoves Curriculum Planner showing a Year 3 class PE plan, at a readable size", "zoom-img", 836, 642, "png")}</figure>')
lead = S.band('peach', f'''
<p class="eyebrow">Leading PE across your school</p>
<h2 id="lead-h">One progressive curriculum. Clear support for every teacher.</h2>
<p class="intro">Start with imoves' recommended Primary PE curriculum, so PE doesn't depend on one enthusiastic PE lead. The government encourages every school to provide at least two hours of PE a week; imoves helps every teacher make that time count.</p>
<ol class="lead">
  <li>{num(1, 'orange')}<h3>Plan the curriculum</h3><p>A recommended progressive curriculum from EYFS to Year 6, with curriculum maps and progression documents, and the online Curriculum Planner to organise it.</p>
    <button type="button" class="zoom-btn" aria-expanded="false" aria-controls="xz-plan" aria-label="View the Curriculum Planner at a readable size">{img('curriculum-planner-2', 'The imoves Curriculum Planner showing a Year 3 class PE plan, with two weekly PE lessons for each teaching period', 'lead-img plan-img', 836, 642, 'png')}</button></li>
  <li>{num(2, 'purple')}<h3>Support your teachers</h3><p>Every class teacher has the same planned lessons, videos and guidance, so PE is taught consistently across the school, whoever is teaching.</p>
    {pic('/video/thumbs/vsaalrj09l', 'Children jumping during an imoves gymnastics lesson', 'lead-img', 1280, 720)}</li>
  <li>{num(3, 'green')}<h3>Understand progression</h3><p>Assessment Snapshots record whether children are emerging, secure or advanced at the start and end of each unit, for physical skills and personal learning outcomes.</p>
    <div class="snap-pair">
      <button type="button" class="zoom-btn" aria-expanded="false" aria-controls="xz-snap" aria-label="View the Assessment Snapshots at a readable size">{img('assessment-snapshot', 'An imoves Assessment Snapshots sheet for ages 8 to 9: the autumn and spring units', 'snap-img', 458, 648, 'png')}</button>
      <button type="button" class="zoom-btn" aria-expanded="false" aria-controls="xz-snap" aria-label="View the Assessment Snapshots at a readable size">{img('assessment-snapshot-p2', 'The same sheet: the summer units and the end-of-year snapshot', 'snap-img', 394, 554, 'png')}</button>
    </div></li>
</ol>
{plan_zoom}{snap_zoom}
<div class="extras"><p class="extras-h">Also in your subscription</p><ul>{"".join(ex_items)}</ul></div>
{"".join(ex_zooms)}''', cls='p-lead', label='One progressive curriculum. Clear support for every teacher.')

# ---- 9. afPE and testimonials ------------------------------------------------------------------------------------
AFPE_Q = [('“A fun, exciting and engaging curriculum package that celebrates diversity.”', 'green'),
          ('“Resourced with excellent demonstration videos and additional materials to support the delivery of lessons.”', 'orange'),
          ('“Well sequenced and aligned to the National Curriculum.”', 'purple')]
TEACH_Q = [('“I can\'t recommend imoves highly enough!”', 'Emma Winder', 'PE Lead'),
           ('“Fantastic planning resources; adaptable to any setting.”', 'T Jackson', "Head Teacher, Captain Shaw's Primary School")]
afpe = f'''<section class="p-afpe wrap" aria-labelledby="afpe-h">
<div class="afpe-head">{AFPE.replace('class="afpe-logo"', 'class="afpe-logo big"')}<h2 id="afpe-h">Independently reviewed and approved by afPE</h2></div>
<p class="small-eyebrow">What afPE said about our Primary PE curriculum, including dance</p>
<div class="aq">{"".join(f'<figure class="vq c-{c}"><span class="dot" aria-hidden="true"></span><blockquote>{esc(q)}</blockquote><figcaption><strong>afPE</strong></figcaption></figure>' for q, c in AFPE_Q)}</div>
<p class="small-eyebrow tq-h">What teachers say</p>
<div class="tq">{"".join(f'<figure class="vq"><blockquote>{esc(q)}</blockquote><figcaption><strong>{esc(n)}</strong>, {esc(r)}</figcaption></figure>' for q, n, r in TEACH_Q)}</div>
</section>'''

# ---- 11. getting started and FAQs ---------------------------------------------------------------------------------
STEPS = [  # Imogen (11 Dec 2026): the steps reflect what schools see in the trial
    ('Sign up for the 28‑day free trial', 'Try imoves PE free for 28 days.', '', ('Start your free trial', PE_TRIAL), 'orange'),
    ('Explore the resources', 'Look through our Fundamentals, Dance, Gymnastics and sports-specific units, with a short tour and teacher training to get you started.', '', None, 'purple'),
    ('Try out the resources', 'Teach a lesson with your class: play the demonstrations and see how your children respond.', '', None, 'green'),
    ('Book a demo to find out more', 'See the full subscription and ask us anything.', '', ('Book a demo', S.DEMO), 'orange')]
steps = ''.join(f'<li>{num(i + 1, c, "lg")}<span><strong>{esc(t)}</strong><span>{esc(d)}</span>'
                + (f'<span class="st-ph">{ph(p)}</span>' if p else '') + (f'<a href="{l[1]}">{esc(l[0])}</a>' if l else '') + '</span></li>'
                for i, (t, d, p, l, c) in enumerate(STEPS))
cost = (f'<p>Prices depend on your school type and are listed on our pricing page. <a href="{S.PRICING}">See our pricing page</a>.'
        + (f' {S.member_faq_sentence()}' if S.MB['enabled'] else '') + '</p>')
FAQS = [
    ('What are i-units?', '<p>The i-units are the fundamental physical literacy skills every child needs, which they can then apply to different sports and activities. Each one develops physical, personal and social skills together, through purposeful activities children enjoy.</p>'),
    ('Is imoves a Primary PE scheme of work?', '<p>Yes. It provides progressive planning from EYFS to Year 6, with the i-units as the foundation and units across dance, gymnastics, athletics, OAA, sports and more.</p>'),
    ('How does imoves PE include every child?', '<p>Lessons can be adapted so every child can take part, be challenged and make progress, including pupils with SEND.</p>'),
    ('Can non-specialist teachers use it?', '<p>Yes. Each lesson comes with a plan, child-facing demonstrations and teaching guidance, so no PE specialism is needed.</p>'),
    ("What's included in the subscription?", '<p>The complete Primary PE curriculum from EYFS to Year 6: the i-units, dance, gymnastics, games and sport, athletics, outdoor and adventurous activities, and Pilates and yoga. With it come planned lessons, child-facing demonstration videos, curriculum maps, progression of skills, Assessment Snapshots, online CPD, and resources such as knowledge organisers, learning journeys, wall displays and vocabulary pyramids. Your whole school gets access.</p>'),
    ('Does the whole school get access?', "<p>Yes. Every school has a superuser, usually the PE lead, who manages the school's subscription, uses the training and creates the school's curriculum map. Teachers then log in to see their own lessons and curriculum.</p>"),
    ('Can teachers change the plan for their class?', '<p>Yes. We provide a ready-made curriculum, already filled in, and it can be adapted however you want. Teachers can change it for their own class, or the PE lead can change it for them.</p>'),
    ('How does the free 28-day trial work?', '<p>Your free trial lasts 28 days, so you can explore the resources and try lessons with your class before you subscribe.</p>'),
    ('How much does imoves PE cost?', cost),
]
start = S.band('peach', f'''
<h2 id="start-h">Getting started</h2>
<p class="pre">Prefer to see it first? <a href="{S.DEMO}">Book a demo</a> · <a href="{S.PRICING}">See prices</a></p>
<ol class="steps">{steps}</ol>
{S.faq(FAQS, heading='Primary PE FAQs').replace('<h2>', '<h2 id="faq-h">', 1)}''', cls='p-start', label='Getting started')

def plain(h): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip().replace(' ,', ',').replace(' .', '.')
BREAD = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://imoves.com/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'Primary PE', 'item': CANONICAL}]}
FAQ_LD = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a).replace(' See our pricing page.', '')}}
    for q, a in FAQS if not S.PH.search(plain(a))]}
SCHEMA = ORG + ''.join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in (BREAD, FAQ_LD))

# ---- 12. final band ----------------------------------------------------------------------------------------------
final = S.band('purple', f'''<div class="final">
  <div class="final-copy">
    <h2>Try imoves PE with your class</h2>
    <p class="big">Free for 28 days.</p>
    <div class="btn-row" id="final-cta">{TRIAL_BTN}{S.btn_demo(on_dark=True)}</div>
  </div>
  <div class="final-visual"><img class="deco-fly" src="{DD}fly-orange.svg" alt="" aria-hidden="true">
    {img('children-stretching', 'Children stretching on mats, smiling', 'tilt-img', 800, 450)}</div>
</div>''', cls='p-final into-footer', label='Try imoves PE with your class')

sticky = (f'<div class="sticky-trial" id="sticky-trial" hidden><span><strong>imoves Primary PE</strong> Free 28-day trial</span>'
          f'<a class="btn btn-primary" href="{PE_TRIAL}">Start free trial</a></div>')

body = hero + included + diff + skills + path + lesson + cpd + lead + afpe + S.member_benefits(shop='pe') + start + final
head_ = META + SCHEMA + f'<link rel="stylesheet" href="{S.bust("/primary-pe/pe.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=head_, footer_joined=True,
                                              extra_end=sticky + f'<script src="{S.bust("/primary-pe/pe.js")}" defer></script>'))
print('wrote', os.path.relpath(OUT, HERE))
