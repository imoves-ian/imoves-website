#!/usr/bin/env python3
"""Build the Knowledge Hub landing page in the Playground: /teacher-knowledge-hub/.

    python3 playground/make-knowledge-hub.py

P0.101 (11 Dec 2026), Ian's brief "Knowledge Hub: extended Playground development". One landing page
that brings the Knowledge Hub and the Resource Hub together: guidance and free resources in the six
agreed areas (Teaching PE, Leading PE, Dance, Active Classrooms, Active Schools, Wellbeing). No search,
filters or new functionality: an introduction, a short "start here" list of common questions, then one
section per area with its main guide, the questions it answers, its free resources and the imoves
package it leads to.

Every link goes to a page or file that exists today at its current address; nothing is redirected and
the Resource Hub stays where it is. Pages still awaiting a Group B correction (Worry Monster, the
"7 Ofsted gold stars" pages, the "bigger brain" pages) are left off this page until they are approved.

Title, description, social tags, structured data and canonical are the live page's, unchanged.
"""
import knowledge as K
import shared as S
from shared import esc

PATH = 'teacher-knowledge-hub'
H = K.HUB

# Rebuilt in the Playground as previews (P0.101): marked "Updated guide" on this page.
PREVIEW = {
    '/teacher-knowledge-hub/6-principles-of-dance/', '/gymnastics-for-primary-schools/',
    '/resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day/',
    '/teacher-knowledge-hub/primary-pe-planning-guide/', '/what-teaching-methods-can-i-use-in-active-learning/',
    '/teacher-knowledge-hub/creating-an-active-school/',
}

