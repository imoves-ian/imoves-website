#!/usr/bin/env python3
"""Build the Teacher Training page in the Playground: /cpd-for-primary-school-teachers/.

    python3 playground/make-training.py

P0.74 (9 Dec 2026): rebuilt to Ian's CPD review ("imoves CPD website review for Ian", 9 Dec). The page
now leads with the formal, practical CPD offer and keeps the wider philosophy as the differentiator.
Three distinct offers, never blurred:
  - practical CPD workshops, face to face (the core offer), delivered by Imogen and Ryan;
  - the Primary Dance CPD course, online, purchased separately;
  - professional development beyond the workshop, built into the subscriptions.

Nine sections: hero; five workshops; training that fits your school or event; meet your trainers; the
online course; professional development beyond the workshop; the knowledge behind the confidence (the two
teaching-example tabs, kept); teacher feedback; discuss your training requirements (support@imoves.com
and Book a call with Imogen, the shared final band). Copy is the review's, word for word, except:
workshop titles in sentence case (brand rule) and Imogen as "Founder" (Ian, 2 Dec), not "Co-founder".

Pictures: the review's photos are on Ian's Google Drive, which this session can't reach. Until he
attaches them, the closest photos already on the page stand in, each marked by a placeholder caption.
The Pilates picture is the slide supplied in the review; Ryan's photo is the one on About us.

Title, meta description, social tags and structured data are copied unchanged from the live page on
`main`. No prices, no Sheffield Hallam evidence (Ian, 2 Dec), no Gymnastics workshop.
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
CANONICAL = f'https://imoves.com/{SLUG}'
IMG, DECO = f'/{SLUG}/img/', f'/{SLUG}/deco/'
ENQ = '#enquire'
EMAIL = 'support@imoves.com'
COURSE = 'https://primarydancecpd.imoves.com/'
GUIDE = '/teacher-knowledge-hub/creating-an-active-school/'
DRIVE = '[Photo: Ian’s image from Google Drive to add]'

def pic(name, alt='', w=800, h=450, cls='', lazy=True, ext='jpg'):
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="{IMG}{name}.webp" type="image/webp"><img{c} src="{IMG}{name}.{ext}" alt="{esc(alt)}" '
            f'width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}></picture>')
def deco(src, cls):
    return f'<img class="{cls}" src="{src}" alt="" aria-hidden="true">'
def icon(path):
    return (f'<svg aria-hidden="true" viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2.6" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{path}"/></svg>')

# ---- 1. hero -----------------------------------------------------------------------------------------
hero = S.band('peach', f'''
<div class="tt-hero-grid">
  <div class="tt-hero-copy">
    <p class="kicker"><span class="dot" aria-hidden="true"></span>Teacher training</p>
    <h1 class="headline">Practical CPD for primary schools</h1>
    <p class="subline">Building confidence that carries into the classroom.</p>
    {deco(DECO + 'line-purple.svg', 'tt-underline')}
    <p class="lede">Practical, hands-on training to help primary school teachers and school leaders develop the knowledge, skills and confidence to teach PE, dance and wellbeing, and make physical activity part of everyday school life.</p>
    <p class="lede-2">Delivered by experienced primary education specialists Imogen Buxton-Pickles and Ryan Smith, our workshops are ideal for school INSET days, PE conferences, cluster meetings and subject leader training.</p>
    <div class="btn-row" id="hero-cta">{S.btn_trial('Enquire about a workshop', href=ENQ)}{S.btn_demo('Explore our workshops', href='#workshops')}</div>
  </div>
  <div class="tt-hero-visual">
    {deco(DECO + 'fly-orange.svg', 'tt-hero-fly')}
    <figure class="tt-hero-main">{pic('teachers-pose', 'Teachers laughing and striking a pose together during an imoves training session', lazy=False)}<figcaption>In the workshop</figcaption></figure>
    <figure class="tt-hero-small">{pic('teacher-ribbons', 'A teacher leading a class dancing with coloured ribbons in the school hall', 800, 800, lazy=False)}<figcaption>…and in the classroom</figcaption></figure>
  </div>
</div>''', cls='tt-hero')

# ---- 2. five workshops --------------------------------------------------------------------------------
# (title, line, outcomes, picture, alt, w, h, colour, stand-in?, extra link)
WORKSHOPS = [
    ('Teaching primary dance with confidence',
     'Helping teachers of all abilities develop the knowledge and practical skills to deliver engaging, creative dance lessons.',
     ['Finding the beat and understanding musical structure.', 'Using the six movement principles to develop creative ideas.',
      'Building choreography and performances.', 'Practical teaching techniques for non-specialist teachers.'],
     'dance-workshop', 'Teachers dancing together at an imoves dance workshop', 800, 450, 'pink', True, ''),
    ('Teaching primary PE with confidence',
     'Helping teachers and PE leads deliver an inclusive, progressive, child-centred PE curriculum that engages and challenges every child.',
     ['Developing children’s movement competence.', 'Teaching rules, strategies and tactics.', 'Planning, delivering and assessing PE.',
      'Developing children’s physical, personal and social skills.'],
     'pe-training', 'School staff practising movements together at an imoves PE workshop', 500, 281, 'orange', True, ''),
    ('Creating a truly active school',
     'Helping schools make physical activity part of everyday school life in a way that supports teachers, rather than adding to their workload.',
     ['Understanding how movement supports learning and wellbeing.', 'Choosing the right movement for the right moment.',
      'Embedding active learning and movement breaks.', 'Creating opportunities for active play.',
      'Seven practical teaching methods staff can use straight away.'],
     'whole-staff', 'A whole staff team moving together during imoves whole-school training', 800, 450, 'purple', True,
     f'<a class="ws-guide" href="{GUIDE}">Read our guide to creating an active school →</a>'),
    ('Supporting children’s mental health and wellbeing',
     'Practical activities and teaching approaches that help school staff support children’s emotional, social and physical wellbeing.',
     ['Developing children’s confidence and resilience.', 'Building positive relationships and healthy friendships.',
      'Helping children understand and manage their emotions.', 'Encouraging healthy lifestyle habits.', 'Supporting PSHE and RSHE teaching.'],
     '', '', 0, 0, 'blue', True, ''),
    ('Teaching Pilates to primary-aged children',
     'Helping teachers use simple Pilates-inspired activities to develop children’s core strength, posture and movement skills.',
     ['Developing agility, balance and coordination.', 'Supporting core strength and functional movement.',
      'Introducing accessible Pilates activities.', 'Using Pilates within PE and the classroom.'],
     'pilates-benefits', 'An imoves training slide on the benefits of yoga and Pilates for children', 715, 401, 'green', False, ''),
]
cards = ''
for i, (t, line, outs, img, alt, w, h, c, standin, extra) in enumerate(WORKSHOPS, 1):
    media = pic(img, alt, w, h, 'ws-img') if img else f'<div class="ws-img ws-noimg" role="img" aria-label="Photo to add">{ph(DRIVE)}</div>'
    note = f'<p class="ws-standin">{ph(DRIVE)}</p>' if standin and img else ''
    cards += (f'<article class="ws c-{c}" id="workshop-{i}"><div class="ws-media">{media}{note}</div><div class="ws-body">'
              f'<h3>{esc(t)}</h3><p>{esc(line)}</p><p class="ws-k">Staff will learn</p>'
              f'<ul class="ws-outs">{"".join(f"<li>{esc(o)}</li>" for o in outs)}</ul>'
              f'<p class="ws-cta"><a class="btn btn-primary" href="{ENQ}">Enquire about this workshop</a>{extra}</p></div></article>')
workshops = f'''<section class="tt-workshops wrap" id="workshops" aria-labelledby="ws-h">
<p class="eyebrow"><span class="dot c-orange" aria-hidden="true"></span>Face-to-face CPD</p>
<h2 id="ws-h">Our practical CPD workshops</h2>
<p class="intro">Five hands-on workshops, each delivered in person by our trainers. Staff learn by doing, and leave with ideas they can use straight away.</p>
<div class="ws-grid">{cards}</div>
</section>'''

# ---- 3. training that fits ---------------------------------------------------------------------------
FITS = [('Flexible sessions', 'One, two or three-hour workshops.', 'orange', 'M17 4 A13 13 0 1 0 17 30 A13 13 0 1 0 17 4 M17 10 V17 L22 21'),
        ('Face-to-face training', 'Practical, interactive sessions where staff learn by doing.', 'pink',
         'M7 10 A4 4 0 1 0 15 10 A4 4 0 1 0 7 10 M19 10 A4 4 0 1 0 27 10 A4 4 0 1 0 19 10 M3 28 Q3 18 11 18 Q19 18 19 28 M17 20 Q19 18 23 18 Q31 18 31 28'),
        ('Schools and organisations', 'INSET days, conferences, MATs, cluster meetings and subject leader events.', 'purple',
         'M4 30 V14 L17 5 L30 14 V30 Z M13 30 V21 H21 V30'),
        ('Remote delivery', 'Live Zoom training where face-to-face delivery is not possible.', 'blue',
         'M4 7 H30 V23 H4 Z M12 29 H22 M17 23 V29')]
fits = ''.join(f'<li><span class="fit-ic c-{c}">{icon(p)}</span><strong>{esc(t)}</strong><span>{esc(d)}</span></li>' for t, d, c, p in FITS)
fit = S.band('lilac', f'''
<h2 id="fit-h">Training that fits your school or event</h2>
<ul class="fits">{fits}</ul>
<p class="fit-note">Face-to-face delivery is always our first choice: the workshops are practical, and staff learn most by taking part. To discuss your training requirements, contact <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<p class="fit-mats">Training across several schools? <a href="/mats/">See Working across schools →</a></p>''', cls='tt-fit', id='delivery', label='Training that fits your school or event')

# ---- 4. meet your trainers -----------------------------------------------------------------------------
TRAINERS = [
    ('imogen', 'Imogen Buxton-Pickles', 'Founder of imoves and primary dance education specialist',
     'With over 20 years of experience supporting primary dance education, Imogen specialises in helping non-specialist teachers develop their understanding of musicality, creative movement and effective teaching approaches, making dance accessible to every teacher and child.', 222, 222),
    ('ryan', 'Ryan Smith', 'Primary educator and PE specialist',
     'Experienced primary educator, former deputy headteacher, PE specialist and BBC Live Lessons presenter, Ryan brings first-hand experience of the challenges facing primary teachers and school leaders, with a focus on inclusive PE, increasing children’s physical activity and embedding practical approaches across the school day.', 400, 400)]
trainers = ''.join(f'<article class="trainer">{pic(k, n, w, h, "trainer-img")}<div><h3>{esc(n)}</h3><p class="trainer-role">{esc(r)}</p><p>{esc(b)}</p>'
                   f'<p class="ws-standin">{ph("[Photo: " + n.split()[0] + "’s image from Google Drive to add]")}</p></div></article>'
                   for k, n, r, b, w, h in TRAINERS)
meet = f'''<section class="tt-trainers wrap" id="trainers" aria-labelledby="tr-h">
<p class="eyebrow"><span class="dot c-pink" aria-hidden="true"></span>Who delivers the training</p>
<h2 id="tr-h">Meet your trainers</h2>
<div class="trainer-grid">{trainers}</div>
</section>'''

# ---- 5. the online course -------------------------------------------------------------------------------
course = f'''<section class="tt-course wrap" id="online-course" aria-labelledby="co-h"><div class="course-card">
<div class="course-media">{pic('dance-video', 'An imoves dance demonstration video playing on screen', 900, 564, 'course-img')}<p class="ws-standin">{ph(DRIVE)}</p></div>
<div class="course-body">
  <p class="eyebrow"><span class="dot c-blue" aria-hidden="true"></span>Online course, purchased separately</p>
  <h2 id="co-h">Primary Dance Online CPD Course</h2>
  <p class="course-lead">Develop your knowledge and confidence in teaching primary dance, at your own pace.</p>
  <p>Our structured online dance course helps teachers understand the fundamentals of primary dance, from musicality and movement principles to creative choreography, progression and effective teaching methods.</p>
  <p>Designed specifically for primary school teachers, no previous dance experience is needed.</p>
  <p><a class="btn btn-secondary" href="{COURSE}">Explore the Primary Dance CPD course</a></p>
</div></div></section>'''

# ---- 6. professional development beyond the workshop -------------------------------------------------------
STEPS = [('Learn', 'purple'), ('Prepare', 'orange'), ('Teach', 'pink'), ('Review', 'blue')]
steps = ''.join(f'<li>{S.num(i, c)}<strong>{esc(t)}</strong></li>' for i, (t, c) in enumerate(STEPS, 1))
beyond = S.band('peach', f'''
<div class="by-grid">
  <div class="by-copy">
    <p class="eyebrow"><span class="dot c-purple" aria-hidden="true"></span>Included in your subscription</p>
    <h2 id="by-h">Professional development beyond the workshop</h2>
    <p class="by-big">We can’t train every member of staff for every moment. We can support them in every moment.</p>
    <p>Formal CPD is a valuable way to develop teachers’ knowledge, skills and confidence. But teachers also need support when they’re back in the classroom, putting that knowledge into practice.</p>
    <p>That’s why imoves builds professional learning and practical teaching guidance directly into its programmes.</p>
    <ol class="by-steps" aria-label="Learn, prepare, teach, review">{steps}</ol>
    <p>Through short CPD videos, clear lesson structures, demonstrations and practical guidance, teachers can continue developing their skills and confidence through the process of teaching itself.</p>
    <p>Teachers can access this support whether or not they have attended a formal CPD session.</p>
    <p><a class="more" href="{S.PRICING}">See what’s included in each subscription →</a></p>
  </div>
  <div class="by-visual">{pic('resources-devices', 'imoves teaching resources on a computer, tablet and phone', 1000, 991, 'by-img', ext='png')}</div>
</div>''', cls='tt-beyond', id='beyond', label='Professional development beyond the workshop')

# ---- 7. the knowledge behind the confidence (tabs kept from P0.59) ------------------------------------------
STEP_C = [('purple', 1), ('orange', 2), ('pink', 3)]
TABS = [
    ('dance', 'Dance: finding the beat', [
        ('The worry', '“I have two left feet.” Many teachers fear they can’t hear the beat, or that they’ll have to perform in front of their class.'),
        ('What teachers learn', 'How dance music is built: a steady beat counted in eights, with ‘the 1’ starting each phrase. Four eights make a 32-count phrase, the frame for a whole dance. Then the six movement principles children use to create.'),
        ('How it works in the lesson', 'Purpose-made music makes the beat and ‘the 1’ easy to hear. Professional dancers model the moves, so the teacher can watch, guide and help children create and perform.')],
     'The teacher guides the learning. The children do the dancing.'),
    ('school', 'Whole school: the right movement for the moment', [
        ('The worry', '“There just isn’t time to fit anything else in.”'),
        ('What staff learn', 'To treat movement as a tool with a purpose (to learn, focus, regulate or build a skill) and match it to the moment, from a two-minute reset to a full active lesson.'),
        ('How it works in school', 'PE leads and champions help colleagues answer one practical question: “What can I do now?” Ready-to-use activities mean any member of staff can act straight away.')],
     'Movement is a tool, not another task to fit in.')]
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
                f'<figcaption>From our dance training: four blocks of eight counts make a 32-count phrase. <span class="phone-only">The circled count is ‘the 1’, where every phrase starts.</span></figcaption></figure>'
                f'<p class="princ"><strong>Six movement principles:</strong>{"".join(f"<span>{esc(p)}</span>" for p in PRINCIPLES)}</p>')
now = ''.join(f'<li><strong>{esc(k)}</strong>{"".join(f"<span>{esc(v)}</span>" for v in vs)}</li>' for k, vs in NOW)
school_visual = (f'<div class="now"><p class="now-q">“What can I do now?”</p><p>The practical question every member of staff asks. We help them answer it.</p><ul>{now}</ul></div>'
                 f'{pic("staff-joining-in", "School staff joining in during an imoves whole-school training session", cls="now-img")}')
tabs, panels = [], []
for i, (k, label, stps, phil) in enumerate(TABS):
    sel = i == 0
    tabs.append(f'<button type="button" role="tab" class="k-tab" id="kt-{k}" aria-controls="kp-{k}" aria-selected="{str(sel).lower()}"'
                f'{"" if sel else " tabindex=\"-1\""}>{esc(label)}</button>')
    st = ''.join(f'<li>{S.num(n, c)}<span><strong>{esc(t)}</strong>{esc(d)}</span></li>' for (t, d), (c, n) in zip(stps, STEP_C))
    panels.append(f'<div role="tabpanel" class="k-panel" id="kp-{k}" aria-labelledby="kt-{k}"{"" if sel else " hidden"}>'
                  f'<div class="k-visual">{dance_visual if k == "dance" else school_visual}</div>'
                  f'<div class="k-text"><ol class="k-steps">{st}</ol><p class="phil">{esc(phil)}</p></div></div>')
inside = f'''<section class="tt-inside" id="inside" aria-labelledby="in-h"><div class="wrap">
<div class="in-head"><div><p class="eyebrow"><span class="dot c-pink" aria-hidden="true"></span>Inside our training</p>
<h2 id="in-h">The knowledge behind the confidence</h2></div>
<div class="k-tabs" role="tablist" aria-label="Teaching examples">{"".join(tabs)}</div></div>
{"".join(panels)}
</div></section>'''

# ---- 8. teacher feedback ------------------------------------------------------------------------------------
QUOTES = [('“A fantastic, engaging and inspirational Dance Workshop!”', 'Alex Young', 'PE Lead', 'pink25'),
          ('“All teachers agreed it was the best PE CPD we’ve ever had.”', 'Mr Rodgers', 'PE Lead, Sheffield', 'peach'),
          ('“This has increased my confidence as a primary dance teacher and provided me with practical strategies that I can apply directly in my classroom.”',
           'Nithya N', 'Trustpilot, September 2026', 'blue25')]
quotes = ''.join(f'<figure class="fq bg-{bg}"><blockquote><p>{esc(q)}</p></blockquote><figcaption><strong>{esc(n)}</strong>, {esc(r)}</figcaption></figure>'
                 for q, n, r, bg in QUOTES)
PHOTOS = [('champions-practising', 'Teachers practising a routine together at an imoves workshop'),
          ('workshop-practising', 'Teachers practising movements at an imoves dance workshop'),
          ('staff-joining-in', 'School staff joining in during an imoves training session')]
photos = ''.join(f'<li>{pic(n, a, cls="fb-photo")}</li>' for n, a in PHOTOS)
feedback = f'''<section class="tt-feedback wrap" id="feedback" aria-labelledby="fb-h">
<h2 id="fb-h">What teachers say about our training</h2>
<div class="fb-grid2">
  <figure class="burns"><span class="burns-mark" aria-hidden="true">“</span>
    <blockquote><p>The staff and I thoroughly enjoyed the twilight session you delivered Tuesday evening.</p></blockquote>
    <p><strong>What happened next:</strong> she ran a lunchtime dance session with pupils, who loved it.</p>
    <figcaption><strong>Miss Burns</strong>, PE Co-ordinator</figcaption></figure>
  <div class="fq-list">{quotes}</div>
</div>
<ul class="fb-photos">{photos}</ul>
</section>'''

# ---- 9. discuss your training requirements: the shared final band --------------------------------------------
final = S.final_band('Discuss your training requirements',
                     'Tell us about your school or event, who the training is for and what you’d like staff to feel confident doing. We’ll suggest the right workshop and format.',
                     [S.btn_trial(f'Email {EMAIL}', href=f'mailto:{EMAIL}'), S.btn_demo('Book a call with Imogen', on_dark=True)],
                     visual=pic('whole-staff', 'A whole staff team moving together during an imoves training day', cls='fb-img'),
                     note=f'Training across several schools? <a href="/mats/">Working across schools</a> · Want to learn online? <a href="#online-course">The Primary Dance CPD course</a>',
                     label='Discuss your training requirements', id='enquire')

body = hero + workshops + fit + meet + course + beyond + inside + feedback + final
headx = META + LD + f'<link rel="stylesheet" href="{S.bust(f"/{SLUG}/training.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=headx, footer_joined=True,
                                              extra_end=S.trial_bar(None, ENQ, button='Enquire about a workshop')
                                              + f'<script src="{S.bust(f"/{SLUG}/training.js")}" defer></script>'))
print('wrote', os.path.relpath(OUT, HERE))
