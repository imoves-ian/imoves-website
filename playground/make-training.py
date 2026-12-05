#!/usr/bin/env python3
"""Build the Teacher Training page in the Playground: /cpd-for-primary-school-teachers/.

    python3 playground/make-training.py

From "Teacher Training page v3 - brought up to date and ready to build (2 Dec 2026)" and its design
canvas (Desktop V3, Mobile V2), copy word for word, built on the shared components (shared.py) like the
other rebuilt pages. Ian, 2 Dec 2026: no Sheffield Hallam evidence on this page; the support steps end
in the site-wide "prepare, teach, review".

Title, meta description, social tags and structured data are copied unchanged from the live page on
`main` (the address stays /cpd-for-primary-school-teachers/).

The page's main action is an enquiry, not the trial: the hero and phone bar say "Enquire about
training" and go to the "Find the right support" section (the final band); "Book a call" opens Imogen's
booking page. The phone bar is the shared trial bar with its action option.

Pictures: taken from the design canvas (they are re-encoded there, so none matched a file already in
the repository) into site/cpd-for-primary-school-teachers/img, each with WebP. On phones the desktop
wording is used throughout (handover rule); the subject cards and support cards stack instead of the
canvas's phone switches, so nothing is hidden behind a tap. The two teaching-example tabs stay as tabs,
and on phones the 32-count picture is redrawn as four readable number blocks (Mobile V2).
"""
import html, os, re, subprocess
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'cpd-for-primary-school-teachers'
OUT = os.path.join(HERE, 'site', SLUG, 'index.html')

# ---- the live page's head: title, description, social tags and structured data, unchanged --------------
live = subprocess.run(['git', '-C', HERE, 'show', f'main:{SLUG}/index.html'], capture_output=True, text=True, check=True).stdout
head = live[:live.index('</head>')]
TITLE = html.unescape(re.search(r'<title>(.*?)</title>', head).group(1))
DESC = html.unescape(re.search(r'<meta content="([^"]*)" name="description"', head).group(1)).strip()
META = ''.join(m for m in re.findall(r'<meta [^>]*>', head) if re.search(r'property="(og:|article:|fb:)|name="twitter:', m))
LD = ''.join(re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S))
CANONICAL = f'https://imoves.com/{SLUG}'   # live address, no-slash form, as the other rebuilt pages
IMG, DECO, BR = f'/{SLUG}/img/', f'/{SLUG}/deco/', '/shared/brush/'
ENQ = '#enquire'
COURSE = 'https://primarydancecpd.imoves.com/'

def pic(name, alt='', w=800, h=450, cls='', lazy=True, ext='jpg'):
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="{IMG}{name}.webp" type="image/webp"><img{c} src="{IMG}{name}.{ext}" alt="{esc(alt)}" '
            f'width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}></picture>')
def deco(src, cls):
    return f'<img class="{cls}" src="{src}" alt="" aria-hidden="true">'
def circle(colour, inner, cls='tt-circle'):
    return f'<span class="{cls} c-{colour}"><img src="{BR}circle-{colour}.svg" alt="" aria-hidden="true"><span>{inner}</span></span>'
def icon(path):
    return (f'<svg aria-hidden="true" viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2.8" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{path}"/></svg>')
def tag(t, c):
    return f'<li class="fmt fmt-{c}">{esc(t)}</li>'

# ---- 1. hero -----------------------------------------------------------------------------------------
hero = S.band('peach', f'''
<div class="tt-hero-grid">
  <div class="tt-hero-copy">
    <h1 class="kicker"><span class="dot" aria-hidden="true"></span>Teacher training for primary schools</h1>
    <p class="headline">Confidence that carries into the classroom.</p>
    {deco(DECO + 'line-purple.svg', 'tt-underline')}
    <p class="lede">From practical guidance in the moment to online CPD and hands-on workshops, imoves helps teachers and school staff build the knowledge and confidence to make movement part of everyday teaching.</p>
    <div class="btn-row" id="hero-cta">{S.btn_trial('Enquire about training', href=ENQ)}{S.btn_demo('Explore online CPD', href='#support')}</div>
  </div>
  <div class="tt-hero-visual">
    {deco(DECO + 'fly-orange.svg', 'tt-hero-fly')}
    <figure class="tt-hero-main">{pic('teachers-pose', 'Teachers laughing and striking a pose together during an imoves training session', lazy=False)}<figcaption>In the workshop</figcaption></figure>
    <figure class="tt-hero-small">{pic('teacher-ribbons', 'A teacher leading a class dancing with coloured ribbons in the school hall', 800, 800, lazy=False)}<figcaption>…and in the classroom</figcaption></figure>
  </div>
</div>''', cls='tt-hero')

