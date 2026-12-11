#!/usr/bin/env python3
"""Build the six Knowledge Hub article previews in the Playground.

    python3 playground/make-kh-articles.py

P0.101 (11 Dec 2026), Ian's brief "Knowledge Hub: extended Playground development". Each page keeps its
existing address, video and download, and replaces the older page at that address in the Playground
only. Nothing on main or production changes.

Pilot articles (the final drafts of the Knowledge Hub review, 11 Dec 2026, word for word apart from
layout): Six principles of dance, Gymnastics for primary schools, Planning the perfect Sports Day.
Example articles (provisional editorial previews, from the existing page plus the approved Knowledge
Centre documents of 10 and 11 Dec 2026): Primary PE planning (Leading PE), Active learning methods
(Active Classrooms), Creating an Active School (Active Schools).

One presentation approach, not one template: every page starts with its question and a short answer,
then uses the parts that suit it (a video-led explainer, numbered steps, a planning checklist and
timetable, a set of method cards, a whole-school model). Every page ends with one relevant next step
into imoves, what to read next, and (Playground only) the preview notes listing what still needs
approval. Review points are highlighted placeholders, so no page can reach staging with one open.

Title, description, social tags, structured data and canonical are the live page's, unchanged; the
drafts' proposed titles and descriptions are shown in the preview notes for the SEO Manager.
"""
import knowledge as K
import shared as S
from shared import esc, ph

