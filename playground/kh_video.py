#!/usr/bin/env python3
"""Teacher summaries for the video-led Knowledge Hub pages (P0.103).

Ian's brief of 11 Dec 2026, "Video summaries, learning points and practical teaching tips". On each page
where a video is central, the video stays beside the title and short answer. Below it, a teacher summary:

  learn   key learning points: what the presenters teach
  tips    practical hints and tips from the video (what to say, demonstrate, organise; mistakes to avoid)
  ideas   examples and activities to try, as the presenters describe them
  kc      what the approved imoves Knowledge Centre adds or clarifies: shown apart, labelled as not said
          in the video, each with its section
  fixes   obvious transcription errors corrected in the displayed transcript only, (wrong, right); each is
          marked on the page and listed in the preview notes. The page's source text on main is unchanged.
  starts  where the transcript begins in the page's material (regex on a heading or paragraph). Material
          before it is the old page's introduction, kept in its own expandable section.
  absorb_starts  the same for each consolidated page, by address
  note    a note for review, e.g. where no transcript is published and the summary rests on page text

Everything in learn, tips and ideas comes from the transcript or the page's own text. Nothing is
invented; where the presenters say something the Knowledge Centre corrects, the point is left out of the
summary and the correction is given under kc. No fixed number of points: as many as the material supports.
"""

KC = lambda text, src: (text, src)