# ---- 2. short bridge ---------------------------------------------------------------------------------
bridge = f'''<section class="tt-bridge wrap" aria-labelledby="bridge-h">
<h2 id="bridge-h">Professional learning matters most when it reaches the lesson.</h2>
<p>That’s why our training builds two connected things: teachers who feel confident in what they teach, and schools where movement is part of everyday life.</p>
<ul class="jumps"><li><a href="#subjects"><span class="dot c-orange" aria-hidden="true"></span>Confident teaching, subject by subject ↓</a></li>
<li><a href="#active-school"><span class="dot c-purple" aria-hidden="true"></span>Creating a more active school ↓</a></li></ul>
</section>'''

# ---- 3. subject confidence ---------------------------------------------------------------------------
SUBJECTS = [
    ('Primary Dance', 'Musicality, beat and phrase, movement principles, creative teaching, choreography, progression and assessment.',
     'dance-workshop', 'Teachers dancing together in a school hall at an imoves Dance workshop',
     [('In-school workshop: enquire', 'pink'), ('Included in your subscription', 'pale'), ('Online course, purchased separately', 'blue')],
     '“A fantastic, engaging and inspirational Dance Workshop!”', 'Alex Young, PE Lead', COURSE, 'The Primary Dance CPD course'),
    ('Primary PE', 'Physical literacy, progressive movement skills and the i-units, inclusive teaching, and children’s physical, personal and social development.',
     'pe-training', 'School staff practising movements together at an imoves training session',
     [('In-school workshop: enquire', 'pink'), ('Included in your subscription', 'pale')],
     '“All teachers agreed it was the best PE CPD we’ve ever had.”', 'Mr Rodgers, PE Lead, Sheffield', ENQ, 'Discuss PE training')]
cards = ''
for t, d, img, alt, fmts, q, by, href, cta in SUBJECTS:
    w, h = (500, 281) if img == 'pe-training' else (800, 450)
    cards += (f'<article class="subj">{pic(img, alt, w, h, "subj-img")}<div class="subj-body"><h3>{esc(t)}</h3><p>{esc(d)}</p>'
              f'<ul class="fmts">{"".join(tag(a, b) for a, b in fmts)}</ul>'
              f'<p class="subj-q">{esc(q)} <span>{esc(by)}</span></p>'
              f'<p class="subj-cta"><a class="btn btn-purple" href="{esc(href)}">{esc(cta)}</a><a class="more" href="{ENQ}">Enquire about a workshop →</a></p></div></article>')
subjects = f'''<section class="tt-subjects wrap" id="subjects" aria-labelledby="sub-h">
<p class="eyebrow"><span class="dot c-orange" aria-hidden="true"></span>Training for teachers</p>
<h2 id="sub-h">Confident teaching, subject by subject</h2>
<p class="intro">For teachers who would never call themselves dancers or PE specialists, and don’t need to be.</p>
<div class="subj-grid">{cards}</div>
<p class="also">{ph("Also as in-school workshops: PSHE and wellbeing · Pilates for primary children [Gymnastics: confirm availability]. Workshops are open to every school, whether or not you subscribe. [Confirm this holds for every workshop]").replace("Also as in-school workshops:", "<strong>Also as in-school workshops:</strong>", 1)}</p>
</section>'''

# ---- 4. creating a more active school ------------------------------------------------------------------
ROLES = [('Senior leaders', 'set a shared ambition and make room for it.', 'purple', 'M17 4 L20 12 L29 12 L22 18 L25 27 L17 21 L9 27 L12 18 L5 12 L14 12 Z'),
         ('PE leads and school champions', 'bring colleagues with them, with our training and resources.', 'orange',
          'M7 10 A4 4 0 1 0 15 10 A4 4 0 1 0 7 10 M19 10 A4 4 0 1 0 27 10 A4 4 0 1 0 19 10 M3 28 Q3 18 11 18 Q19 18 19 28 M17 20 Q19 18 23 18 Q31 18 31 28'),
         ('Teachers, TAs and other staff', 'put movement into lessons, transitions and play.', 'pink',
          'M17 5 A3 3 0 1 0 17 11 A3 3 0 1 0 17 5 M17 11 V21 M17 14 L9 10 M17 14 L25 10 M17 21 L11 30 M17 21 L23 30')]