rv, P = K.rv, (lambda s: f'<p>{s}</p>')
def UL(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def OL(items): return '<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'


# =====================================================================================================
# 1. Six principles of dance (pilot) - /teacher-knowledge-hub/6-principles-of-dance
# =====================================================================================================
def dance():
    path = 'teacher-knowledge-hub/6-principles-of-dance'
    vid = K.video('9778ed716f0946c57c3b181d8947c43f', 'Six Principles of Dance', 'oqmwkzdt3u',
                  'Watch: the six principles in five minutes (5 min 11 s). Gaye Holmes explains each principle. Then two children show how they '
                  'combine in a simple circus-themed dance for 5 to 7 year olds.', colour='blue')
    hero = K.article_hero('dance', 'The six principles of dance: how to guide children to create their own dances',
        P('The six principles of dance are <strong>Travel, Turn, Jump, Stillness, Level and Gesture</strong>. imoves uses them as the building blocks '
          'of every primary dance. They give children a small set of movement ideas to work with, and they give you a simple way to prompt, shape '
          'and assess what children create.'), 'Six principles of dance', aside=vid)
    body = (
        P('In the video you’ll hear some older names for the principles: Travelling, Turning, Jumping and leaping, Balance and stillness, and Levels. '
          f'They are the same principles described below. Balance is part of Stillness. {rv("D1")}')
        + section_role()
        + K.download('6 Principles of Dance poster', '/images/downloads-2023/6-principles-of-dance.pdf',
                     'A free poster for your hall or classroom wall (PDF).', 'Download the free poster')
        + K.section('The six principles at a glance', K.table(['Principle', 'What it means', 'A prompt you could use'], [
            ['Travel', 'Moving from one place to another, using any movement: walking, skipping, sidestepping, galloping, crawling or rolling', '“How would your character travel across the room?”'],
            ['Turn', 'Any change of direction, from turning to face the side to a full spin', '“Can you turn to face a new direction?”'],
            ['Jump', 'Leaving the ground: two feet to two feet, two feet to one, one foot to two, or one foot to the other (a leap)', '“Show me a jump with a soft landing.”'],
            ['Stillness', 'Holding a clear shape, like a statue or a photograph. Balance, a controlled stillness on a small base such as one foot, is part of Stillness', '“Freeze in a shape that shows us who you are.”'],
            ['Level', 'Moving high, at mid-level, low or on the floor', '“Can you do that move at a low level?”'],
            ['Gesture', 'Movements that show a character, action, emotion or idea: the part of dance that tells the story', '“What would your character do with their hands?”'],
        ]) + P(f'{rv("D2")} The prompts are new wording.'), id='at-a-glance')
        + K.section('Where a dance can start',
            P('A dance can start from different places. Choose the one that suits your class and your topic:')
            + UL(['<strong>Music:</strong> its beat, mood or style suggests how to move.',
                  '<strong>Movement:</strong> a set of moves from a dance style, such as Bollywood, Jive or Disco, which children learn first.',
                  '<strong>A theme or topic:</strong> the circus, the Romans or a class story.',
                  '<strong>A stimulus:</strong> a character, a photograph, a picture, an object or a poem.'])
            + P('In a <strong>style</strong> dance, children usually learn the moves first, then use the principles to change and arrange them. '
                'In a <strong>topic</strong> dance, children usually start by creating movement for characters and ideas, using the principles as their “shopping list”.'))
        + K.section(f'Your role: from guiding to letting go {rv("D3")}',
            P('imoves uses four teaching methods. They run from the most teacher-led to the most creative, and one unit often uses more than one:')
            + K.table(['Method', 'What children do', 'What you do'], [
                ['Adding On', 'Learn a short dance one move at a time, adding each new move to the last', 'Lead the moves, or play the demonstration video'],
                ['Structured Moves, then a creative task', 'Learn three or four moves from a style, then put them in their own order in small groups and start to make formations', 'Introduce the moves, set the task, manage practice and sharing'],
                ['Pose and Transition', 'Hold a pose for 8 counts, move to a new pose for 8 counts, and repeat', 'Supply pictures and music, count, and prompt with the six principles'],
                ['Creative Freestyle', 'In small groups, create moves for each character in a story, then order them into a routine', 'Set the brief, ask questions, and choose good ideas to share'],
            ])
            + P('Most teachers start with the more guided methods and move towards the creative ones as their own and the children’s confidence grows. '
                'Read <a href="/what-teaching-methods-can-i-use-to-teach-primary-school-dance/">What teaching methods can I use to teach primary school dance?</a> for more detail.'))
        + K.section('Building a dance with the principles: the circus example',
            P('The video shows how this works. In a topic dance, you can guide children through four steps:')
            + K.steps([('Choose the character or story.', P('This gives you the gesture.')),
                       ('Ask how that character would travel, turn, jump or be still.', P('Take children’s ideas, and have the class try them, first without music and then with it.')),
                       ('Add different levels to those moves.', ''),
                       ('Use the regular beat and the slow beat to make the dance more dynamic.', '')], colour='blue')
            + K.table(['Character', 'Principles used', 'Ideas children might come up with'], [
                ['Clown', 'Level and Turn', 'Juggling, then bending low and spinning'],
                ['Tightrope walker', 'Stillness (balance) and Travel', 'Arms out, wobbling along a line, freezing on one foot'],
                ['Show horse', 'Travel and Jump', 'Prancing with knees high, leaping'],
                ['Strongman', 'Stillness (balance) and Level', 'Lifting a heavy weight from low to high and holding it'],
            ])
            + K.callout('Tip from the video', P('Each character can be danced for a set number of counts. The teacher suggests 32 to 64 counts at first, to help young children settle into the movement.'), 'blue'))
        + K.section('Developing the dance',
            P('Once children have a move, help them develop it by changing which principle it uses, or how:')
            + UL(['add a turn to a travel;', 'take a jump to a lower level;', 'hold a stillness for longer;', 'perform a gesture on the slow beat instead of the regular beat.'])
            + P('The principles give structure and variety, so the dance doesn’t become repetitive.'))
        + K.section('What to look for',
            P('When children perform, the principles become simple criteria:')
            + UL(['travel that covers the space with control;', 'turns with a clear change of direction;', 'jumps with safe landings;',
                  'stillness that is truly still;', 'clear changes of level;', 'gestures an audience can read.']))
        + K.section('How the principles grow from Reception to Year 6',
            UL(['<strong>Younger children</strong> explore one principle at a time.',
                '<strong>By Year 2</strong>, they combine them, for example travelling and jumping, or turning at different levels.',
                '<strong>In Key Stage 2</strong>, children combine several with increasing precision. They also use the four elements of dance (actions, space, dynamics and relationships) to develop ideas and show a mood or story to an audience.']))
        + K.section('Fitting the principles to the music',
            P('imoves dances follow the music’s structure:')
            + UL(['a <strong>regular beat</strong>;', '<strong>blocks of eight counts</strong>;', 'a <strong>32-count phrase</strong> that starts on “the Big One”.'])
            + P('Starting together on the Big One keeps everyone in time. Read <a href="/teacher-knowledge-hub/teaching-beat-and-phrase/">How do I teach the beat to the music?</a>'))
        + K.next_step('dance', 'Turn the six principles into complete lessons',
            P(f'The imoves Primary Dance programme gives you: {rv("D4")}')
            + UL(['over 200 ready-to-teach lessons across more than 60 styles and topics;',
                  'child-facing video demonstrations, so you don’t have to demonstrate every move yourself;',
                  'original music built for learning;', 'progressive planning and simple assessment from EYFS to Year 6.']),
            'dance-6-principles')
        + K.read_next([('How do I teach the beat to the music?', '/teacher-knowledge-hub/teaching-beat-and-phrase/'),
                       ('What teaching methods can I use to teach primary school dance?', '/what-teaching-methods-can-i-use-to-teach-primary-school-dance/'),
                       ('How to deliver dance as a non-specialist', '/how-to-teach-primary-school-dance/')])
    )
    notes = K.review_panel([
        ('D1', 'Imogen: approve the note explaining the older names heard in the video.'),
        ('D2', 'Imogen: approve the suggested prompts (new wording).'),
        ('D3', 'Imogen: check that the four-method table and “Where a dance can start” match how you want the methods described publicly. Both are drawn from the approved Dance document.'),
        ('D4', 'Imogen: confirm the programme figures (200+ lessons, 60+ styles and topics) are current. They are taken from the live /dance page.'),
        ('Video', 'Ian: captions and trimming or replacing the outdated end card are a separate decision. The video file is unchanged; no re-recording.'),
    ], kept=['The address', 'The video, unchanged', 'The poster download', 'The non-specialist reassurance', 'The circus example and the 32 to 64 counts advice', 'The reading links', 'The trial route'],
       changed=['The teacher’s guiding role is explained; children are not expected to invent everything', 'A “Where a dance can start” section covers music, movement, themes and stimuli', 'The four teaching methods are shown with the teacher’s role in each', 'Layout: the video beside the answer at the top'],
       seo=('The 6 principles of dance: a guide for primary teachers | imoves',
            'Travel, Turn, Jump, Stillness, Level and Gesture: six movement principles that help primary teachers guide children to create, develop and perform dance. Includes a five-minute video and a free poster.'))
    strip = K.preview_strip('Pilot article: final draft of 11 December 2026. Imogen’s review points are highlighted.')
    K.write(path, K.page(path, K.article(hero, body, notes, strip)))


def section_role():
    return K.section('You don’t need to be a dancer',
        P('You don’t need to be a dancer to teach with them. Your role is to guide:')
        + UL(['choose a starting point;', 'teach or show some moves;', 'set a clear task using the principles;', 'ask questions;',
              'pick out good ideas to share;', 'use the music to give the dance its structure.'])
        + P('Children then create movement within that structure. How much they create on their own grows as they gain confidence.'))


# =====================================================================================================
# 2. Gymnastics for primary schools (pilot) - /gymnastics-for-primary-schools
# =====================================================================================================
def gymnastics():
    path = 'gymnastics-for-primary-schools'
    hero = K.article_hero('teaching-pe', 'Gymnastics for primary schools: how to plan and teach a great lesson',
        P('A good primary gymnastics lesson has three parts:')
        + UL(['a <strong>warm-up</strong> linked to the skill;', 'a <strong>main activity</strong>, where children learn and practise a small number of movements;', 'a <strong>cool down</strong>.'])
        + P('Children should spend most of the lesson moving, in small groups, in a space set up safely for the activity. You don’t need to be a gymnast to teach it well. '
            'Planning, a few clear teaching points and good resources make the difference.'),
        'Gymnastics for primary schools', meta=f'By Imogen Buxton-Pickles, imoves {rv("G7")}')
    body = (
        K.download('Guide to gymnastics', '/files/downloads/guide-to-gymnastics.pdf',
                   'The free PDF guide with printable resources, including lesson plans.', 'Download the free guide',
                   note='Link corrected to the existing file; the PDF itself is unchanged.')
        + K.section('Worried about teaching gymnastics?',
            P('If you’re reading this, you probably want to teach gymnastics but aren’t sure where to start. You might:')
            + UL(['not feel confident enough to demonstrate the moves;', 'be unsure about keeping children safe;',
                  'not know how to structure a lesson or choose skills that suit the children’s age;', 'be unsure how to assess it.'])
            + P('This guide takes each of these in turn.'))
        + K.section('Four guiding principles',
            P('These four principles shape how imoves plans any PE lesson, including gymnastics:')
            + K.cards([('Start simple', P('Begin with the basic skills children need.')),
                       ('Practice makes perfect', P('Give children lots of chances to practise those skills in different ways.')),
                       ('Small is beautiful', P('Let children use equipment in small groups, cut waiting times and give everyone a chance to shine.')),
                       ('Fun, fun, fun!', P('Make every lesson a positive experience for everyone, teacher included.'))])
            + P('Following them stops you being swept towards a full performance before children can do the basic skills, and avoids many of the negative experiences children (and adults) can have in PE.'))
        + K.section('The five gymnastics topics',
            P('The imoves approach organises primary gymnastics into five topics: <strong>travelling</strong>, <strong>rolling</strong>, <strong>balancing</strong>, '
              '<strong>jumping</strong> and <strong>apparatus</strong>. For example, a rolling topic might include the teddy bear roll and the forward roll.')
            + K.callout(f'Skill demonstration: the teddy bear roll {rv("G6")}',
                P('This short clip shows one rolling skill, the teddy bear roll, on a mat. It demonstrates that skill only, not a whole lesson.')
                + P('<a href="https://youtu.be/e7EzEgKQssU" target="_blank" rel="noopener">Watch the teddy bear roll on YouTube</a> (34 seconds)'), 'orange'))
        + K.section('The seven-step approach', K.steps([
            ('Plan the lesson',
             P('Have a “toolbox” of activities ready for the warm-up, the main activity and the cool down. You won’t use them all, but having ideas ready means children are never left waiting, which is when most behaviour problems happen.')
             + P('Choose a topic and activities that suit the children’s age. Decide how you’ll demonstrate each movement and its technique: flashcards, a video, modelling it yourself, or asking a child to model it.')),
            ('Warm up',
             P('The warm-up gets bodies and minds ready. Use movements similar to the main activity, and recap previous learning.')
             + K.callout('Example for a travelling lesson', UL(['Children lead a partner around the room, one behind the other, changing pathway (direction) every five or six steps.',
                                                               'Leaders use their eyes to find space and don’t touch anyone else.', 'Say “freeze” to stop. Swap so both children lead.']), 'orange')),
            ('Main activity',
             P('Children learn and practise the movements that are the lesson’s main learning outcome. They can also link movements they have learned into sequences, practise them and perform them to the class.')
             + UL(['<strong>Don’t squeeze in too many movements.</strong> Children won’t remember the names or the technique. It is better to learn fewer, practise them and explore them in different ways.',
                   '<strong>Vary the practice:</strong> individual practice; children demonstrating before the class tries; teaching a partner; working in a group and putting the move into a formation; showcasing good ideas and hard work.',
                   '<strong>When children watch a demonstration,</strong> tell them two or three things to look for, such as straight arms or head up.',
                   f'<strong>Group size:</strong> try not to have more than four children in a group, so nobody waits too long for a turn. {rv("G3")}',
                   '<strong>Making it look good:</strong> encourage children to make their movements look good, for example arms straight and head up.',
                   '<strong>Sequences:</strong> older children can put moves into a sequence with a theme, set to themed music.',
                   f'<strong>Before using equipment,</strong> spend a few minutes reminding children how to stay safe, for example no jumping from the frame and only one person on a table or bench at a time. {rv("G2")}'])),
            (f'Cool down {rv("G4")}',
             P('Slow the movements down and reduce their range, so children’s heart rate, breathing and body temperature return towards normal before they go back to class. Some gentle stretching, relaxation or mindfulness can help children settle.')
             + P('<em>Example:</em> children choose a level and travel slowly into spaces. Finish with everyone travelling slowly at a high level, on the balls of their feet with arms high, stretching through the body.')),
            (f'Prepare the space and equipment {rv("G1")} {rv("G2")}',
             P('You may not always have as much space or equipment as you’d like, so have a plan B.')
             + UL(['<strong>Space:</strong> Make sure you have a large, clear space that is safe for the number of children in your class.',
                   '<strong>Mats:</strong> If children are working mainly on their feet, mats are not necessary. If they are putting their body on the floor, mats are essential, even if they are only thin exercise mats.',
                   '<strong>Crash mats:</strong> These are needed when children are jumping off equipment, doing assisted jumps using springboards or trampolines, or dismounting from equipment such as a beam or bars.',
                   '<strong>Small equipment:</strong> For items such as ribbons, hoops or balls, aim for one per child, or at least one between two. If children share, the child without the equipment should still be practising the move.',
                   '<strong>Large equipment:</strong> With items such as benches or a beam, set out a circuit around the room rather than one queue. Children perform a different move on each mat, beam and hoop, and wait until the child in front has moved off before they step on.'])
             + P('Always follow your school’s PE policy, risk assessment and recognised safe-practice guidance for physical education.')),
            (f'Assess simply {rv("G5")}',
             P('Many teachers find gymnastics assessment daunting, but it needn’t be. Rather than assessing every lesson, use:')
             + UL(['<strong>good questions in each lesson</strong> (formative assessment);', '<strong>a short assessment at the start and end of the topic</strong> (summative assessment).'])
             + P('<strong>Questioning</strong> is a key tool. Use it to check knowledge and understanding, invite discussion, give feedback and spot what each child needs next. Plan a few questions into your lesson, exactly as you would in any other subject.')
             + P('Children can also assess themselves with a simple checklist. <strong>Younger children</strong> answer yes or no. <strong>Older children</strong> use “doing it some of the time”, “doing it most of the time” or “doing it all of the time”.')
             + P('Collect the results into a class record so you can see progress across the topic and the year.')),
            ('Use good resources',
             P('Visual resources such as flashcards, videos and children modelling movements help children see what to do, and take some of the pressure off you.')),
        ], colour='orange'))
        + K.section('A final thought',
            P('After reading this, I hope you’re thinking “I can do this!” You may feel less worried about teaching gymnastics, and more confident about the structure and content of a lesson. '
              'If you’d like help, or someone to bounce ideas off, get in touch at <a href="mailto:imogen@imoves.com">imogen@imoves.com</a>.'))
        + K.next_step('pe', f'Gymnastics in imoves PE {rv("G7")}',
            P('Gymnastics is included in the imoves PE and Active School packages. It provides:')
            + UL(['step-by-step lessons that build skills safely;', 'child-facing demonstration videos, so you don’t have to demonstrate every move;',
                  'music mixes, flashcards, knowledge organisers and assessment tools;', 'skill progressions in travelling, rolling, jumping, balance, sequences and small apparatus.'])
            + P('The programme is flexible and runs over 6 to 10 weeks.'),
            'gymnastics-guide', extra='<p class="kh-next-more"><a href="/imoves-gymnastics/">Explore imoves Gymnastics</a></p>')
        + K.read_next([('How can I build my confidence in teaching PE?', '/how-can-i-build-my-confidence-in-teaching-physical-education/'),
                       ('Primary PE planning: a guide for teachers', '/teacher-knowledge-hub/primary-pe-planning-guide/'),
                       ('How can I use Pilates in PE?', '/how-can-i-use-pilates-in-pe-for-my-primary-school-children/')])
    )
    notes = K.review_panel([
        ('G1', 'Imogen with an experienced gymnastics reviewer: mats and crash mats are kept exactly as the current guidance states. Confirm they are correct and complete, including when crash mats are needed and whether springboards and trampolines should be mentioned at all.'),
        ('G2', 'Imogen with a gymnastics reviewer: equipment safety (rules examples, circuits and sharing). Confirm, and name which safe-practice guidance the page should refer to, if any.'),
        ('G3', 'Imogen with a gymnastics reviewer: “no more than four in a group”.'),
        ('G4', 'Imogen with a gymnastics reviewer: cool down. The claim that stretching “can reduce soreness” has been removed; confirm the remaining wording.'),
        ('G5', 'Imogen: assessment wording. “Some, most, all of the time” comes from the 2024 guide; the “beginning, developing and mastery” labels are omitted. Confirm against the current gymnastics assessment tools.'),
        ('G6', 'Imogen: the teddy bear roll clip is kept as a single skill demonstration, linked to YouTube as now (no new embed).'),
        ('G7', 'Before publication: confirm that Gymnastics is in the PE and Active School packages, the 6 to 10 weeks, the resource list, the 28-day trial, that the free PDF is current, and the author line.'),
    ], kept=['The address', 'The full teaching guidance: the worries, the four principles, the five topics, all seven steps and the example warm-up', 'The circuit, the questioning tip and the self-assessment',
             'The final thought and the contact', 'The free PDF', 'The teddy bear roll clip'],
       changed=['An answer-first opening and one h1', 'The missing topic list restored', 'The broken PDF link and the stray admin link fixed', 'The British Gymnastics home-page link removed',
                'One programme section at the end', '“Free for life account” replaced with the current trial', 'Two overclaims removed: “successfully fulfil national curriculum requirements” and “better for their bodies and their brains”'],
       seo=('Gymnastics for primary schools: how to plan and teach a great lesson | imoves',
            'A practical guide for non-specialist teachers: four guiding principles and a seven-step approach to planning, warm-ups, main activities, cool downs, space and equipment, and simple assessment. Free PDF guide.'))
    strip = K.preview_strip('Pilot article: final draft of 11 December 2026. Safety, apparatus, equipment and assessment points are not approved and are highlighted.')
    K.write(path, K.page(path, K.article(hero, body, notes, strip)))


# =====================================================================================================
# 3. Planning the perfect Sports Day (pilot)
# =====================================================================================================
def sports_day():
    path = 'resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day'
    hero = K.article_hero('active-schools', 'Planning the perfect Sports Day',
        P('A great primary Sports Day does three things:')
        + UL(['gives every child plenty of turns;', 'lets children compete against others of a similar age;', 'celebrates effort and teamwork as well as winning.'])
        + P('The imoves approach splits the day into two halves: <strong>traditional races and field events in the morning</strong>, and <strong>a carousel of short, varied activity stations in the afternoon</strong>, '
            'so every child finds something they enjoy. It is a starting point, not a fixed plan. Use as much of it as suits your school.'),
        'Planning the perfect Sports Day')
    body = (
        K.download('Sports Day planning guide', '/files/downloads-2023/planning-the-perfect-sports-day.pdf',
                   'A to-do list, team tables, morning and afternoon plans, scorecards, station ideas and an equipment list (PDF).', 'Download the free guide',
                   note=f'{rv("S1")} This is the current download, unchanged. The 2026 edition is not approved and does not replace it.')
        + K.section('Why two halves?',
            P('Traditional races give children the buzz of friendly competition and a link with school tradition. Not every child will stand on the podium, though. '
              'The afternoon carousel is about taking part, discovering new activities and showing the School Games Values. Together, the two halves give every child a role and a chance to shine. '
              'The bigger aim is a love of being active that lasts long after Sports Day.'))
        + K.section('Adapting it to your school', K.cards([
            ('Short on time', UL(['run the morning races only;', 'or run the carousel only;', 'or shorten each station.'])),
            ('Short on space', UL(['use fewer lanes (the guide includes tables for six lanes as well as eight);', 'split relays into KS1 and KS2 races;', 'use indoor stations in the hall.'])),
            ('Small or large school', UL(['teams can be organised by class or mixed across years;', 'you can have more than one team per colour;', 'change the number of stations to match the number of groups.'])),
            ('Different weather', P('Many carousel activities work indoors.')),
        ]))
        + K.section('Planning checklist', OL(['Look at the indoor and outdoor space you have.', 'Count the children taking part.', 'Split the children into teams.',
            'Plan the morning and afternoon events.', 'Work out how many staff and volunteers you need.', 'Organise the equipment for each event.', 'Plan the afternoon rotation.',
            'Organise medals, prizes or certificates for participation and for winners.', 'Send invitations and any consent forms to parents and carers.',
            'Share the plan with all staff involved.', 'Set up before or on the day.']))
        + K.section('Teams',
            P('The guide uses four colour teams: Red, Blue, Green and Purple. You can have more than one team of each colour.')
            + UL(['<strong>Teams can mix year groups</strong> to encourage children to mix, while children still <strong>race against others in their own year group</strong>: Year 1 against Year 1, Year 2 against Year 2, and so on.',
                  '<strong>Relays:</strong> bring each team back together and spread runners around the track. On a small track, run separate KS1 and KS2 relays, or pair a KS1 child with a KS2 child to run together.']))
        + K.section('A sample morning: races and field events',
            P('Children complete each race, then the field event running alongside it, before returning to their base.')
            + K.table(['Time', 'Race', 'Field event alongside'], [
                ['9:30 to 9:50', 'Flat sprint', 'Long jump'], ['9:55 to 10:15', 'Egg and spoon', 'Shot put'], ['10:20 to 10:40', 'Sack race', 'Discus'],
                ['10:45 to 11:05', 'Relay', 'High jump'], ['11:10 to 11:30', ph('[Review S2]'), 'Javelin']])
            + P('<strong>Race order:</strong> run all the races of one kind with every group before starting the next kind. For example, run all the flat races, then all the egg and spoon races.')
            + P('<strong>Scoring:</strong> 3 points for 1st, 2 for 2nd and 1 for 3rd.')
            + K.callout('Not yet in this plan', P(f'{rv("S2")} The 2023 timetable also includes a wheelbarrow race (11:10) and tug of war (11:30 to 12:00). They are left out here until the safe-practice review. Equipment for the throwing events is confirmed in the same review.'), 'pink'))
        + K.section('A sample afternoon: the activity carousel',
            P('Stations run for up to 10 minutes each, with 2 minutes to move on.')
            + UL(['Each team starts at a different station and moves round in the same direction, following a logical route around the school.',
                  'Signal changeovers with a whistle or an announcement.', 'Make sure every station has an adult.'])
            + '<h3>Station ideas</h3>'
            + P('Skipping · bean bag toss · hula hoops · imoves Active Blasts · Boccia · indoor kurling · balloon pop · frisbee golf · obstacle course · cricket · long jump · football dribble · penalty shoot-out · netball shots · a rest station. The guide lists many more, with equipment.')
            + K.callout('Scoring values, not winning', P('At each station, teams earn 1 or 2 points for showing the School Games Values: Passion, Self-Belief, Respect, Honesty, Determination and Teamwork. It is quick for adults to score and rewards effort and teamwork.'), 'pink'))
        + K.section('Map it out',
            P('A simple map helps children, staff and visitors find every event.')
            + OL(['Take a screenshot of your school grounds from an online map.', 'Mark each station with a number or symbol.', 'Use colours for indoor and outdoor activities.', 'Add a key.']))
        + K.section('Making Sports Day inclusive',
            K.table(['Principle', 'What it looks like'], [
                ['Everyone takes part', 'Several turns for every child, little waiting, nobody only watching'],
                ['Fair competition', 'Children race others of a similar age; team scores mean every contribution counts'],
                ['Different strengths', 'Activities that reward precision, balance, rhythm and strategy as well as speed'],
                ['Personal challenge', 'Children can aim to beat their own previous score or distance'],
                ['Celebrate more than winning', 'Recognise effort, values, improvement and teamwork alongside placings']])
            + P(f'{rv("S3")} Guidance on adapting events for individual children (SEND) needs specialist input before anything is added.'))
        + K.section('Parents and carers',
            P('Parents and carers add to the atmosphere, especially in the afternoon, when they could help earn extra points for their child’s team. Agree simple ground rules beforehand: parents are there as encouraging spectators or supportive participants, not sideline referees or critics.'))
        + K.section('After the day',
            P('Ask: what will children do differently next week because of Sports Day? A station that introduced Boccia, frisbee golf or an Active Blast can become a new lunchtime zone, club or classroom routine.'))
        + K.next_step('school', 'How imoves can help',
            UL(['<strong>On the imoves platform:</strong> the Sports Day area includes the planning guide, four Sports Day Active Blasts, and running, jumping, throwing and mini-station resources for KS1 and KS2.',
                '<strong>Through the year:</strong> Active School and Active Blasts help keep children moving every day, not just on Sports Day.']),
            'sports-day', extra='<p class="kh-next-more"><a href="/active-blasts/">Explore Active Blasts</a></p>')
        + K.read_next([('Creating an Active School', '/teacher-knowledge-hub/creating-an-active-school/'),
                       ('How can I get more children active at breaktime?', '/structured-active-play/'),
                       ('How can I fit more activity into the school day?', '/how-can-i-fit-more-activity-into-the-primary-school-day/')])
    )
    notes = K.review_panel([
        ('S1', 'The download stays exactly as it is. The corrected 2026 edition is published at the same address only once its ten corrections (P1 to P10 in the review) are made and approved. The 2026 PDF is not presented as approved anywhere on this page.'),
        ('S2', 'Imogen with a specialist: safe-practice review of the wheelbarrow race and tug of war, the throwing events’ equipment, and the activities listed for the PDF (archery, darts, dodgeball, blindfolded walk).'),
        ('S3', 'Imogen with a SEND specialist: adapting events for individual children and the inclusive framing, including how wheelchair basketball is presented.'),
        ('Sponsor', 'Ian: the Davies Sports sponsor panels and the “20% off” banner in the 2026 PDF (P1, P9), and the profitability, entrance-fee and stall wording (P4, P8). None of it appears on this page.'),
    ], kept=['The address and the PDF address', 'The two-part approach and its rationale', 'The teams, same-year racing and relay advice', 'The race order, timings, carousel rotation and values scoring',
             'The map idea', 'The parents’ ground rules', 'The planning checklist'],
       changed=['Presented as the imoves approach, with “Adapting it to your school”', 'The practical guidance moved onto the page', 'An inclusion table and “After the day”', 'Product links',
                'The profitability, entrance-fee and sponsorship paragraph removed'],
       seo=('Planning a primary school Sports Day: ideas, agenda and free guide | imoves',
            'The imoves approach to an inclusive primary Sports Day: traditional races in the morning and a carousel of activity stations in the afternoon, with a planning checklist, sample timetable, event ideas, scoring and a free guide.'))
    strip = K.preview_strip('Pilot article: final draft of 11 December 2026. Safe-practice, inclusion and sponsor decisions are outstanding and highlighted.')
    K.write(path, K.page(path, K.article(hero, body, notes, strip)))



# The sample year (P0.106, Ian's brief "Fundamental movement skills and physical literacy", 11 Dec 2026).
# The i-unit order, physical focus and PLO focus for ages 7 to 8 are the approved Holistic PE document's
# Year 3 table (section 1, verified on the platform). The second-lesson column is an editorial example only.
YEAR3 = [
    ('Autumn 1', 'imove', 'Agility and fitness: reaction and response, jumping and landing', 'Control and consistent movements', 'Games'),
    ('Autumn 2', 'ipractise', 'Coordination: footwork; strength and balance: one-leg balance', 'Perseverance and resilience', 'Dance'),
    ('Spring 1', 'icommunicate', 'Coordination: send and receive; counter balance with a partner', 'Listening, encouragement and feedback', 'Gymnastics'),
    ('Spring 2', 'icreate', 'Strength and balance: floorwork; locomotion: balancing along a line', 'Creativity, adaptation and creation', 'Games'),
    ('Summer 1', 'ithink', 'Ball skills; seated balance', 'Identifying, prioritising and evaluating', 'Athletics'),
    ('Summer 2', 'iexercise', 'Posture; equipment tracking', 'Knowledge about exercise and lifestyle', 'OAA'),
]


def year_map():
    """The sample year as a picture: the skills foundation running under the whole year, the leading
    i-unit and its focus for each half term, the second lesson applying the skills, and the four
    connected kinds of learning underneath. Stacks on a phone."""
    terms = ''.join(
        f'<li><p class="kh-year-term">{h}</p>'
        f'<div class="kh-year-build"><p class="sr-only">Lesson 1, Holistic PE, leading i-unit:</p>'
        f'<p class="kh-year-unit">{u}</p><p class="kh-year-focus">{f}</p>'
        f'<p class="kh-year-plo"><span>Personal focus:</span> {plo}</p></div>'
        f'<div class="kh-year-apply"><p class="kh-year-act"><span class="sr-only">Lesson 2, for example: </span>{act}</p></div></li>'
        for h, u, f, plo, act in YEAR3)
    whole = ''.join(f'<li><strong>{k}</strong> {v}</li>' for k, v in [
        ('Physical', 'moving with growing control, skill and fitness'),
        ('Cognitive', 'tactics, decisions, creating and evaluating'),
        ('Social', 'communicating, teamwork, fairness and leadership'),
        ('Emotional', 'confidence, perseverance, resilience and enjoyment')])
    return (f'<figure class="kh-year" aria-labelledby="kh-year-cap">'
            f'<figcaption id="kh-year-cap"><strong>An example year at ages 7 to 8 (Year 3).</strong> Skills run through the whole year; each half term one i-unit leads, and the second lesson applies the skills. {rv("L4")}</figcaption>'
            '<div class="kh-year-found"><p class="kh-year-tag">All year, every lesson: the foundation</p>'
            '<p><strong>Fundamental movement skills</strong> of locomotion (such as running and jumping), stabilisation (such as balancing and landing) and manipulation (such as throwing and catching): '
            'revisited, practised, refined and applied.</p></div>'
            '<div class="kh-year-key" aria-hidden="true"><span class="k1"><i></i>Lesson 1: Holistic PE builds the skills, with one i-unit leading</span><span class="k2"><i></i>Lesson 2: other activities apply them (for example)</span></div>'
            f'<ol class="kh-year-terms">{terms}</ol>'
            f'<div class="kh-year-whole"><p class="kh-year-tag">Connected in every lesson</p><ul>{whole}</ul></div>'
            '</figure>')

# =====================================================================================================
# 4. Primary PE planning (Leading PE example) - /teacher-knowledge-hub/primary-pe-planning-guide
# =====================================================================================================
def pe_planning():
    path = 'teacher-knowledge-hub/primary-pe-planning-guide'
    hero = K.article_hero('leading-pe', 'Primary PE planning: how to plan a progressive curriculum and choose a scheme of work',
        P('Good primary PE planning sets out what children will learn from EYFS to Year 6, how each unit builds on the last, and how teachers will see progress. '
          'It should cover a broad range of activities, be adaptable for every child, and be simple enough for a non-specialist teacher to pick up and deliver.')
        + P('Whether you are a PE lead planning the whole-school curriculum or a class teacher preparing your next lesson, this guide covers what a good plan includes, a sample year, '
            'and what to look for if you are choosing a scheme of work.'),
        'Primary PE planning')
    body = (
        K.section('Why planning matters',
            P('A structured PE curriculum helps children develop the physical skills, confidence and understanding they need to enjoy being active. It can:')
            + UL(['develop fundamental movement skills such as balance, coordination, agility, running, jumping, throwing and catching;',
                  'build confidence and enjoyment by giving children opportunities to practise, improve and experience success;',
                  'develop personal and social skills, including teamwork, communication, resilience and decision-making;',
                  'support inclusion, with activities that can be adapted to different abilities and needs;',
                  'make sure children build on their learning from EYFS through to Year 6.'])
            + P('Without it, lessons can become repetitive and progression inconsistent. Good planning gives teachers a clear direction while leaving room to adapt lessons to their pupils.'))
        + K.section('What a good PE plan includes', K.steps([
            ('Alignment with the National Curriculum', P('Your plan should meet the requirements of the National Curriculum for PE at KS1 and KS2, with age-appropriate physical development in EYFS. A clear scheme of work shows what children need to learn, how lessons connect and how skills develop through primary school.')),
            ('Breadth', P('Fundamental movement skills and games; dance and gymnastics; athletics and sports-specific activities; outdoor and adventurous activities (OAA); Pilates, yoga and fitness. Activities should suit children’s developmental stage and grow with their abilities.')),
            ('Progression and inclusion', P('Each unit builds on previous learning and becomes progressively more challenging. Lessons should be adaptable, so children with different abilities, confidence and additional needs can take part and make progress.')),
            ('Simple assessment', P('Clear learning objectives, practical observation and straightforward tools help teachers see what children can do and what they need next, without unnecessary paperwork.')),
        ], colour='purple'))
        + K.section('A sample year',
            P('Many primary schools plan two curriculum PE lessons each week. In imoves PE, fundamental movement skills are not a topic that is taught in the autumn and then left behind. '
              'They are the foundation that runs through the whole year: one lesson builds them, and the other gives children more chances to revisit, practise, refine and apply them in different activities.')
            + year_map()
            + UL(['<strong>A foundation, not a phase:</strong> every Holistic PE lesson develops fundamental movement skills, whichever i-unit is leading. '
                  'Lessons run from an activity, to the skill, to the activity again with the skill, so children use what they learn straight away.',
                  '<strong>One i-unit leads each half term:</strong> imove, ipractise, icommunicate, icreate, ithink and iexercise each take a turn at the front, with their own physical focus and Personal Learning Objective. The order shifts as children get older; the example shows ages 7 to 8.',
                  '<strong>The second lesson applies the skills:</strong> dance, gymnastics, games, athletics, outdoor and adventurous activities (OAA) and Pilates all draw on the same movement skills, in new contexts.',
                  '<strong>Links to sport:</strong> the progression documents show which sports each skill feeds into. At ages 7 to 8, for example, footwork and one-leg balance link to football, rugby, tennis and basketball.',
                  f'<strong>The whole child, together:</strong> physical, cognitive, social and emotional learning happen in the same lessons, often in the same activity {rv("L5")}.'])
            + P('This is one example, not a timetable to follow. Adapt it to your pupils’ needs, facilities and long-term plans, including swimming and water safety at Key Stage 2. '
                'What matters is a broad, progressive curriculum rather than repeating the same activities each year.'))
        + K.section(f'Choosing a scheme of work {rv("L1")}',
            P('A good scheme should do more than provide lesson plans. It should help teachers understand what children need to learn, how their skills develop and how to adapt activities so every child can take part. '
              'The best scheme for your school isn’t necessarily the one with the most resources; it’s the one your teachers can use effectively and consistently.')
            + '<h3>Questions to ask before you choose</h3>'
            + K.table(['Question', 'What to look for'], [
                ['Curriculum coverage', 'The activities and age groups you need, from EYFS to Year 6'],
                ['Clear progression', 'How skills, knowledge and understanding develop from year to year'],
                ['Teacher confidence', 'Could a non-specialist pick up a lesson and deliver it without hours of preparation?'],
                ['Video demonstrations', 'Practical demonstrations that help teachers and children understand movements'],
                ['Inclusion and SEND', 'Lessons that can be adapted for different physical abilities, confidence and additional needs'],
                ['Simple assessment', 'Recording progress without unnecessary paperwork'],
                ['Teacher CPD and support', 'Training, tutorials and guidance to build staff confidence'],
                ['Flexibility', 'Adaptable to your facilities, equipment, timetable and pupils'],
                ['Value for money', 'Whether lessons, assessment, videos and CPD are included or charged separately'],
                ['Whole-school access', 'Whether every teacher can use the resources'],
            ])
            + K.callout('A simple test before you buy', P('Give a sample lesson to a teacher who isn’t particularly confident teaching PE. Can they understand the learning objectives, prepare the equipment and deliver the activity without extensive extra planning? Their feedback may tell you more than a long list of features.'), 'purple')
            + '<h3>Mistakes to avoid</h3>'
            + UL(['<strong>Choosing on the number of lessons alone.</strong> The quality of progression, guidance and accessibility matters more than quantity.',
                  '<strong>Focusing only on sports.</strong> Children also need fundamental movement skills, creativity, coordination, balance and physical confidence.',
                  '<strong>Overlooking teacher support.</strong> A curriculum document cannot deliver a lesson.',
                  '<strong>Assessment that is too complicated.</strong> If recording progress takes longer than teaching, question the approach.',
                  '<strong>Leaving inclusion until later.</strong> It shouldn’t depend on individual teachers adapting activities after the scheme is bought.'])
            + P('For the full set of questions and answers, read <a href="/teacher-knowledge-hub/pe-scheme-of-work/">Primary PE scheme of work: how to choose the right programme for your school</a>.'))
        + K.next_step('pe', 'A ready-made, progressive PE curriculum',
            P(f'imoves Primary PE is an afPE Approved Curriculum Resource {rv("L2")} with progressive planning from EYFS to Year 6:')
            + UL(['ready-to-teach units covering fundamental movement skills, games, dance, gymnastics, athletics, OAA, Pilates and yoga;',
                  'child-facing video demonstrations for pupils and less confident teachers;', 'simple assessment tools to recognise progress and next steps;',
                  'on-demand teacher CPD, and whole-school access for every teacher.']),
            'pe-planning')
        + K.read_next([('Primary PE scheme of work: how to choose the right programme', '/teacher-knowledge-hub/pe-scheme-of-work/'),
                       ('What are Ofsted looking for in a PE programme?', '/teacher-knowledge-hub/choosing-an-ofsted-appropriate-pe-programme/'),
                       ('I’m new to the role of PE lead. Where do I start?', '/getting-started-as-a-pe-lead/'),
                       ('PE Curriculum Builder workbook', '/physical-education-curriculum-builder-workbook/')])
    )
    notes = K.review_panel([
        ('Provisional', 'Ian and Imogen: a provisional editorial preview, not an approved publication. It follows Ian’s decision that /primary-pe targets “primary PE planning” searches and this guide covers how to plan and how to choose a scheme.'),
        ('L1', 'The scheme-of-work questions are condensed from /teacher-knowledge-hub/pe-scheme-of-work, which stays at its own address, unchanged and not redirected. Whether the two pages are later combined is a separate decision.'),
        ('L2', 'Confirm the date and scope of the afPE Approved Curriculum Resource status before publication (Holistic PE document, H10). The wording is the live page’s.'),
        ('L3', 'Imogen: confirm the activity list (including Pilates and yoga) still matches the current PE programme.'),
        ('L4', 'Imogen: the sample year now shows the six i-units as a continuing foundation (Year 3 order, physical focus and PLO focus from the approved Holistic PE document, section 1). The second-lesson activities are an editorial example: confirm they are a sensible illustration.'),
        ('L5', 'Imogen: the four connected kinds of learning (physical, cognitive, social, emotional) follow Ian’s brief and the draft 2028 curriculum’s rationale; the approved whole-child model has six dimensions. Confirm this wording for a teacher audience.'),
    ], kept=['The address, title and description', 'The why, the four components and the swimming note', 'The product description (afPE status, videos, assessment, CPD)', 'The reading links'],
       changed=['An answer-first opening', 'The duplicated “Challenges” section (it repeated the assessment text) removed', 'The four “Linking imoves” sections folded into one next step',
                'A short “Choosing a scheme of work” section, from the scheme-of-work page', 'The sample year redesigned (P0.106): fundamental movement skills shown as a foundation all year, with the six i-units leading in turn and other activities applying the skills', 'The PE and sport premium note removed (outdated funding content, P0.105)', 'Repeated trial links reduced to one'])
    strip = K.preview_strip('Example article (Leading PE): a provisional editorial preview built from the existing page.')
    K.write(path, K.page(path, K.article(hero, body, notes, strip)))


# =====================================================================================================
# 5. Active learning methods (Active Classrooms example) - /what-teaching-methods-can-i-use-in-active-learning
# =====================================================================================================
def active_classrooms():
    path = 'what-teaching-methods-can-i-use-in-active-learning'
    vid = K.video('111886476217645644ccc5772931c1a4', 'Teaching Methods For Activity in the Classroom', 'acee3gzot9',
                  'Watch: Imogen introduces the imoves active teaching methods.', colour='red')
    hero = K.article_hero('active-classrooms', 'What teaching methods can I use in active learning?',
        P('Active learning builds movement into the lesson itself, so children practise, explore and show what they know on their feet. '
          'Start with a simple format such as Choose Between, keep the learning objective at the centre, and build up from there.')
        + P('Here are the imoves methods, what each is best for, and how to get started without losing control of the class.'),
        'Active learning methods', aside=vid)
    body = (
        K.section('Active learning or a movement break?',
            P('Both get children moving, but they do different jobs:')
            + K.table(['', 'Active learning', 'Movement break'], [
                ['Purpose', 'Supports the lesson’s learning objective through movement', 'Changes children’s state: re-energise, refocus or calm'],
                ['When', 'Inside the lesson, as the practice, exploration or check', 'Between or within lessons, at any point'],
                ['Length', 'As long as the learning task needs', 'Short: 2 to 10 minutes'],
                ['Success looks like', 'Better understanding or practice of the objective', 'Children ready to learn afterwards'],
            ])
            + P('Many teachers start with short movement breaks, such as <a href="/active-blasts/">Active Blasts</a>, so children get used to moving in the classroom, then add active learning over the next few weeks.'))
        + K.section(f'The imoves methods {rv("AC1")}', K.cards([
            ('Choose Between', P('Children answer a question with a movement: jump up if true, crouch down if false.') + P('<strong>Best for:</strong> quick checks and misconceptions. The easiest way to start.')),
            ('Word Action Games', P('Words or ideas are given actions, or children act out stories and poems. For formal and informal speech, children march on the spot for a formal word and freestyle dance for an informal one.') + P('<strong>Best for:</strong> spelling, vocabulary, grammar, poetry.')),
            ('Circuits', P('10 or 12 cards around the room, each with a problem in literacy, maths or science. Small groups spend one to three minutes at each, then move on.') + P('<strong>Best for:</strong> mixed practice and revision.')),
            ('Data Collection Circuits', P('Data cards are placed at different heights and in awkward but safe places, such as under tables or on shelves, so children bend, stretch and reach to collect the data.') + P('<strong>Best for:</strong> statistics and finding information.')),
            ('Team Games', P('Relays and team challenges built around an objective, such as sorting objects into hoops for different materials.') + P('<strong>Best for:</strong> classification, facts, vocabulary. Needs more space.')),
            ('Drama', P('Children act out events, processes or stories, sharing their ideas in groups.') + P('<strong>Best for:</strong> English, history, science processes, and building confidence.')),
            ('Music', P('Songs and raps with actions help children learn and remember content, and work with older children as well as younger ones.') + P('<strong>Best for:</strong> rules, facts, times tables.')),
            ('Discovery', P('Walk and talk while discussing a question, around the room or outdoors.') + P('<strong>Best for:</strong> discussion, reasoning, reflection.')),
        ]) + K.callout('Top and Tail', P('Begin and end a learning outcome with a short dance or set of moves (two to three minutes), for example a times-tables dance before and after maths problems. It works best when the dance also rehearses the content.'), 'red'))
        + K.section('Choosing the right method',
            P('Start with the learning objective, then choose movement that supports it:')
            + K.table(['What the lesson needs', 'Methods that usually fit'], [
                ['A quick check of a fact or rule', 'Choose Between, Word Action Games'],
                ['Practice across several examples', 'Circuits, Team Games'],
                ['Exploring or gathering information', 'Data Collection Circuits, Discovery'],
                ['Explaining or representing an idea', 'Drama, Music'],
                ['Consolidation at the end of a unit', 'Circuits, Top and Tail, songs revisited']])
            + P('This is a guide to choosing, not a rule.'))
        + K.section('Getting started', K.steps([
            ('Make some space', P('Clear bags, trays and unused furniture so children can move safely. Standing behind chairs is enough for Choose Between and Word Action Games; circuits need stations around the room.')),
            ('Teach a start and stop signal', P('Practise a consistent signal, such as a sound, a hand up or a countdown, before you add any content.')),
            ('Start small', P('Begin with Choose Between, and with one or two activities a week. Run a new format once with easy content so children learn the routine before the thinking gets harder.')),
            ('Settle afterwards', P('End with a drink and a calm moment, such as short breathing or stillness, before the next task.')),
        ], colour='red'))
        + K.section('What if the class gets over-excited?',
            P('Some classes are over-excited when movement is first introduced, and behaviour may be unsettled for a while before it settles. Many classes won’t show this at all. If yours does:')
            + UL(['stay calm and keep going: it is usually temporary;', 'establish routines before content;', 'set clear, shared expectations beforehand;',
                  'adapt the activity: shorten it, lower the intensity or switch to a simpler format;',
                  'offer children alternative ways to take part, and follow your school’s behaviour and SEND policies.'])
            + P('Withholding physical activity is not the default response to behaviour difficulties. Read more in <a href="/how-can-i-manage-behaviour-during-active-lessons/">How can I manage behaviour during active lessons?</a>'))
        + K.section('What the research says',
            P('Research generally finds that physically active learning makes lessons more active and improves children’s on-task behaviour, although results vary between studies. '
              'Some studies find small gains in attainment, especially in maths. Studies have generally not found that active lessons reduce attainment on average, but this is not a guarantee for every intervention. '
              'imoves uses movement because it makes learning more active, engaging and visible, and because it adds to children’s daily activity, not because it guarantees higher test scores.'))
        + K.next_step('learning', 'Active lessons ready to teach',
            P('imoves Active Learning has active lessons in maths, English, science and humanities, organised by year group and topic, with PSHE and wellbeing included. '
              'For short movement breaks, <a href="/active-blasts/">Active Blasts</a> are follow-along videos you can play at any point in the day.'),
            'active-learning-methods')
        + K.read_next([('How can I manage behaviour during active lessons?', '/how-can-i-manage-behaviour-during-active-lessons/'),
                       ('How can I set up my classroom for active lessons?', '/how-can-i-set-up-my-classroom-for-active-lessons-with-my-primary-school-class/'),
                       ('What can I do to make my lessons more active?', '/primary-school-active-learning-ideas/'),
                       ('Active maths: learning by doing', '/blog-active-maths-learning-by-doing-not-just-thinking/')])
    )
    notes = K.review_panel([
        ('Provisional', 'Ian and Imogen: a provisional editorial preview, not an approved publication. Built from the existing page and the approved Active Learning document (10 Dec 2026).'),
        ('AC1', 'The methods follow the approved core set (Choose Between, Word Action Games, Circuits, Data Collection Circuits, Team Games, Drama, Music, Discovery), with Top and Tail as a supporting technique. The video, unchanged, still presents the older list of eight (with Top and Tail, without Discovery). Confirm this is acceptable alongside the video.'),
        ('AC2', 'Imogen: the full video transcript is no longer on the page; its examples are in the method cards. Confirm whether the transcript should stay (for example in a “Read the transcript” section) for accessibility.'),
        ('AC3', 'Confirm the Active Learning product description (subjects, PSHE and wellbeing) against the current package.'),
    ], kept=['The address, title and description', 'The video, unchanged', 'The eight methods from the video and their examples (formal and informal speech, data cards under tables, materials relay, times tables)'],
       changed=['An answer-first opening with the video beside it', '“Free for life account” replaced with the current trial', 'The approved distinction between active learning and movement breaks, choosing a method, getting started and behaviour',
                'Claims that children “will actually become better behaved” replaced with the approved evidence wording'])
    strip = K.preview_strip('Example article (Active Classrooms): a provisional editorial preview built from the existing page and the approved Knowledge Centre document.')
    K.write(path, K.page(path, K.article(hero, body, notes, strip)))


# =====================================================================================================
# 6. Creating an Active School (Active Schools example) - /teacher-knowledge-hub/creating-an-active-school
# =====================================================================================================
# P0.109 (Ian, 11 Dec 2026, "Complete the Playground Experience"): the four Active School articles, from the four drafts in
# the Knowledge Hub plan (written from the approved Active School document, 11 Dec 2026). The Active School Review is not
# mentioned on any page and nothing implies it is available: none of its questions, response options, recommendation logic,
# action library or school-specific process is reproduced. The four pages link to one another.
AS_PATH = 'teacher-knowledge-hub/creating-an-active-school'
HOW_PATH = 'teacher-knowledge-hub/how-active-is-our-school'
START_PATH = 'teacher-knowledge-hub/making-your-primary-school-more-active'
ONBOARD_PATH = 'how-can-i-get-my-head-teacher-on-board-in-becoming-a-more-active-school'
AS_LINKS = {
    'create': ('Creating an Active School', f'/{AS_PATH}/'),
    'how': ('How active is our school? A simple way to find out', f'/{HOW_PATH}/'),
    'start': ('Where should we start making our school more active?', f'/{START_PATH}/'),
    'onboard': ('How can I get my head teacher and colleagues on board?', f'/{ONBOARD_PATH}/'),
}
def asl(key, text=None):
    t, h = AS_LINKS[key]
    return f'<a href="{h}">{text or t}</a>'


def new_head(path, h1, title, desc, about):
    """The head for a new page at a new address: no live page to copy. No dates, authors or ratings are claimed."""
    about_j = ','.join(f'"{a}"' for a in about)
    ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Article",'
          f'"headline":"{h1}","about":[{about_j}],'
          '"author":{"@type":"Organization","name":"imoves"},"publisher":{"@type":"Organization","name":"imoves"},'
          f'"mainEntityOfPage":"https://imoves.com/{path}"' '}</script>')
    return dict(title=title, desc=desc, meta='', ld=ld, canonical=f'https://imoves.com/{path}')


