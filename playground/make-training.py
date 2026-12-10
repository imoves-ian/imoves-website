#!/usr/bin/env python3
"""Build the Teacher Training page in the Playground: /cpd-for-primary-school-teachers/.

    python3 playground/make-training.py

P0.74 (9 Dec 2026): rebuilt to Ian's CPD review ("imoves CPD website review for Ian", 9 Dec). The page
now leads with the formal, practical CPD offer and keeps the wider philosophy as the differentiator.
Three distinct offers, never blurred:
  - practical CPD workshops, face to face (the core offer), delivered by Imogen and Ryan;
  - the Primary Dance CPD course, online, purchased separately;
  - professional development beyond the workshop, built into the subscriptions.

P0.85 (10 Dec, Imogen's brief): the teaching-approaches section has four tabs (Dance, PE, Active everywhere,
Wellbeing), each a flow diagram in HTML beside the teacher-facing explanation; the feedback section is
"Taking confidence back into the classroom", with the teachers' film (Ian, 10 Dec).
P0.79 (9 Dec, Ian): the six movement principles on one line under their label; the small hero photo moves to the bottom-left so it no longer covers a face.
P0.78 (9 Dec, Ian): one hero button; the subscription section is about the online CPD in every subscription.
P0.77 (9 Dec, Ian): hero line without "and school leaders"; Ian's online course picture; the Dance workshop photo approved; no links under the final band's buttons.
P0.76 (9 Dec, Ian): shorter hero copy; four workshops (Pilates removed), four across, one enquiry button under
them; Ian's photos for PE (IMG_0299) and Active School (Fenstanton), the old Active School photo now on
Wellbeing; no guide link on the card; Ryan's new photo; the two statements on two lines each; the "What can
I do now?" card on its own, one line per question.

Nine sections: hero; four workshops; training that fits your school or event; meet your trainers; the
online course; professional development beyond the workshop; the knowledge behind the confidence (the two
teaching-example tabs, kept); teacher feedback; discuss your training requirements (support@imoves.com
and Book a call with Imogen, the shared final band). Copy is the review's, word for word, except:
workshop titles in sentence case (brand rule) and Imogen as "Founder" (Ian, 2 Dec), not "Co-founder".

Pictures: the review's photos are on Ian's Google Drive, which this session can't reach. Until he
attaches them, the closest photos already on the page stand in, each marked by a placeholder caption.
Ryan's photo is the one Ian supplied on 9 Dec; Imogen's stays the 222px one until a larger round photo arrives.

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
    <p class="lede">Hands-on training that helps teachers teach PE, dance and wellbeing with confidence.</p>
    <p class="lede-2">Led by Imogen Buxton-Pickles and Ryan Smith, for INSET days, PE conferences, cluster meetings and subject leader training.</p>
    <div class="btn-row" id="hero-cta">{S.btn_trial('Enquire about a workshop', href=ENQ)}</div>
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
     'dance-workshop', 'Teachers dancing together at an imoves dance workshop', 800, 450, 'pink', False, ''),
    ('Teaching primary PE with confidence',
     'Helping teachers and PE leads deliver an inclusive, progressive, child-centred PE curriculum that engages and challenges every child.',
     ['Developing children’s movement competence.', 'Teaching rules, strategies and tactics.', 'Planning, delivering and assessing PE.',
      'Developing children’s physical, personal and social skills.'],
     'pe-workshop-balloons', 'Teachers jumping and catching balls and balloons at an imoves PE workshop', 1000, 750, 'orange', False, ''),
    ('Creating a truly active school',
     'Helping schools make physical activity part of everyday school life in a way that supports teachers, rather than adding to their workload.',
     ['Understanding how movement supports learning and wellbeing.', 'Choosing the right movement for the right moment.',
      'Embedding active learning and movement breaks.', 'Creating opportunities for active play.',
      'Seven practical teaching methods staff can use straight away.'],
     'fenstanton-playground', 'Children playing a hoop game together in a circle on the school playground', 1000, 750, 'purple', False, ''),
    ('Supporting children’s mental health and wellbeing',
     'Practical activities and teaching approaches that help school staff support children’s emotional, social and physical wellbeing.',
     ['Developing children’s confidence and resilience.', 'Building positive relationships and healthy friendships.',
      'Helping children understand and manage their emotions.', 'Encouraging healthy lifestyle habits.', 'Supporting PSHE and RSHE teaching.'],
     'whole-staff', 'A whole staff team moving together during imoves whole-school wellbeing training', 800, 450, 'blue', False, ''),
]

cards = ''
for i, (t, line, outs, img, alt, w, h, c, standin, extra) in enumerate(WORKSHOPS, 1):
    media = pic(img, alt, w, h, 'ws-img') if img else f'<div class="ws-img ws-noimg" role="img" aria-label="Photo to add">{ph(DRIVE)}</div>'
    note = f'<p class="ws-standin">{ph(DRIVE)}</p>' if standin and img else ''
    cards += (f'<article class="ws c-{c}" id="workshop-{i}"><div class="ws-media">{media}{note}</div><div class="ws-body">'
              f'<h3>{esc(t)}</h3><p>{esc(line)}</p><p class="ws-k">Staff will learn</p>'
              f'<ul class="ws-outs">{"".join(f"<li>{esc(o)}</li>" for o in outs)}</ul></div></article>')
workshops = f'''<section class="tt-workshops wrap" id="workshops" aria-labelledby="ws-h">
<p class="eyebrow"><span class="dot c-orange" aria-hidden="true"></span>Face-to-face CPD</p>
<h2 id="ws-h">Our practical CPD workshops</h2>
<p class="intro">Four hands-on workshops, each delivered in person by our trainers. Staff learn by doing, and leave with ideas they can use straight away.</p>
<div class="ws-grid">{cards}</div>
<p class="ws-one">{S.btn_trial('Enquire about a workshop', href=ENQ)}</p>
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
     'With over 20 years of experience supporting primary dance education, Imogen specialises in helping non-specialist teachers develop their understanding of musicality, creative movement and effective teaching approaches, making dance accessible to every teacher and child.', 222, 222, 'jpg'),
    ('ryan-circle', 'Ryan Smith', 'Primary educator and PE specialist',
     'Experienced primary educator, former deputy headteacher, PE specialist and BBC Live Lessons presenter, Ryan brings first-hand experience of the challenges facing primary teachers and school leaders, with a focus on inclusive PE, increasing children’s physical activity and embedding practical approaches across the school day.', 400, 400, 'png')]
trainers = ''.join(f'<article class="trainer">{pic(k, n, w, h, "trainer-img" + (" ringed" if ext == "png" else ""), ext=ext)}<div><h3>{esc(n)}</h3><p class="trainer-role">{esc(r)}</p><p>{esc(b)}</p></div></article>'
                   for k, n, r, b, w, h, ext in TRAINERS)
meet = f'''<section class="tt-trainers wrap" id="trainers" aria-labelledby="tr-h">
<p class="eyebrow"><span class="dot c-pink" aria-hidden="true"></span>Who delivers the training</p>
<h2 id="tr-h">Meet your trainers</h2>
<div class="trainer-grid">{trainers}</div>
</section>'''

# ---- 5. the online course -------------------------------------------------------------------------------
course = f'''<section class="tt-course wrap" id="online-course" aria-labelledby="co-h"><div class="course-card">
<div class="course-media">{pic('online-dance-course', 'The imoves Primary Dance online course: lesson videos, course chapters, a lesson plan template and the teacher’s guide on laptop, screen and tablet', 900, 900, 'course-img')}</div>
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
    <p class="eyebrow"><span class="dot c-purple" aria-hidden="true"></span>Online training</p>
    <h2 id="by-h">Online CPD in every subscription</h2>
    <p class="by-big"><span>We can’t train every member of staff for every moment.</span><span>We can support them in every moment.</span></p>
    <p>Every imoves subscription includes online CPD for every teacher in your school: short CPD videos and practical teaching guidance that sit beside the lessons, ready whenever staff need them.</p>
    <ol class="by-steps" aria-label="Learn, prepare, teach, review">{steps}</ol>
    <p>Teachers learn at their own pace, then prepare, teach and review with clear lesson structures and demonstrations, building their skills and confidence through teaching itself.</p>
    <p>No workshop needed: the online CPD is there from day one of your subscription.</p>
    <p><a class="more" href="{S.PRICING}">See what’s included in each subscription →</a></p>
  </div>
  <div class="by-visual">{pic('resources-devices', 'imoves teaching resources on a computer, tablet and phone', 1000, 991, 'by-img', ext='png')}</div>
</div>''', cls='tt-beyond', id='online-cpd', label='Online CPD in every subscription')

# ---- 7. the teaching approaches behind our training: four tabs (Imogen's brief, 10 Dec) ---------------------
# Each tab: a flow diagram in HTML on the left (the brief's concept, drawn with the site's colours), and the
# teacher-facing explanation on the right. Copy is the brief's, word for word, except tab label case.
TABS = [
    ('dance', 'Dance', 'pink',
     [('Musicality', 'Beat • Phrase • Musical structure'),
      ('Actions: six movement principles', 'Travel • Turn • Jump • Stillness • Level • Gesture'),
      ('Develop the Actions', 'Dynamics • Space • Relationships'),
      ('Creative dance', 'Create • Develop • Express • Perform')],
     'How can I teach great dance lessons when I’m not a dancer?',
     'You don’t need to be a dancer to teach engaging, creative dance lessons. Understand music, movement and how to bring them together.',
     ['Work effectively with the beat and phrase of the music.',
      'Use the six movement principles (Actions) to create and develop movement sequences and performances.',
      'Develop Actions using Dynamics, Space and Relationships to express ideas and tell stories through dance.'],
     'Combine music, a theme and the elements of dance to help children explore movement, develop choreography and create meaningful performances.',
     ['The teacher guides the learning.', 'The children do the dancing.']),
    ('pe', 'PE', 'orange',
     [('The whole child', 'At the heart of PE'),
      ('Physical learning', 'Movement competence • Skills'),
      ('Personal learning', 'Confidence • Resilience • Cooperation'),
      ('Physical literacy', 'Confidence • Joy in movement and sport')],
     'How can I deliver high-quality PE that develops every child?',
     'The holistic, whole-child approach is at the heart of imoves PE. We build personal learning objectives around physical skills to develop physical literacy, confidence and joy in physical activity and sport.',
     ['Develop physical skills alongside personal learning objectives.',
      'Adapt activities to engage, support and challenge children of different abilities.',
      'Support non-specialist teachers to deliver engaging, high-quality PE lessons.'],
     'For example, a paired throwing and catching activity can develop movement competence while children practise communication, encouragement and perseverance. Make both the physical and personal learning objectives explicit.',
     ['Developing physical skills.', 'Developing the whole child.', 'Inspiring a love of movement.']),
    ('active', 'Active everywhere', 'purple',
     [('What does my class need?', 'Choose the purpose'),
      ('Energise / Settle / Refocus', 'Short movement breaks'),
      ('Practise learning', 'Active maths, English and other subjects'),
      ('Use the moments already there', 'Classroom • Transitions • Play')],
     'How can I get children moving without losing teaching time?',
     'Movement can help teachers achieve what they are already trying to do, without having to find extra time in the school day.',
     ['Choose the right movement for the right moment: energise, settle, refocus or practise learning.',
      'Use movement breaks, active learning, transitions and active play in the moments already there.',
      'Help staff across the school use movement with a clear purpose.'],
     'After lunch, use a short settling activity before teaching; when practising multiplication, use movement to rehearse number facts. Choose an activity that supports the learning or classroom need.',
     ['Movement is a teaching tool, not another task to fit in.']),
    ('wellbeing', 'Wellbeing', 'blue',
     [('Emotional wellbeing', 'Recognise feelings • Manage emotions'),
      ('Social wellbeing', 'Friendships • Cooperation'),
      ('Physical wellbeing', 'Movement • Healthy habits'),
      ('Everyday practice', 'Notice • Move • Reflect')],
     'How can I help children manage their emotions and build confidence?',
     'Support children’s emotional, social and physical wellbeing through practical activities that fit everyday primary school life.',
     ['Help children recognise emotions and develop self-regulation skills.',
      'Build confidence, resilience and positive relationships.',
      'Explore movement, breathing and reflection as practical tools for wellbeing.'],
     'For example, guide children through a short breathing and gentle movement activity, then invite them to notice how they feel. Explore cooperative activities that build positive friendships.',
     ['Give children practical tools to support their own wellbeing.']),
]
tabs, panels = [], []
for i, (k, label, colour, flow, q, intro, learn, practice, line) in enumerate(TABS):
    sel = i == 0
    tabs.append(f'<button type="button" role="tab" class="k-tab" id="kt-{k}" aria-controls="kp-{k}" aria-selected="{str(sel).lower()}"'
                f'{"" if sel else " tabindex=\"-1\""}>{esc(label)}</button>')
    steps = ''.join(f'<li class="fl-step{" fl-top" if j == 0 else ""}"><strong>{esc(t)}</strong><span>{esc(d)}</span></li>' for j, (t, d) in enumerate(flow))
    visual = f'<ol class="flow c-{colour}" aria-label="{esc(label)}: how the learning builds">{steps}</ol>'
    panels.append(f'<div role="tabpanel" class="k-panel" id="kp-{k}" aria-labelledby="kt-{k}"{"" if sel else " hidden"}>'
                  f'<div class="k-visual">{visual}</div>'
                  f'<div class="k-text"><h3>{esc(q)}</h3><p>{esc(intro)}</p>'
                  f'<h4>What you’ll learn</h4><ul class="k-learn">{"".join(f"<li>{esc(x)}</li>" for x in learn)}</ul>'
                  f'<h4>Putting it into practice</h4><p>{esc(practice)}</p>'
                  f'<p class="phil">{"".join(f"<span>{esc(x)}</span>" for x in line)}</p></div></div>')
inside = f'''<section class="tt-inside" id="inside" aria-labelledby="in-h"><div class="wrap">
<div class="in-head"><p class="eyebrow"><span class="dot c-pink" aria-hidden="true"></span>Inside our training</p>
<h2 id="in-h">Practical training. Meaningful learning.</h2>
<p class="intro">Discover the teaching approaches behind our training and how they can help you make a real difference in your lessons.</p></div>
<div class="k-tabs" role="tablist" aria-label="Teaching approaches">{"".join(tabs)}</div>
{"".join(panels)}
</div></section>'''

# ---- 8. taking confidence back into the classroom: the teachers' film, then the quotes ----------------------
# The film is self-hosted on the Playground (720p, under 25 MiB) until it is on Cloudflare Stream; then it
# moves to S.video() like every other film on the site. No captions yet.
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
film = (f'<figure class="fb-film"><video controls preload="none" playsinline width="1280" height="720" '
        f'poster="{IMG}teacher-testimonials-pe.jpg" aria-label="Video: teachers talk about imoves PE">'
        f'<source src="/{SLUG}/video/teacher-testimonials-pe.mp4" type="video/mp4"></video>'
        f'<figcaption>Teachers from Madley Brook and Devonshire Road primary schools · 1 min 50 sec</figcaption></figure>')
feedback = f'''<section class="tt-feedback wrap" id="feedback" aria-labelledby="fb-h">
<h2 id="fb-h">Taking confidence back into the classroom</h2>
<div class="fb-grid2">
  {film}
  <figure class="burns"><span class="burns-mark" aria-hidden="true">“</span>
    <blockquote><p>The staff and I thoroughly enjoyed the twilight session you delivered Tuesday evening.</p></blockquote>
    <p><strong>What happened next:</strong> she ran a lunchtime dance session with pupils, who loved it.</p>
    <figcaption><strong>Miss Burns</strong>, PE Co-ordinator</figcaption></figure>
</div>
<div class="fq-list">{quotes}</div>
<ul class="fb-photos">{photos}</ul>
</section>'''

# ---- 9. discuss your training requirements: the shared final band --------------------------------------------
final = S.final_band('Discuss your training requirements',
                     'Tell us about your school or event, who the training is for and what you’d like staff to feel confident doing. We’ll suggest the right workshop and format.',
                     [S.btn_trial(f'Email {EMAIL}', href=f'mailto:{EMAIL}'), S.btn_demo('Book a call with Imogen', on_dark=True)],
                     visual=pic('whole-staff', 'A whole staff team moving together during an imoves training day', cls='fb-img'),
                     label='Discuss your training requirements', id='enquire')

body = hero + workshops + fit + meet + course + beyond + inside + feedback + final
headx = META + LD + f'<link rel="stylesheet" href="{S.bust(f"/{SLUG}/training.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=headx, footer_joined=True,
                                              extra_end=S.trial_bar(None, ENQ, button='Enquire about a workshop')
                                              + f'<script src="{S.bust(f"/{SLUG}/training.js")}" defer></script>'))
print('wrote', os.path.relpath(OUT, HERE))