roles = ''.join(f'<li>{circle(c, icon(p), "tt-circle tt-role")}<span><strong>{esc(t)}</strong>{esc(d)}</span></li>' for t, d, c, p in ROLES)
active = S.band('lilac', f'''
<div class="as-grid">
  <div class="as-copy">
    <p class="eyebrow"><span class="dot c-purple" aria-hidden="true"></span>Training for the whole school</p>
    <h2 id="as-h">Creating a more active school</h2>
    <p>An active school doesn’t depend on one enthusiastic PE lead. We help everyone who shapes the school day work to a shared approach, so movement becomes a tool, not another task to fit in.</p>
    <ul class="roles">{roles}</ul>
    <div class="ws-card"><h3>Whole-school workshop: creating a truly active school</h3>
      <p>Leaders, PE leads and teachers together: why movement matters, practical routines, active learning and movement breaks, and how to bring colleagues with you. Twilight, half day or full day.</p>
      {S.btn_trial('Discuss whole-school training', href=ENQ)}</div>
  </div>
  <div class="as-visual">
    {deco(DECO + 'fly-pink.svg', 'as-fly')}
    <figure class="as-main">{pic('whole-staff', 'A whole staff team moving together during imoves whole-school training')}<figcaption>Whole-staff training</figcaption></figure>
    <figure class="as-small as-left">{pic('champions-practising', 'A small group of teachers practising a routine together')}<figcaption>Champions practising together</figcaption></figure>
    <figure class="as-small as-right">{pic('teacher-ribbons', 'A teacher and her class dancing with ribbons in the hall', 800, 800)}<figcaption>Back in the classroom</figcaption></figure>
  </div>
</div>
<p class="as-mats">New to the idea? <a href="/teacher-knowledge-hub/creating-an-active-school/">Read our guide to creating an active school →</a></p>
<p class="as-mats">Supporting several schools? <a href="/mats/">See Working across schools →</a></p>''', cls='tt-active', id='active-school', label='Creating a more active school')

# ---- 5. support in every moment ------------------------------------------------------------------------
FORMS = [
    ('Learn together', 'In-person workshops', 'Learn by doing.', 'Lively, hands-on sessions in your school where staff try the activities, practise methods and ask questions.',
     'In-school workshop: enquire', ENQ, 'Enquire about a workshop →', pic('workshop-practising', 'Teachers practising movements together at an imoves workshop'), 'pink25', False),
    ('Learn at your own pace', 'Self-paced online CPD', 'Learn when it suits you.',
     'Short online CPD sits beside the lessons in every subscription. To go deeper, the Primary Dance CPD course is a structured online course you can pause and revisit.',
     'Included in your subscription · Online course, purchased separately', COURSE, 'The Primary Dance CPD course →',
     pic('dance-video', 'An imoves Dance demonstration video playing on screen', 900, 564), 'blue25', False),
    ('Prepare, teach, review', 'In-the-moment teaching support', 'Help whenever you teach.',
     'Lesson structures, demonstrations, purpose-made music and guidance inside our programmes, so learning doesn’t stop when a course ends. What’s included varies by programme.',
     'Included in your subscription', S.PRICING, 'See what’s included →',
     pic('resources-devices', 'imoves teaching resources on a computer, tablet and phone', 1000, 991, 'contain', ext='png'), 'peach', True)]
forms = ''.join(f'<li class="form{" form-feature" if feat else ""}"><div class="form-media bg-{tint}">{media}<span class="step">{esc(step)}</span></div>'
                f'<div class="form-body"><h3>{esc(t)}</h3><p class="promise">{esc(pr)}</p><p>{esc(d)}</p>'
                f'<p class="access">{esc(acc)}</p><a href="{esc(href)}">{esc(cta)}</a></div></li>'
                for step, t, pr, d, acc, href, cta, media, tint, feat in FORMS)
support = f'''<section class="tt-support wrap" id="support" aria-labelledby="sup-h">
<div class="sup-head"><h2 id="sup-h">Support in every moment</h2>
<div><p class="sup-big">We can’t train every member of staff for every moment. We can support them in every moment.</p>
<p>Learn with us, then <strong>prepare, teach and review</strong> with support beside every lesson. Start wherever you need. Nothing is compulsory.</p></div></div>
<ol class="forms">{forms}</ol>
</section>'''