def as_review_common():
    return ('AS-R', 'The Active School Review is not mentioned, as the plan proposed, pending Ian’s decision. Nothing on this page lists or paraphrases its questions, '
                    'response options, recommendation logic, action library or school-specific process, and nothing says it is available or included in a subscription.')


def active_school():
    path = AS_PATH
    hero = K.article_hero('active-schools', 'Creating an Active School',
        P('An Active School makes physical activity a normal, enjoyable part of every child’s school day: in lessons, PE, play, clubs and events. '
          'It is built gradually from what the school already does, not launched as another initiative.')
        + P('Most primary schools already have plenty of moments when children could move: the start of the day, lessons, lining up, breaktimes, lunchtimes and clubs. '
            'Becoming an Active School is about using those moments well, for every child. Our short version: <strong>use the moments already there</strong>.'),
        'Creating an Active School')
    body = (
        K.section('More than a school with lots of activities',
            P('A school can run many clubs and a big Sports Day and still not be an Active School. The difference is less about what is offered and more about what actually happens, and for whom.')
            + K.table(['A school that offers lots of activities', 'An Active School'], [
                ['Activity happens mostly in PE, clubs and events', 'Activity is part of <strong>every day</strong>, in lessons, between lessons and at break as well'],
                ['Success is judged by what is on offer', 'Success is judged by <strong>who takes part and what children experience</strong>'],
                ['Keen, confident children do most of it', 'Activities are chosen so that <strong>every child can and wants to join in</strong>'],
                ['A few enthusiasts run it', '<strong>Leaders and staff share it</strong>'],
                ['Activity is done to children', '<strong>Children have a say</strong>, and the school acts on what it hears'],
            ]))
        + K.section('The five areas of an Active School',
            P('These are connected parts of one school day, not five separate projects. Leadership, staff confidence and listening to children support every other area.')
            + K.cards([
                ('Active Classrooms', P('Movement within learning, short movement breaks and active transitions, in every class.') + P('<em>Ideas:</em> Active Blasts; Choose Between and circuits in lessons; a marching rhyme while lining up.')),
                ('High-quality PE', P('The PE children actually receive, taught progressively and confidently. Everyday activity adds to PE; it never replaces it.') + P('<em>Ideas:</em> small-sided games and mini-games to cut waiting; start simple and give lots of practice.')),
                ('Active Play', P('Breaktimes and lunchtimes with varied choices and room for children’s own play, with adults helping children who hold back.') + P('<em>Ideas:</em> activity zones such as ball games, creative play and dance; supervisors who facilitate play; children suggesting new zones.')),
                ('Wider Experiences', P('Clubs, events and inspiring experiences through the year, with fair access. Active travel can be part of this.') + P('<em>Ideas:</em> a wheelie club with bikes and scooters; Pilates for kids; walking buses; Sports Day.')),
                ('Making It Happen', P('Leaders who make movement a shared priority, and a school that listens to children.') + P('<em>Ideas:</em> a lead and a few ambassador teachers who try things first and share them; a children’s activity forum.')),
            ]))
        + K.section('Across the school day', K.table(['Part of the day', 'What it is for', 'Example'], [
            ['<strong>Before school</strong>', 'A gentle start, play, social time', 'A morning Active Blast; a breakfast wheelie club'],
            ['<strong>Lessons</strong>', 'Learning the lesson’s content through movement', 'Choose Between: children stand for one answer, crouch for another'],
            ['<strong>Between tasks</strong>', 'Energising, settling or refocusing a class', 'A two to five minute movement break behind chairs'],
            ['<strong>Transitions</strong>', 'Turning waiting time into short, calm activity', 'A marching rhyme while lining up'],
            ['<strong>PE and dance</strong>', 'Progressive teaching of movement and personal and social skills', 'Small-sided games so fewer children wait'],
            ['<strong>Break and lunch</strong>', 'Play, choice, friendship', 'Simple zones: ball games, dance, a quieter movement space'],
            ['<strong>After school</strong>', 'Trying new things, belonging, competition', 'A range of clubs, not only team sports'],
            ['<strong>Events</strong>', 'Celebration and trying something new', 'A Sports Day carousel that introduces a new lunchtime game'],
        ]) + P('<strong>A useful test for any event:</strong> what will children do differently next week because of it?')
           + K.callout('Active 30', P('Aim for every child to be active for at least 30 minutes across the school day, through PE, active lessons and breaks, active play and clubs. This is part of the 60 minutes a day children need, not instead of good PE.'), 'pink'))
        + K.section('Who does what', UL([
            '<strong>Senior leaders</strong> make physical activity part of the school’s priorities, protect PE and breaktime, and give staff time.',
            '<strong>The PE or active school lead</strong> coordinates, supports colleagues and keeps an eye on what is working.',
            '<strong>Class teachers</strong> use active lessons, movement breaks and routines, and notice who misses out.',
            '<strong>Teaching assistants and lunchtime staff</strong> help children join in. Lunchtime staff don’t need to lead a workout; they set up, explain simple rules and draw in children at the edge.',
            '<strong>Pupils</strong> share ideas, lead games and tell you what would help them join in.',
            '<strong>Parents and carers</strong> support active travel, clubs and events.']))
        + K.section('Getting started',
            P('Two steps come before any big plan:')
            + K.steps([
                ('Look honestly at what happens now', P(f'Across the whole day and for every child. See {asl("how")}.')),
                ('Choose one change you can sustain', P(f'Get it working, then build from there. See {asl("start")}.')),
            ], colour='pink')
            + P(f'Getting colleagues behind the change matters as much as the change itself. See {asl("onboard")}'))
        + K.section('What the research says',
            P('Children need regular physical activity, and fewer than half of children in England get enough. Schools can provide many of the opportunities, and children often enjoy them. '
              'But school programmes have found it hard to raise children’s overall activity by much, and evidence that activity improves attainment, attendance, behaviour or wellbeing is mixed or modest. '
              'We help schools make movement a normal, enjoyable part of every day because that is good for children in itself, not because it guarantees particular results.'))
        + K.download('Active Schools Guide', '/files/downloads/active-schools-guide.pdf', 'The printable guide (PDF).', 'Download the guide',
                     note=f'{rv("AS2")} The current download, unchanged.')
        + P('For more support, email Imogen at <a href="mailto:imogen@imoves.com">imogen@imoves.com</a>.')
        + K.next_step('school', 'Whole-school support from imoves',
            P(f'imoves Active School brings together Active Blasts, active lessons, PE, breaktime supervisor training and roll-out support for leaders, so the whole school can move more every day {rv("AS4")}.'),
            'active-school-guide')
        + K.read_next([AS_LINKS['how'], AS_LINKS['start'], AS_LINKS['onboard'],
                       ('How do I plan a Sports Day every child enjoys?', '/resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day/'),
                       ('How can structured active play get more children active at breaktime?', '/structured-active-play/'),
                       ('How can I fit more activity into the school day? (Active 30)', '/how-can-i-fit-more-activity-into-the-primary-school-day/')])
    )
    notes = K.review_panel([
        ('Provisional', 'Imogen and Ian: draft 1 of the Active School articles (Knowledge Hub plan, P0.109), written from the approved Active School document (11 Dec 2026). Not yet reviewed by Imogen.'),
        as_review_common(),
        ('AS1', 'The five areas are the current ones (Active Classrooms, High-quality PE, Active Play, Wider Experiences, Making It Happen), replacing the 2024 guide’s. The fixed four-step programme is not used. '
                'The earlier preview’s “seven questions” section is gone: the first two steps now link to their own articles, so the three pages don’t repeat each other, and the six barriers it listed are no longer on this page.'),
        ('AS2', 'The Active Schools Guide PDF is kept unchanged as the download, but it still contains the historical claims this page no longer makes (“an additional year”, “15 minutes”, brain and hormone claims). Decide whether to keep linking it until a corrected edition exists.'),
        ('AS3', 'Inclusion and SEND across the day need specialist review before any detailed guidance is added (Active School document, section 7).'),
        ('AS4', 'Confirm the Active School product description in the closing panel against the current package.'),
    ], kept=['The address, title and description', 'The PDF download and the contact for Imogen', 'The five areas, the school-day table, Active 30 and the research summary'],
       changed=['A new opening comparison: a school with lots of activities and an Active School (Active School document, 1.5)',
                'The school-day table now gives one concrete example for each part of the day; the event test added',
                '“Getting started” replaces the seven questions, linking to the three companion articles'])
    strip = K.preview_strip('Active Schools article 1 of 4: a provisional editorial preview rewritten from the approved Knowledge Centre document.')
    K.write(path, K.page(path, K.article(hero, body, notes, strip)))