GUIDES = {
# --------------------------------------------------------------------------------------------- Teaching PE
'how-can-i-use-pilates-with-my-primary-school-class': dict(
    learn=['<strong>What core strength is:</strong> The muscles that support the trunk, the spine and the shoulder girdle (the “upper core”), not a six-pack.',
           '<strong>Signs of a weak core:</strong> Fidgeting and not sitting properly, poor balance and coordination, and poor motor skills such as handwriting.',
           '<strong>Why long sitting matters:</strong> Long periods of sitting hold the spine in one position, usually flexed forwards. Moving it regularly helps children feel less stiff and tired.',
           '<strong>Five spine positions to practise:</strong> Neutral, flexion (forwards), lateral flexion (to the side), rotation (twisting) and extension (arching back). Each can be done standing, seated, lying or kneeling.',
           '<strong>The “tree” idea:</strong> A strong trunk (the core) allows controlled movement of the branches (arms and legs) and precise movement of the leaves (hands, fingers, feet and toes).',
           '<strong>For everyone:</strong> Pilates can be inclusive and non-competitive: everyone can take part and achieve.',
           '<strong>What mindfulness means:</strong> Being fully present, aware of where you are and what you are doing, and not overwhelmed by the world around you.'],
    tips=['<strong>Join in yourself:</strong> It helps you learn the moves and lead them.',
          '<strong>Videos and flashcards:</strong> Use the demonstration videos to teach the moves; flashcards give more detail on doing each move correctly, and children can teach each other from them.',
          '<strong>Tell a story:</strong> Put the learned moves into a theme with a story, so reluctant children join in.',
          '<strong>No hall needed:</strong> Classroom Pilates can be done in and around chairs: no hall, PE kit or mat needed. Children who are self-conscious about exercise may be more willing to join a short burst in the classroom.',
          '<strong>When focus drops:</strong> Do spine moves seated when children lose focus, or standing at the start of a lesson.',
          '<strong>Sitting position:</strong> Encourage children who “W-sit” to sit cross-legged instead (see the review note on this point).'],
    ideas=['<strong>The Hundred</strong>, a well-known core-strength exercise, taught with easier and harder levels.',
           '<strong>Spine sequence:</strong> run through the five spine positions seated, then standing.',
           '<strong>Pilates phonics:</strong> a movement for each sound (for example a caterpillar move along the ground for “c”), then link the cards into a flowing sequence that spells a word.',
           '<strong>Calming stretches and breathing</strong> after registration, in an assembly, after lunch, as a PE cool-down, at the end of a long day or week, in a staff meeting, or before SATs.',
           '<strong>Pilates in the Jungle:</strong> a themed classroom activity shown in the video.'],
    kc=[KC('<strong>Physical literacy:</strong> The approved Holistic PE document describes physical literacy using the 2023 Physical Literacy Consensus Statement: physical competence, confidence, motivation, knowledge and understanding, and positive experiences. The workshop’s older definition and its “0 to 7 window” are not used.', 'Holistic PE, section 4; EV-006, EV-007'),
        KC('<strong>Four guiding principles:</strong> Holistic PE uses four guiding principles for non-specialist teachers: start simple, practice makes perfect, small is beautiful, and fun, fun, fun.', 'Holistic PE, section 9')],
    fixes=[('policies for yourself', 'Pilates for yourself'), ('invertebral', 'intervertebral'), ('SAT’s', 'SATs')],
    absorb_starts={},
),

'how-can-i-build-my-confidence-in-teaching-physical-education': dict(
    note='No transcript is published for this video (22-minute webinar on YouTube). The summary rests on the page’s own text and the approved Holistic PE document; the video itself was not reviewed.',
    learn=['<strong>A free guide:</strong> The page offers a guided workbook and a 22-minute webinar, for newly qualified and experienced teachers alike, whatever resources the school uses.'],
    kc=[KC('<strong>Where imoves starts:</strong> Most primary PE is taught by class teachers who are not PE specialists. imoves’ approach starts from their worries: a shortage of skills, confidence and time.', 'Holistic PE, section 9'),
        KC('<strong>Four guiding principles:</strong> Start simple, practice makes perfect, small is beautiful, and fun, fun, fun.', 'Holistic PE, section 9'),
        KC('<strong>Assessment can stay light:</strong> The right questions in each lesson and a short assessment at the start and end of a unit.', 'Holistic PE, section 8')],
),

# --------------------------------------------------------------------------------------------- Leading PE
'getting-started-as-a-pe-lead': dict(
    note='No transcript is published for this video (10 minutes 29 seconds, on Vimeo). The summary rests on the page’s written summary of the conversation between Imogen and Jools.',
    learn=['<strong>Trust your skills:</strong> PE is a big subject and national guidance is not detailed, which can make new PE leads uncertain. Jools encourages them to trust their skills as primary teachers and set their own vision for PE in their school.',
           '<strong>Know your school:</strong> Look closely at the school’s community and its needs.',
           '<strong>The SOAR principle:</strong> Activities should be Safe, Open (inclusive), Active and Relevant.',
           '<strong>Broaden PE:</strong> Move beyond sport-dominated PE to include more play, exploration and adaptation.'],
    tips=['<strong>Share the role:</strong> Consider splitting the role: one person for competitions, one for curriculum development.',
          '<strong>Plan the premium:</strong> Before spending the PE and sport premium, audit staff skills and community needs, and prioritise sustainability, support for staff and the right equipment.'],
    kc=[KC('<strong>Support for PE leads:</strong> imoves offers three steps: the curriculum and suggested timetables; progression and assessment documents; and rolling out to the team, with a staff audit, governors’ report and PE and sport premium report templates.', 'Holistic PE, section 9'),
        KC('<strong>PPA cover:</strong> The PE and sport premium cannot be used to pay coaches to cover planning, preparation and assessment time.', 'Holistic PE, section 9; EV-004')],
),

# --------------------------------------------------------------------------------------------- Dance
'teacher-knowledge-hub/teaching-beat-and-phrase': dict(
    starts=r'^How to find the beat to the music',
    learn=['<strong>Understand the music first:</strong> Before they dance, children need to know the beat (the steady pulse), the block (8 beats) and the phrase (4 blocks of 8, 32 beats).',
           '<strong>The Big One:</strong> The first beat of each phrase is the Big One. Start routines on it and make a big show of it.',
           '<strong>Why it matters:</strong> Once children can hear the blocks of eight and the Big One, they can move in time and create their own choreography much more easily.'],
    tips=['<strong>Start seated:</strong> Seat the children where they can hear the music, put it on and get them bopping, clapping or tapping to the beat before anyone stands up.',
          '<strong>Count out loud:</strong> “One, two, three … eight”, and keep repeating until the class can hear the “one” for themselves.',
          '<strong>Make it a routine:</strong> Use the counting warm-up at the start of every lesson, and whenever you use a new piece of music.',
          '<strong>Keep it simple:</strong> Walking between two spots is easy to manage: forward for 4 beats, back for 4. Then change the movement (a hand roll instead of a clap).'],
    ideas=['<strong>Clap and walk</strong> (younger children): clap along, then walk forward for 4 beats and back for 4.',
           '<strong>Dance-Off</strong> (older children): two lines about 10 paces apart walk in for 8, freestyle, and change moves on the Big One.',
           '<strong>Funky Handshake Walk:</strong> walk towards a partner for 8, make up a handshake for 8, walk back for 8, pose for 8, and repeat.',
           '<strong>Group Challenge:</strong> each group creates one block of 8, then join the blocks into a 32-beat routine.'],
    kc=[KC('<strong>Not all music fits:</strong> The beat, block and phrase structure fits music in 4/4 time built in eights, such as the imoves music mixes and much popular dance music. It does not describe all music: a waltz (3/4) or irregular phrases don’t fit it. The video’s line that “most music has been created with these 32 count blocks” overstates this.', 'Dance, section 2'),
        KC('<strong>Three speeds of beat:</strong> Once children hear the structure, they can find three speeds of beat in the same block: regular (8), slow (4, on 1, 3, 5, 7) and quick (16, on the half beat). The speed changes the size and energy of the movement.', 'Dance, section 2'),
        KC('Count children in with “5, 6, 7, 8”.', 'Dance, section 2')],
),

'what-teaching-methods-can-i-use-to-teach-primary-school-dance': dict(
    starts=r'^What teaching methods can I use to teach primary school dance\?$',
    learn=['<strong>No expertise needed:</strong> You don’t have to be a dance professional. Dance is about children expressing themselves.',
           '<strong>Adding On:</strong> teach one small part, then add the next and go back to the beginning, and so on. Good for younger children or a set performance piece, when you need more control.',
           '<strong>Creative Freestyle:</strong> give a brief (the characters) and let children create the moves themselves.',
           '<strong>Structured Moves with a creative task:</strong> for styles with set moves (Bollywood, Charleston, disco), children learn three or four moves, then in small groups put them in their own order and formations.',
           '<strong>Pose and Transition:</strong> hold a pose for 8 counts, transition for 8 to a new pose, hold for 8, transition for 8, and repeat.',
           '<strong>Choose what suits you:</strong> Any teacher can use any of the four methods with 4 to 11 year olds; choose the one you feel confident with.'],
    tips=['<strong>Character stations:</strong> For a Creative Freestyle circuit, set up four to six character stations (for example strongman, show horse, clown, tightrope walker); groups spend 2 or 3 minutes at each, then share and agree the best moves.',
          '<strong>Face the audience:</strong> Make sure children know where the audience will be. A circle leaves someone’s back to the audience; semicircles, diamonds, triangles, lines or diagonals work better.',
          '<strong>Balance the routine:</strong> Don’t let groups all travel one way and end up in a corner: if they move forward, move back; if right, then left.',
          '<strong>Floor spots:</strong> A coloured spot on the floor for each group shows them where to work, so they don’t collide.',
          '<strong>Poses first:</strong> For Pose and Transition, flashcards inspire poses. Let children develop the poses first, then add transitions using the six principles.',
          '<strong>Where to begin:</strong> If you’re not confident yet, start with flashcards and Pose and Transition.'],
    ideas=['<strong>Disco:</strong> learn a few structured moves from the demonstration movie, then create a routine in groups.',
           '<strong>Bollywood:</strong> Pose and Transition with flashcard poses. The same method works for Egyptians, Romans or any topic.',
           '<strong>Circus:</strong> a Creative Freestyle circuit with character stations.'],
    kc=[KC('<strong>Progression:</strong> The approved progression runs from copying to creating: Adding On, then Structured Moves with a creative task, then Pose and Transition and Creative Freestyle.', 'Dance, section 5'),
        KC('<strong>Canon:</strong> The correct spelling is “canon”: the same move performed one after another, like a Mexican wave. Unison and canon are introduced in Year 4.', 'Dance, sections 4 and 6; COR-023'),
        KC('<strong>Under review:</strong> The video’s remarks about boys and girls, and the “cats” framing, are under inclusion review (open decision D8).', 'Dance, section 5')],
    fixes=[('delivery an amazing', 'delivering an amazing'), ('pain points that we hear a lot are is', 'pain points that we hear a lot is')],
),

'how-to-teach-a-dance-style-versus-teaching-a-topic-using-dance': dict(
    starts=r'^How to teach a dance style versus teaching a topic using dance$',
    learn=['<strong>Teaching a style:</strong> A dance style (for example jive, hip hop, Charleston, Bollywood) has set moves. Children learn a toolkit of moves from the demonstration movie, then use them to create their own choreography.',
           '<strong>Teaching a topic:</strong> A topic dance (for example the Great Fire of London or the Victorians) follows a story to a piece of music, and children create their own movements to tell it.',
           '<strong>Your role:</strong> In both, the teacher facilitates, inspires and encourages, as in any other lesson. No dance experience is needed.'],
    tips=['<strong>Use long mixes:</strong> Long music mixes (up to 15 minutes) let groups practise over and over while you move round to coach, without restarting the track.',
          '<strong>Use the structure:</strong> The music repeats a 32-count phrase with a regular beat, so children can move in time. The more time they spend on the music’s structure, the easier creating becomes.',
          '<strong>Coach as they go:</strong> Encourage children, show good performances to the rest of the group, and help them keep in time.',
          '<strong>Tell the story:</strong> For topics, use key-word flashcards to help children tell the story. You can model the moves yourself or play the movies on the whiteboard.'],
    kc=[KC('<strong>Shared building blocks:</strong> Topic and style work both use the same building blocks: the six movement principles (Travel, Turn, Jump, Stillness, Level, Gesture) and the four teaching methods.', 'Dance, sections 3 and 5')],
    note='The transcript on the page mostly describes how imoves resources support each approach, rather than general teaching advice.',
),

'dance-terminology': dict(
    starts=r'^Key terminology used when creating dance performance',
    learn=['<strong>Matching:</strong> side by side, partners do the same move at the same time.',
           '<strong>Mirroring:</strong> partners face each other and move as if in a mirror, starting on opposite legs.',
           '<strong>Opposite:</strong> both face the front but work on opposite sides.',
           '<strong>Unison:</strong> more than two people doing the same thing at the same time.',
           '<strong>Formations:</strong> lines, diamonds, circles, semicircles, squares, triangles. Simple moves look spectacular when the formation changes.',
           '<strong>Canon:</strong> the same move performed one after another. Three versions: each person moves then stops; each person joins in and keeps going; or the next person starts before the first has finished (halfway through, or after one count).',
           '<strong>Motif:</strong> a repeated pattern or action that keeps coming back and pulls the whole performance together.'],
    tips=['<strong>Stay together:</strong> Count each device in (“one, two, three, four …”) so partners and groups stay together.',
          '<strong>Plan the canon:</strong> Agree before you start when the next person comes in for a canon.'],
    ideas=['<strong>One move, many ways:</strong> Try one simple move as matching, then mirroring, then opposite, then in unison with a group, then in canon, so children see how the same move changes.'],
    kc=[KC('<strong>Motif:</strong> A short movement idea that represents something (a character, feeling or theme) and is repeated and developed. Year 3 creates and develops a motif; unison and canon are introduced in Year 4.', 'Dance, section 6'),
        KC('<strong>Relationships:</strong> These devices belong to the “Relationships” element of dance, one of the four elements (Action, Space, Dynamics, Relationships).', 'Dance, section 4')],
    fixes=[('Lots time and stop', 'Last time and stop')],
),

'how-to-teach-primary-school-dance': dict(
    starts=r'^How to teach primary school dance$',
    learn=['<strong>Music first.</strong> Music is the foundation: it inspires the story and the moves. Choose engaging music with an easy beat.',
           '<strong>Beat, block and phrase:</strong> 8 beats make a block, 4 blocks make a 32-beat phrase, and the first beat of the phrase is the Big One.',
           '<strong>Timing:</strong> the regular beat, a slow beat (on 1, 3, 5, 7) and a quick beat (on the half beat). A slow beat gives time for long movements; a quick beat suits small, dynamic ones.',
           '<strong>Cueing:</strong> count children into a new move with “5, 6, 7, 8”.',
           '<strong>The six principles</strong> are the building blocks of choreography (the webinar uses their older names).',
           '<strong>Four teaching methods:</strong> Adding On, Creative Freestyle (including circuits), Structured Moves with a creative task, and Pose and Transition.',
           '<strong>Assessment:</strong> a simple point-in-time assessment at the end of a half term or unit.'],
    tips=['<strong>Count every time:</strong> Use the counting warm-up at the start of a lesson and with every new piece of music.',
          '<strong>Feel the speeds:</strong> Have children create one movement for the regular beat, one for the slow beat and one for the quick beat, so they feel how much movement fits each.',
          '<strong>Win over reluctant dancers:</strong> Choose up-to-date music and characters children won’t feel embarrassed by, to win over reluctant dancers.',
          '<strong>Posters:</strong> Show the six principles on posters so children can see what each means.',
          '<strong>Think about the audience:</strong> Plan formations with the audience in mind, and balance the routine across the space.'],
    ideas=['<strong>Clap, walk and Dance-Off</strong> with the samba music.', '<strong>Funky Handshake Walk</strong> for older classes.',
           '<strong>Circus</strong> themed movement: clowns using levels and turns, the tightrope walker for stillness.',
           '<strong>Disco</strong> (structured moves) and <strong>Bollywood</strong> (pose and transition).'],
    kc=[KC('<strong>The six principles:</strong> Their approved names are Travel, Turn, Jump, Stillness, Level and Gesture. Balance is part of Stillness.', 'Dance, section 3; COR-019'),
        KC('<strong>Not all music fits:</strong> The 32-count structure fits music in 4/4 built in eights, not all music.', 'Dance, section 2'),
        KC('<strong>Under review:</strong> The “cats and dogs” framing, and its gendered examples, are under inclusion review (open decision D8).', 'Dance, section 5'),
        KC('<strong>Safe practice:</strong> No dance-specific safe-practice guidance exists yet; lesson plans ask for a large ventilated space and water breaks.', 'Dance, section 5')],
    fixes=[('Traveling', 'Travelling'), ('They led these structured', 'They learn these structured'), ('queuing', 'cueing')],
),

# --------------------------------------------------------------------------------------------- Active Classrooms
'how-can-i-create-a-more-active-classroom': dict(
    starts=r'^How can I create a more active classroom\?$',
    learn=['<strong>Show you mean it:</strong> Rearranging the classroom shows children you “mean business” about being active.',
           '<strong>Make a space for activity:</strong> Create a permanent pocket of space for activity, so children know where to go for a brain break. If space is tight, declutter.',
           '<strong>Little and often:</strong> Build short bursts of activity into the day: even a couple of minutes every two to three hours.',
           '<strong>Tables and chairs are fine:</strong> Activity doesn’t have to mean running round a field. It can happen at tables and chairs.'],
    tips=['<strong>Arrange the furniture:</strong> Place the furniture to make activity easy. Once the space exists, there are no excuses not to use it.',
          '<strong>Balance balls:</strong> Use them instead of some chairs, and set the expectation that they are for sitting on, not playing with.',
          '<strong>After lunch:</strong> Use a brain-break video on the whiteboard to beat the post-lunch lull: no preparation needed.',
          '<strong>Activity cards:</strong> Show a card and call out how long (30 seconds or a minute).'],
    ideas=['<strong>No-Chairs Tuesday:</strong> one day a week without chairs, combined with active lessons.',
           '<strong>An active learning week:</strong> make every lesson active for a week, then repeat each term.',
           '<strong>Active registration:</strong> children make shapes with their bodies to spell their names as they answer.',
           '<strong>Book delivery:</strong> hand out books at random; children have 30 seconds to deliver each one to its owner.'],
    kc=[KC('<strong>Two parts:</strong> An active classroom uses two things: active learning, which teaches the lesson objective through movement, and short movement breaks (Active Blasts), chosen to energise, settle, refocus or bring the class together.', 'Active Learning, section 3; Active Blasts, section 3'),
        KC('<strong>Not used:</strong> The video’s explanation that activity “flushes toxins” from the brain is not supported and is not used.', 'Active Learning, section 10; Group B3')],
    absorb_starts={'what-tips-and-activities-can-you-share-for-an-active-class': r'^Top tips and ideas to help Primary School teachers build a more active classroom$'},
),

'what-are-the-benefits-of-an-active-classroom': dict(
    starts=r'^The benefits of active learning$',
    learn=['<strong>Five areas of benefit:</strong> The presenters group the benefits into five areas: memory and focus; mood and resilience; sleep; physical fitness; and, together, academic development. They call the combination “total wellness”.',
           '<strong>Three levels of activity:</strong> Light: standing, walking round the room, stretching. Moderate: heart rate up, a little out of breath but able to talk. Vigorous: running, jumping, jumping jacks, really out of breath.',
           '<strong>Not always vigorous:</strong> A common misconception is that activity must always be vigorous. Light activity can quickly help focus.',
           '<strong>Something is better than nothing:</strong> Short, regular bursts count.'],
    tips=['<strong>Start with staff:</strong> Ask staff to spend 30 seconds noting down the benefits they think activity brings, then compare.',
          '<strong>Light activity:</strong> Have children move from desk to desk collecting information in a maths lesson, or act out a scene from history.',
          '<strong>Moderate activity:</strong> Use a brain break of a couple of minutes.',
          '<strong>A quick refresh:</strong> Even standing up and sitting down a few times works like a “refresh button”.'],
    kc=[KC('<strong>Approved evidence wording:</strong> Studies of active lessons report more physical activity and more time on task, with smaller and more mixed effects on attainment. The video’s brain mechanisms (“bigger brain”, toxins, hormones, BDNF) are not used.', 'Active Learning, section 10.5; Group B3'),
        KC('<strong>Active 30:</strong> Aim for every child to be active for at least 30 minutes across the school day, through PE, active lessons and breaks, active play and clubs. The video’s “10 or 15 minutes a day” is not the agreed figure.', 'Active School, section 2.5'),
        KC('<strong>Effort scale:</strong> The 1 to 10 effort scale used in the video is not yet agreed (open decision D3). For thinking tasks, light to moderate effort suits best.', 'Active Learning, section 6.2')],
),

'how-can-i-manage-behaviour-during-active-lessons': dict(
    starts=r'^Setting expectations',
    learn=['<strong>Set expectations:</strong> Do this before you start, just as you would for anything new.',
           '<strong>Explain why:</strong> Talk with the class about how they feel after sitting for a long time and why being active helps.',
           '<strong>Explain when:</strong> Tell children when activity will happen during the day, so there are no surprises.',
           '<strong>Explain how they might feel:</strong> Hot, out of breath, perhaps a little sweaty. That’s normal.',
           '<strong>Explain what happens afterwards:</strong> A drink of water, sit back down, ready to learn.',
           '<strong>Build up slowly:</strong> One activity a day, or a short period, before doing more.'],
    tips=['<strong>Show the timetable:</strong> A visual timetable showing when the class will be active helps children know what is coming.',
          '<strong>Clear instructions:</strong> Before children stand up, tell them exactly what to do: stand up, mouths closed, looking at you for the next instruction.',
          '<strong>Guide every step:</strong> Talk the class through every step while they do it, then bring it back to a calm finish.',
          '<strong>Restate calmly:</strong> If the class doesn’t settle afterwards, calmly restate the expectations.',
          '<strong>Keep going:</strong> Routines become normal within a few days, especially when children see it isn’t a one-off.'],
    ideas=['<strong>One break a day:</strong> Start with a single brain break at a fixed time of day, then add an active lesson.'],
    kc=[KC('<strong>Possible, not inevitable:</strong> Some classes are over-excited when movement is first introduced. imoves treats this as possible, not inevitable: many classes don’t show it. The video’s “bad behaviour hump” as a predictable stage is not used.', 'Active Learning, section 8.1'),
        KC('<strong>If a class is over-excited:</strong> Stay calm, establish routines (start and stop signals, where to stand, how to return to calm), adapt the activity (shorter, gentler, simpler, more space), and support individual children within the school’s behaviour and SEND policies.', 'Active Learning, sections 8.1 and 8.2'),
        KC('<strong>Don’t withhold activity:</strong> imoves does not recommend withholding physical activity as the default response to behaviour.', 'Active Learning, section 8.1')],
    absorb_starts={'how-can-i-make-sure-the-kids-behave-when-being-active-in-my-primary-class': r'^How can I make sure the kids behave when we’re being active in the classroom\?$'},
),

'how-can-i-set-up-my-classroom-for-active-lessons-with-my-primary-school-class': dict(
    starts=r'^How should I layout my primary classroom',
    learn=['<strong>Four steps:</strong> Declutter; rethink the layout of tables and chairs; try a themed day; and use the space you already have more effectively.',
           '<strong>Use what you have:</strong> An active classroom probably looks much like yours now. A reading area can double as an activity area.',
           '<strong>Layouts that work:</strong> A horseshoe of tables with activity space in the middle (larger rooms), or a block of tables with standing desks and a small activity zone (smaller rooms).'],
    tips=['<strong>Declutter:</strong> Box up or remove what you don’t use. It also tells the class that things are changing.',
          '<strong>Low-cost standing desks:</strong> Standing desks don’t have to be expensive: a clipboard and paper, or the side of a cupboard, will do.',
          '<strong>Let them stand:</strong> Given the choice, some children will choose to stand. That’s fine.',
          '<strong>Baby steps:</strong> Introduce changes in baby steps: an hour at a time, at the start or end of the day.'],
    ideas=['<strong>No-Chairs Tuesday:</strong> start with an hour with chairs tucked under, then build up over a few weeks until Tuesday mornings are chair-free.'],
    kc=[KC('<strong>Match the activity to the space:</strong> Standing at or behind chairs suits Choose Between and Word Action Games; circuits need stations round the room or in a corridor; team games and drama may need the hall.', 'Active Learning, section 6.3'),
        KC('<strong>Safety:</strong> Be mindful of furniture. The school’s own health and safety policies apply.', 'Active Learning, section 6.3'),
        KC('<strong>Not verified:</strong> The video’s claim that standing improves handwriting through core strength is not verified.', 'Knowledge Hub review')],
    fixes=[('really pen up the space', 'really open up the space')],
),

'primary-school-active-learning-ideas': dict(
    starts=r'^Active learning ideas - what can I do',
    learn=['<strong>Two kinds of activity:</strong> A brain break (Active Blast) can be slotted in any time the class looks sluggish. An active lesson keeps the same lesson outcome but teaches it through movement.',
           '<strong>Use the lessons you teach:</strong> Several simple formats can be used in lessons you already teach.'],
    tips=['<strong>Plug and play:</strong> A plug-and-play video (2 to 10 minutes) around tables and chairs refreshes a sluggish class, and gives you a moment to prepare the next part of the day.',
          '<strong>Check understanding:</strong> Use active formats at the end of a lesson to see who has understood, instead of written answers.',
          '<strong>Circuits:</strong> Work in small groups of three or four.'],
    ideas=['<strong>Top and Tail:</strong> do something active at the start and end of a piece of work, for example an Active Blast that includes key points of the lesson, or a celebration circuit.',
           '<strong>Choose Between:</strong> children answer by choosing an action, for example jump up or crouch down.',
           '<strong>Word Action Games:</strong> younger children spell a number, then make a movement that shows it (for example two partners joining knees, hands or feet for “two”).',
           '<strong>Agile Adverbs:</strong> pick an action and an adverb, and do the action in that way (“run on the spot gracefully”).',
           '<strong>Prefix–Suffix game:</strong> in pairs, one child faces the board and reads a word; the other acts out its answer.',
           '<strong>Circuit cards:</strong> activity cards around the room for groups to move between.',
           '<strong>Music and drama in science:</strong> children play opposite magnetic poles to show attraction and repulsion (see the review note on the wording).'],
    kc=[KC('<strong>Core methods:</strong> The approved core active learning methods are Choose Between, Word Action Games, Circuits, Data Collection Circuits, Team Games, Drama, Music and Discovery. Top and Tail is a supporting technique, not a core method.', 'Active Learning, section 5; COR-033'),
        KC('<strong>Active Learning and Active Blasts differ:</strong> Active Learning teaches the lesson objective through movement; Active Blasts are short movement breaks. The video’s “two areas of active learning” is corrected accordingly.', 'Active Learning, section 3; COR-034'),
        KC('<strong>Science correction:</strong> Magnets have north and south poles, not “positive and negative forces”: opposite poles attract and like poles repel.', 'COR-031')],
),

'unlock-the-power-of-brain-breaks': dict(
    note='No transcript is published for these videos (on YouTube). The summary rests on the page’s own text and the approved Active Blasts document.',
    learn=['<strong>Part 1, setting up:</strong> The guide covers classroom set-up and expectations, and the difference between light, moderate and vigorous activity.',
           '<strong>Part 2, activities:</strong> Covers practical activities: short bursts of activity, Choose Between, word action games, circuit cards, line activities and “active corridor” posters.'],
    kc=[KC('<strong>Choose by purpose:</strong> Active Blasts are chosen to Energise, Settle, Refocus or Move Together. Read the state of the class and choose to match it.', 'Active Blasts, section 3'),
        KC('<strong>Evidence wording:</strong> Benefits should be described in the approved evidence wording; mechanisms such as “brain fog” or brain growth are not used to explain the effect of short classroom breaks.', 'Active Blasts, section 10')],
),

# --------------------------------------------------------------------------------------------- Active Schools
'how-can-i-fit-more-activity-into-the-primary-school-day': dict(
    note='No transcript is published for Ryan’s video (on YouTube). The summary rests on the page’s own text and the agreed Active 30 wording.',
    learn=['<strong>Ryan’s tips:</strong> The page introduces Ryan, an experienced teacher, sharing tips to add activity to the classroom day, with a free Active Learning guide to download.'],
),

'structured-active-play': dict(
    starts=r'^How can I use structured play in my primary school class',
    learn=['<strong>Mix both kinds of play:</strong> Unstructured play is valuable and shouldn’t be limited, but some children don’t join in or feel left out. Mix unstructured and structured play.',
           '<strong>Don’t ban football:</strong> Give it a zone, so there is space for other activities too.',
           '<strong>Zones:</strong> They give children ideas to try different activities.',
           '<strong>Break-time supervisors are key:</strong> They are in the playground every day.'],
    tips=['<strong>Brief the supervisors:</strong> Explain to supervisors why the zones exist and what each is for, then give them activities to lead, especially for children who are left out or lack confidence.',
          '<strong>Young leaders:</strong> Use older children as sports or activity leaders for younger ones. It builds their leadership too.',
          '<strong>Funding equipment:</strong> Look at the PE and sport premium, charities or the local council; some councils lend bikes and scooters.'],
    ideas=['<strong>Wheelie club:</strong> children bring anything with wheels and use ramps and obstacles, for fun rather than competition.',
           '<strong>Playground zones:</strong> a football zone, a raised dance zone with a music box and props, and a circuit zone with skipping ropes, exercise bands and coaching cards.'],
    kc=[KC('<strong>Child-led play:</strong> imoves supports child-led play alongside adult-facilitated options. Adults don’t need to organise all play; look at who regularly misses out.', 'Active School, section 3.2'),
        KC('<strong>Don’t withhold breaks:</strong> Withholding break or lunch should not be a default response to behaviour; decisions follow the school’s behaviour policy.', 'Active School, section 3.1'),
        KC('<strong>Premium limits:</strong> The PE and sport premium can fund equipment and training, but not capital spending above the de minimis limit.', 'Active School, section 3; EV-004')],
),

'how-can-i-use-standing-in-line-activities-in-a-primary-school': dict(
    starts=r'^How can I use standing-in-line activities',
    learn=['<strong>Make lining up active:</strong> Lining up is boring, which is why behaviour often slips. Use it as a chance to be active.',
           '<strong>Music and stories:</strong> Music, or a story with actions, gives children something to do as they wait and move.'],
    tips=['<strong>Learn it once:</strong> Teach the rhyme or song with its actions once; after that you can use it any time children are in a line.',
          '<strong>No music needed:</strong> Once children know it, you can do it outside without music.'],
    ideas=['<strong>The marching rhyme:</strong> march to the beat to where you want the line, then add the actions: “Oh, we’re marching in a line, we’re waiting to move, we can touch our toes, we can touch the sky, we can do a funky groove!”'],
    kc=[KC('<strong>A shared topic:</strong> Line activities and transitions are shared between Active Learning and Active Schools: classification follows purpose.', 'Knowledge Centre decisions, 11 December 2026')],
),

'how-can-i-get-my-head-teacher-on-board-in-becoming-a-more-active-school': dict(
    starts=r'^How can I get my SLT on board',
    learn=['<strong>Show, don’t tell:</strong> Statistics alone rarely persuade. A child who usually causes chaos at the back of the room and is suddenly at the front, involved, is the most powerful evidence.',
           '<strong>Take baby steps:</strong> A whole school can take two to three years to come on board.',
           '<strong>One teacher at a time:</strong> Change starts with one teacher. Other staff see the results and follow; build ambassadors rather than asking everyone to start at once.'],
    tips=['<strong>Start in your own classroom:</strong> It is where you can take your own risks.',
          '<strong>Lead by example:</strong> Without being pushy, as colleagues may have had poor experiences of activity themselves.',
          '<strong>Gather local evidence:</strong> Use your own class, with children colleagues know.',
          '<strong>Don’t try to be superhuman:</strong> Change your class first, then help change the school.'],
    kc=[KC('<strong>Figures not used:</strong> The video’s research figures (an “additional year” of attainment, “15 minutes” more focus) are not used by the Knowledge Centre.', 'Active School; EV-011, COR-028'),
        KC('<strong>Where to start:</strong> The Active School Review’s seven questions can help a school decide where to start.', 'Active School, section 8.3')],
),

# --------------------------------------------------------------------------------------------- Wellbeing
'how-can-i-use-mindfulness-with-my-primary-school-children': dict(
    learn=['<strong>What mindfulness means:</strong> Being fully present, aware of where you are and what you are doing, and not overly reacting to or being overwhelmed by the world around you.',
           '<strong>A calm moment:</strong> Gentle seated stretches and slow breathing give children a calm moment and a chance to notice how they feel.'],
    tips=['Join in yourself.',
          '<strong>Starting position:</strong> Sit forward on the chair, feet flat on the floor, sitting tall with shoulders down and a long neck “like a giraffe”.'],
    ideas=['<strong>Deep breaths:</strong> four big breaths in, and out.',
           '<strong>Roll down:</strong> head relaxes towards the floor, fingertips creep down the legs, then walk back up to sitting tall. Repeat four times.',
           '<strong>Seated twist:</strong> fingertips together under the chin, twist to one side keeping bottom and legs still, back to the middle, then the other way. Add a breath in as you twist and out as you return.',
           '<strong>When to use it:</strong> after registration, in an assembly, after lunch, as a cool-down, at the end of a long day or week, in a staff meeting, or before SATs.'],
    kc=[KC('<strong>No health claims:</strong> Calming techniques are something children can try. imoves makes no claim that they prevent or treat mental health problems.', 'PSHE and Wellbeing, sections 5.2 and 5.4'),
        KC('<strong>Not used:</strong> The video’s mechanisms (endorphins, “flooding the brain with oxygen and hormones”) are not used.', 'PSHE and Wellbeing, section 10.2')],
    fixes=[('policies for yourself', 'Pilates for yourself'), ('over over SATs', 'over SATs'), ('and and hormones', 'and hormones')],
),

'empowering-emotional-wellbeing-in-primary-schools': dict(
    note='No transcript is published for this webinar (on YouTube). The summary rests on the page’s own text.',
    learn=['<strong>Three aspects:</strong> The webinar covers three aspects of emotional wellbeing: mental strength and resilience; developing mindfulness; and a growth mindset.'],
    kc=[KC('Feelings are noticed, named and managed, not got rid of.', 'PSHE and Wellbeing; COR-045, COR-047')],
),

'how-can-i-help-my-primary-school-pupils-manage-their-emotions': dict(
    note='No transcript is published for these two short videos (on YouTube). The summary rests on the instructions on both pages.',
    learn=['<strong>The Grumpy Jar:</strong> The swirling glitter in a Grumpy Jar is like the mind in a moment of worry or stress; watching it settle while breathing slowly shows children how feelings can calm.',
           '<strong>Star breathing:</strong> It slows the breath by following the outline of a hand.'],
    tips=['<strong>Make it together:</strong> Do it as a class, or build it into a lesson; each child can make their own jar.',
          '<strong>Combine them:</strong> Use the Grumpy Jar and star breathing together: breathe until the glitter settles.',
          '<strong>Vary the shape:</strong> Change the shape (not just a star) to keep breathing practice interesting.'],
    kc=[KC('<strong>Managing, not removing:</strong> Feelings are noticed and managed, not got rid of. The aim is for children to recognise a feeling and choose a way to calm down.', 'PSHE and Wellbeing; COR-045, COR-047'),
        KC('<strong>Wording under review:</strong> “Managing anxiety” is better read as managing everyday worries; the wording is under review in context.', 'PSHE and Wellbeing, section 5.3')],
),

'empower-your-primary-school-class-to-share-their-worries-and-concerns': dict(
    note='No transcript is published for this video (on YouTube). The summary rests on the page’s own instructions.',
    learn=['<strong>A private way to share:</strong> A Worry Monster gives children a private way to share a worry: they write it down and post it into a decorated box.'],
    ideas=['<strong>Make a Worry Monster:</strong> Cut a slot in the lid of a shoebox and decorate it as a monster. Display the poem beside it: “Worry Monster, please eat my worry, gobble it up quick, I’m in a hurry, chew it up and take it away, so I can be happy for the rest of the day!”'],
    kc=[KC('<strong>Plan the follow-up:</strong> Before you start, decide who reads the worries, how soon, and what happens next. Don’t promise secrecy. Follow the school’s safeguarding policy and speak to the DSL about anything that raises a concern.', 'PSHE and Wellbeing, sections 7.3 and 7.6 (to be checked by a qualified person)')],
),

'how-can-i-help-my-primary-school-class-be-more-resilient-and-confident': dict(
    note='No transcript is published for the two videos (on YouTube). The summary rests on the page’s own text.',
    learn=['<strong>Growth mindset:</strong> Summed up as “I can’t do it yet, but if I practise, I can.”'],
    tips=['<strong>The Power of Yet brain break:</strong> Make sure every child has room to move, then play the video on the whiteboard.'],
    ideas=['<strong>Create a poem</strong> on a theme such as “the power of practice”; groups bring it to life with body percussion or a backbeat. Older children can write their own poem or rap.',
           '<strong>A class phrase</strong> that reminds everyone to persevere when a task feels too hard.',
           '<strong>Growth mindset posters</strong> designed by the children.'],
    kc=[KC('<strong>Mixed evidence:</strong> Evidence on growth mindset interventions is mixed; describe effects as small or mixed where that is what the evidence shows.', 'PSHE and Wellbeing, section 10.3')],
),
}