# ---- 6. inside our training ------------------------------------------------------------------------------
STEP_C = [('purple', 1), ('orange', 2), ('pink', 3)]
TABS = [
    ('dance', 'Dance: finding the beat', [
        ('The worry', '“I have two left feet.” Many teachers fear they can’t hear the beat, or that they’ll have to perform in front of their class.'),
        ('What teachers learn', 'How dance music is built: a steady beat counted in eights, with ‘the 1’ starting each phrase. Four eights make a 32-count phrase, the frame for a whole dance. Then the six movement principles children use to create.'),
        ('How it works in the lesson', 'Purpose-made music makes the beat and ‘the 1’ easy to hear. Professional dancers model the moves, so the teacher can watch, guide and help children create and perform.')],
     'The teacher guides the learning. The children do the dancing.',
     '“This has increased my confidence as a primary dance teacher and provided me with practical strategies that I can apply directly in my classroom.”',
     'Nithya N,', 'Trustpilot, September 2026'),
    ('school', 'Whole school: the right movement for the moment', [
        ('The worry', '“There just isn’t time to fit anything else in.”'),
        ('What staff learn', 'To treat movement as a tool with a purpose (to learn, focus, regulate or build a skill) and match it to the moment, from a two-minute reset to a full active lesson.'),
        ('How it works in school', 'PE leads and champions help colleagues answer one practical question: “What can I do now?” Ready-to-use activities mean any member of staff can act straight away.')],
     'Movement is a tool, not another task to fit in.', '[Quote from a whole-school workshop: to collect]', '', '')]
PRINCIPLES = ['Travel', 'Turn', 'Jump', 'Stillness', 'Levels', 'Gesture']
NOW = [('Who?', ['Teacher', 'TA', 'Lunchtime staff', 'Club leader']), ('Where?', ['Classroom', 'Hall', 'Playground']),
       ('How long?', ['2 mins', '5 mins', '20 mins', 'Full lesson']), ('What for?', ['Learn', 'Focus', 'Regulate', 'Move', 'Build a skill'])]
BLOCKS = [('purple', 'Block 1'), ('red', 'Block 2'), ('pink', 'Block 3'), ('blue', 'Block 4')]
def counts(first):
    """Eight counts; in the first block, count 1 ('the 1', where every phrase starts) is circled."""
    return ''.join(f'<span class="one">{n}</span>' if first and n == 1 else f'<span>{n}</span>' for n in range(1, 9))
blocks = ''.join(f'<li class="blk c-{c}"><span class="nums">{counts(i == 0)}</span>{esc(lab)}</li>' for i, (c, lab) in enumerate(BLOCKS))
dance_visual = (f'<figure class="phrase">{pic("phrase-32-count", "The imoves 32-count phrase: four blocks of eight counts, with ‘the big one’ marking the start", cls="phrase-img")}'
                f'<ol class="blocks" aria-hidden="true">{blocks}</ol>'
                f'<figcaption>From our Dance training: four blocks of eight counts make a 32-count phrase. <span class="phone-only">The circled count is ‘the 1’, where every phrase starts.</span></figcaption></figure>'
                f'<p class="princ"><strong>Six movement principles:</strong>{"".join(f"<span>{esc(p)}</span>" for p in PRINCIPLES)}</p>')
now = ''.join(f'<li><strong>{esc(k)}</strong>{"".join(f"<span>{esc(v)}</span>" for v in vs)}</li>' for k, vs in NOW)
school_visual = (f'<div class="now"><p class="now-q">“What can I do now?”</p><p>The practical question every member of staff asks. We help them answer it.</p><ul>{now}</ul></div>'
                 f'{pic("staff-joining-in", "School staff joining in during an imoves whole-school training session", cls="now-img")}')
tabs, panels = [], []
for i, (k, label, steps, phil, quote, by, note) in enumerate(TABS):
    sel = i == 0
    tabs.append(f'<button type="button" role="tab" class="k-tab" id="kt-{k}" aria-controls="kp-{k}" aria-selected="{str(sel).lower()}"'
                f'{"" if sel else " tabindex=\"-1\""}>{esc(label)}</button>')
    st = ''.join(f'<li>{S.num(n, c)}<span><strong>{esc(t)}</strong>{esc(d)}</span></li>' for (t, d), (c, n) in zip(steps, STEP_C))
    cap = f'<figcaption><strong>{esc(by)}</strong> {esc(note)}</figcaption>' if by else ''
    panels.append(f'<div role="tabpanel" class="k-panel" id="kp-{k}" aria-labelledby="kt-{k}"{"" if sel else " hidden"}>'
                  f'<div class="k-visual">{dance_visual if k == "dance" else school_visual}</div>'
                  f'<div class="k-text"><ol class="k-steps">{st}</ol><p class="phil">{esc(phil)}</p>'
                  f'<figure class="k-quote"><blockquote><p>{ph(quote)}</p></blockquote>{cap}</figure></div></div>')