def how_active():
    path = HOW_PATH
    h1 = 'How active is our school? A simple way to find out'
    title = 'How active is our school? A simple way to find out | imoves'
    desc = ('Look beyond the timetable: a simple way for primary school leaders to see what really happens in a normal week, '
            'and for whom, without new forms.')
    head = new_head(path, h1, title, desc, ['Active schools', 'Physical activity in primary schools'])
    hero = K.article_hero('active-schools', h1,
        P('To find out how active your school really is, look beyond what is on the timetable. Ask what actually happens across a normal week, which children take part, and what they experience.')
        + P('You can do this in a few weeks, using information you already have, without new forms or tracking.'),
        'How active is our school?')
    body = (
        K.section('Why the timetable isn’t enough',
            P('Most schools can list what they offer: two PE lessons, a set of clubs, a playground with equipment. That tells you what is offered. It doesn’t tell you what children actually get. Four questions help separate the two:')
            + K.table(['Look at', 'Ask', 'What it can reveal'], [
                ['<strong>What is offered</strong>', 'What is planned or available?', 'Movement breaks are available to every class'],
                ['<strong>What actually happens</strong>', 'How often, and in how many classes?', 'Daily in two classes, rarely in the rest'],
                ['<strong>Who takes part</strong>', 'Who joins in, and who usually doesn’t?', 'Clubs are full of children who already love sport'],
                ['<strong>What children experience</strong>', 'What do they enjoy, find hard or avoid?', 'Some children spend every lunchtime at the edge of the playground'],
            ])
            + P('Daily movement in a few classes is not the same as occasional movement across the whole school. Both are useful to know, and they lead to different next steps.'))
        + K.section('Walk through a normal week',
            P('Pick an ordinary week, not one with Sports Day or a residential in it. With one or two colleagues, go through the day in order: before school, lessons, the moments between lessons, '
              'lining up and moving around school, PE, breaktimes, lunchtimes, after school, and the events that happen across the year. For each part, note what is offered, what actually happens, and anything you’re unsure about.')
            + P('Two things often surprise schools:')
            + UL(['<strong>PE time.</strong> The timetable may show two hours, but lessons can be lost to assemblies, rehearsals, hall bookings or wet weather. Asking teachers how many PE lessons were missed last half term gives a truer picture than the timetable.',
                  '<strong>Breaktimes.</strong> A busy playground can hide children who rarely move. Being busy is not the same as every child being active.']))
        + K.section('Use what you already have',
            P('You don’t need a survey or a spreadsheet. Most of the information is already in school:')
            + UL(['<strong>Club registers</strong> you keep for safety. Once a term, look at which year groups and groups of children are under-represented.',
                  '<strong>Staff knowledge.</strong> Class teachers and lunchtime staff usually know which children rarely join in. Ten minutes at a staff meeting can tell you more than a form.',
                  '<strong>The playground itself.</strong> Walk round at one lunchtime. Which areas are busy? Who isn’t in any of them?',
                  '<strong>Children’s views.</strong> A class discussion or a school council meeting. Ask what they enjoy, what they avoid and what would help them join in. Listen to quieter and less active children, not just the keenest.',
                  '<strong>A quick word with teachers</strong> about how often their class moves during lessons and between them.'])
            + K.callout('No individual tracking',
                P('imoves never asks schools to track individual children. The aim is to notice patterns and act on them, for example “few girls in upper Key Stage 2 come to after-school clubs”, not to build records on individual pupils.'), 'pink'))
        + K.section('Be honest about what you don’t know',
            P('“We’re not sure” is a useful finding, not a failure. If nobody knows what happens at lunchtime for the least active children, that is where to look next. A weaker area is an opportunity to choose, not a judgement on staff.'))
        + K.section('What to avoid', UL([
            '<strong>Scores and ratings.</strong> A single number hides the differences that matter.',
            '<strong>Judging success by attainment or attendance data.</strong> Too many other things affect them.',
            '<strong>Collecting data nobody will use.</strong>',
            '<strong>Making the review a project in itself.</strong> It should lead quickly to a decision.']))
        + K.section('What you end up with',
            P('A short note, one side of A4 at most:')
            + UL(['what is working well, and for whom', 'where what is offered and what happens don’t match', 'which children seem to miss out', 'what you’re still unsure about'])
            + P(f'That note is your starting point. The next step is choosing what to change first: see {asl("start")}'))
        + K.section('Other frameworks you may meet',
            P('Some local areas offer the Creating Active Schools framework, which includes a school profile. The DfE’s enrichment resources include a self-assessment tool, and Public Health England’s '
              '<em>What works in schools and colleges to increase physical activity</em> (2019) sets out eight principles for a whole-school approach. '
              f'If your school already uses one of these, use what it tells you; you don’t need to start again {rv("HA2")}.'))
        + K.next_step('school', 'See how imoves supports the whole school day',
            P('imoves Active School brings Active Blasts, active lessons, PE and breaktime support together, so a school can act on what it finds.'),
            'how-active-is-our-school')
        + K.read_next([AS_LINKS['create'], AS_LINKS['start'], AS_LINKS['onboard'],
                       ('How can structured active play get more children active at breaktime?', '/structured-active-play/'),
                       ('Back to the Knowledge Hub', K.HUB + '#active-schools')])
    )
    notes = K.review_panel([
        ('Provisional', 'A new article (Active Schools draft 2 in the Knowledge Hub plan), Playground only, for Imogen and Ian. Written from the approved Active School document, sections 1.4, 7.5, 8.5 and 9.'),
        as_review_common(),
        ('HA1', 'Ian: the plan left a placeholder here for a possible mention of the Active School Review. Nothing is said about it on this page until you decide. If it is mentioned, describe it only as optional support that helps a leader choose practical improvements.'),
        ('HA2', 'The other frameworks are named without links or detail: the DfE self-assessment tool and the Creating Active Schools profile are not reproduced. Check the names before publication.'),
        ('HA3', 'The closing panel’s description of imoves Active School needs the same confirmation as AS4.'),
    ], kept=['Nothing: a new page'],
       changed=['New page at a new address in Active Schools', f'Proposed title: “{title}” ({len(title)} characters); description as in the page head. For the SEO Manager'])
    strip = K.preview_strip('Active Schools article 2 of 4 (new): a provisional draft for educational review.')
    K.write(path, K.page(path, K.article(hero, body, notes, strip), head=head))