# area: (main guide, questions, free resources, package)
#   main guide: (title, href, one-line summary, video thumbnail or None)
#   questions: [(question, href)]
#   resources: [(title, kind, href)]
SECTIONS = {
    'teaching-pe': (
        ('Gymnastics for primary schools: how to plan and teach a great lesson', '/gymnastics-for-primary-schools/',
         'Four guiding principles and a seven-step approach, from warm-up to simple assessment, for teachers who aren’t gymnasts.', None),
        [('How can I build my confidence in teaching PE?', '/how-can-i-build-my-confidence-in-teaching-physical-education/'),
         ('How can I use Pilates in PE?', '/how-can-i-use-pilates-in-pe-for-my-primary-school-children/'),
         ('How can I build core strength with my class?', '/how-can-i-build-core-strength-for-my-primary-school-children/'),
         ('What do children need to know about netball?', '/netball-knowledge-organiser/')],
        [('Teacher’s guide to gymnastics', 'PDF guide with lesson plans', '/teachers-guide-to-gymnastics/'),
         ('Netball knowledge organiser', 'Printable organiser', '/netball-knowledge-organiser/')],
        'pe'),
    'leading-pe': (
        ('Primary PE planning: how to plan a progressive curriculum and choose a scheme of work', '/teacher-knowledge-hub/primary-pe-planning-guide/',
         'What a good PE plan includes, a sample year, and the questions to ask before you choose a scheme of work.', None),
        [('What should I look for in a PE scheme of work?', '/teacher-knowledge-hub/pe-scheme-of-work/'),
         ('I’m new to the role of PE lead. Where do I start?', '/getting-started-as-a-pe-lead/'),
         ('What are Ofsted looking for in a PE programme?', '/teacher-knowledge-hub/choosing-an-ofsted-appropriate-pe-programme/'),
         ('How should we spend the PE and sport premium?', '/resource-hub/policy-funding/pess-funding-active-schools/')],
        [('PE Curriculum Builder workbook', 'PDF workbook', '/physical-education-curriculum-builder-workbook/')],
        'pe'),
    'dance': (
        ('The six principles of dance: how to guide children to create their own dances', '/teacher-knowledge-hub/6-principles-of-dance/',
         'Travel, Turn, Jump, Stillness, Level and Gesture: a five-minute video, the teacher’s role and a worked circus example.', 'oqmwkzdt3u'),
        [('The ultimate guide to teaching dance in primary schools', '/teacher-knowledge-hub/teaching-dance-in-primary-schools-guide/'),
         ('How do I teach children to find the beat?', '/teacher-knowledge-hub/teaching-beat-and-phrase/'),
         ('What teaching methods can I use to teach dance?', '/what-teaching-methods-can-i-use-to-teach-primary-school-dance/'),
         ('Should I teach a dance style or a topic?', '/how-to-teach-a-dance-style-versus-teaching-a-topic-using-dance/'),
         ('How can I teach dance as a non-specialist?', '/how-to-teach-primary-school-dance/')],
        [('Six principles of dance poster', 'PDF poster', '/images/downloads-2023/6-principles-of-dance.pdf'),
         ('Monster Mash dance lesson', 'Free lesson plan', '/resource-hub/primary-pe-and-dance-lesson-planning/monster-mash-primary-school-dance-lesson-plan/'),
         ('Teacher’s guide to dance', 'PDF guide', '/teachers-guide-to-dance/')],
        'dance'),
    'active-classrooms': (
        ('Eight ways to get children moving while they learn', '/what-teaching-methods-can-i-use-in-active-learning/',
         'Choose Between, Word Action Games, Circuits and more: simple formats that turn an ordinary task into an active one.', 'acee3gzot9'),
        [('How can I manage behaviour during active lessons?', '/how-can-i-manage-behaviour-during-active-lessons/'),
         ('How can I set up my classroom for active lessons?', '/how-can-i-set-up-my-classroom-for-active-lessons-with-my-primary-school-class/'),
         ('What can I do to make my lessons more active?', '/primary-school-active-learning-ideas/'),
         ('How can I make maths more active?', '/blog-active-maths-learning-by-doing-not-just-thinking/'),
         ('How do I use Active Blasts to support learning?', '/how-do-i-use-active-blasts-to-support-learning/')],
        [('Brain breaks guide, parts 1 and 2', 'Two PDF guides with videos', '/unlock-the-power-of-brain-breaks/')],
        'learning'),
    'active-schools': (
        ('Creating an Active School', '/teacher-knowledge-hub/creating-an-active-school/',
         'Five connected areas, from active classrooms to play and clubs, and seven questions to help a school decide where to start.', None),
        [('How do I plan a Sports Day every child enjoys?', '/resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day/'),
         ('How do I build an active school without another initiative?', '/blog-how-to-build-an-active-school-without-creating-another-initiative/'),
         ('How can I fit more activity into the school day?', '/how-can-i-fit-more-activity-into-the-primary-school-day/'),
         ('How can I get more children active at breaktime?', '/structured-active-play/'),
         ('How can I use standing-in-line activities?', '/how-can-i-use-standing-in-line-activities-in-a-primary-school/'),
         ('How can I get my head teacher on board?', '/how-can-i-get-my-head-teacher-on-board-in-becoming-a-more-active-school/')],
        [('Sports Day planning guide', 'PDF guide', '/files/downloads-2023/planning-the-perfect-sports-day.pdf'),
         ('Active play zones', 'PDF guide', '/files/downloads/active-play-zones.pdf')],
        'school'),
    'wellbeing': (
        ('How can I support emotional wellbeing in my primary school?', '/empowering-emotional-wellbeing-in-primary-schools/',
         'Practical classroom ideas to help children recognise, talk about and manage their feelings.', None),
        [('How can I help pupils manage their emotions?', '/how-can-i-help-my-primary-school-pupils-manage-their-emotions/'),
         ('How can I help my class be more resilient and confident?', '/how-can-i-help-my-primary-school-class-be-more-resilient-and-confident/'),
         ('How can I help pupils manage anxiety?', '/how-can-i-help-my-primary-school-pupils-manage-anxiety/'),
         ('How can I support social wellbeing?', '/how-can-i-support-social-wellbeing-within-my-primary-school/'),
         ('How can I use mindfulness with my class?', '/how-can-i-use-mindfulness-with-my-primary-school-children/'),
         ('Should we teach children that stress isn’t a mental health issue?', '/resource-hub/mental-health-well-being/teaching-children-stress-vs-mental-health/')],
        [('Growth mindset poster', 'PDF poster', '/files/mental-health-week-2022/growth-mindset-poster.pdf'),
         ('Teacher’s guide to mental wellbeing', 'PDF guide', '/teachers-guide-to-mental-wellbeing/')],
        'learning'),
}

START = [
    ('How do I plan and teach a great gymnastics lesson?', '/gymnastics-for-primary-schools/', 'teaching-pe'),
    ('How do I plan primary PE across the school?', '/teacher-knowledge-hub/primary-pe-planning-guide/', 'leading-pe'),
    ('What are the six principles of dance?', '/teacher-knowledge-hub/6-principles-of-dance/', 'dance'),
    ('How can I get children moving during lessons?', '/what-teaching-methods-can-i-use-in-active-learning/', 'active-classrooms'),
    ('How do I plan a Sports Day every child enjoys?', '/resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day/', 'active-schools'),
    ('How can I help children manage their emotions?', '/how-can-i-help-my-primary-school-pupils-manage-their-emotions/', 'wellbeing'),
]

PRODUCT_LINE = {
    'pe': 'Ready-to-teach lessons, video demonstrations and assessment are in imoves PE.',
    'dance': 'Over 200 ready-to-teach dance lessons, music and video demonstrations are in imoves Dance.',
    'learning': 'Active lessons in every subject, with PSHE and wellbeing, are in imoves Active Learning.',
    'school': 'Whole-school support, from Active Blasts to playtime, is in imoves Active School.',
}
PRODUCT_LINE_AREA = {
    'active-classrooms': 'Active lessons are in imoves Active Learning, and short movement breaks in Active Blasts.',
}

def is_preview(href):
    return href in PREVIEW

