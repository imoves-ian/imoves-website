#!/usr/bin/env python3
"""The proposed final Knowledge Hub: every page, its area, its editorial decision and what it is built from.

P0.102 (11 Dec 2026), Ian's brief "Build the complete proposed final hub". One list, used by both
make-kh-hub.py (which builds the pages) and make-knowledge-hub.py (which lists them on the landing page),
so the landing page and the pages can't disagree.

Decisions follow the Knowledge Hub review (11 Dec 2026: main audit, search evidence of round 2, pilot drafts):
  retain        kept as it is apart from hub presentation (breadcrumb, related questions, one next step)
  improve       the existing page, with a new short answer, key points and tidier presentation
  consolidate   the existing page plus the useful material of pages that answer the same question;
                those pages are proposed for a redirect later (nothing is redirected now)
  review        kept in the preview but undecided: flagged for Ian
Every claim the review found unsupported, and every Group B item, stays visible but highlighted, with
its review marker. Nothing here is approved for publication.

Each page: path, area, decision, h1, crumb, answer (HTML), points (key points), sections (extra written
sections: [(h2, html)]), main (dict: how the existing page's own material is shown), absorb (pages
consolidated into it), downloads, related, package, next (heading, body), review (code, text), flags
(regex, code) for claims to highlight, changed (what the preview changes), from_ (source page IDs).
"""