def where_to_start():
    path = START_PATH
    h1 = 'Where should we start making our school more active?'
    title = 'Where to start making your school more active | imoves'
    desc = ('Start with one daily change that staff believe in. Practical first steps for primary schools, an example half term '
            'and how to know it’s working.')
    head = new_head(path, h1, title, desc, ['Active schools', 'Physical activity in primary schools'])
    hero = K.article_hero('active-schools', h1,
        P('Start with one change that can happen every day, that staff believe in, and that fits what you found when you looked at your school. '
          'For many schools that is a short movement break in every class.')
        + P('Get one thing working well before adding the next.'),
        'Where to start')
    body = (
        K.section('What makes a good first change', UL([
            '<strong>It happens often.</strong> Something every day builds a habit faster than a termly event.',
            '<strong>Any member of staff can do it.</strong> No specialist knowledge, no new equipment, no extra planning.',
            '<strong>It reaches everyone.</strong> Every class, or the children who currently miss out, rather than the children who are already keen.',
            '<strong>It uses time you already have.</strong> The start of the day, the moments between lessons, lining up, breaktime.',
            '<strong>You can see whether it’s happening.</strong> A walk down the corridor or a word at a staff meeting will tell you.'])
            + K.callout('Tip', P('Avoid launching everything at once. Doing too much too soon is one of the most common reasons good ideas fade.'), 'pink'))
        + K.section('Match the first step to your starting point',
            P(f'If you’ve looked at what happens now (see {asl("how", "How active is our school?")}), use what you found. These are examples, not a menu you must follow.')
            + K.table(['If you found that…', 'A sensible first step might be…'], [
                ['Movement happens in a few classes but not most', 'A short daily movement break in every class. Show it at an existing staff meeting, then try it for two weeks and talk about how it went'],
                ['The playground is busy but some children rarely join in', 'Two or three simple zones, such as ball games, dance and a quieter movement space. Help lunchtime staff draw in children at the edge, and ask children what would help'],
                ['PE is timetabled but often lost', 'Agree as a staff that PE time is protected, and what happens when the hall is unavailable or it rains'],
                ['Clubs mostly attract the same keen children', 'One lunchtime club, or a non-competitive option, for children who don’t stay after school. Check cost, timing and kit'],
                ['Staff feel unsure about leading activity', 'Follow-along video movement breaks, which need no expertise. Ask one confident colleague to try first and share what happened'],
                ['Lots is already working', 'Don’t add more for the sake of it. Keep it going, share it with new staff, and look at who still misses out'],
            ]))
        + K.section('Name what might get in the way',
            P('Before you start, ask what is most likely to stop it happening. It might be time, staff confidence, space or equipment, getting colleagues on side, or children not wanting to join in. '
              'The answer shapes the first step. If time is the problem, choose something that takes two minutes. If confidence is the problem, choose something that comes with a video or a model to copy.'))
        + K.section('An example first half term',
            P('This is one illustrative way a school might start with movement breaks. Adapt it freely.')
            + K.steps([
                ('At a staff meeting', P('Spend five minutes doing a movement break together, so staff experience it rather than hear about it.')),
                ('For two weeks', P('Every class tries one short break a day, at a time that suits the class: after register, after a long stretch of sitting, or before a calm task.')),
                ('At the next staff meeting', P('Ask three questions. Did it happen? How did children respond? What got in the way?')),
                ('By half term', P('Decide whether to keep it as it is, adjust it, or add a second change, such as an active transition when lining up.')),
            ], colour='pink')
            + K.callout('Right moment, right movement', P('Choose the movement to suit the moment: something calm before quiet work, something energetic after long sitting.'), 'pink'))
        + K.section('Things to keep in mind', UL([
            '<strong>PE stays PE.</strong> Everyday activity adds to curriculum PE; it never replaces it.',
            '<strong>Encourage, don’t compel.</strong> Participation should be encouraged, and the activity adapted so every child can join in. Don’t withdraw activity as a routine sanction.',
            '<strong>No new paperwork.</strong> You don’t need a separate plan or individual records. If your school already uses a development plan, add your physical activity priority there.',
            '<strong>Plan, launch, embed, review</strong> is a useful rhythm, not a set of compulsory stages. Start wherever makes sense.']))
        + K.section('How you’ll know it’s working',
            UL(['<strong>Is it happening</strong> in most classes, most days?',
                '<strong>Do more children join in</strong> at break, and who still doesn’t?',
                '<strong>What do children say</strong> about it?',
                '<strong>Do staff feel more confident?</strong>'])
            + P('Then decide what to keep, change or get help with.')
            + P(f'As the first change becomes routine, getting colleagues behind the next one matters. See {asl("onboard")}'))
        + K.next_step('blasts', 'A first change that needs no planning',
            P('Active Blasts are short, follow-along movement breaks for every class, chosen to energise, settle or refocus. Try them free with your staff for a few weeks.'),
            'where-to-start-active-school',
            extra=f'<p class="kh-next-also">For the whole school day, see <a href="/active-school/">imoves Active School</a>.</p>')
        + K.read_next([AS_LINKS['how'], AS_LINKS['onboard'], AS_LINKS['create'],
                       ('How can I make lining up and transitions active?', '/how-can-i-use-standing-in-line-activities-in-a-primary-school/'),
                       ('Back to the Knowledge Hub', K.HUB + '#active-schools')])
    )
    notes = K.review_panel([
        ('Provisional', 'A new article (Active Schools draft 3 in the Knowledge Hub plan), Playground only, for Imogen and Ian. Written from the approved Active School document, sections 2, 3, 8.3 to 8.6.'),
        as_review_common(),
        ('WS1', 'The starting points are illustrative examples (“not a menu”), and common barriers are mentioned in ordinary words as advice, not as a list of options to choose from.'),
        ('WS2', 'The two-week classroom trial with a demonstration at a staff meeting is the agreed illustrative approach (Active School, 8.3), not a required programme.'),
    ], kept=['Nothing: a new page'],
       changed=['New page at a new address in Active Schools', f'Proposed title: “{title}” ({len(title)} characters); description as in the page head. For the SEO Manager'])
    strip = K.preview_strip('Active Schools article 3 of 4 (new): a provisional draft for educational review.')
    K.write(path, K.page(path, K.article(hero, body, notes, strip), head=head))



# =====================================================================================================
# 7. Physical literacy (new article, P0.106) - /teacher-knowledge-hub/what-is-physical-literacy
# =====================================================================================================
# Ian's brief "Fundamental movement skills and physical literacy" (11 Dec 2026). A new page at a new address,
# Playground only. imoves content comes from the approved Holistic PE document (10 and 11 Dec 2026) and the
# approved foundation, section 3. External sources: the Physical Literacy Consensus Statement for England
# (2023; EV-006) and Ofsted's research review for PE (2022; EV-005). No outcome claims for Holistic PE.
PL_PATH = 'teacher-knowledge-hub/what-is-physical-literacy'
PL_CONSENSUS = 'https://www.ljmu.ac.uk/research/centres-and-institutes/physical-literacy/consensus-statement'
PL_CONSENSUS_NEWS = 'https://sportengland.org/news-and-inspiration/physical-literacy-consensus-statement-england-published'
PL_OFSTED = 'https://www.gov.uk/government/publications/research-review-series-pe/research-review-series-pe'