# ---- 1. hero -------------------------------------------------------------------------------------
tiles = ''.join(f'<li><a class="kh-tile c-{a["colour"]}" href="#{k}"><span class="dot" aria-hidden="true"></span>{esc(a["name"])}</a></li>'
                for k, a in K.AREAS.items())
hero = S.band('lilac', f'''
<div class="kh-hub-hero">
  <nav class="kh-crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">›</span> <span aria-current="page">Knowledge Hub</span></nav>
  <h1>Knowledge Hub</h1>
  <p class="kh-hub-sub">Practical guidance and free resources for primary teachers</p>
  <p class="kh-hub-lede">Clear answers to the questions teachers ask us most, with videos, free downloads and ideas you can use in your next lesson. Choose an area to get started.</p>
  <ul class="kh-tiles" aria-label="Areas">{tiles}</ul>
</div>''', cls='kh-hero-band')

# ---- 2. start here ----------------------------------------------------------------------------------
start = ''.join(f'<li><a class="kh-q c-{K.AREAS[a]["colour"]}" href="{h}"><span class="kh-q-area">{esc(K.AREAS[a]["name"])}</span>'
                f'<span class="kh-q-text">{esc(q)}</span><span class="kh-q-arrow" aria-hidden="true">→</span></a></li>' for q, h, a in START)
start = (f'<section class="wrap kh-start" aria-labelledby="start-h"><h2 id="start-h">Questions teachers ask most</h2>'
         f'<ul class="kh-qs">{start}</ul></section>')

# ---- 3. the six areas -----------------------------------------------------------------------------
def area_section(key):
    a = K.AREAS[key]
    (gt, gh, gs, thumb), qs, res, pkg = SECTIONS[key]
    p = S.F['packages'][pkg]
    pic = ''
    if thumb:
        pic = (f'<picture class="kh-feature-pic"><source srcset="/video/thumbs/{thumb}.webp" type="image/webp">'
               f'<img src="/video/thumbs/{thumb}.jpg" alt="" width="1280" height="720" loading="lazy"></picture>')
    tag = '<span class="kh-tag">Updated guide · preview</span>' if is_preview(gh) else '<span class="kh-tag">Guide</span>'
    vid = '<span class="kh-tag kh-tag-video">Video</span>' if thumb else ''
    feature = (f'<a class="kh-feature" href="{gh}">{pic}<span class="kh-feature-body"><span class="kh-tags">{tag}{vid}</span>'
               f'<span class="kh-feature-title">{esc(gt)}</span><span class="kh-feature-sum">{esc(gs)}</span>'
               f'<span class="kh-feature-go">Read the guide <span aria-hidden="true">→</span></span></span></a>')
    ql = ''.join(f'<li><a href="{h}">{esc(q)}</a>{" <span class=\"kh-new\">updated</span>" if is_preview(h) else ""}</li>' for q, h in qs)
    rl = ''.join(f'<li><a href="{h}"><span class="kh-res-title">{esc(t)}</span><span class="kh-res-kind">{esc(kind)}</span></a></li>' for t, kind, h in res)
    line = PRODUCT_LINE_AREA.get(key, PRODUCT_LINE[pkg])
    extra = ' · <a href="/active-blasts/">Explore Active Blasts</a>' if key == 'active-classrooms' else ''
    return f'''
<section class="kh-area c-{a["colour"]}" id="{key}" aria-labelledby="{key}-h">
  <div class="kh-area-head"><h2 id="{key}-h"><span class="dot" aria-hidden="true"></span>{esc(a["name"])}</h2><p>{esc(a["line"])}</p></div>
  <div class="kh-area-grid">
    {feature}
    <div class="kh-area-lists">
      <div><h3>Questions teachers ask</h3><ul class="kh-links">{ql}</ul></div>
      <div><h3>Free resources</h3><ul class="kh-res">{rl}</ul></div>
    </div>
  </div>
  <p class="kh-area-product">{esc(line)} <a href="{p["page"]}">Explore {esc(p["name"])}</a>{extra}</p>
</section>'''

areas = '<div class="wrap kh-areas">' + ''.join(area_section(k) for k in K.AREAS) + '</div>'

# ---- 4. the Resource Hub note and the closing band ---------------------------------------------------
note = ('<p class="wrap kh-hub-note">Looking for the Resource Hub? Its guides and downloads are listed in the areas above, and '
        '<a href="/resource-hub/">the Resource Hub</a> is still available while the two hubs come together.</p>')

final = S.final_band('Ready-made lessons, planning and training',
                     'The Knowledge Hub introduces the ideas. The imoves platform has the lessons, videos, planning and CPD to put them into practice.',
                     [S.btn_trial('Start your free 28-day trial', K.TRIAL + '?utm_source=website&utm_medium=knowledge-hub&utm_campaign=hub'),
                      S.btn_demo(on_dark=True)])

K.write(PATH, K.page(PATH, hero + start + areas + note + final))
