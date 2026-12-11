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
the Resource Hub stays where it is.

P0.102 (11 Dec 2026, "Build the complete proposed final hub"): every proposed final page is listed, from
kh_pages.py. Pages awaiting a Group B correction are now included, with the correction highlighted on the
page; pages under review are marked. Also builds the Playground-only review index at
/teacher-knowledge-hub/preview-index/ (every page, its decision, its sources, and the pages proposed for
retirement later).

Title, description, social tags, structured data and canonical are the live page's, unchanged.
"""
import knowledge as K
import shared as S
from shared import esc

PATH = 'teacher-knowledge-hub'
H = K.HUB

import kh_pages as KP

# P0.102: every page in each area comes from kh_pages.py, the one list of the proposed final hub.
# area: (main guide, questions, free resources, package)
def _sections():
    out = {}
    for area in KP.AREA_ORDER:
        pages = KP.by_area(area)
        feat = next((p for p in pages if p.get('feature')), pages[0])
        main = (feat['h1'], KP.href(feat), feat.get('summary', ''), feat.get('thumb'))
        qs = [(p['h1'], KP.href(p), p['decision']) for p in pages if p is not feat]
        pkg = {'active-classrooms': 'learning', 'wellbeing': 'learning', 'leading-pe': 'pe', 'teaching-pe': 'pe',
               'dance': 'dance', 'active-schools': 'school'}[area]
        # P0.109: a free resource that is already a question in the same area is not listed twice.
        listed = {main[1]} | {q[1] for q in qs} | {a[1] for a in KP.ALSO.get(area, [])}
        out[area] = (main, qs, [r for r in KP.RESOURCES[area] if r[2] not in listed], pkg)
    return out

SECTIONS = _sections()
STATUS = {'review': 'under review', 'new': 'new draft'}

# P0.108 (Ian, 11 Dec 2026): chosen for search demand (Search Console, 30 days to 11 Dec 2026: gymnastics 3,020
# impressions; Sports Day page 6,071 and its guide 3,343; six principles 1,599), imoves' PE priorities (scheme of
# work, the proposed curriculum, physical literacy) and links into the platform. Not one per area.
START = [
    # P0.110 (Ian, 11 Dec 2026): replaces the gymnastics question, in the same place.
    ('How do I get my colleagues on board with creating a more active school?', '/how-can-i-get-my-head-teacher-on-board-in-becoming-a-more-active-school/', 'active-schools'),
    ('How do I choose a primary PE scheme of work?', '/teacher-knowledge-hub/pe-scheme-of-work/', 'leading-pe'),
    ('What does the proposed 2028 PE curriculum mean for my school?', '/teacher-knowledge-hub/proposed-2028-primary-pe-curriculum/', 'leading-pe'),
    ('What is physical literacy, and why does it matter?', '/teacher-knowledge-hub/what-is-physical-literacy/', 'teaching-pe'),
    ('What are the six principles of dance?', '/teacher-knowledge-hub/6-principles-of-dance/', 'dance'),
    ('How do I plan an inclusive Sports Day?', '/resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day/', 'active-schools'),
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

# ---- 1. hero -------------------------------------------------------------------------------------
tiles = ''.join(f'<li><a class="kh-tile c-{a["colour"]}" href="#{k}"><span class="dot" aria-hidden="true"></span>{esc(a["name"])}</a></li>'
                for k, a in K.AREAS.items())
hero = S.band('lilac', f'''
<div class="kh-hub-hero">
  <nav class="kh-crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">›</span> <span aria-current="page">Knowledge Hub</span></nav>
  <h1>Knowledge Hub</h1>
  <p class="kh-hub-sub">Practical guidance and free resources for primary teachers</p>
  <p class="kh-hub-lede">Clear, practical answers to teachers’ questions, with videos, free downloads and ideas you can use in your next lesson. Choose an area to get started.</p>
  <ul class="kh-tiles" aria-label="Areas">{tiles}</ul>
</div>''', cls='kh-hero-band')

# ---- 2. start here ----------------------------------------------------------------------------------
start = ''.join(f'<li><a class="kh-q c-{K.AREAS[a]["colour"]}" href="{h}"><span class="kh-q-area">{esc(K.AREAS[a]["name"])}</span>'
                f'<span class="kh-q-text">{esc(q)}</span><span class="kh-q-arrow" aria-hidden="true">→</span></a></li>' for q, h, a in START)
start = (f'<section class="wrap kh-start" aria-labelledby="start-h"><h2 id="start-h">Questions we often hear</h2>'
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
    tag = '<span class="kh-tag">Main guide · preview</span>'
    vid = '<span class="kh-tag kh-tag-video">Video</span>' if thumb else ''
    feature = (f'<a class="kh-feature" href="{gh}">{pic}<span class="kh-feature-body"><span class="kh-tags">{tag}{vid}</span>'
               f'<span class="kh-feature-title">{esc(gt)}</span><span class="kh-feature-sum">{esc(gs)}</span>'
               f'<span class="kh-feature-go">Read the guide <span aria-hidden="true">→</span></span></span></a>')
    item = lambda q, h, d: f'<li><a href="{h}">{esc(q)}</a>{" <span class=\"kh-new\">" + STATUS[d] + "</span>" if d in STATUS else ""}</li>'
    also = ''.join(f'<li><a href="{h}">{esc(q)}</a> <span class="kh-also">in {esc(K.AREAS[ar]["name"])}</span></li>' for q, h, ar in KP.ALSO.get(key, []))
    # cross-links sit after the area's own guidance and before pages under review
    ql = (''.join(item(*x) for x in qs if x[2] != 'review') + also + ''.join(item(*x) for x in qs if x[2] == 'review'))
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
      {f'<div><h3>Free resources</h3><ul class="kh-res">{rl}</ul></div>' if rl else ''}
    </div>
  </div>
  <p class="kh-area-product">{esc(line)} <a href="{p["page"]}">Explore {esc(p["name"])}</a>{extra}</p>
</section>'''

areas = '<div class="wrap kh-areas">' + ''.join(area_section(k) for k in K.AREAS) + '</div>'

# ---- 4. the Resource Hub note and the closing band ---------------------------------------------------
note = ('<p class="wrap kh-hub-note">Looking for the Resource Hub? Its guides and downloads are listed in the areas above, and '
        '<a href="/resource-hub/">the Resource Hub</a> is still available while the two hubs come together.</p>'
        f'<p class="wrap kh-hub-note">{S.ph("[Playground only]")} <a href="{H}preview-index/">Review index: every proposed page, its decision and its sources</a>.</p>')

final = S.final_band('Ready-made lessons, planning and training',
                     'The Knowledge Hub introduces the ideas. The imoves platform has the lessons, videos, planning and CPD to put them into practice.',
                     [S.btn_trial('Start your free 28-day trial', K.TRIAL + '?utm_source=website&utm_medium=knowledge-hub&utm_campaign=hub'),
                      S.btn_demo(on_dark=True)])

K.write(PATH, K.page(PATH, hero + start + areas + note + final))


# ---- 5. Playground-only review index: every proposed page, its decision and sources ----------------
import re as _re
from shared import ph as _ph

IDS = {}   # source page ID -> address, from the review's inventory (only the ones named on this index)
_ID_PATHS = {
    'R11': 'gymnastics-for-primary-schools', 'P5': 'how-can-i-build-my-confidence-in-teaching-physical-education',
    'L5': 'how-can-i-use-pilates-with-my-primary-school-class', 'L1': 'how-can-i-build-core-strength-for-my-primary-school-children',
    'L2': 'how-can-i-develop-more-flexibility-with-my-primary-school-children', 'L3': 'how-can-i-use-pilates-in-pe-for-my-primary-school-children',
    'R9': 'netball-knowledge-organiser', 'X15': 'girls-in-sport-are-we-doing-enough', 'P7': 'teacher-knowledge-hub/primary-pe-planning-guide',
    'P6': 'teacher-knowledge-hub/pe-scheme-of-work', 'P1': 'teacher-knowledge-hub/what-should-i-look-for-in-a-pe-programme',
    'P3': 'teacher-knowledge-hub/how-to-choose-the-right-pe-programme-for-your-primary-school', 'E5': '7-key-ingredients-for-selecting-the-right-pe-programme',
    'X10': 'how-to-choose-the-right-pe-programme-for-your-school', 'X17': 'best-educational-resources-for-primary-schools',
    'R10': 'physical-education-curriculum-builder-workbook', 'P4': 'teacher-knowledge-hub/how-do-i-build-my-pe-curriculum',
    'X9': 'getting-started-as-a-pe-lead', 'P2': 'teacher-knowledge-hub/choosing-an-ofsted-appropriate-pe-programme',
    'R7': 'resource-hub/policy-funding/pess-funding-active-schools', 'X16': 'pe-premium2025-26', 'E4': 'where-did-our-pe-teachers-go',
    'D3': 'teacher-knowledge-hub/6-principles-of-dance', 'D1': 'teacher-knowledge-hub/teaching-dance-in-primary-schools-guide',
    'D6': 'how-can-i-engage-my-primary-school-class-in-dance', 'X8': 'how-can-i-start-teaching-dance-in-my-primary-school',
    'D2': 'teacher-knowledge-hub/teaching-beat-and-phrase', 'D4': 'what-teaching-methods-can-i-use-to-teach-primary-school-dance',
    'D5': 'how-to-teach-a-dance-style-versus-teaching-a-topic-using-dance', 'D7': 'dance-terminology', 'D8': 'how-to-teach-primary-school-dance',
    'R3': 'resource-hub/primary-pe-and-dance-lesson-planning/monster-mash-primary-school-dance-lesson-plan',
    'A5': 'what-teaching-methods-can-i-use-in-active-learning', 'X2': 'how-can-i-create-a-more-active-classroom',
    'X3': 'what-tips-and-activities-can-you-share-for-an-active-class', 'A2': 'what-are-the-benefits-of-an-active-classroom',
    'A3': 'how-can-i-manage-behaviour-during-active-lessons', 'X5': 'how-can-i-make-sure-the-kids-behave-when-being-active-in-my-primary-class',
    'X6': 'how-to-get-primary-school-kids-to-behave-during-active-learning',
    'A4': 'how-can-i-set-up-my-classroom-for-active-lessons-with-my-primary-school-class', 'A8': 'primary-school-active-learning-ideas',
    'X14': 'blog-active-maths-learning-by-doing-not-just-thinking', 'X11': 'unlock-the-power-of-brain-breaks',
    'X12': 'how-do-i-use-active-blasts-to-support-learning', 'A1': 'teacher-knowledge-hub/creating-an-active-school',
    'R2': 'resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day', 'X18': 'sports-day-planning',
    'E1': 'blog-how-to-build-an-active-school-without-creating-another-initiative', 'X4': 'how-can-i-fit-more-activity-into-the-primary-school-day',
    'A7': 'structured-active-play', 'A6': 'how-can-i-use-standing-in-line-activities-in-a-primary-school',
    'X7': 'how-can-i-get-my-head-teacher-on-board-in-becoming-a-more-active-school', 'E2': 'resource-hub/active-advent',
    'W8': 'how-can-i-support-mental-wellbeing-within-my-primary-school', 'W1': 'empowering-emotional-wellbeing-in-primary-schools',
    'W2': 'how-can-i-support-social-wellbeing-within-my-primary-school', 'W3': 'how-can-i-support-physical-wellbeing-within-my-primary-school',
    'W4': 'how-can-i-help-my-primary-school-pupils-manage-their-emotions', 'W6': 'how-can-i-help-my-primary-school-pupils-manage-anxiety',
    'W5': 'empower-your-primary-school-class-to-share-their-worries-and-concerns',
    'W7': 'how-can-i-help-my-primary-school-class-be-more-resilient-and-confident', 'L4': 'how-can-i-use-mindfulness-with-my-primary-school-children',
    'R5': 'resource-hub/mental-health-well-being/teaching-children-stress-vs-mental-health', 'E8': 'sats-survival-guide-for-children',
}


def _src(i):
    pth = _ID_PATHS.get(i)
    return f'<a href="/{pth}/">{esc(i)}</a>' if pth else esc(i)


_DEC = {'new': 'New article', 'retain': 'Retained', 'improve': 'Improved', 'consolidate': 'Consolidated', 'review': 'Under review'}
rows = []
for area in KP.AREA_ORDER:
    a = K.AREAS[area]
    items = ''
    for pg in KP.by_area(area):
        dec = _DEC[pg['decision']]
        cls = ' s-review' if pg['decision'] == 'review' else ''
        built = {'pilot': ' (pilot, P0.101)', 'example': ' (example, P0.101)', 'article': ' (draft for review)'}.get(pg.get('built'), '')
        srcs = ', '.join(_src(i) for i in pg['from_'])
        items += (f'<li><a href="{KP.href(pg)}">{esc(pg["h1"])}</a> <span class="kh-status{cls}">{dec}{built}</span>'
                  f'<br><small>Built from: {srcs}</small></li>')
    rows.append(f'<section class="kh-sec" id="ix-{area}"><h2><span class="dot c-{a["colour"]}" aria-hidden="true"></span> {esc(a["name"])}</h2>'
                f'<ul class="kh-hub-index">{items}</ul></section>')

ret = ''.join(f'<li><a href="{h}">{esc(t)}</a> ({esc(i)}) → '
              + (f'<a href="{to}">{esc(to)}</a>' if to.startswith('/') else esc(to)) + '</li>' for h, i, t, to in KP.RETIRE)
out = ''.join(f'<li><a href="{h}">{esc(h)}</a>{" (" + esc(i) + ")" if i else ""}: {esc(t)}</li>' for h, i, t in KP.OUTSIDE)
n = len(KP.PAGES)
ix_hero = S.band('lilac', f'''
<div class="kh-hub-hero">
  <p class="kh-preview" role="note">{_ph("[Playground only: review index, not part of the website]")}</p>
  <nav class="kh-crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">›</span> <a href="{H}">Knowledge Hub</a> <span aria-hidden="true">›</span> <span aria-current="page">Review index</span></nav>
  <h1>Proposed final Knowledge Hub: review index</h1>
  <p class="kh-hub-lede">All {n} proposed pages in the six areas, with the editorial decision for each and the existing pages it is built from (IDs from the Knowledge Hub review of 11 December 2026). Nothing here is approved for publication, and nothing on imoves.com has changed.</p>
</div>''', cls='kh-hero-band')
ix_body = (''.join(rows)
           + K.section('Proposed for retirement or a redirect later', '<p>Each of these stays live at its address. Nothing has been redirected or removed.</p>'
                       f'<ul>{ret}</ul>')
           + K.section('Left outside the hub on purpose', f'<ul>{out}</ul>'))
K.write(PATH + '/preview-index',
        K.page(PATH + '/preview-index',
               ix_hero + f'<article class="wrap kh-article"><div class="kh-narrow">{ix_body}</div></article>',
               head=dict(title='Knowledge Hub review index (Playground)', desc='Review index of the proposed Knowledge Hub.', meta='', ld='',
                         canonical='https://imoves.com/teacher-knowledge-hub/preview-index')))