def physical_literacy():
    path = PL_PATH
    title = 'What is physical literacy? A guide for primary PE | imoves'
    desc = ('What physical literacy means, how it differs from fundamental movement skills, and why practising and applying '
            'skills, confidence and enjoyment belong at the heart of primary PE.')
    ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Article",'
          '"headline":"What is physical literacy, and why should it be at the heart of primary PE?",'
          '"about":["Physical literacy","Fundamental movement skills","Primary physical education"],'
          '"author":{"@type":"Organization","name":"imoves"},"publisher":{"@type":"Organization","name":"imoves"},'
          f'"mainEntityOfPage":"https://imoves.com/{path}"' '}</script>')
    head = dict(title=title, desc=desc, meta='', ld=ld, canonical=f'https://imoves.com/{path}')
    hero = K.article_hero('teaching-pe', 'What is physical literacy, and why should it be at the heart of primary PE?',
        P('Physical literacy is a child’s relationship with movement and physical activity. It grows from how well they move, how confident and '
          f'motivated they feel, what they know and understand, and whether their experiences of being active are positive {rv("PL1")}.')
        + P('Fundamental movement skills are an important part of it, but not the whole. Primary PE builds physical literacy when children '
            'practise skills often, use them in many different activities, sport included, and enjoy moving enough to keep going.'),
        'What is physical literacy?')
    five = K.table(['Element', 'What it looks like in a child', 'How imoves PE develops it'], [
        ['Physical competence', 'Moves with growing control, coordination and skill', 'A named fundamental movement skills focus in every unit, built from age 4 to 11, with core strength in iexercise'],
        ['Confidence', 'Is willing to have a go, and to try again', 'Start simple, plenty of practice, small groups and a chance for everyone to shine; personal bests; Then and Now confidence checks'],
        ['Motivation', 'Wants to take part, in school and beyond', 'A wide range of activities so every child finds something; designing their own games and sequences in icreate'],
        ['Knowledge and understanding', 'Knows how to move well, why it matters and how the body works', 'How the body works in iexercise; tactics and evaluation in ithink; knowledge organisers and vocabulary pyramids'],
        ['Positive experiences', 'Remembers being active as something good', 'Every lesson planned to be fun and positive, teacher included; reflection in the Tactical Timeout'],
    ])
    compare = K.table(['', 'Fundamental movement skills', 'Physical literacy'], [
        ['What it is', 'Basic movement patterns children learn, such as running, jumping, balancing, throwing and catching', 'A child’s whole relationship with movement and physical activity'],
        ['What it includes', 'Locomotion, stabilisation and manipulation', 'Physical competence, confidence, motivation, knowledge and understanding, and positive experiences'],
        ['How it grows', 'Through teaching and plenty of practice', 'Throughout life, shaped by experiences and the people around us'],
        ['How you see it', 'In how a child moves', 'In how a child moves, feels, thinks about and chooses to take part in activity'],
    ])
    strands = K.table(['i-unit', 'What it develops'], [
        ['imove', 'Basic movements of locomotion, stabilisation and manipulation, and increasing motor competence'],
        ['ipractise', 'Resilience, persistence, improving performance, and personal best targets and goals'],
        ['icommunicate', 'Talking and listening, feedback, fairness and respect, working with others and leadership'],
        ['icreate', 'Exploring game ideas, tactics and rule changes, and creating movement sequences'],
        ['ithink', 'Ordering instructions, understanding tactics, explaining choices and evaluating performance'],
        ['iexercise', 'How the body works, the benefits of exercise and a healthy active lifestyle, with core strength'],
    ])
    body = (
        K.section('What physical literacy means',
            P('The Physical Literacy Consensus Statement for England, published with Sport England in 2023, puts it simply: '
              '“Physical literacy is our relationship with movement and physical activity throughout life.” It describes that relationship through four connected areas: '
              'how we <strong>move</strong> (physical), <strong>connect</strong> with others (social), <strong>think</strong> (cognitive) and <strong>feel</strong> (affective). '
              'It is personal, so every child’s physical literacy is different, and it changes over time.')
            + P(f'imoves describes physical literacy as five things that grow together {rv("PL1")}:')
            + five
            + P('Seen this way, a child who can catch a ball well but dreads PE still has work to do on their physical literacy. So does a child who loves PE but hasn’t yet learned to land safely from a jump.'))
        + K.section('Physical literacy and fundamental movement skills: what’s the difference?',
            P('Fundamental movement skills are the basic movement patterns that more complex movements are built from. Ofsted’s research review describes them as '
              '“a set of basic, learned motor patterns that do not occur naturally”: children need to be taught them and to practise them. '
              'imoves groups them in three families:')
            + UL(['<strong>Locomotion:</strong> moving from place to place, such as running, jumping, hopping and skipping.',
                  '<strong>Stabilisation:</strong> controlling the body, such as balancing and landing.',
                  '<strong>Manipulation:</strong> controlling objects, such as throwing, catching, kicking and striking.'])
            + P('These skills are part of physical competence, one of the five elements. Physical literacy is the bigger picture.')
            + compare)
        + K.section('Why practising skills matters more than rotating through sports',
            P('A PE curriculum can look busy, with a different sport every half term, and still leave children without the movement skills to enjoy any of them. '
              'Ofsted’s review warns that short blocks across many activities can leave a curriculum “a mile wide and an inch thick”, and that '
              '“a focus on fewer sports or physical activities, taught in more depth” can help more pupils develop competence. It also notes a direct link between the time pupils spend practising a skill and what they learn.')
            + UL(['<strong>Skills need repetition:</strong> in imoves PE, skills are “practised in many different ways to ensure they are embedded before moving on”.',
                  '<strong>The early years matter:</strong> Ofsted’s review notes that it can be argued fundamental movement skills are best developed between about 3 and 8 years old. That makes Reception to Year 3 a valuable time, but skills keep developing all through primary school.',
                  '<strong>Plan by skills, not by sports:</strong> a skills-based curriculum map, with sports used to apply those skills, keeps the purpose of each unit clear.'])
            + K.callout('Sport still matters',
                P('This isn’t an argument against sport. Games, competition and sport-specific activities are important contexts for learning, applying and enjoying skills, '
                  'and competition helps children develop personal challenge, cooperation, fair play and resilience. Winning just shouldn’t be the only measure of success.'), 'orange'))
        + K.section('How skills are developed and applied through different activities',
            P('Children don’t have to master every fundamental skill before they are allowed to play. In imoves PE, “skills first” is a sequence inside each lesson, not a gate:')
            + K.steps([
                ('Play an activity', P('Children start with a game or task that needs the skill.')),
                ('Learn the skill', P('The teacher teaches the skill, with a short video and key questions such as “What makes it easier to avoid your defender?”')),
                ('Play again, using the skill', P('Children go back to the activity and use what they have just learned, then review how it went.')),
            ], colour='orange')
            + P(f'The same skills then reappear in other activities across the year {rv("PL3")}. For example:')
            + UL(['<strong>Jumping and landing:</strong> in a Holistic PE agility unit, then in gymnastics, dance and athletics.',
                  '<strong>Footwork and one-leg balance:</strong> in a Holistic PE coordination unit; the imoves progression documents link these to football, rugby, tennis and basketball.',
                  '<strong>Sending and receiving:</strong> with a partner in Holistic PE, then in net, wall and invasion games.',
                  '<strong>Balance and control:</strong> along a line or on the floor in Holistic PE, then in gymnastics sequences and moments of stillness in dance.'])
            + P('Each new context asks children to adapt the skill: to a partner, an apparatus, a rhythm or a game. That is how a skill becomes something a child can really use.'))
        + K.section('Why confidence, motivation and enjoyment matter',
            P('The Consensus Statement points out that positive experiences of movement which meet our needs encourage us to keep being active, and that the people around us shape our physical literacy, for better or worse. '
              'Skill on its own isn’t enough if a child has decided PE “isn’t for them”.')
            + UL(['<strong>Confidence:</strong> grows when activities start simple, children get lots of goes and success is possible for everyone.',
                  '<strong>Motivation:</strong> comes from variety, choice and the chance to create, so every child finds something they enjoy.',
                  '<strong>Knowledge and understanding:</strong> help children know what good movement looks like and why being active matters to their bodies.',
                  '<strong>Positive experiences:</strong> are the ones children want to repeat. A lesson that leaves a child embarrassed or left out can undo a lot of good skills teaching.']))
        + K.section('Developing the whole child',
            P('PE is the one lesson where a child’s body, feelings and relationships are on show at once. They can succeed or struggle in front of others, win or lose, lead or follow. '
              'imoves treats those moments as learning to plan for, not side effects to manage.')
            + P('Every Holistic PE lesson sets a Skill Outcome and a Personal Learning Objective (PLO), an “I can…” statement for the personal, social or thinking learning. For example, at ages 7 to 8: '
                '“I can set a PB and try to beat it and I can show perseverance and resilience when trying something new.” '
                'Teamwork, decision-making, communication and resilience are taught and assessed alongside the physical skills, not left to chance.')
            + P('The six i-units each bring one kind of learning to the front:')
            + strands
            + P('Every i-unit is still physical: children move and practise skills in every lesson, whichever unit is leading.'))
        + K.section('How imoves PE supports physical literacy',
            UL(['<strong>A continuing foundation:</strong> 36 Holistic PE lessons a year, in six half-term units, each with its own fundamental movement skills focus, from age 4 to 11.',
                '<strong>Progression for skills and personal learning:</strong> the Progression of Physical and Personal Skills sets out Skill Objectives, PLOs and links to sport for every i-unit and age.',
                '<strong>Variety to apply the skills:</strong> dance, gymnastics, Pilates, athletics, OAA and games programmes for a second hour of PE.',
                '<strong>Simple assessment:</strong> a baseline and an end-of-unit observation, recording how many children are Emerging, Secure or Advanced for both the skill and the PLO.',
                '<strong>Support for non-specialists:</strong> lesson videos, coaching points, key questions and ways to make each activity easier or harder.'])
            + P('For how this fits into a whole-school plan, see the <a href="/teacher-knowledge-hub/primary-pe-planning-guide/">sample year in the PE planning guide</a>.'))
        + K.section('Hints and tips for the classroom teacher',
            UL(['<strong>Play, teach, play again:</strong> start with the activity, teach the skill, then go straight back so children use it.',
                '<strong>Keep groups small:</strong> more turns, less waiting and more practice for every child.',
                '<strong>Make it easier or harder:</strong> change the distance, the space or the rules, or let children adapt the game themselves.',
                '<strong>Ask, don’t just tell:</strong> a key question helps children understand why a movement works.',
                '<strong>Use personal bests:</strong> children measure progress against themselves, not only against each other.',
                '<strong>Give every role weight:</strong> a feeder, a scorer or a leader has an important job, and children can learn from each.',
                '<strong>Take a Tactical Timeout:</strong> pause between games to talk about the skill and the PLO, such as asking for help or persevering.',
                '<strong>Check confidence, not just skill:</strong> a quick Then and Now check (children stand by red, amber or green) shows how children feel about a skill at the start and end of a lesson.']))
        + K.section('Common questions',
            '<h3>Is physical literacy the same as fundamental movement skills?</h3>'
            + P('No. Fundamental movement skills are part of physical competence, which is one element of physical literacy. Physical literacy also includes confidence, motivation, knowledge and understanding, and positive experiences.')
            + '<h3>Do children need to master every fundamental skill before they play sport?</h3>'
            + P('No. Children learn skills best by practising them and using them in games and activities, including sport. Skills come first within each lesson, but they are not a test children must pass before they can play.')
            + '<h3>Is physical literacy only about PE?</h3>'
            + P('No. The Consensus Statement includes sport, active recreation, play, exercise, everyday activity and active travel. PE is where it can be taught most deliberately, but breaktimes, active lessons and clubs all contribute.')
            + '<h3>How can I tell whether a child’s physical literacy is developing?</h3>'
            + P('Watch how they move, and also how they take part: whether they have a go, keep trying, work with others, talk about what they are doing and choose to be active. In imoves PE, the skill and the PLO are assessed side by side.'))
        + K.section('Sources',
            UL([f'<a href="{PL_CONSENSUS}">Physical Literacy Consensus Statement for England</a> (2023), developed with Liverpool John Moores University; <a href="{PL_CONSENSUS_NEWS}">announced by Sport England</a>.',
                f'<a href="{PL_OFSTED}">Ofsted, Research review series: PE</a> (18 March 2022).',
                'imoves Knowledge Centre: Holistic PE (approved 10 December 2026) and The imoves educational approach, section 3.']), cls='kh-sources')
        + K.next_step('pe', 'Build skills all year with imoves PE',
            P('Holistic PE develops fundamental movement skills in every lesson, with a personal learning objective alongside each one, and programmes for dance, gymnastics, Pilates, athletics, OAA and games to apply them.'),
            'physical-literacy')
        + K.read_next([('Primary PE planning: how to plan a progressive curriculum', '/teacher-knowledge-hub/primary-pe-planning-guide/'),
                       ('How do I choose a primary PE scheme of work?', '/teacher-knowledge-hub/pe-scheme-of-work/'),
                       ('How can I feel more confident teaching PE?', '/how-can-i-build-my-confidence-in-teaching-physical-education/'),
                       ('Gymnastics for primary schools', '/gymnastics-for-primary-schools/')])
    )
    notes = K.review_panel([
        ('Provisional', 'A new article, Playground only, for Ian and Imogen. Nothing at this address exists on imoves.com. The Hub was checked first: no page answers this question (physical literacy appears only in passing on the Pilates pages).'),
        ('PL1', 'Imogen: the definition. imoves’ five elements are approved (foundation, section 3), but which published definition to cite alongside them is open decision D2. This draft quotes the 2023 Consensus Statement (EV-006) and does not use the older IPLA wording or the “0 to 7 window” (EV-007, COR-004).'),
        ('PL2', 'Imogen: educational approval of the whole article, including the comparison table, the tips and the common questions.'),
        ('PL3', 'Imogen: the examples of skills reappearing in gymnastics, dance, athletics and games are editorial illustrations. Only the football, rugby, tennis and basketball links come from the progression documents.'),
        ('PL4', 'The four guiding principles are paraphrased, not quoted, because their wording is open decision D6.'),
        ('PL5', 'No impact claim is made for Holistic PE: no independent evaluation of it exists (Holistic PE, sections 9 and 13). Inclusion and SEND are not described, as imoves guidance there is still in development (section 10).'),
        ('PL6', 'Ofsted’s age range is given as the review frames it (“it can be argued”), not as an established finding. Check both external quotations against the sources before publication; the Consensus Statement was read from its published text, the Ofsted review from gov.uk.'),
    ], kept=['Nothing: a new page'],
       changed=['New page at a new address, proposed for the Teaching PE area', 'Proposed title: “What is physical literacy? A guide for primary PE | imoves” (57 characters); description as in the page head. For the SEO Manager'])
    strip = K.preview_strip('New article (Teaching PE): a provisional draft for educational review.')
    K.write(path, K.page(path, K.article(hero, body, notes, strip), head=head))



# =====================================================================================================
# 8. The proposed 2028 PE curriculum (new article, P0.107) - /teacher-knowledge-hub/proposed-2028-primary-pe-curriculum
# =====================================================================================================
# Ian's brief "Proposed 2028 primary PE curriculum" (11 Dec 2026). New page at a new address, Playground only.
# Proposed curriculum: DfE digital prototype (nationalcurriculum.uk, SRC-011) and consultation CP 1711 (SRC-010),
# as summarised in the Knowledge Centre's comparison document; current curriculum: DfE 2013 (SRC-009).
# imoves content: approved Holistic PE (sections 1 to 11) and Dance (sections 1, 2 and 5). The alignment
# wording follows Holistic PE section 11; no claim of readiness or compliance (comparison doc, section 6).
NC_PATH = 'teacher-knowledge-hub/proposed-2028-primary-pe-curriculum'
NC_PROTO = 'https://nationalcurriculum.uk/subjects/physical-education/by-strand/overview'
NC_CONSULT = 'https://www.gov.uk/government/consultations/education-for-all-a-national-curriculum-with-ambition-for-every-child'
NC_2013 = 'https://www.gov.uk/government/publications/national-curriculum-in-england-physical-education-programmes-of-study'


def _prio(n, title, means, why, look, try_):
    return K.section(f'{n}. {title}',
        f'<h3>What it means</h3>{means}<h3>Why it matters to children</h3>{why}'
        f'<h3>What to look for in your school</h3>{look}'
        + K.callout('Something to try now', try_, 'purple'), cls='kh-prio')