P = lambda s: f'<p>{s}</p>'
def UL(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

# Review codes used on more than one page --------------------------------------------------------
PROV = ('Provisional', 'The short answer, key points and headings are new, written for this preview from the existing page '
        'and the approved Knowledge Centre. Not yet reviewed by imoves.')
B1 = ('B1', 'Safeguarding (Group B, not approved): the safeguarding reminder is Ian’s wording from the approved PSHE and '
      'Wellbeing document (section 7.6). It must be checked by a suitably qualified person before publication.')
B2 = ('B2', '“7 Ofsted gold stars” (Group B, not approved): Ofsted awards no stars. Highlighted where it appears; proposed for removal.')
B3 = ('B3', '“Bigger brain”, “flushes toxins” and hormone mechanisms (Group B, not approved): not supported by the approved '
      'Active Learning evidence wording (section 10.5). Highlighted; proposed for replacement with the approved wording.')
B4 = ('B4', 'Monster Mash terms (Group B, not approved): older principle names, “phrase of 8 counts” and “slow” beat (COR-025).')
ADD_YEAR = ('Evidence', '“Additional year” of attainment and similar figures are not used by the approved Knowledge Centre '
            '(EV-011, COR-028). Highlighted; needs replacing or removing.')
A30 = ('Active 30', 'A daily-activity target that differs from the agreed Active 30 wording (Knowledge Centre, Active School 2.5). '
       'Highlighted; proposed for the agreed wording.')
OLDNAMES = ('Dance names', 'Older names for the six principles (COR-019). The approved names are Travel, Turn, Jump, Stillness, Level, Gesture.')
CANON = ('Canon', '“Cannon” should read “canon” (COR-023).')
GENDER = ('Gendered framing', 'Gendered remarks (for example about boys and dance) are open decision D8 in the approved Dance document.')
VIDEO = ('Video', 'The video is kept unchanged. Its wording has not been checked against the approved Knowledge Centre.')
STATS = ('Statistics', 'Pandemic-era or untraced statistics (as COR-039). Highlighted; need a current source or removal.')
CLINICAL = ('Clinical wording', 'Wording that suggests a clinical outcome (for example “manage anxiety”) is to be reviewed in context (COR-046, PSHE and Wellbeing 5.3).')

AREA_ORDER = ['teaching-pe', 'leading-pe', 'dance', 'active-classrooms', 'active-schools', 'wellbeing']

SAFEGUARDING = ('<p><strong>Safeguarding reminder</strong></p>'
                '<p>Some PSHE and Wellbeing activities may encourage children to share personal feelings or experiences.</p>'
                '<p>Teachers should follow their school’s safeguarding policy and established procedures at all times, including where a '
                'child shares information that raises a concern. Refer any safeguarding concerns to the school’s Designated Safeguarding '
                'Lead (DSL) in accordance with that policy.</p>'
                '<p>imoves provides educational resources and does not replace the school’s safeguarding arrangements.</p>')

BOUNDARY = ('These activities help children notice, name and manage everyday feelings. They are not a treatment for mental health '
            'conditions. If you are worried about a child, follow your school’s policies and speak to your Designated Safeguarding Lead '
            'or the colleague who leads on mental health.')

PAGES = [
# =====================================================================================================
# TEACHING PE
# =====================================================================================================
dict(path='teacher-knowledge-hub/what-is-physical-literacy', area='teaching-pe', decision='new', built='article', from_=['New (P0.106)'],
     h1='What is physical literacy, and why should it be at the heart of primary PE?',
     summary='What physical literacy means, how it differs from fundamental movement skills, and why practice, confidence and enjoyment matter.'),

dict(path='gymnastics-for-primary-schools', area='teaching-pe', decision='improve', built='pilot', from_=['R11'],
     h1='Gymnastics for primary schools: how to plan and teach a great lesson', feature=True,
     summary='Four guiding principles and a seven-step approach, from warm-up to simple assessment, for teachers who aren’t gymnasts.'),

dict(path='how-can-i-build-my-confidence-in-teaching-physical-education', area='teaching-pe', decision='improve', from_=['P5'],
     h1='How can I feel more confident teaching PE?', crumb='Confidence in teaching PE',
     answer=P('Most primary PE is taught by class teachers, not PE specialists, so feeling unsure is normal. Confidence comes from a simple, '
              'well-planned lesson, knowing what to look for, and giving every child plenty of practice. You don’t need to be sporty to teach good PE.'),
     points=['<strong>Start simple.</strong> Begin each unit with skills every child can do, then add challenge.',
             '<strong>Plenty of practice.</strong> Children improve by doing: keep explanations short and activity time long.',
             '<strong>Small is beautiful.</strong> Small groups mean more turns, more success and fewer children waiting.',
             '<strong>Fun, fun, fun.</strong> Enjoyment keeps children (and you) coming back.',
             '<strong>Prepare to teach.</strong> Before a unit, read the key vocabulary, the knowledge organiser and the learning journey, and watch any demonstration videos.',
             '<strong>Assess lightly.</strong> The right questions in each lesson, with a short check at the start and end of a unit, is enough.'],
     main=dict(heading='The free guide and webinar'),
     review=[PROV, ('TP1', 'The download linked on the live page appears to be the PE Curriculum Builder, not a confidence guide. Confirm which guide this page should offer.'), VIDEO],
     changed=['A written answer added: the live page has 148 words and relies on the video.',
              'Key points taken from the approved Holistic PE document (section 9, supporting non-specialist teachers).'],
     related=[('Gymnastics for primary schools', '/gymnastics-for-primary-schools/'),
              ('How can I use Pilates with my class?', '/how-can-i-use-pilates-with-my-primary-school-class/'),
              ('What should I look for in a PE scheme of work?', '/teacher-knowledge-hub/pe-scheme-of-work/'),
              ('I’m new to the role of PE lead: where do I start?', '/getting-started-as-a-pe-lead/')],
     package='pe', next=('Lessons that show you what to teach', 'imoves PE gives you lesson plans with coaching points, key questions and short videos for every unit, written for specialists and non-specialists alike.')),

dict(path='how-can-i-use-pilates-with-my-primary-school-class', area='teaching-pe', decision='consolidate', from_=['L5', 'L1', 'L2', 'L3'],
     h1='How can I use Pilates with my primary school class?', crumb='Pilates', feature=False,
     summary='Core strength, moving the spine and physical literacy: simple Pilates for PE and the classroom.',
     answer=P('Pilates is a set of controlled movements that build core strength, posture, balance and coordination. With children it works '
              'well as a short classroom session or as part of PE, and you don’t need any experience to start: simple exercises, done often, '
              'with you joining in.'),
     points=['<strong>Core strength:</strong> The muscles that support the trunk, spine and shoulders, not a six-pack. Fidgeting and finding it hard to sit up for long can be signs it needs work.',
             '<strong>Move the spine.</strong> Long periods of sitting hold the spine in one position; Pilates moves it in every direction.',
             '<strong>Build up in levels.</strong> Exercises such as the Hundred have easier and harder versions, so every child can take part.',
             '<strong>Join in.</strong> Doing the exercises with the class helps you teach them and feel the benefit yourself.'],
     main=dict(heading='The Pilates workshop: full transcript', transcript=True),
     absorb=[dict(src='how-can-i-build-core-strength-for-my-primary-school-children', heading='Core strength (video and transcript)'),
             dict(src='how-can-i-develop-more-flexibility-with-my-primary-school-children', heading='Moving the spine (video and transcript)'),
             dict(src='how-can-i-use-pilates-in-pe-for-my-primary-school-children', heading='Pilates in PE and physical literacy (video and transcript)')],
     flags=[(r'90 ?%', 'TP5'), (r"\bW[-'’ ]{0,2}sitting|'W'", 'TP6'), (r'zero and seven|0 (to|and) 7|age of seven', 'TP7'), (r'flood', 'TP5')],
     review=[PROV, ('TP5', '“90% of nutrition and stimulation to the brain comes from movement of the spine” and similar mechanisms: unsupported. Highlighted; proposed for removal.'),
             ('TP6', 'W-sitting health claim: needs a source or removal.'),
             ('TP7', 'The older IPLA definition and the “0 to 7 window” (COR-004, EV-007). The approved Holistic PE document uses the 2023 Physical Literacy Consensus Statement.'),
             VIDEO],
     changed=['One Pilates page: the workshop (L5) with the three short Pilates videos (L1 to L3) beneath it, each with its transcript.',
              'Short answer and key points added; the long transcript is folded away.'],
     related=[('How can I use mindfulness and calm moments with my class?', '/how-can-i-use-mindfulness-with-my-primary-school-children/'),
              ('How can I feel more confident teaching PE?', '/how-can-i-build-my-confidence-in-teaching-physical-education/'),
              ('Pilates CPD for your staff', '/teaching-pilates-to-primary-aged-children/'),
              ('Gymnastics for primary schools', '/gymnastics-for-primary-schools/')],
     package='pe', next=('Pilates lessons ready to teach', 'Pilates units with videos for each exercise are part of imoves PE.')),

dict(path='netball-knowledge-organiser', area='teaching-pe', decision='improve', from_=['R9'], resource=True,
     h1='Netball knowledge organiser: positions, key words and facts', crumb='Netball knowledge organiser',
     answer=P('A one-page summary of netball for Key Stage 2: the seven positions and what each one does, the key words children need, '
              'and a few facts. Print it for the wall or hand it out before a netball unit.'),
     main=dict(heading='What’s on the organiser'),
     downloads=[('Netball knowledge organiser', '/files/downloads/netball-knowledge-organiser.pdf', 'Printable PDF, one page.')],
     flags=[(r'\b1 ?m\b|1 metre', 'TP2'), (r'1963', 'TP3')],
     review=[('TP2', 'Marking distance: the page says 1m; the usual figure is 0.9 m (3 feet). Check the PDF too.'),
             ('TP3', '“First tournament 1963”: 1963 was the first World Championships.')],
     changed=['A heading (h1) and short introduction added; the live page has none.'],
     related=[('How can I feel more confident teaching PE?', '/how-can-i-build-my-confidence-in-teaching-physical-education/'),
              ('Gymnastics for primary schools', '/gymnastics-for-primary-schools/')],
     package='pe', next=('Knowledge organisers for every unit', 'imoves PE includes a knowledge organiser and vocabulary pyramid for each unit.')),

dict(path='girls-in-sport-are-we-doing-enough', area='teaching-pe', decision='review', from_=['X15'],
     h1='Girls in sport: are we doing enough?', crumb='Girls in sport',
     answer=P('Many girls fall out of love with sport and physical activity by their teens. This short opinion piece looks at why '
              '(confidence, pressure, feeling unsafe outdoors, PE that feels samey) and suggests changes primary schools can make.'),
     main=dict(heading='The article'),
     flags=[(r'recent study|study has found', 'TP4')],
     review=[('TP4', 'Undecided: keep as a Teaching PE article, rewrite, or leave out of the hub. The “recent study” is not named; the author is not shown.')],
     changed=['Brought into the hub preview from an unlinked page, so it can be judged in context.'],
     related=[('What should I look for in a PE scheme of work?', '/teacher-knowledge-hub/pe-scheme-of-work/'),
              ('How can I get more children active at breaktime?', '/structured-active-play/')],
     package='pe', next=('PE every child can enjoy', 'imoves PE is built around the whole child, with personal goals alongside physical skills.')),

# =====================================================================================================
# LEADING PE
# =====================================================================================================
dict(path='teacher-knowledge-hub/proposed-2028-primary-pe-curriculum', area='leading-pe', decision='new', built='article', from_=['New (P0.107)'],
     h1='The proposed 2028 primary PE curriculum: five things PE leads can start doing now',
     summary='What the draft national PE curriculum says, and five practical ways to strengthen progression, confidence and learning now.'),

dict(path='teacher-knowledge-hub/how-to-assess-primary-pe', area='leading-pe', decision='new', built='article', from_=['New (P0.109)'],
     h1='How do I assess progress in primary PE? A practical guide for teachers',
     summary='What to watch, when to judge and how to use it, without stopping the class or adding paperwork, with a worked Year 3 example.'),

dict(path='teacher-knowledge-hub/primary-pe-planning-guide', area='leading-pe', decision='improve', built='example', from_=['P7'],
     h1='Primary PE planning: how to plan a progressive curriculum', feature=True,
     summary='What a good PE plan includes, a sample year, and how to plan progression across the school.'),

dict(path='teacher-knowledge-hub/pe-scheme-of-work', area='leading-pe', decision='consolidate', from_=['P6', 'P1', 'P3', 'E5', 'X10', 'X17'],
     h1='How do I choose a primary PE scheme of work?', crumb='Choosing a PE scheme of work',
     answer=P('Choose a scheme that gives clear progression from EYFS to Year 6, builds the confidence of non-specialist teachers, includes '
              'every child, keeps assessment simple and develops the whole child, not just sport skills. Try a few lessons with real '
              'teachers before you buy.'),
     main=dict(heading='The full guide', article=True),
     cut=[r'PE and Sport Premium'],
     absorb=[dict(src='teacher-knowledge-hub/what-should-i-look-for-in-a-pe-programme', heading='What to look for: intent, implementation and impact'),
             dict(src='teacher-knowledge-hub/how-to-choose-the-right-pe-programme-for-your-primary-school', heading='Three approaches to avoid'),
             dict(src='how-to-choose-the-right-pe-programme-for-your-school', heading='The three-part video series'),
             dict(src='7-key-ingredients-for-selecting-the-right-pe-programme', heading='Seven key ingredients (video)'),
             dict(src='best-educational-resources-for-primary-schools', heading='Comparing resource providers')],
     flags=[(r'gold star', 'B2'), (r'afPE|AfPE|association for physical education', 'LP2'), (r'Ofstead|stratergie', 'LP3'),
            (r'comparison chart|leading players', 'LP8')],
     review=[B2, ('LP2', 'afPE accreditation: the date and scope are unconfirmed in the approved Holistic PE document. Confirm before publication.'),
             ('LP3', 'Misspelt Ofsted quotation in the “approaches to avoid” page; the quotation itself is unsourced.'),
             ('LP8', 'The comparison of five providers (X17) is out of date and names competitors. Proposed: leave it out.'),
             ('E5', 'The “seven key ingredients” exist only in the videos. Writing them into this page needs the video content confirmed.')],
     changed=['The strongest page (P6) is the pillar; five pages that answer the same buyer question are gathered beneath it, folded away.',
              'The question on using the PE and sport premium is left out (outdated funding content, P0.105).'],
     related=[('Primary PE planning guide', '/teacher-knowledge-hub/primary-pe-planning-guide/'),
              ('Curriculum Builder workbook', '/physical-education-curriculum-builder-workbook/'),
              ('What does Ofsted look for in primary PE?', '/teacher-knowledge-hub/choosing-an-ofsted-appropriate-pe-programme/')],
     package='pe', next=('See a whole year of PE', 'Explore the imoves PE scheme of work: 36 lessons a year for every year group, with progression and assessment built in.')),

dict(path='physical-education-curriculum-builder-workbook', area='leading-pe', decision='consolidate', from_=['R10', 'P4'], resource=True,
     h1='How do I build a whole-school PE curriculum?', crumb='Curriculum Builder workbook',
     answer=P('Start with a whole-school intent, turn it into an intent for each year group, plan units that meet it, share the plan with '
              'staff, then check its impact. The free Curriculum Builder workbook takes a PE lead through those five steps, with templates.'),
     points=['Step 1: create a whole-school intent', 'Step 2: write a year-group intent', 'Step 3: plan to meet your intent',
             'Step 4: share the curriculum plan with staff', 'Step 5: assess and measure the impact'],
     main=dict(heading='The workbook', article=True),
     absorb=[dict(src='teacher-knowledge-hub/how-do-i-build-my-pe-curriculum', heading='Building an effective PE curriculum (earlier guide)')],
     downloads=[('PE Curriculum Builder workbook', '/files/downloads-2023/pe-curriculum-builder.pdf', 'Printable PDF with the curriculum builder and curriculum map templates.')],
     flags=[(r'additional year', 'Evidence'), (r'15 minutes', 'Evidence'), (r'gold star', 'B2'), (r'non[- ]competitiveness', 'LP9')],
     review=[ADD_YEAR, B2, ('LP9', '“Non competitiveness” (COR-018): align with the approved position on competition.'),
             ('LP10', 'Search evidence: this URL earns the clicks (position 8), so it is kept and the older curriculum guide (P4) is gathered into it, the reverse of the first audit.')],
     changed=['Question-style heading and a short answer added (the live page has no h1).', 'The older curriculum guide (P4) folded in beneath.'],
     related=[('How do I choose a primary PE scheme of work?', '/teacher-knowledge-hub/pe-scheme-of-work/'),
              ('Primary PE planning guide', '/teacher-knowledge-hub/primary-pe-planning-guide/'),
              ('I’m new to the role of PE lead: where do I start?', '/getting-started-as-a-pe-lead/')],
     package='pe', next=('A curriculum ready to adapt', 'imoves PE includes suggested timetables, learning journeys and progression documents to build your plan on.')),

dict(path='getting-started-as-a-pe-lead', area='leading-pe', decision='improve', from_=['X9'],
     h1='I’m new to the role of PE lead: where do I start?', crumb='New PE lead',
     answer=P('Start by believing in what you already know as a primary teacher, then look closely at your school and its community. '
              'Decide what PE should look like for your children, audit staff confidence before you spend, and keep activities safe, '
              'open to everyone, active and relevant.'),
     points=['<strong>Set your vision:</strong> Define your own vision for PE in your school.', '<strong>Know your community:</strong> Get to know your school’s community and its needs.',
             '<strong>Share the role:</strong> One person for competitions, one for the curriculum.',
             '<strong>Audit first:</strong> Check staff confidence and needs before spending on PE.',
             '<strong>Use the SOAR principle:</strong> Safety, Openness, Activeness and Relevance.'],
     main=dict(heading='The conversation, summarised'),
     review=[PROV, VIDEO, ('LP11', 'The video is on Vimeo; the live page opens it in a pop-up. Confirm it should stay on Vimeo.')],
     changed=['Brought into the hub from an unlinked page.', 'Short answer and key points added from the existing summary.'],
     related=[('How do I build a whole-school PE curriculum?', '/physical-education-curriculum-builder-workbook/'),
              ('How do I choose a primary PE scheme of work?', '/teacher-knowledge-hub/pe-scheme-of-work/')],
     package='pe', next=('Support for PE leads', 'imoves PE includes PE lead and staff training decks, a staff audit and a governors’ report template.')),

dict(path='teacher-knowledge-hub/choosing-an-ofsted-appropriate-pe-programme', area='leading-pe', decision='review', from_=['P2'],
     h1='What does Ofsted look for in primary PE?', crumb='Ofsted and PE',
     answer=P('This page is due to be rewritten from Ofsted’s own publications, starting with its research review for PE (2022). Until then '
              'it holds imoves’ own checklist for primary PE planning, which is not an Ofsted list. ' ),
     main=dict(heading='The current checklist and video'),
     review=[('LP1', 'Undecided: rewrite from Ofsted’s PE research review and subject report, or fold the checklist into the scheme of work guide. Nothing here is grounded in Ofsted’s publications yet.'),
             ('LP12', 'The live SEO title says “Sports Day Ideas”; to correct when the page is rewritten.')],
     changed=['Kept in the preview and flagged rather than removed: a distinct question school leaders ask.'],
     related=[('How do I choose a primary PE scheme of work?', '/teacher-knowledge-hub/pe-scheme-of-work/'),
              ('Primary PE planning guide', '/teacher-knowledge-hub/primary-pe-planning-guide/')],
     package='pe', next=('A curriculum with progression built in', 'imoves PE sets out progression of physical and personal skills from EYFS to Year 6.')),

dict(path='where-did-our-pe-teachers-go', area='leading-pe', decision='review', from_=['E4'],
     h1='Where did our PE teachers go?', crumb='Fewer PE specialists',
     answer=P('An opinion piece on the fall in PE specialists and PE time since London 2012, and what it means for class teachers who now '
              'teach most primary PE.'),
     main=dict(heading='The article'),
     flags=[(r'7,000', 'LP7'), (r'41,000', 'LP7'), (r'one-third|one third', 'LP7'), (r'Rothmans', 'LP7')],
     review=[('LP7', 'Undecided: cite sources for “7,000 PE teachers”, “41,000 hours” and the activity figure, or retire the page. Informal tone.')],
     changed=['Kept in the preview and flagged.'],
     related=[('How can I feel more confident teaching PE?', '/how-can-i-build-my-confidence-in-teaching-physical-education/')],
     package='pe', next=('PE any teacher can deliver', 'imoves PE is written for non-specialists, with videos for every lesson.')),

# =====================================================================================================
# DANCE
# =====================================================================================================
dict(path='teacher-knowledge-hub/6-principles-of-dance', area='dance', decision='improve', built='pilot', from_=['D3'], feature=True, thumb='oqmwkzdt3u',
     h1='The six principles of dance: how to guide children to create their own dances',
     summary='Travel, Turn, Jump, Stillness, Level and Gesture: a five-minute video, the teacher’s role and a worked example.'),

dict(path='teacher-knowledge-hub/teaching-dance-in-primary-schools-guide', area='dance', decision='consolidate', from_=['D1', 'D6', 'X8'],
     h1='How do I teach dance in primary school?', crumb='Teaching dance',
     answer=P('You don’t need to be a dancer. Help children find the beat, give them the six principles (Travel, Turn, Jump, Stillness, '
              'Level and Gesture) as building blocks, and use simple methods to shape their ideas into a dance. Your role is to prompt, '
              'guide and then let go.'),
     points=['<a href="/teacher-knowledge-hub/teaching-beat-and-phrase/">Find the beat and phrase</a> so children move in time.',
             '<a href="/teacher-knowledge-hub/6-principles-of-dance/">Use the six principles</a> as the building blocks.',
             '<a href="/what-teaching-methods-can-i-use-to-teach-primary-school-dance/">Choose a teaching method</a> that suits the lesson.',
             '<a href="/how-to-teach-a-dance-style-versus-teaching-a-topic-using-dance/">Decide on a style or a topic</a>.',
             '<a href="/dance-terminology/">Learn a few key terms</a> such as unison, canon and motif.'],
     main=dict(heading='The full guide', article=True),
     absorb=[dict(src='how-can-i-start-teaching-dance-in-my-primary-school', heading='Starting to teach dance (video with Imogen)'),
             dict(src='how-can-i-engage-my-primary-school-class-in-dance', heading='Engaging the whole class (video)')],
     flags=[(r'learning style', 'DA1'), (r'add[- ]on', 'DA2'), (r'Travelling|Jumping and leaping|Balance and stillness|\bLevels\b', 'Dance names'),
            (r'cats and dogs|particularly with boys|\bboys\b', 'Gendered framing'), (r'cannon', 'Canon')],
     review=[PROV, ('DA1', '“Learning styles” are not supported (approved Dance document).'), ('DA2', 'Modelling labelled “Add on” (COR-027).'),
             OLDNAMES, GENDER, CANON, ('DA7', 'Pillar rewrite from the approved Dance document (progression, the four elements) not yet done: this preview keeps the live text.')],
     changed=['The two shorter “getting started” pages (D6, X8) are folded in beneath, with their videos.', 'A route map of the dance pages added at the top.'],
     related=[('The six principles of dance', '/teacher-knowledge-hub/6-principles-of-dance/'),
              ('How do I help children find the beat?', '/teacher-knowledge-hub/teaching-beat-and-phrase/'),
              ('Teaching dance as a non-specialist: the webinar', '/how-to-teach-primary-school-dance/')],
     package='dance', next=('Dance lessons ready to teach', 'imoves Dance has ready-to-teach lessons, music and video demonstrations for every year group.')),

dict(path='teacher-knowledge-hub/teaching-beat-and-phrase', area='dance', decision='improve', from_=['D2'],
     h1='How do I help children find the beat in music?', crumb='Beat and phrase',
     answer=P('Count the music in eights. Clap or step on the beat, group the counts into blocks of eight, and build blocks into a phrase. '
              'Once children can feel the beat, they can move in time, learn a routine and create their own choreography.'),
     main=dict(heading='The method, step by step', article=True),
     flags=[(r'most music', 'DA5')],
     review=[PROV, ('DA5', '“Most music has been created with these 32 count blocks” (COR-024): overstated.'), VIDEO],
     changed=['Short answer added; the “How imoves can help” block that broke up the steps moves to the end.'],
     related=[('The six principles of dance', '/teacher-knowledge-hub/6-principles-of-dance/'),
              ('What methods can I use to teach dance?', '/what-teaching-methods-can-i-use-to-teach-primary-school-dance/'),
              ('How do I teach dance in primary school?', '/teacher-knowledge-hub/teaching-dance-in-primary-schools-guide/')],
     package='dance', next=('Music that’s ready to count', 'Every imoves Dance lesson comes with music and counts, so you can start on the beat.')),

dict(path='what-teaching-methods-can-i-use-to-teach-primary-school-dance', area='dance', decision='improve', from_=['D4'],
     h1='What methods can I use to teach primary school dance?', crumb='Dance teaching methods',
     answer=P('Four methods cover most primary dance lessons: Adding On, Creative Freestyle, Structured Moves, and Pose and Transition. '
              'Formations then help children organise their dance in the space.'),
     main=dict(heading='The four methods: video and transcript', transcript=True),
     flags=[(r'cannon', 'Canon'), (r'\bboys\b|\bgirls\b', 'Gendered framing')],
     review=[PROV, CANON, GENDER, VIDEO],
     changed=['Short answer added; the transcript is folded away.'],
     related=[('How do I help children find the beat?', '/teacher-knowledge-hub/teaching-beat-and-phrase/'),
              ('What dance terms should I know?', '/dance-terminology/'),
              ('The six principles of dance', '/teacher-knowledge-hub/6-principles-of-dance/')],
     package='dance', next=('See the methods in action', 'imoves Dance lessons use these methods, with video demonstrations for each one.')),

dict(path='how-to-teach-a-dance-style-versus-teaching-a-topic-using-dance', area='dance', decision='improve', from_=['D5'],
     h1='Should I teach a dance style or a topic through dance?', crumb='Style or topic',
     answer=P('Both work. A dance style (jive, hip hop, the Charleston) teaches the moves and feel of that style; a topic dance (the Romans, '
              'the environment) uses movement to explore and remember learning from another subject. The same principles and methods apply to both.'),
     main=dict(heading='Video and transcript', transcript=True),
     flags=[(r'cannon', 'Canon')],
     review=[PROV, CANON, VIDEO, ('DA8', 'The live page describes imoves products more than the teaching difference; the new answer leads with the teaching.')],
     changed=['Short answer added that leads with the teaching distinction.'],
     related=[('What methods can I use to teach dance?', '/what-teaching-methods-can-i-use-to-teach-primary-school-dance/'),
              ('Monster Mash: a free Halloween dance lesson', '/resource-hub/primary-pe-and-dance-lesson-planning/monster-mash-primary-school-dance-lesson-plan/')],
     package='dance', next=('Styles and topics ready to teach', 'imoves Dance includes dance styles and cross-curricular topic dances for every year group.')),

dict(path='dance-terminology', area='dance', decision='improve', from_=['D7'],
     h1='What dance terms should I know?', crumb='Dance terminology',
     answer=P('A handful of terms help you shape a performance: <strong>unison</strong> (everyone moves together), <strong>canon</strong> '
              '(the same move one after another), <strong>matching</strong> and <strong>mirroring</strong> (copying a partner, the same or '
              'opposite way) and <strong>motif</strong> (a short movement idea that is repeated and developed).'),
     main=dict(heading='Video and transcript', transcript=True),
     flags=[(r'cannon', 'Canon')],
     review=[PROV, CANON, VIDEO],
     changed=['Short glossary answer added; the transcript is folded away.'],
     related=[('The six principles of dance', '/teacher-knowledge-hub/6-principles-of-dance/'),
              ('What methods can I use to teach dance?', '/what-teaching-methods-can-i-use-to-teach-primary-school-dance/')],
     package='dance', next=('Key words in every lesson', 'imoves Dance lessons include vocabulary pyramids and knowledge organisers.')),

dict(path='how-to-teach-primary-school-dance', area='dance', decision='improve', from_=['D8'],
     h1='Teaching primary dance as a non-specialist: the webinar', crumb='Dance webinar',
     answer=P('A recorded webinar for teachers who find dance daunting. Gaye and Imogen cover finding the beat, the six principles, '
              'creating stories, teaching methods and putting a dance together. Watch it whole, or use the topic pages for each part.'),
     points=['<a href="/teacher-knowledge-hub/teaching-beat-and-phrase/">Find the beat to the music</a>',
             '<a href="/teacher-knowledge-hub/6-principles-of-dance/">The six principles of dance</a>',
             '<a href="/what-teaching-methods-can-i-use-to-teach-primary-school-dance/">Teaching methods</a>',
             '<a href="/dance-terminology/">Dance terms</a>'],
     points_title='The webinar, topic by topic',
     main=dict(heading='Full webinar transcript', transcript=True),
     flags=[(r'cats and dogs|\bboys\b', 'Gendered framing'), (r'Travelling|Jumping and leaping|Balance and stillness', 'Dance names'), (r'cannon', 'Canon')],
     review=[PROV, GENDER, OLDNAMES, ('DA9', 'The storytelling section promised in the introduction is missing from the transcript.'), VIDEO],
     changed=['Presented as the webinar: summary, links to the topic pages, then the 6,000-word transcript folded away.'],
     related=[('How do I teach dance in primary school?', '/teacher-knowledge-hub/teaching-dance-in-primary-schools-guide/'),
              ('The six principles of dance', '/teacher-knowledge-hub/6-principles-of-dance/')],
     package='dance', next=('Every dance lesson planned', 'imoves Dance gives non-specialists lessons, music and video demonstrations.')),

dict(path='resource-hub/primary-pe-and-dance-lesson-planning/monster-mash-primary-school-dance-lesson-plan', area='dance', decision='improve', from_=['R3'], resource=True, seasonal='October',
     h1='Monster Mash: a free Halloween dance lesson', crumb='Monster Mash lesson',
     answer=P('A ready-made Halloween dance lesson that develops rhythm, travelling and stillness. Download the plan, play the music and teach it in one session.'),
     main=dict(heading='About the lesson'),
     downloads=[('Monster Mash lesson plan', '/files/downloads/monster-mash-lesson-plan.pdf', 'Free PDF with choreography notes.')],
     flags=[(r'Travelling, Turning|Falling|phrase of 8|8 counts|\bslow\b', 'B4')],
     review=[B4],
     changed=['Hub presentation only.'],
     related=[('The six principles of dance', '/teacher-knowledge-hub/6-principles-of-dance/'),
              ('Should I teach a dance style or a topic?', '/how-to-teach-a-dance-style-versus-teaching-a-topic-using-dance/')],
     package='dance', next=('More dances for every season', 'imoves Dance has themed dances across the year.')),

# =====================================================================================================
# ACTIVE CLASSROOMS
# =====================================================================================================
dict(path='what-teaching-methods-can-i-use-in-active-learning', area='active-classrooms', decision='improve', built='example', from_=['A5'], feature=True, thumb='acee3gzot9',
     h1='Eight ways to get children moving while they learn',
     summary='Choose Between, Word Action Games, Circuits and more: simple formats that turn an ordinary task into an active one.'),

dict(path='how-can-i-create-a-more-active-classroom', area='active-classrooms', decision='consolidate', from_=['X2', 'X3'],
     h1='How can I create a more active classroom?', crumb='A more active classroom',
     answer=P('Start small and build a habit: a short movement break between lessons, one active task in a lesson, and active routines '
              'for times like lining up. Set clear expectations first, and the class will soon see moving as a normal part of learning.'),
     sections=[('Two ways to get a class moving', P('<strong>Active learning</strong> teaches the lesson objective through movement, for example '
               '<a href="/what-teaching-methods-can-i-use-in-active-learning/">Choose Between or Word Action Games</a>. <strong>Movement breaks</strong> '
               '(<a href="/unlock-the-power-of-brain-breaks/">Active Blasts</a>) are short bursts of activity that energise, settle or refocus a class. '
               'An active classroom uses both.'))],
     main=dict(heading='Ryan’s tips: video and transcript', transcript=True),
     absorb=[dict(src='what-tips-and-activities-can-you-share-for-an-active-class', heading='More tips and activities (video and transcript)')],
     flags=[(r'bigger brain|toxin|flush', 'B3'), (r'additional year', 'Evidence')],
     review=[PROV, B3, ADD_YEAR, ('AC14', 'Search evidence: this page outranks “What are the benefits of an active classroom?” for “active classroom”, so it is kept as the main “how to” page and the benefits page stays separate.')],
     changed=['The near-duplicate tips page (X3) is folded in beneath.', 'A short section separates active learning from movement breaks, following the approved decisions of 10 and 11 December.'],
     related=[('Eight ways to get children moving while they learn', '/what-teaching-methods-can-i-use-in-active-learning/'),
              ('How can I manage behaviour during active lessons?', '/how-can-i-manage-behaviour-during-active-lessons/'),
              ('How can I set up my classroom for active lessons?', '/how-can-i-set-up-my-classroom-for-active-lessons-with-my-primary-school-class/'),
              ('What are the benefits of an active classroom?', '/what-are-the-benefits-of-an-active-classroom/')],
     package='learning', next=('Active lessons in every subject', 'imoves Active Learning has ready-made active lessons across the curriculum.')),

dict(path='what-are-the-benefits-of-an-active-classroom', area='active-classrooms', decision='improve', from_=['A2'],
     h1='What are the benefits of an active classroom?', crumb='Benefits of an active classroom',
     answer=P('Regular movement supports children’s health and wellbeing, and many teachers find it helps focus and behaviour in the lessons '
              'that follow. Research on active lessons suggests benefits for activity levels and engagement, with smaller and more mixed '
              'effects on attainment. ' + '<mark class="ph">[Review AC15]</mark>'),
     main=dict(heading='Video and transcript', transcript=True),
     flags=[(r'bigger brain|toxin|flush|hormone', 'B3'), (r'10 to 15 minutes|10-15 minutes', 'Active 30'), (r'1 to 10|scale of 1', 'AC16')],
     review=[B3, ('AC15', 'The short answer paraphrases the approved Active Learning evidence wording (section 10.5). Check it against that wording before publication.'),
             A30, ('AC16', 'The 1 to 10 effort scale differs from the guides (open decision D3).'), VIDEO],
     changed=['Short, evidence-led answer added; the transcript is folded away with its claims highlighted.'],
     related=[('How can I create a more active classroom?', '/how-can-i-create-a-more-active-classroom/'),
              ('The Sheffield Hallam research on active lessons', '/active-learning-research/'),
              ('How can I fit more activity into the school day?', '/how-can-i-fit-more-activity-into-the-primary-school-day/')],
     package='learning', next=('Activity built into lessons', 'imoves Active Learning adds movement to lessons without taking time from other subjects.')),

dict(path='how-can-i-manage-behaviour-during-active-lessons', area='active-classrooms', decision='consolidate', from_=['A3', 'X5', 'X6'],
     h1='How can I manage behaviour during active lessons?', crumb='Behaviour in active lessons',
     answer=P('Set expectations before you start, just as you would for anything new: why you are moving, when it will happen, how children '
              'might feel, and what happens straight afterwards. Build up slowly, keep routines the same, and finish every activity with a '
              'calm return to learning.'),
     points=['<strong>Explain why:</strong> Talk with the class about why being active helps.', '<strong>Explain when:</strong> Show when activity will happen (a visual timetable helps).',
             '<strong>Explain how it feels:</strong> Getting hot and out of breath is normal.', '<strong>Agree what happens after:</strong> A drink of water, sit down, ready to learn.',
             '<strong>Build up gradually:</strong> Start with one activity a day and build up over weeks.'],
     main=dict(heading='Imogen’s advice: video and transcript', transcript=True),
     absorb=[dict(src='how-can-i-make-sure-the-kids-behave-when-being-active-in-my-primary-class', heading='Ryan’s tips (video and transcript)')],
     flags=[(r'bad behaviour hump', 'AC4')],
     review=[PROV, ('AC4', 'The “bad behaviour hump” as a predictable stage (COR-030). The approved Active Learning behaviour guidance (8.1) does not use it.'), VIDEO,
             ('AC5', 'A third page (/how-to-get-primary-school-kids-to-behave-during-active-learning) is a near copy of Ryan’s tips; it is not repeated here and is proposed for a redirect.')],
     changed=['Two near-identical behaviour pages (X5, X6) gathered here; one copy shown.'],
     related=[('How can I set up my classroom for active lessons?', '/how-can-i-set-up-my-classroom-for-active-lessons-with-my-primary-school-class/'),
              ('Eight ways to get children moving while they learn', '/what-teaching-methods-can-i-use-in-active-learning/'),
              ('How can I use standing-in-line activities?', '/how-can-i-use-standing-in-line-activities-in-a-primary-school/')],
     package='learning', next=('Active lessons with routines built in', 'imoves Active Learning lessons include clear routines for starting and finishing activity.')),

dict(path='how-can-i-set-up-my-classroom-for-active-lessons-with-my-primary-school-class', area='active-classrooms', decision='improve', from_=['A4'],
     h1='How can I set up my classroom for active lessons?', crumb='Classroom set-up',
     answer=P('You don’t need a big room. Clear the floor of bags and clutter, create space by moving or stacking chairs, agree safe zones '
              'and routines, and try ideas such as standing desks or a “No Chairs” lesson.'),
     main=dict(heading='Video and transcript', transcript=True),
     flags=[(r'handwriting', 'AC6')],
     review=[PROV, ('AC6', 'The link between core strength and handwriting is unverified.'), VIDEO,
             ('AC7', 'The live page links an old CloudFront PDF; the file is kept as it is.')],
     changed=['Short answer added; transcript folded away.'],
     related=[('How can I manage behaviour during active lessons?', '/how-can-i-manage-behaviour-during-active-lessons/'),
              ('How can I create a more active classroom?', '/how-can-i-create-a-more-active-classroom/')],
     package='learning', next=('Active lessons for any classroom', 'imoves Active Learning lessons are designed for ordinary classrooms.')),

dict(path='primary-school-active-learning-ideas', area='active-classrooms', decision='improve', from_=['A8'],
     h1='What active learning ideas can I use in my lessons?', crumb='Active learning ideas',
     answer=P('Turn a question into a movement choice, act out words, or move around stations to collect answers. Worked examples here '
              'include Agile Adverbs and a prefix jump.'),
     main=dict(heading='Imogen’s ideas: video and transcript', transcript=True),
     flags=[(r'positive and negative force|magnet', 'AC8'), (r'two areas of active learning', 'AC9')],
     review=[PROV, ('AC8', 'Magnets described as “positive and negative force” (COR-031).'), ('AC9', '“Two areas of active learning” (COR-034).'), VIDEO,
             ('AC10', 'The live SEO title says “PE lessons”; to correct.')],
     changed=['Short answer added; transcript folded away.'],
     related=[('Eight ways to get children moving while they learn', '/what-teaching-methods-can-i-use-in-active-learning/'),
              ('Active maths: learning by doing', '/blog-active-maths-learning-by-doing-not-just-thinking/')],
     package='learning', next=('Hundreds of ideas, ready to teach', 'imoves Active Learning has active lessons in maths, English, science and more.')),

dict(path='blog-active-maths-learning-by-doing-not-just-thinking', area='active-classrooms', decision='retain', from_=['X14'],
     h1='Active maths: learning by doing, not just thinking', crumb='Active maths',
     answer=P('Active maths is more than star jumps between questions: the movement is the maths. Imogen shares activities built for a Year 5 '
              'class that keep the learning objective at the centre.'),
     main=dict(heading='The blog', article=True),
     review=[('AC11', 'Retained as it is: it ranks well (position 5 to 6). Check the Davies Sports kit references are current.')],
     changed=['Brought into the hub from an unlinked page.'],
     related=[('Eight ways to get children moving while they learn', '/what-teaching-methods-can-i-use-in-active-learning/'),
              ('What active learning ideas can I use?', '/primary-school-active-learning-ideas/')],
     package='learning', next=('Active maths lessons', 'imoves Active Learning includes active maths lessons for every year group.')),

dict(path='unlock-the-power-of-brain-breaks', area='active-classrooms', decision='consolidate', from_=['X11', 'X12'], resource=True,
     h1='How can brain breaks help my class?', crumb='Brain breaks',
     answer=P('A brain break is a short burst of movement, often just a few minutes, used to energise, settle, refocus or bring a class '
              'together. Choose the break to suit how the class is right now. Two free guides and a video show how to set up your room and use breaks well.'),
     points=['<strong>Energise</strong> a sleepy class.', '<strong>Settle</strong> an excited one.', '<strong>Refocus</strong> before the next task.', '<strong>Move together</strong> to build the class as a team.'],
     points_title='Four reasons to use a break',
     main=dict(heading='Free guides and video'),
     absorb=[dict(src='how-do-i-use-active-blasts-to-support-learning', heading='Using Active Blasts to support learning')],
     flags=[(r'proven|evidence shows', 'AC12')],
     review=[PROV, ('AC12', 'Benefit claims need the approved Active Blasts evidence wording (section 10).'),
             ('AC13', 'The two guides (PDF) date from earlier materials; not checked against the approved Active Blasts document.')],
     changed=['The two brain-break pages (X11, X12) are combined. The four purposes come from the approved Active Blasts document.'],
     related=[('How can I create a more active classroom?', '/how-can-i-create-a-more-active-classroom/'),
              ('How can I fit more activity into the school day?', '/how-can-i-fit-more-activity-into-the-primary-school-day/')],
     package='blasts', next=('Hundreds of ready-made breaks', 'Active Blasts are short, ready-to-play movement breaks chosen by purpose.')),

# =====================================================================================================
# ACTIVE SCHOOLS
# =====================================================================================================
dict(path='teacher-knowledge-hub/creating-an-active-school', area='active-schools', decision='improve', built='example', from_=['A1'], feature=True,
     h1='Creating an Active School',
     summary='What makes an Active School, the five connected areas across the school day, who does what, and how to get started.'),

dict(path='teacher-knowledge-hub/how-active-is-our-school', area='active-schools', decision='new', built='article', from_=['New (P0.109)'],
     h1='How active is our school? A simple way to find out',
     summary='Look beyond the timetable at what happens in a normal week, who takes part and what children experience, using what you already have.'),

dict(path='teacher-knowledge-hub/making-your-primary-school-more-active', area='active-schools', decision='new', built='article', from_=['New (P0.109)'],
     h1='Where should we start making our school more active?',
     summary='Choose one change that happens every day and that staff believe in, with first steps matched to your starting point.'),

dict(path='resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day', area='active-schools', decision='consolidate', built='pilot', from_=['R2', 'X18'], seasonal='Spring and summer',
     h1='Planning the perfect Sports Day', summary='A two-part day, a planning checklist and ideas for making it inclusive.'),

dict(path='blog-how-to-build-an-active-school-without-creating-another-initiative', area='active-schools', decision='improve', from_=['E1'],
     h1='How do we build an active school without another initiative?', crumb='Active school without another initiative',
     answer=P('Build on what already happens. Audit the activity in a normal day, pick one or two changes that fit, and roll them out in '
              'stages, so activity becomes part of how the school works rather than an extra project.'),
     main=dict(heading='Imogen’s blog', article=True),
     flags=[(r'\[DAVIES SPORTS\]|\[ACTIVE SCHOOL\]', 'AS5'), (r'brain fog|release of chem|BDNF|hormone', 'AS6')],
     review=[('AS5', 'Two unfilled placeholders, “[DAVIES SPORTS]” and “[ACTIVE SCHOOL]”, are in the live text.'),
             ('AS6', 'Brain mechanisms (brain fog, chemical release) are not used by the approved Active School and Active Blasts documents.')],
     changed=['A question-style heading and short answer added; the blog itself is unchanged.'],
     related=[('Creating an Active School', '/teacher-knowledge-hub/creating-an-active-school/'),
              ('How can I get my head teacher on board?', '/how-can-i-get-my-head-teacher-on-board-in-becoming-a-more-active-school/')],
     package='school', next=('A whole-school approach', 'imoves Active School brings Active Blasts, active lessons, PE and breaktime support together across the school day.')),

dict(path='how-can-i-fit-more-activity-into-the-primary-school-day', area='active-schools', decision='improve', from_=['X4', 'Active 30 PDF'],
     h1='How can I fit more activity into the school day? (What is Active 30?)', crumb='Active 30',
     answer=P('Aim for every child to be active for at least 30 minutes across the school day, through PE, active lessons and breaks, active '
              'play and clubs. This is part of the 60 minutes a day children need, not instead of good PE.'),
     sections=[('Where the 30 minutes can come from', UL(['<a href="/what-teaching-methods-can-i-use-in-active-learning/">Active lessons</a> that teach through movement',
                                                      '<a href="/unlock-the-power-of-brain-breaks/">Short movement breaks</a> between lessons',
                                                      '<a href="/structured-active-play/">Active play</a> at break and lunchtime',
                                                      '<a href="/how-can-i-use-standing-in-line-activities-in-a-primary-school/">Active transitions</a>, such as lining up',
                                                      'PE lessons and clubs'])
                + P('Two hours of curriculum PE a week remains the benchmark the government expects schools to provide. Counting PE within the 30 minutes doesn’t replace it.'))],
     main=dict(heading='Ryan’s tips (video)'),
     review=[('AS11', 'The Active 30 answer is the agreed wording (Knowledge Centre, Active School 2.5, 11 Dec 2026). It replaces the hub’s link to the old Active 30 PDF, which says “in addition to” PE (COR-003).'), VIDEO],
     changed=['Answers the hub’s old “What is the Active 30 minutes?” link on an existing page, rather than a new page.'],
     related=[('Creating an Active School', '/teacher-knowledge-hub/creating-an-active-school/'),
              ('How can I create a more active classroom?', '/how-can-i-create-a-more-active-classroom/'),
              ('How can brain breaks help my class?', '/unlock-the-power-of-brain-breaks/')],
     package='school', next=('Activity across the whole day', 'imoves Active School brings PE, active lessons, Active Blasts and play together.')),

dict(path='structured-active-play', area='active-schools', decision='improve', from_=['A7'],
     h1='How can structured active play get more children active at breaktime?', crumb='Structured active play',
     answer=P('Keep free play, and add a few structured options alongside it: zones for different games, trained play leaders and staff who '
              'encourage rather than organise everything. Look at who usually misses out, and give every child a way to move that they enjoy.'),
     main=dict(heading='Video and transcript', transcript=True),
     downloads=[('Active play zones', '/files/downloads/active-play-zones.pdf', 'Free PDF with two zone layouts.')],
     flags=[(r'non-competitive|non competitive', 'AS7'), (r'PESS funding', 'PESS')],
     review=[PROV, ('AS7', 'Mixes “non-competitive” and competitive framing; align with the approved position on competition.'), VIDEO,
             ('PESS', 'The video transcript says PESS funding can help with equipment. The transcript is left as spoken; the teacher summary no longer mentions the premium (P0.105).')],
     changed=['Short answer added, following the approved Active School document (section 3.2: child-led play with adult-facilitated options).'],
     related=[('Creating an Active School', '/teacher-knowledge-hub/creating-an-active-school/'),
              ('How can I use standing-in-line activities?', '/how-can-i-use-standing-in-line-activities-in-a-primary-school/'),
              ('Planning the perfect Sports Day', '/resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day/')],
     package='school', next=('Play ideas for the whole school', 'imoves Active School includes active play support for break and lunchtimes.')),

dict(path='how-can-i-use-standing-in-line-activities-in-a-primary-school', area='active-schools', decision='improve', from_=['A6'],
     h1='How can I make lining up and transitions active?', crumb='Lining up and transitions',
     answer=P('Lining up is often when behaviour slips, because waiting is boring. Give children something to do: march to the beat, follow '
              'a short action rhyme, or move to music as they go. Once they know it, you can use it anywhere, even without music.'),
     main=dict(heading='Video and transcript', transcript=True),
     review=[PROV, VIDEO, ('AS12', 'The audit proposed widening this page to transitions generally; the preview widens the question only, with no new activities added.')],
     changed=['Question widened to transitions; the marching rhyme pulled out so it works without the video.'],
     related=[('How can I manage behaviour during active lessons?', '/how-can-i-manage-behaviour-during-active-lessons/'),
              ('How can I fit more activity into the school day?', '/how-can-i-fit-more-activity-into-the-primary-school-day/')],
     package='blasts', next=('Ready-made movement for any moment', 'Active Blasts include short routines for transitions and moments in between.')),

dict(path='how-can-i-get-my-head-teacher-on-board-in-becoming-a-more-active-school', area='active-schools', decision='improve', from_=['X7'],
     h1='How can I get my head teacher and colleagues on board with becoming a more active school?', crumb='Getting colleagues on board',
     answer=P('Show colleagues what movement looks like in a real classroom, rather than asking them to sign up to a new initiative. Start small, make it easy, '
              'involve the staff who shape children’s day, and give it time. Most schools change gradually, one teacher at a time.'),
     main=dict(heading='Ryan’s advice: video and transcript', transcript=True),
     sections_first=True,
     sections=[
        ('Why colleagues hesitate', P('It helps to understand the reasons before trying to answer them. Common ones are:')
            + UL(['<strong>Too much on already.</strong> It sounds like one more initiative.',
                  '<strong>Worries about behaviour.</strong> Will the class ever settle again?',
                  '<strong>Confidence.</strong> Some staff had poor experiences of PE themselves, or don’t see themselves as “sporty”.',
                  '<strong>Doubt.</strong> They’ve heard big claims before and seen them come to nothing.'])
            + P('None of these is unreasonable. Each points to a different response.')),
        ('Show, don’t tell', P('Statistics rarely change practice. Seeing it work with children colleagues know does. Start in your own classroom, where you can try things and adjust. '
                                'When it’s working, invite a colleague in, or share what happened at a staff meeting: what you did, how long it took, and how the class responded.')
            + P('Even better, let colleagues experience it. Five minutes of a movement break at the start of a staff meeting does more than a presentation.')),
        ('Make it easy to say yes', UL(['<strong>Start with the smallest version.</strong> A two-minute, follow-along movement break needs no planning, no equipment and no expertise.',
                                        '<strong>Fit it into time that already exists,</strong> not new time.',
                                        '<strong>Offer a model to copy.</strong> A video, a colleague to watch, or a simple routine to repeat.',
                                        '<strong>Don’t make it compulsory</strong> for staff or children. Encourage, support and share success.'])),
        ('Take behaviour worries seriously', P('Some initial excitement is possible, but it isn’t inevitable. Establish a clear routine first: how the movement starts, a stop signal, and how the class returns to work. '
                                               'Choose calmer movement for calmer moments. If it isn’t working, adapt the activity rather than abandoning it, and don’t use taking activity away as the default response.')
            + P('<a href="/how-can-i-manage-behaviour-during-active-lessons/">How can I manage behaviour during active lessons?</a>')),
        ('Build a small team, not a mandate', P('A few willing teachers who try ideas first and share what works (we call them ambassadors) are usually more persuasive than an instruction from the front. '
                                                'Others follow when they’ve seen it work in a classroom like theirs.')
            + UL(['<strong>Teaching assistants</strong> help children who hold back to join in.',
                  '<strong>Lunchtime staff</strong> have a big influence on breaktimes. Their role isn’t to lead a workout; it’s to feel confident setting up simple activities, explaining the rules and drawing in children at the edge. Involve them early and give them support.',
                  '<strong>Children</strong> can be advocates too. Ask them what they enjoy and what would help them join in, and tell them what changed as a result.'])),
        ('Bringing your head teacher on board', P('Leaders weigh many priorities, so make your case short and practical. It might cover:')
            + UL(['<strong>What you’ve tried,</strong> and what you and the children noticed.',
                  '<strong>One change you’d like to extend,</strong> and the time it needs (usually very little).',
                  '<strong>How you’ll know whether it’s working,</strong> without new paperwork.',
                  '<strong>What you need from them:</strong> a slot at a staff meeting, a clear message that movement is part of the school day, and protection for PE and breaktime.'])
            + P('Connect it to what the school already cares about, such as children’s enjoyment, readiness to learn and wellbeing. Be honest about the evidence. Activity is good for children in itself, '
                'and many find it helps a class settle or refocus, but it is not a guaranteed route to better test results or attendance. Overpromising is the quickest way to lose a sceptical colleague.')),
        ('Give it time', P('A whole-school culture can take two or three years to establish. That’s normal. Keep the first change going, share small successes regularly, and add the next change when the first has become routine.')
            + P('For where to begin, see <a href="/teacher-knowledge-hub/making-your-primary-school-more-active/">Where should we start making our school more active?</a>')),
     ],
     flags=[(r'additional year', 'Evidence'), (r'meta study|10,000 children', 'Evidence')],
     review=[('Provisional', 'Active Schools article 4 of 4 (draft 4 in the Knowledge Hub plan), written from the approved Active School document (sections 2.3, 8.2, 8.3, 8.6 and 9) and the video. Not yet reviewed by Imogen.'),
             ('AS-R', 'The Active School Review is not mentioned. The Knowledge Centre box no longer says the Review’s “seven questions” help a school decide where to start (those questions come from the Knowledge Centre, not the Review), '
                      'and the closing panel no longer says imoves Active School “gives leaders a review, an action plan and support to embed it”.'),
             ADD_YEAR, VIDEO],
     changed=['Widened from the head teacher to colleagues, lunchtime staff and children; the article sections come first, with the video’s summary and full transcript kept below.',
              'The closing panel is now an Active Blasts trial with a link to Active School.'],
     related=[('Where should we start making our school more active?', '/teacher-knowledge-hub/making-your-primary-school-more-active/'),
              ('How active is our school? A simple way to find out', '/teacher-knowledge-hub/how-active-is-our-school/'),
              ('Creating an Active School', '/teacher-knowledge-hub/creating-an-active-school/'),
              ('How do we build an active school without another initiative?', '/blog-how-to-build-an-active-school-without-creating-another-initiative/')],
     package='blasts', next=('Start with a two-minute movement break', 'Active Blasts are follow-along movement breaks that need no planning, equipment or expertise, so any colleague can try one tomorrow.'),
     next_extra='<p class="kh-next-also">For the whole school day, see <a href="/active-school/">imoves Active School</a>.</p>'),

dict(path='resource-hub/active-advent', area='active-schools', decision='review', from_=['E2'], seasonal='December',
     h1='The story behind Active Advent', crumb='Active Advent',
     answer=P('How a simple idea for keeping children moving in December became a national tradition: one short festive movement break a day through Advent.'),
     main=dict(heading='The story', article=True),
     flags=[(r'science is clear|proven', 'AS9')],
     review=[('AS9', '“The science is clear: short bursts proven to boost mood, concentration and memory” (COR-036): overstated.'),
             ('AS10', 'Undecided until January: compare this page with /active-advent over 16 months of search data, then combine or keep.')],
     changed=['Hub presentation only.'],
     related=[('Active Advent', '/active-advent/'), ('How can brain breaks help my class?', '/unlock-the-power-of-brain-breaks/')],
     package='blasts', next=('Movement breaks all year', 'Active Blasts have short, ready-made breaks for every week of the year.')),

# =====================================================================================================
# WELLBEING
# =====================================================================================================
dict(path='how-can-i-support-mental-wellbeing-within-my-primary-school', area='wellbeing', decision='improve', from_=['W8'], feature=True,
     h1='How can I support wellbeing in my primary school?', crumb='Supporting wellbeing',
     summary='Emotional, social and physical wellbeing: practical classroom ideas, and where a teacher’s role ends.',
     answer=P('Think of wellbeing in three connected parts: emotional (understanding and managing feelings), social (relationships and '
              'respect) and physical (activity, food and sleep). Simple, regular classroom activities help children notice, name and manage '
              'everyday feelings.'),
     points=['<a href="/empowering-emotional-wellbeing-in-primary-schools/">Emotional wellbeing</a>',
             '<a href="/how-can-i-support-social-wellbeing-within-my-primary-school/">Social wellbeing</a>',
             '<a href="/how-can-i-support-physical-wellbeing-within-my-primary-school/">Physical wellbeing</a>',
             '<a href="/how-can-i-help-my-primary-school-pupils-manage-their-emotions/">Managing emotions</a> and <a href="/how-can-i-use-mindfulness-with-my-primary-school-children/">calm moments</a>',
             '<a href="/empower-your-primary-school-class-to-share-their-worries-and-concerns/">Sharing worries</a> and <a href="/how-can-i-help-my-primary-school-class-be-more-resilient-and-confident/">resilience</a>'],
     points_title='Wellbeing, topic by topic',
     safeguarding=True,
     main=dict(heading='Emotional wellbeing: video and transcript', transcript=True, dedupe=['how-can-i-support-social-wellbeing-within-my-primary-school', 'how-can-i-support-physical-wellbeing-within-my-primary-school']),
     flags=[(r'81%', 'Statistics'), (r'74%', 'Statistics'), (r'20%|brain speed', 'WB2'), (r'worry monster', 'B1')],
     review=[PROV, B1, STATS, ('WB2', 'Super Movers “brain speed… almost 20%” (COR-032, COR-038).'),
             ('WB1', 'The boundary statement (“not a treatment for mental health conditions”) is new wording based on the approved PSHE and Wellbeing document (sections 1.5 and 7.5).')],
     changed=['Shortened: the two thirds of the page that copied the social and physical wellbeing pages word for word are left out here and linked instead.',
              'Safeguarding reminder and a clear boundary statement added.'],
     related=[('How can I help pupils manage their emotions?', '/how-can-i-help-my-primary-school-pupils-manage-their-emotions/'),
              ('Should we teach children that stress isn’t a mental health issue?', '/resource-hub/mental-health-well-being/teaching-children-stress-vs-mental-health/')],
     package='learning', next=('PSHE and wellbeing lessons', 'PSHE and wellbeing lessons are part of imoves Active Learning.')),

dict(path='empowering-emotional-wellbeing-in-primary-schools', area='wellbeing', decision='improve', from_=['W1'],
     h1='How can I support children’s emotional wellbeing?', crumb='Emotional wellbeing',
     answer=P('Help children recognise and name feelings, and give them simple, practised ways to manage them, such as a Grumpy Jar or a '
              'breathing technique. Short, regular activities work better than one-off lessons.'),
     safeguarding=True,
     main=dict(heading='The webinar and guide'),
     flags=[(r'81%', 'Statistics')],
     review=[PROV, B1, STATS, VIDEO],
     changed=['Short answer and safeguarding reminder added.'],
     related=[('How can I help pupils manage their emotions?', '/how-can-i-help-my-primary-school-pupils-manage-their-emotions/'),
              ('How can my class share their worries?', '/empower-your-primary-school-class-to-share-their-worries-and-concerns/'),
              ('How can I support wellbeing in my school?', '/how-can-i-support-mental-wellbeing-within-my-primary-school/')],
     package='learning', next=('Wellbeing lessons ready to teach', 'PSHE and wellbeing lessons are part of imoves Active Learning.')),

dict(path='how-can-i-support-social-wellbeing-within-my-primary-school', area='wellbeing', decision='improve', from_=['W2'],
     h1='How can I support children’s social wellbeing?', crumb='Social wellbeing',
     answer=P('Social wellbeing is about building and keeping good relationships and respecting others and the world around us. Activities '
              'such as the Trust Balance and a Thankfulness Chain give children practice at trust, kindness and gratitude.'),
     main=dict(heading='Video and transcript', transcript=True),
     flags=[(r'74%', 'Statistics')],
     cut=[r'other chapters'],
     review=[PROV, STATS, ('WB3', 'Post-Covid framing and links to other providers’ brain-break videos to review.'), VIDEO],
     changed=['Short answer added; “email me for the other chapters” left out.'],
     related=[('How can I support emotional wellbeing?', '/empowering-emotional-wellbeing-in-primary-schools/'),
              ('How can I support physical wellbeing?', '/how-can-i-support-physical-wellbeing-within-my-primary-school/')],
     package='learning', next=('Wellbeing lessons ready to teach', 'PSHE and wellbeing lessons are part of imoves Active Learning.')),

dict(path='how-can-i-support-physical-wellbeing-within-my-primary-school', area='wellbeing', decision='improve', from_=['W3'],
     h1='How can I support children’s physical wellbeing?', crumb='Physical wellbeing',
     answer=P('Physical wellbeing covers being active, eating well and sleeping well. Practical classroom activities help children understand '
              'focus, food groups and sleep, and why they matter for how they feel.'),
     main=dict(heading='Video and transcript', transcript=True),
     flags=[(r'20%|brain speed', 'WB2')],
     review=[PROV, ('WB2', 'Super Movers “brain speed… almost 20%” (COR-032, COR-038).'), VIDEO],
     changed=['Short answer added.'],
     related=[('How can I fit more activity into the school day?', '/how-can-i-fit-more-activity-into-the-primary-school-day/'),
              ('How can I support social wellbeing?', '/how-can-i-support-social-wellbeing-within-my-primary-school/')],
     package='learning', next=('Wellbeing lessons ready to teach', 'PSHE and wellbeing lessons are part of imoves Active Learning.')),

dict(path='how-can-i-help-my-primary-school-pupils-manage-their-emotions', area='wellbeing', decision='consolidate', from_=['W4', 'W6'],
     h1='How can I help pupils manage their emotions?', crumb='Managing emotions',
     answer=P('Feelings are normal: the aim is to notice them and learn ways to manage them, not to get rid of them. Two simple techniques '
              'work with any age: the Grumpy Jar, which shows how feelings settle, and star breathing, which slows the breath.'),
     sections=[('Try it in class', '<ol class="kh-plain"><li><strong>Grumpy Jar.</strong> Fill a clear jar with water and glitter and seal it. Shake it: '
               'the swirling glitter is like busy, cross feelings. Watch together as it settles, and breathe slowly while you wait.</li>'
               '<li><strong>Star breathing.</strong> Hold up one hand with fingers spread like a star. Trace up each finger as you breathe in, and '
               'down as you breathe out. Try other shapes to keep it interesting.</li></ol>')],
     main=dict(heading='The Grumpy Jar: Imogen’s how-to'),
     absorb=[dict(src='how-can-i-help-my-primary-school-pupils-manage-anxiety', heading='Star breathing (video)')],
     flags=[(r'get rid of', 'WB4'), (r'manage (their )?anxiet', 'Clinical wording')],
     review=[PROV, ('WB4', 'Align with the approved position: feelings are noticed and managed, not got rid of (COR-045, COR-047).'), CLINICAL, VIDEO],
     changed=['The short anxiety page (W6) is folded in as a calming technique.', 'Both techniques written out so they work without the videos.'],
     related=[('How can I use mindfulness and calm moments?', '/how-can-i-use-mindfulness-with-my-primary-school-children/'),
              ('How can I support emotional wellbeing?', '/empowering-emotional-wellbeing-in-primary-schools/')],
     package='learning', next=('Calming activities, ready to use', 'Settle and refocus activities are part of imoves Active Learning and Active Blasts.')),

dict(path='empower-your-primary-school-class-to-share-their-worries-and-concerns', area='wellbeing', decision='improve', from_=['W5'], resource=True,
     h1='How can my class share their worries?', crumb='Sharing worries',
     answer=P('A Worry Monster gives children a private way to share a worry: they write it down and “feed” it to a decorated box. Decide '
              'before you start who reads the worries, how soon, and what happens next, and follow your school’s safeguarding policy.'),
     safeguarding=True, safeguarding_first=True,
     main=dict(heading='The Worry Monster: video and how-to'),
     flags=[(r'monitor', 'B1')],
     review=[B1, ('WB5', 'The second sentence of the short answer (who reads the worries, how soon, what happens next) reflects the gaps named in the approved PSHE and Wellbeing document (7.3). It needs the same qualified review as the reminder.'), VIDEO],
     changed=['Safeguarding reminder placed first, before the activity.'],
     related=[('How can I support emotional wellbeing?', '/empowering-emotional-wellbeing-in-primary-schools/'),
              ('How can I support wellbeing in my school?', '/how-can-i-support-mental-wellbeing-within-my-primary-school/')],
     package='learning', next=('Wellbeing lessons ready to teach', 'PSHE and wellbeing lessons are part of imoves Active Learning.')),

dict(path='how-can-i-help-my-primary-school-class-be-more-resilient-and-confident', area='wellbeing', decision='improve', from_=['W7'],
     h1='How can I help my class be more resilient and confident?', crumb='Resilience and confidence',
     answer=P('Teach the idea “I can’t do it yet, but if I practise, I can.” A short poem, a brain break and a growth mindset poster help '
              'children talk about mistakes, keep trying and notice their progress.'),
     main=dict(heading='Videos and resources'),
     review=[PROV, ('WB6', 'Growth mindset is presented without caveats; the approved PSHE and Wellbeing document asks for evidence to be described as mixed where it is.'), VIDEO],
     changed=['Short answer added.'],
     related=[('How can I help pupils manage their emotions?', '/how-can-i-help-my-primary-school-pupils-manage-their-emotions/'),
              ('Should we teach children that stress isn’t a mental health issue?', '/resource-hub/mental-health-well-being/teaching-children-stress-vs-mental-health/')],
     package='learning', next=('Wellbeing lessons ready to teach', 'PSHE and wellbeing lessons are part of imoves Active Learning.')),

dict(path='how-can-i-use-mindfulness-with-my-primary-school-children', area='wellbeing', decision='improve', from_=['L4'],
     h1='How can I use mindfulness and calm moments with my class?', crumb='Mindfulness and calm moments',
     answer=P('Mindfulness means being present and aware of where you are and what you’re doing. Gentle stretches and slow breathing, done '
              'seated in the classroom, give children a calm moment to notice how they feel before the next task.'),
     main=dict(heading='Video and transcript', transcript=True),
     flags=[(r'endorphin|flood|oxygen|hormone', 'WB7')],
     review=[PROV, ('WB7', 'Mechanisms such as endorphins and “flooding the brain with oxygen” overclaim; the approved document describes calming techniques as something children can try, with no clinical claim (5.4).'), VIDEO],
     changed=['Moved from the Pilates group to Wellbeing as a calm-moments page.'],
     related=[('How can I help pupils manage their emotions?', '/how-can-i-help-my-primary-school-pupils-manage-their-emotions/'),
              ('How can I use Pilates with my class?', '/how-can-i-use-pilates-with-my-primary-school-class/')],
     package='learning', next=('Calm moments, ready to use', 'Settle activities are part of imoves Active Learning and Active Blasts.')),

dict(path='resource-hub/mental-health-well-being/teaching-children-stress-vs-mental-health', area='wellbeing', decision='improve', from_=['R5', 'E8'],
     h1='Should we teach children that stress isn’t a mental health issue?', crumb='Stress and mental health',
     answer=P('Everyday stress, worry and sadness are normal parts of life, and children benefit from learning the difference between those '
              'feelings and a mental health condition. Teaching that difference helps them cope, and know when to ask for help.'),
     main=dict(heading='The article', article=True),
     downloads=[('7 top tips for a stress-free SATs', '/files/downloads-2023/sats-poster.pdf', 'Free poster for Year 6 (PDF).')],
     flags=[(r'84%', 'WB8')],
     review=[PROV, ('WB8', 'CSJ “84% of GPs” figure to verify.'), ('WB9', 'The SATs poster (from a page proposed for retirement) is offered here.')],
     changed=['The SATs survival poster brought here from its own 10-word page.', 'Boundary statement added.'],
     boundary=True,
     related=[('How can I support wellbeing in my school?', '/how-can-i-support-mental-wellbeing-within-my-primary-school/'),
              ('How can I help my class be more resilient and confident?', '/how-can-i-help-my-primary-school-class-be-more-resilient-and-confident/')],
     package='learning', next=('Wellbeing lessons ready to teach', 'PSHE and wellbeing lessons are part of imoves Active Learning.')),
]

RT = 'Flag for retirement, no redirect proposed: a funding-only page with no purpose once the outdated PE and sport premium content goes (P0.105)'

# Pages proposed for retirement or a redirect later. Nothing is redirected now: each stays live at its address.
RETIRE = [
    ('/resource-hub/', 'H2', 'Resource Hub landing page', '/teacher-knowledge-hub/'),
    ('/advice-centre-for-teachers/', 'X1', 'Advice Centre for Teachers (older third hub)', '/teacher-knowledge-hub/'),
    ('/resource-hub/primary-pe-and-dance-lesson-planning/', 'R1', 'Resource Hub: lesson planning sub-hub', '/teacher-knowledge-hub/#dance'),
    ('/resource-hub/mental-health-well-being/', 'R4', 'Resource Hub: mental health sub-hub', '/teacher-knowledge-hub/#wellbeing'),
    ('/resource-hub/policy-funding/', 'R6', 'Resource Hub: policy and funding sub-hub', RT),
    ('/resource-hub/policy-funding/a-brighter-financial-outlook-for-schools-whats-changing-from-september/', 'R8', 'School funding outlook 2024-25 (out of date)', RT),
    ('/resource-hub/policy-funding/pess-funding-active-schools/', 'R7', 'How to spend the PE and sport premium 2025/26', RT),
    ('/pe-premium2025-26/', 'X16', 'PE and sport premium 2025/26', RT),
    ('/pe-and-sports-funding/', '', 'PE and sport premium funding (already forwards to the homepage)', 'Flag: it forwards to the unrelated homepage. Proposed: retire the address instead (P0.105)'),
    ('/files/downloads/sports-premium-2024.pdf', '', 'PE and sport premium evidence template 2023/24 (PDF; its link on /sgo/ is removed on the Playground)', 'Flag for retirement: an outdated PE and sport premium template (P0.105)'),
    ('/teacher-knowledge-hub/what-should-i-look-for-in-a-pe-programme/', 'P1', 'What to look for in a PE programme', '/teacher-knowledge-hub/pe-scheme-of-work/'),
    ('/teacher-knowledge-hub/how-to-choose-the-right-pe-programme-for-your-primary-school/', 'P3', 'Three outdated approaches to PE', '/teacher-knowledge-hub/pe-scheme-of-work/'),
    ('/7-key-ingredients-for-selecting-the-right-pe-programme/', 'E5', 'Seven key ingredients (2023 email)', '/teacher-knowledge-hub/pe-scheme-of-work/'),
    ('/how-to-choose-the-right-pe-programme-for-your-school/', 'X10', 'Choosing the right PE programme (video series)', '/teacher-knowledge-hub/pe-scheme-of-work/'),
    ('/best-educational-resources-for-primary-schools/', 'X17', 'Best educational resources (provider comparison)', '/teacher-knowledge-hub/pe-scheme-of-work/'),
    ('/teacher-knowledge-hub/how-do-i-build-my-pe-curriculum/', 'P4', 'Building a PE curriculum (older guide)', '/physical-education-curriculum-builder-workbook/'),
    ('/how-can-i-build-core-strength-for-my-primary-school-children/', 'L1', 'Pilates: core strength', '/how-can-i-use-pilates-with-my-primary-school-class/'),
    ('/how-can-i-develop-more-flexibility-with-my-primary-school-children/', 'L2', 'Pilates: flexibility', '/how-can-i-use-pilates-with-my-primary-school-class/'),
    ('/how-can-i-use-pilates-in-pe-for-my-primary-school-children/', 'L3', 'Pilates in PE', '/how-can-i-use-pilates-with-my-primary-school-class/'),
    ('/how-can-i-engage-my-primary-school-class-in-dance/', 'D6', 'Engaging a class in dance (131 words)', '/teacher-knowledge-hub/teaching-dance-in-primary-schools-guide/'),
    ('/how-can-i-start-teaching-dance-in-my-primary-school/', 'X8', 'Starting to teach dance', '/teacher-knowledge-hub/teaching-dance-in-primary-schools-guide/'),
    ('/what-tips-and-activities-can-you-share-for-an-active-class/', 'X3', 'Tips for an active class', '/how-can-i-create-a-more-active-classroom/'),
    ('/how-can-i-make-sure-the-kids-behave-when-being-active-in-my-primary-class/', 'X5', 'Behaviour when being active', '/how-can-i-manage-behaviour-during-active-lessons/'),
    ('/how-to-get-primary-school-kids-to-behave-during-active-learning/', 'X6', 'Behaviour during active learning (near copy of X5)', '/how-can-i-manage-behaviour-during-active-lessons/'),
    ('/how-do-i-use-active-blasts-to-support-learning/', 'X12', 'Using Active Blasts to support learning', '/unlock-the-power-of-brain-breaks/'),
    ('/sports-day-planning/', 'X18', 'Sports Day planning (no h1)', '/resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day/'),
    ('/how-can-i-help-my-primary-school-pupils-manage-anxiety/', 'W6', 'Managing anxiety (one technique)', '/how-can-i-help-my-primary-school-pupils-manage-their-emotions/'),
    ('/sats-survival-guide-for-children/', 'E8', 'SATs survival poster (10 words)', '/resource-hub/mental-health-well-being/teaching-children-stress-vs-mental-health/'),
    ('/walk-to-school-week-is-back-join-the-5-day-challenge/', 'E6', 'Walk to School Week 2023 (dated email)', '/teacher-knowledge-hub/creating-an-active-school/'),
    ('/kings-coronation-resources-for-primary-school-teachers/', 'E7', 'King’s Coronation resources 2023 (dated email)', '/teacher-knowledge-hub/teaching-dance-in-primary-schools-guide/'),
    ('/imoves-in-the-edtech-top-50/', 'E3', 'EdTech Top 50 (company news)', 'About us or a news page'),
]
# Left outside the hub on purpose (not retired): CPD and lead-capture pages, linked from the areas.
OUTSIDE = [
    ('/teaching-pilates-to-primary-aged-children/', 'X13', 'Pilates CPD page: stays with CPD, linked from the Pilates page'),
    ('/teachers-guide-to-gymnastics/', '', 'Guide download pages (gymnastics, dance, mental wellbeing, active schools): stay as lead-capture pages, linked as free resources'),
]

# Free resources per area, for the landing page: (title, kind, href)
RESOURCES = {
    'teaching-pe': [('Teacher’s guide to gymnastics', 'PDF guide with lesson plans', '/teachers-guide-to-gymnastics/'),
                    ('Netball knowledge organiser', 'Printable organiser', '/netball-knowledge-organiser/')],
    'leading-pe': [('PE Curriculum Builder workbook', 'PDF workbook', '/physical-education-curriculum-builder-workbook/')],
    'dance': [('Six principles of dance poster', 'PDF poster', '/images/downloads-2023/6-principles-of-dance.pdf'),
              ('Monster Mash dance lesson', 'Free lesson plan', '/resource-hub/primary-pe-and-dance-lesson-planning/monster-mash-primary-school-dance-lesson-plan/'),
              ('Teacher’s guide to dance', 'PDF guide', '/teachers-guide-to-dance/')],
    'active-classrooms': [('Brain breaks guides, parts 1 and 2', 'Two PDF guides with a video', '/unlock-the-power-of-brain-breaks/'),
                          ('Active learning research', 'Sheffield Hallam evaluation', '/active-learning-research/')],
    'active-schools': [('Sports Day planning guide', 'PDF guide', '/files/downloads-2023/planning-the-perfect-sports-day.pdf'),
                       ('Active play zones', 'PDF guide', '/files/downloads/active-play-zones.pdf'),
                       ('Teacher’s guide to active schools', 'PDF guide', '/teachers-guide-to-active-schools/')],
    'wellbeing': [('Worry Monster', 'PDF activity (safeguarding review pending)', '/files/taya/worry-monster-for-emotional-wellbeing.pdf'),
                  ('Growth mindset poster', 'PDF poster', '/files/mental-health-week-2022/growth-mindset-poster.pdf'),
                  ('Teacher’s guide to mental wellbeing', 'PDF guide', '/teachers-guide-to-mental-wellbeing/')],
}


def href(p):
    return '/' + p['path'].strip('/') + '/'


# P0.108 (Ian, 11 Dec 2026): the order of the Leading PE questions, so the area leads with guidance on improving
# PE (the proposed curriculum, getting started, choosing and building a curriculum) before pages under review.
AREA_ORDER_PAGES = {
    'leading-pe': ['teacher-knowledge-hub/primary-pe-planning-guide', 'teacher-knowledge-hub/how-to-assess-primary-pe', 'teacher-knowledge-hub/proposed-2028-primary-pe-curriculum',
                   'getting-started-as-a-pe-lead', 'teacher-knowledge-hub/pe-scheme-of-work', 'physical-education-curriculum-builder-workbook',
                   'teacher-knowledge-hub/choosing-an-ofsted-appropriate-pe-programme', 'where-did-our-pe-teachers-go'],    # P0.109: the four Active School articles first, in reading order, then the practical guides.
    'active-schools': ['teacher-knowledge-hub/creating-an-active-school', 'teacher-knowledge-hub/how-active-is-our-school',
                       'teacher-knowledge-hub/making-your-primary-school-more-active', 'how-can-i-get-my-head-teacher-on-board-in-becoming-a-more-active-school',
                       'resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day', 'how-can-i-fit-more-activity-into-the-primary-school-day',
                       'structured-active-play', 'how-can-i-use-standing-in-line-activities-in-a-primary-school',
                       'blog-how-to-build-an-active-school-without-creating-another-initiative', 'resource-hub/active-advent'],
}

# Cross-links shown in an area's question list: pages that live in another area (each page stays in one area
# only). (question, address, home area).
ALSO = {
    'leading-pe': [('How can I support teachers who aren’t PE specialists?', '/how-can-i-build-my-confidence-in-teaching-physical-education/', 'teaching-pe'),
                   ('What is physical literacy, and why does it matter?', '/teacher-knowledge-hub/what-is-physical-literacy/', 'teaching-pe'),
                   ('How do we create an Active School?', '/teacher-knowledge-hub/creating-an-active-school/', 'active-schools')],
    'teaching-pe': [('How do I assess progress in a PE lesson?', '/teacher-knowledge-hub/how-to-assess-primary-pe/', 'leading-pe'),
                    ('What does the proposed 2028 PE curriculum mean for my school?', '/teacher-knowledge-hub/proposed-2028-primary-pe-curriculum/', 'leading-pe')],
}


def by_area(area):
    pages = [p for p in PAGES if p['area'] == area]
    order = AREA_ORDER_PAGES.get(area)
    if order:
        pages.sort(key=lambda p: order.index(p['path']) if p['path'] in order else len(order))
    return pages