TEAM = [('Caroline Newman', 'Dance CPD, South West', 'caroline-newman', 222, 223), ('Elise Blake', 'Gymnastics and Dance CPD, North', 'elise-blake', 222, 222),
        ('Gary Kirby', 'Gymnastics CPD', 'gary-kirby', 400, 400)]
team = ''.join(f'<li>{pic(img, n, w, h, "team-img")}<span><strong>{esc(n)}</strong>{esc(r)}</span></li>' for n, r, img, w, h in TEAM)
inside = f'''<section class="tt-inside" id="inside" aria-labelledby="in-h"><div class="wrap">
<div class="in-head"><div><p class="eyebrow"><span class="dot c-pink" aria-hidden="true"></span>Inside our training</p>
<h2 id="in-h">The knowledge behind the confidence</h2></div>
<div class="k-tabs" role="tablist" aria-label="Teaching examples">{"".join(tabs)}</div></div>
{"".join(panels)}
<div class="people">
  <div class="imogen">
    <div class="imogen-pic">{pic("imogen", "Imogen Buxton-Pickles, founder of imoves", 222, 222, "imogen-img")}
      <p class="video-ph">{ph("[Watch Imogen: video]")}</p></div>
    <div class="imogen-text"><p class="people-kicker">Meet the people behind the training</p>
      <h3>Imogen Buxton-Pickles</h3>
      <p class="role">Founder of imoves {ph("[title to confirm]")}</p>
      <p>Imogen created imoves Primary Dance in 2010 and has spent years seeing dance and PE through a non-specialist teacher’s eyes. Her sessions are lively, practical and reassuring, and turn subject knowledge into lessons any teacher can lead. {ph("[Qualifications wording to confirm]")}</p>
      <p class="team-h">Our trainers {ph("[Current trainers, roles and photos to confirm]")}</p>
      <ul class="team">{team}</ul></div>
  </div>
  <figure class="burns"><span class="burns-mark" aria-hidden="true">“</span>
    <blockquote><p>The staff and I thoroughly enjoyed the twilight session you delivered Tuesday evening.</p></blockquote>
    <p><strong>What happened next:</strong> she ran a lunchtime dance session with pupils, who loved it.</p>
    <figcaption><strong>Miss Burns</strong>, PE Co-ordinator</figcaption></figure>
</div>
</div></section>'''

# ---- 7. find the right support: the final band, straight into the footer -----------------------------------
FIELDS = [('name', 'Name', 'text', 'name'), ('org', 'School or organisation', 'text', 'organization'), ('email', 'Email', 'email', 'email')]
fields = ''.join(f'<label for="tt-{i}">{esc(l)}<input id="tt-{i}" name="{i}" type="{t}" autocomplete="{a}"></label>' for i, l, t, a in FIELDS)
form = (f'<form class="tt-form" aria-label="Enquire about training">{fields}'
        f'<label for="tt-message">Message<textarea id="tt-message" name="message" rows="4" placeholder="What would you like training in, and who is it for?"></textarea></label>'
        f'<button type="button" class="btn btn-primary">Enquire about training</button>'
        f'<p class="tt-form-note">{ph("[Where the form goes: who receives it, and the thank-you page]")}</p></form>')
final = S.band('purple', f'''<div class="enq-grid" id="enquire">
  <div class="enq-copy"><h2 id="enq-h">Find the right support</h2>
    <p class="fb-line">Tell us about your school and what you’d like staff to feel confident doing. We’ll suggest the right format and agree the details with you.</p>
    <div id="final-cta">
      <div class="cpd-card"><h3>Want to start learning today?</h3>
        <p>Online CPD is included with every imoves subscription. To go deeper, the Primary Dance CPD course is open to individual teachers and staff teams.</p>
        {S.btn_demo('Explore online CPD', href='#support')}</div>
      <p class="talk-call"><span><strong>Prefer to talk?</strong> Book a call with Imogen.</span>{S.btn_demo("Book a call")}</p>
      <p class="enq-mats">Coordinating training across several schools? <a href="/mats/">Working across schools →</a></p>
    </div></div>
  {form}
</div>''', cls='final-band into-footer tt-enquire', label='Find the right support')

body = hero + bridge + subjects + active + support + inside + final
headx = META + LD + f'<link rel="stylesheet" href="{S.bust(f"/{SLUG}/training.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=headx, footer_joined=True,
                                              extra_end=S.trial_bar(None, ENQ, button='Enquire about training')
                                              + f'<script src="{S.bust(f"/{SLUG}/training.js")}" defer></script>'))
print('wrote', os.path.relpath(OUT, HERE))