def curriculum_2028():
    path = NC_PATH
    h1 = 'The proposed 2028 primary PE curriculum: five things PE leads can start doing now'
    title = 'The 2028 primary PE curriculum: 5 things to do now | imoves'
    desc = ('What the proposed national PE curriculum for 2028 says, what it means for primary schools, and five practical ways PE leads '
            'can strengthen progression, confidence and learning now.')
    ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Article",'
          f'"headline":"{h1}",'
          '"about":["Proposed national curriculum for physical education","Primary PE","Fundamental movement skills"],'
          '"author":{"@type":"Organization","name":"imoves"},"publisher":{"@type":"Organization","name":"imoves"},'
          f'"mainEntityOfPage":"https://imoves.com/{path}"' '}</script>')
    head = dict(title=title, desc=desc, meta='', ld=ld, canonical=f'https://imoves.com/{path}')
    hero = K.article_hero('leading-pe', h1,
        P('The Department for Education has published a draft national curriculum for PE, for first teaching from September 2028. It is a proposal, '
          'open to consultation until 7 February 2027, and it may change. Until then, the current 2013 curriculum remains the statutory one.')
        + P('The direction is clear: progressive movement skills, wider personal and social learning, and health and wellbeing, all taught through '
            'active, practical PE. Children can benefit from that kind of PE now. Schools don’t need to wait until 2028 to strengthen progression, enjoyment, confidence and learning.'),
        'The proposed 2028 PE curriculum', meta='Draft curriculum status checked on 11 December 2026')
    status = K.table(['', 'Current statutory curriculum (2013)', 'Proposed curriculum (draft, November 2026)'], [
        ['Status', 'Statutory now, until the new curriculum takes effect', 'A draft for consultation. Not a requirement, and it may change'],
        ['Structure', 'Short lists of content for each key stage', 'Three strands, taught through four activity areas: competitive and cooperative; expressive and creative; adventure and water; health and wellbeing'],
        ['Movement skills', 'KS1: master basic movements, with balance, agility and coordination. KS2: use them in isolation and in combination', 'KS1: develop and link fundamental movement skills. KS2: select, combine and adapt them for different contexts'],
        ['Wider learning', 'Comparing performances to achieve a personal best (KS2)', 'Communication, cooperation, teamwork and leadership; reflection, feedback and personal bests to improve performance'],
        ['Health', 'An aim to lead healthy, active lives', 'Understanding the effects and benefits of activity, being active each day, and staying safe'],
    ])
    compare = K.table(['', 'Approach A: activity-led', 'Approach B: learning-led'], [
        ['Starting point', 'Which game the class will play this week', 'What the children need to learn next, and which game will help them learn it'],
        ['Most of the lesson', 'Practising the rules, then a match', 'Play, learn the skill, then play again using it'],
        ['What the teacher watches', 'Whether the game runs smoothly', 'How children move to get free, and how they support each other'],
        ['What children take away', 'They played the game', 'They can say what they got better at, and how they helped their team'],
    ])
    lesson_b = K.steps([
        ('The physical skill', P('Dodging and footwork to get away from a defender. Teaching point: start dodging at a low pace and increase the speed as confidence and ability grow.')),
        ('The activity', P('A simple tag game to practise dodging, then a small-sided invasion game in which children use it to get free and receive a pass. Make it easier or harder by changing the size of the space.')),
        ('The Personal Learning Objective', P('From icommunicate: support others by listening carefully and offering useful feedback. Each child has a role to play.')),
        ('A key question', P('“What makes it easier to avoid your defender?” Ask it after the first game, and again after the second.')),
        ('Observing and feedback', P('In a Tactical Timeout between games, children talk about the skill and the PLO. The teacher watches footwork and teamwork, and at the start and end of the unit records how many children are Emerging, Secure or Advanced for each.')),
    ], colour='purple')
    body = (
        K.section('What is the proposed curriculum?',
            P(f'On 30 November 2026 the DfE published <a href="{NC_CONSULT}">Education for all</a>, a consultation on a new national curriculum, with the proposed PE content on its '
              f'<a href="{NC_PROTO}">digital national curriculum prototype</a>. The consultation closes on 7 February 2027. The final curriculum is due in summer 2027, for first teaching from September 2028, '
              'and the government has proposed that schools could adopt it early, in 2027 to 2028. It also proposes that academies follow the national curriculum from 2028.')
            + P('The draft describes PE as developing pupils “physically, cognitively, socially and emotionally”, and organises it in three strands:')
            + UL(['<strong>Physical competence and confidence:</strong> developing fundamental movement skills, and taking part, performing and competing with growing confidence.',
                  '<strong>Developing wider skills through physical activity:</strong> creativity and problem-solving, teamwork and leadership.',
                  '<strong>Physical activity for health and wellbeing:</strong> valuing physical activity and developing active habits.'])
            + P('For primary schools, the draft keeps PE an active, practical subject: pupils should spend most of each lesson learning through meaningful physical activity. '
                'Dance stays a core part of PE at every key stage, gymnastics and adventurous activities feature from Key Stage 1, swimming and water safety remain in Key Stage 2, and competition and competitive sport remain '
                '“central and distinctive” alongside cooperation and performance. The government continues to strongly encourage at least two hours of PE a week, though this is not a legal requirement. '
                'Inclusion runs throughout, and Paralympic, disability and adapted sports are recognised as sports in their own right.')
            + P('Here is how the current and proposed curricula compare, in brief. For the full detail, read the draft itself.')
            + status
            + K.callout('Current or proposed?',
                P('Everything above described as proposed is a draft. Keep planning to the current 2013 curriculum, which stays statutory until the new one takes effect. '
                  f'You can read the <a href="{NC_2013}">current PE programmes of study</a> on GOV.UK.'), 'orange'))
        + K.section('From sport-led to learning-led PE',
            P('Many primary schools have organised PE around a sequence of sports and activities: football one half term, netball the next, athletics in the summer. '
              'There is nothing wrong with children experiencing different sports. But taking part in a sport doesn’t, on its own, mean children are progressively developing their movement skills, '
              'physical literacy, knowledge, understanding or confidence.')
            + UL(['<strong>Sport-led delivery:</strong> the main question is which sport or activity children will do next.',
                  '<strong>Learning-led PE:</strong> the teacher starts from what children need to learn, teaches it progressively, and uses sports and activities as the contexts in which children practise and apply it.'])
            + P('A well-designed football, netball or athletics unit can be excellent PE when it develops meaningful learning. The difference is about intent, progression and teaching, not whether sport is involved. '
                'Many teachers and coaches work within schemes they inherited, with little access to PE-specific training, so this is about better tools, not blame.')
            + P('None of this is new. The current curriculum already asks children to master basic movements and then use and combine them. The proposed curriculum gives schools a good reason to make progression and wider learning more explicit and more consistent.'))
        + _prio(1, 'Develop fundamental movement skills progressively',
            P('Fundamental movement skills are the basic patterns of locomotion (such as running and jumping), stabilisation (such as balancing and landing) and manipulation (such as throwing and catching). '
              'They are a foundation children revisit, refine and apply all through primary school, not a topic taught for a term and then replaced by sports.'),
            P('They underpin a child’s ability to join in confidently with almost any activity. Children who haven’t learned to dodge, land or catch can find games frustrating rather than fun.'),
            UL(['<strong>Skills named in every unit:</strong> does each unit say which movement skills it develops, whatever the activity?',
                '<strong>Skills that come back:</strong> do skills reappear in later units and year groups, with more challenge?',
                '<strong>Skills used straight away:</strong> do children use a skill in a game or task in the same lesson they learn it?']),
            P('Pick one skill, such as jumping and landing, and trace where it appears across a year group’s PE. If it appears once, plan where children will meet it again, in gymnastics, dance or athletics. '
              'Children don’t have to master a skill before they play: in imoves PE each lesson runs from an activity, to the skill, to the activity again using the skill.'))
        + _prio(2, 'Develop the whole child',
            P('High-quality PE develops physical, cognitive, social and emotional learning together. Teamwork, communication, problem-solving, decision-making, resilience and confidence '
              'don’t develop just because children play together; they develop when teachers plan for them, name them and give feedback on them.'),
            P('PE is the one lesson where a child’s body, feelings and relationships are on show at once. Children can succeed or struggle in front of others, win or lose, lead or follow. Those are moments to learn from.'),
            UL(['<strong>Two objectives, not one:</strong> does each lesson set a physical skill objective and a personal or social one?',
                '<strong>Wider learning in the open:</strong> do children know what they are learning about teamwork or resilience, and can they say how they did?',
                '<strong>Time to reflect:</strong> is there a short pause for children to talk about how they are working together?']),
            P(f'Add a personal objective to one unit. imoves PE pairs every Skill Objective with a Personal Learning Objective (PLO) written as an “I can…” statement, such as “I can set a PB and try to beat it and I can show perseverance and resilience when trying something new” {rv("NC2")}. '
              'Give roles real weight (a feeder in a rally game has a “particularly important job”) and use a Tactical Timeout between games to talk about the PLO as well as the skill.'))
        + _prio(3, 'Make PE inclusive, enjoyable and confidence-building',
            P('Every child should have meaningful opportunities to take part, improve and experience success, whatever their starting point, confidence or experience of being active. The proposed curriculum puts inclusion at the centre of PE.'),
            P('A child who leaves PE feeling embarrassed, left out or always losing learns that PE “isn’t for them”. Confidence and enjoyment are part of physical literacy, and they decide whether children keep moving.'),
            UL(['<strong>Lots of turns:</strong> are groups small enough that nobody waits long?',
                '<strong>The right challenge:</strong> can activities be made easier or harder, and can children choose a level?',
                '<strong>Success beyond winning:</strong> do children also measure success against their own personal bests and how well they worked with others?']),
            P('Try a simple confidence check. In imoves PE’s Then and Now, children stand by red, amber or green to show how confident they feel about a skill at the start and end of the lesson. '
              'For children with SEND, plan adaptations with your SENCo and follow your school’s SEND, inclusion and safety policies and recognised safe-practice guidance for PE.'))
        + _prio(4, 'Use a broad range of activities to develop and apply learning',
            P('Dance, gymnastics, games, athletics, outdoor and adventurous activities and swimming each give children new contexts to use and adapt their skills, alongside creativity, cooperation, competition, performance and personal challenge. '
              'Breadth works best when it supports progression: each activity builds on what children already know, rather than starting again.'),
            P('Variety helps every child find something they enjoy, and applying a skill in a new context is how it becomes something a child can really use. Competition teaches children to cope with winning and losing; performance builds confidence.'),
            UL(['<strong>Breadth with a thread:</strong> can you see the same skills and personal learning running through different activities?',
                '<strong>Dance taught progressively:</strong> does dance build year on year, or is it a one-off performance unit?',
                '<strong>Competition in proportion:</strong> is competition used to develop fair play and resilience, with winning not the only measure of success?']),
            P('Look at dance. imoves Dance always starts with the music: children learn to hear the beat, the block of eight counts and the 32-count phrase starting on “the Big One”, so they can move in time. '
              'They then create movement with six principles (Travel, Turn, Jump, Stillness, Level and Gesture). Purposeful movement set to music gives every child a structure to create and perform with confidence. '
              'See <a href="/teacher-knowledge-hub/6-principles-of-dance/">the six principles of dance</a>.'))
        + _prio(5, 'Support teachers to deliver high-quality PE',
            P('A well-designed curriculum only helps children when teachers can deliver it. Most primary PE is taught by class teachers who are not PE specialists, and many worry about skills, confidence and time.'),
            P('Children get consistently good PE all year when every teacher who teaches it knows what the lesson is for, what good looks like and what to say next.'),
            UL(['<strong>Clear sequencing:</strong> does each lesson follow a structure teachers can rely on?',
                '<strong>Demonstrations:</strong> can teachers show children the skill, even if they can’t demonstrate it themselves?',
                '<strong>Light assessment:</strong> is assessment simple enough that it actually happens?']),
            P('Before a unit, give teachers ten minutes with its key vocabulary and the skill videos, so they know what they are teaching. '
              'Keep assessment light: imoves’ view is that the right questions in each lesson and an assessment at the start and end of a unit are enough for high-quality assessment.'))
        + K.section('What the difference looks like in practice',
            P('Here are two lessons using the same simple invasion game. Both can be good fun. The difference is the intention behind the learning.')
            + compare
            + '<h3>Planning Approach B</h3>'
            + P(f'This example follows the structure of an imoves Holistic PE lesson for ages 7 to 8 {rv("NC3")}:')
            + lesson_b
            + P('The game is the same in both lessons. In Approach B, children leave knowing what they got better at and how they helped their team.'))
        + K.section('Where imoves PE already fits',
            P('The direction of the draft is close to how imoves Holistic PE is already built. The draft’s sub-strands line up closely with the six i-units:')
            + K.table(['Proposed sub-strand (draft)', 'imoves i-unit'], [
                ['Developing movement skills', 'imove'],
                ['Participation, performance and personal bests', 'ipractise'],
                ['Creativity and problem-solving', 'icreate and ithink'],
                ['Teamwork and leadership', 'icommunicate'],
                ['Valuing physical activity and developing active habits', 'iexercise'],
            ])
            + UL(['<strong>Six i-units every year:</strong> from age 4 to 11, each year works through all six, one leading each half term, with a named fundamental movement skills focus in every unit.',
                  '<strong>Skills applied in many activities:</strong> Holistic PE provides one hour of PE a week; dance, gymnastics, Pilates, athletics, OAA and games programmes provide the second.',
                  '<strong>Two objectives in every lesson:</strong> a Skill Outcome and a Personal Learning Objective, with Emerging, Secure and Advanced descriptors.',
                  '<strong>Progression across the years:</strong> the Progression of Physical and Personal Skills sets out Skill Objectives, PLOs and links to sport for every i-unit and age.',
                  '<strong>Reflection built in:</strong> the Tactical Timeout, Then and Now and Head, Hands, Heart match the draft’s aim about reflection, feedback and self-regulation.',
                  '<strong>Support for non-specialists:</strong> lesson videos, coaching points, key questions, Prepare to Teach resources and a light assessment snapshot.'])
            + K.callout('Alignment, not compliance',
                P('This is a match of direction, not a claim of compliance. The curriculum is a draft, and a detailed mapping of imoves programmes can follow once the final curriculum is published. '
                  'Holistic PE does not cover dance, gymnastics, OAA or swimming on its own: imoves offers dance, gymnastics, athletics and OAA as separate programmes, and swimming is for the school to provide.'), 'orange'))
        + K.section('Key points for PE leads',
            UL(['<strong>Nothing changes yet:</strong> the 2013 curriculum is statutory until the new one takes effect.',
                '<strong>The direction is clear:</strong> progressive movement skills, wider personal learning, and health and wellbeing.',
                '<strong>Sport stays:</strong> as a context for learning and applying skills, with competition and performance valued.',
                '<strong>Start small:</strong> one skill traced across the year, one personal objective added to a unit, one confidence check.',
                '<strong>Children benefit now:</strong> better progression, enjoyment and confidence don’t need to wait for 2028.']))
        + K.section('Sources',
            UL([f'DfE, <a href="{NC_PROTO}">digital national curriculum prototype: physical education</a> (draft, viewed 11 December 2026).',
                f'DfE, <a href="{NC_CONSULT}">Education for all: a national curriculum with ambition for every child</a>, consultation (30 November 2026, closes 7 February 2027), PE summary pages 129 to 130.',
                f'DfE, <a href="{NC_2013}">National curriculum in England: physical education programmes of study</a> (2013, statutory).',
                'imoves Knowledge Centre: Holistic PE (approved 10 December 2026) and Dance (approved 10 December 2026).']), cls='kh-sources')
        + K.next_step('pe', 'Learning-led PE, ready to teach',
            P('imoves PE gives every teacher progressive lessons built on fundamental movement skills and personal learning objectives, with videos, coaching points and simple assessment.'),
            'pe-2028')
        + K.read_next([('What is physical literacy, and why should it be at the heart of primary PE?', '/teacher-knowledge-hub/what-is-physical-literacy/'),
                       ('Primary PE planning: how to plan a progressive curriculum', '/teacher-knowledge-hub/primary-pe-planning-guide/'),
                       ('How do I choose a primary PE scheme of work?', '/teacher-knowledge-hub/pe-scheme-of-work/'),
                       ('imoves PE', '/primary-pe/')])
    )
    notes = K.review_panel([
        ('Provisional', 'A new article, Playground only, for Ian and Imogen. The Hub was checked first: no page covers the proposed curriculum.'),
        ('NC1', 'Ian: every statement about the draft comes from the DfE prototype and consultation as summarised in the Knowledge Centre comparison document, which is a supporting document, not itself approved. Check against the prototype before publication, and again when the final curriculum is published (summer 2027). The afPE National PE Curriculum page currently describes only the 2014 curriculum, so it is not cited.'),
        ('NC2', 'Imogen: the brief says “Physical Learning Objectives”; the approved Holistic PE document uses Skill Objectives (progression documents) and Skill Outcomes (lessons). This draft uses those terms. Confirm the wording for the public page.'),
        ('NC3', 'Imogen: the invasion-game lesson is assembled from verified Holistic PE material (the lesson structure, the dodging teaching point, the key question, the Year 3 icommunicate PLO, the Tactical Timeout and the snapshot). The pairing of that skill with that PLO in one lesson is illustrative.'),
        ('NC4', 'Imogen: the five “Something to try now” suggestions and the “What to look for” prompts are editorial, built from imoves methods. Confirm they are sound advice for PE leads.'),
        ('NC5', 'Inclusion: no imoves SEND or safe-practice guidance is described, because it is still in development (Holistic PE, section 10). The page points to the school’s SENCo and policies and recognised safe-practice guidance only.'),
        ('NC6', 'Competition is described in line with the approved competition decision (Holistic PE, decision 3). Parts of the website still describe the programme as non-competitive (correction candidate).'),
        ('NC7', 'No claim is made that imoves is endorsed by the DfE or afPE, or ready for or compliant with the 2028 curriculum. The afPE accreditation is not mentioned (date and scope unconfirmed).'),
    ], kept=['Nothing: a new page'],
       changed=['New page at a new address, proposed for the Leading PE area', f'Proposed title: “{title}” ({len(title)} characters); description as in the page head. For the SEO Manager'])
    strip = K.preview_strip('New article (Leading PE): a provisional draft for educational review.')
    K.write(path, K.page(path, K.article(hero, body, notes, strip), head=head))


# =====================================================================================================
# 9. Assessing progress in primary PE (new article, P0.109) - /teacher-knowledge-hub/how-to-assess-primary-pe
# =====================================================================================================
# Ian's brief "Complete the Playground Experience" (11 Dec 2026), item 2, with his refinement: "How do I actually assess children
# in a primary PE lesson?" One worked example from the approved Holistic PE document (10 and 11 Dec 2026), sections 3 to 8:
# Year 3 Autumn 2, ipractise. Emerging, Secure and Advanced are verified there as the imoves scale ("One scale", section 8), and
# the PLO descriptors are quoted from lesson 3 (section 5). The skill examples are illustrative and flagged for Imogen.
# The Assessment Snapshot sheet, the toolkit and any template are not reproduced; no new framework is created.
PA_PATH = 'teacher-knowledge-hub/how-to-assess-primary-pe'


def assessment():
    path = PA_PATH
    h1 = 'How do I assess progress in primary PE? A practical guide for teachers'
    title = 'Assessing progress in primary PE: a practical guide | imoves'
    desc = ('How to assess children in a primary PE lesson without stopping the class or adding paperwork, with a worked '
            'example from a Year 3 unit.')
    head = new_head(path, h1, title, desc, ['Assessment in primary physical education', 'Primary PE'])
    hero = K.article_hero('leading-pe', h1,
        P('Assess PE by watching children while they play. Choose one physical skill and one personal learning objective for the unit, '
          'see where the class starts, notice and ask questions in every lesson, and look again at the end of the unit.')
        + P('You don’t need to stop the class, test children one at a time or fill in a form every lesson. '
            'Here is how it works in a real unit, step by step.'),
        'Assessing progress in PE')
    what = K.table(['', 'What it is', 'In the example below'], [
        ['<strong>The physical skill</strong>', 'What children are learning to do with their bodies. imoves PE calls it the lesson’s Skill Outcome ' + rv('PA1'), 'Footwork, and balancing on one leg'],
        ['<strong>The personal learning</strong>', 'The Personal Learning Objective (PLO): an “I can…” statement about the personal, social or thinking side of the unit', '“I can set a PB and try to beat it”'],
    ])
    levels = K.table(['', 'Personal learning: “I can set a PB and try to beat it” (from the lesson)', 'Footwork and balance: what you might see ' + rv('PA2')], [
        ['<strong>Emerging</strong>', '“Set a PB and attempt to better that score”', 'Moves to the ball, but is often flat-footed or loses balance when passing'],
        ['<strong>Secure</strong>', '“Set a PB, analyse how they might be able to improve it - and try it”', 'Takes quick, light steps to get into position and stays balanced to pass'],
        ['<strong>Advanced</strong>', '“Set a PB, analyse their strengths and weaknesses, adapt their style accordingly and react positively through adversity”', 'Adjusts footwork smoothly as the pace rises, stays balanced, and can say what helps'],
    ])
    steps = K.steps([
        ('Choose what you’re assessing', P('One physical skill and one PLO for the whole unit, not a long list. In this Year 3 unit (ages 7 to 8, the ipractise unit in the second half of the autumn term), '
            'the physical focus is <strong>footwork and one-leg balance</strong>, and the personal focus is <strong>perseverance and resilience</strong>, through the PLO “I can set a PB and try to beat it”.')),
        ('Decide what you’ll watch for', P('Before the lesson, picture what Emerging, Secure and Advanced look like for each (see the table below). Two or three things to look for are enough: '
            'here, how quickly and lightly children move their feet, whether they stay balanced, and how they respond to their own score.')),
        ('Find the starting point', P('In the first lesson, set up one activity that shows the skill. In this unit it is “Score Doors”: pairs pass a ball through cone doors for 30 seconds while you watch their footwork, '
            'their balance and their motivation to beat a personal best. Judge where each child is for the skill and for the PLO. Another adult can help you watch.')),
        ('Assess while they play', P('The activity is the assessment, so nobody waits for a turn in front of you. Stand where you can see the whole space, watch a few pairs at a time, and run the activity more than once so you see every child. '
            'You’re forming a picture of the class, not marking a test.')),
        ('Ask questions and give feedback', P('Use a key question and a short Tactical Timeout between games: “What helped you beat your score?” “What will you change for your next go?” '
            'In imoves PE, lessons 2 and 3 end with Head, Hands, Heart (what children learned in their thinking, their skills and their character), and lessons 4 and 5 with Then and Now, a quick confidence check.')),
        ('Notice progress across the lessons', P('Over lessons 2 to 5, look out for children who have moved on and children who are stuck. Make the activity easier or harder for them there and then: '
            'more space or a slower pace for some, a smaller door or a tighter time for others.')),
        ('Make the end-of-unit judgement', P('In the last lesson, run the same kind of activity as the first and look again. How many children are now Emerging, Secure and Advanced, compared with the start? '
            'That difference is the progress the class has made.')),
        ('Use it for what comes next', P('Decide what to reteach or revisit, which children need more support or more challenge next time, and what to tell the PE lead. '
            'The same skills come back in later units with more challenge, so the judgement shapes your next unit, not just a record.')),
    ], colour='orange')
    body = (
        K.section('What you are assessing',
            P('In a good PE lesson children are learning two things at once: a physical skill and something personal or social. Assess both, side by side.')
            + what
            + P('Keep it to these two for the unit. Trying to assess everything at once is the quickest way for assessment not to happen at all.'))
        + K.section('A worked example: footwork, balance and personal bests in Year 3',
            P(f'This example follows a real imoves PE unit for Year 3 {rv("PA3")}. You can use the same steps with any unit or scheme.')
            + steps)
        + K.section('What Emerging, Secure and Advanced look like',
            P('imoves PE uses one scale for both kinds of learning: <strong>Emerging</strong> (a basic standard), <strong>Secure</strong> (a good standard) and <strong>Advanced</strong> (a high standard). '
              'By the end of a unit, expect almost all children to reach Emerging, most to be Secure, and some to be Advanced.')
            + levels
            + P('The personal learning descriptors are quoted from the unit’s lesson. Use your scheme’s own criteria for the skill where it has them.'))
        + K.section('How to observe without stopping the class', UL([
            '<strong>Watch the class, not one child:</strong> scan the whole space first, then zoom in on a few pairs at a time.',
            '<strong>Keep everyone moving:</strong> choose an activity in pairs or small groups, so nobody queues to be assessed.',
            '<strong>See children more than once:</strong> repeat a short activity two or three times rather than trying to catch everyone in one go.',
            '<strong>Ask while they play:</strong> a quick question to a pair (“What helped you then?”) tells you about their thinking without stopping the game.',
            '<strong>Share the watching:</strong> a teaching assistant or another adult can watch one half of the hall.',
            '<strong>Count, don’t grade:</strong> at the start and end of the unit, note roughly how many children are at each level. Jot down the names of only the few who need more support or more challenge.']))
        + K.section('Confidence and enjoyment: notice them, don’t score them',
            P('Confidence and enjoyment matter enormously in PE, and they are part of physical literacy. But they are not attainment, and they shouldn’t be scored or graded.')
            + UL(['<strong>Assess:</strong> what children can do and show you, in the skill and in the PLO, such as setting a PB and trying to beat it.',
                  '<strong>Notice, but don’t score:</strong> how confident children feel and how much they enjoy the lesson. Use them to adjust your teaching.'])
            + P('A quick check like Then and Now, where children stand by red, amber or green to show how confident they feel, measures confidence, not attainment. '
                'Use it to see who needs encouragement or a different level of challenge, not as a grade.'))
        + K.section('What would I actually do tomorrow?', OL([
            '<strong>Pick your next PE unit</strong> and write down its one physical skill and one personal objective.',
            '<strong>Picture three children:</strong> what would Emerging, Secure and Advanced look like for each?',
            '<strong>Plan one activity</strong> in the first lesson that shows the skill, in pairs or small groups.',
            '<strong>Watch, and count</strong> roughly how many children are at each level. Note the names of the few who need more support or challenge.',
            '<strong>Plan one key question</strong> for each lesson, and ask it during play or in a short timeout.',
            '<strong>Run the same activity</strong> in the last lesson, count again, and decide what comes next.']))
        + K.section('Hints and tips', UL([
            '<strong>Assess the learning you taught:</strong> if the lesson focused on footwork, don’t judge throwing.',
            '<strong>Use the same activity</strong> at the start and end of the unit, so the comparison is fair.',
            '<strong>Keep judgements quick:</strong> a confident first impression, checked on a second look, is enough.',
            '<strong>Tell children what you’re looking for:</strong> they can judge themselves against an “I can…” statement too.',
            '<strong>Don’t let one moment decide:</strong> a child who struggles in one game may be Secure in another. Look across the unit.',
            '<strong>Personal bests make progress visible:</strong> children can see their own scores improve, whatever their starting point.']))
        + K.section('Why this is enough',
            P('imoves’ view is that the right questions in each lesson, and an assessment at the beginning and end of the topic, are enough for high-quality assessment. '
              'Starting from a baseline measures progress from where each class actually starts. Assessing personal learning beside the skill keeps the whole child in view. '
              'Counting rather than grading every child keeps the workload light, so assessment actually happens.')
            + P('Neither the current national curriculum nor the proposed 2028 draft prescribes how PE should be assessed. Ofsted’s research review for PE describes three kinds of knowledge '
                '(motor competence; rules, strategies and tactics; and healthy participation), which is a useful check that your assessment covers more than one kind of learning.'))
        + K.next_step('pe', 'Progression and assessment, planned for you',
            P('imoves PE plans the progression for every unit and year group, with a starting-point and end-of-unit assessment activity, Emerging, Secure and Advanced descriptors in every lesson, '
              'and a simple class snapshot to record progress.'),
            'pe-assessment')
        + K.read_next([('Primary PE planning: how to plan a progressive curriculum', '/teacher-knowledge-hub/primary-pe-planning-guide/'),
                       ('The proposed 2028 primary PE curriculum: five things PE leads can start doing now', f'/{NC_PATH}/'),
                       ('What is physical literacy, and why should it be at the heart of primary PE?', f'/{PL_PATH}/'),
                       ('How do I choose a primary PE scheme of work?', '/teacher-knowledge-hub/pe-scheme-of-work/'),
                       ('Back to the Knowledge Hub', K.HUB + '#leading-pe')])
    )
    notes = K.review_panel([
        ('Provisional', 'A new article, Playground only, for Imogen and Ian. The Hub was checked first: no page answers how to assess a PE lesson (the plan names assessment as the one new article worth writing). Written from the approved Holistic PE document, sections 3 to 8.'),
        ('PA1', 'Imogen: the brief says “Physical Learning Objective”. The approved Holistic PE document uses Skill Objective (progression documents) and Skill Outcome (lessons); this page uses Skill Outcome. Confirm the public wording (also NC2).'),
        ('PA2', 'Imogen: the skill examples for Emerging, Secure and Advanced (footwork and balance) are illustrative and written for this page. The Knowledge Centre does not record the lesson’s own skill criteria. Replace them with the unit’s criteria, or confirm them.'),
        ('PA3', 'Verified against the approved Holistic PE document: the scale and what each level means; the unit’s physical and PLO focus; “Score Doors” as the baseline activity; the PLO descriptors (lesson 3, quoted); Head, Hands, Heart in lessons 2 and 3 and Then and Now in lessons 4 and 5; '
                'Then and Now measuring confidence, not attainment; the expectation of almost all, most and some; no individual record required; imoves’ view that questions and a start and end assessment are enough (SRC-002). The two Tactical Timeout questions are written for this page.'),
        ('PA4', 'Not reproduced: the Assessment Snapshot sheet and its layout, the Excel version, the observation assessment toolkit and the individual templates. The closing panel mentions the snapshot by name only. The “online assessment tracker” wording (a correction candidate) is not used.'),
        ('PA5', 'Inclusion: no SEND assessment guidance is given; that needs specialist review (Holistic PE, section 10).'),
    ], kept=['Nothing: a new page'],
       changed=['New page at a new address in Leading PE', f'Proposed title: “{title}” ({len(title)} characters); description as in the page head. For the SEO Manager'])
    strip = K.preview_strip('New article (Leading PE): a provisional draft for educational review.')
    K.write(path, K.page(path, K.article(hero, body, notes, strip), head=head))



for build in (dance, gymnastics, sports_day, pe_planning, active_classrooms, active_school, how_active, where_to_start,
              physical_literacy, curriculum_2028, assessment):
    build()
