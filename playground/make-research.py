#!/usr/bin/env python3
"""Build the research evidence page in the Playground: /active-learning-research/.

    python3 playground/make-research.py

From "Build handover: Research evidence (Sheffield Hallam) (v1)" (30 Nov 2026) and its design canvas
(Main desktop, Mobile phone), copy word for word. A new page: its address, title, description and
structured data are drafts for the SEO Manager to sign off before staging (see the README, P0.39).

The four charts are drawn here from the figures in the report (Tables 2 to 4), to the same geometry as
the canvas, so the numbers live in one place (DATA below) and the "View the data as a table" panel
uses the same figures.
"""
import html, json, os
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'active-learning-research'
OUT = os.path.join(HERE, 'site', SLUG, 'index.html')
CANONICAL = f'https://imoves.com/{SLUG}'          # draft address: to agree with the SEO Manager
TITLE = 'Active learning research: Sheffield Hallam evaluation | imoves'   # draft
DESC = ("Sheffield Hallam University's 2018 evaluation of imoves active lessons and movement breaks with Year 4 "
        "pupils: what was measured, the findings and sources.")   # SEO Manager, 2 Dec 2026 (155 characters)
REPORT_PDF = '/files/research/sheffield-hallam-evaluation-of-imoves-2018.pdf'      # full permission (Ian, 2 Dec 2026)
ARTICLE_PDF = '/files/research/physical-education-matters-spring-2019-active-lessons.pdf'
PUBLISHED = '2026-12-02'   # set to the go-live date when the page moves to main
B = '/shared/brush/'
LIVE = 'https://imoves.com'                       # Knowledge Hub articles are on the main site
PURPLE, BLUE, RED, LILAC, GRID, INK = '#702F8A', '#0085CA', '#E03C31', '#DBCBE2', '#E6E1E8', '#231F20'

# ---- the figures (Sheffield Hallam report, 2018) ---------------------------------------------------------
DATA = {
    # measured one-hour lesson: (baseline, follow-up), each (mean, 95% CI low, CI high), minutes
    'total': {'imoves': ((21.47, 19.23, 23.72), (31.79, 30.07, 33.51)), 'comparison': ((20.15, 17.74, 22.57), (18.77, 16.58, 20.96))},
    'mvpa': {'imoves': ((1.82, 1.41, 2.23), (4.86, 4.22, 5.50)), 'comparison': ((2.68, 2.15, 3.21), (1.94, 1.32, 2.56))},
    # school-day MVPA, imoves classes: (least active third, most active third)
    'thirds': {'Baseline': (20.42, 29.14), 'Follow-up': (28.14, 31.94)},
    # teacher-rated behaviour at follow-up, 1 to 5: (item, comparison, imoves, significant)
    'behaviour': [('Follows rules and instructions', 4.07, 4.38, False), ('Follows directions', 4.07, 4.35, False),
                  ('Listens attentively', 3.78, 4.40, True), ('Completes work on time', 3.91, 5.00, True),
                  ('Works autonomously', 4.08, 3.76, False), ('Works and plays co-operatively', 3.98, 4.26, False),
                  ('Works neatly and carefully', 3.78, 5.00, True)],
}

def line_chart(key, title, ymax, step, uid):
    """Two lines (imoves, comparison) from baseline to follow-up, with 95% CI error bars, as the canvas."""
    x0, x1, yb, yt, bx, fx = 64, 410, 320, 24, 124, 360
    sy = lambda v: yb - (yb - yt) * v / ymax
    out = [f'<svg class="chart" role="img" aria-labelledby="{uid}" viewBox="0 0 560 380"><title id="{uid}">{esc(title)}</title>']
    v = 0
    while v <= ymax + 1e-9:
        y = sy(v)
        out.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{GRID}"/><text x="54" y="{y + 5:.1f}" text-anchor="end" font-size="14" fill="{INK}">{v:g}</text>')
        v += step
    out.append(f'<line x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}" stroke="{INK}" stroke-width="1.5"/>'
               f'<text x="18" y="172" transform="rotate(-90 18 172)" text-anchor="middle" font-size="14" fill="{INK}">Minutes in the one-hour lesson</text>'
               f'<text x="{bx}" y="346" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Baseline (March)</text>'
               f'<text x="{fx}" y="346" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Follow-up (May)</text>')
    for grp, col, w, dash, label in (('comparison', BLUE, 3, '8 6', 'Comparison'), ('imoves', PURPLE, 5, '0', 'imoves')):
        (b, blo, bhi), (f, flo, fhi) = DATA[key][grp]
        out.append(f'<line x1="{bx}" y1="{sy(b):.1f}" x2="{fx}" y2="{sy(f):.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{dash}"/>')
        for x, m, lo, hi in ((bx, b, blo, bhi), (fx, f, flo, fhi)):
            out.append(f'<line x1="{x}" y1="{sy(lo):.1f}" x2="{x}" y2="{sy(hi):.1f}" stroke="{col}" stroke-width="2"/>'
                       f'<line x1="{x - 6}" y1="{sy(lo):.1f}" x2="{x + 6}" y2="{sy(lo):.1f}" stroke="{col}" stroke-width="2"/>'
                       f'<line x1="{x - 6}" y1="{sy(hi):.1f}" x2="{x + 6}" y2="{sy(hi):.1f}" stroke="{col}" stroke-width="2"/>'
                       f'<circle cx="{x}" cy="{sy(m):.1f}" r="7" fill="#fff" stroke="{col}" stroke-width="3"/>')
        out.append(f'<text x="{bx - 16}" y="{sy(b) + 5:.1f}" text-anchor="end" font-size="14" font-weight="700" fill="{col}">{b:.2f}</text>'
                   f'<text x="{fx + 16}" y="{sy(f) + 5:.1f}" font-size="15" font-weight="700" fill="{col}">{f:.2f} · {label}</text>')
    return ''.join(out) + '</svg>'

def thirds_chart():
    sx = lambda v: 140 + v * 11.5
    t = ('Dot chart. School-day moderate-to-vigorous physical activity in the imoves classes. At baseline the least active third averaged '
         '20.42 minutes and the most active third 29.14, a gap of 8.72 minutes. At follow-up they averaged 28.14 and 31.94, a gap of 3.80 minutes.')
    out = [f'<svg class="chart" role="img" aria-labelledby="c3t" viewBox="0 0 640 250"><title id="c3t">{t}</title>']
    for v in range(0, 41, 10):
        out.append(f'<line x1="{sx(v):.1f}" y1="30" x2="{sx(v):.1f}" y2="200" stroke="{GRID}"/><text x="{sx(v):.1f}" y="222" text-anchor="middle" font-size="14" fill="{INK}">{v}</text>')
    out.append(f'<text x="370" y="244" text-anchor="middle" font-size="14" fill="{INK}">Minutes of MVPA in the school day (one measured day)</text>')
    for y, (lab, (lo, hi)) in zip((70, 150), DATA['thirds'].items()):
        out.append(f'<text x="120" y="{y + 5}" text-anchor="end" font-size="16" font-weight="700" fill="{INK}">{lab}</text>'
                   f'<line x1="{sx(lo):.1f}" y1="{y}" x2="{sx(hi):.1f}" y2="{y}" stroke="{LILAC}" stroke-width="14" stroke-linecap="round"/>'
                   f'<text x="{(sx(lo) + sx(hi)) / 2:.1f}" y="{y - 16}" text-anchor="middle" font-size="14" font-weight="700" fill="{PURPLE}">{hi - lo:.2f} min gap</text>')
        for v, col in ((lo, RED), (hi, PURPLE)):
            out.append(f'<circle cx="{sx(v):.1f}" cy="{y}" r="11" fill="{col}"/><text x="{sx(v):.1f}" y="{y + 30}" text-anchor="middle" font-size="14" font-weight="700" fill="{col}">{v:.2f}</text>')
    return ''.join(out) + '</svg>'

def behaviour_chart():
    sx = lambda v: 250 + (v - 1) * 87.5
    t = ('Dot chart. Teacher-rated behaviour at follow-up on a 1 to 5 scale, comparison versus imoves classes, for seven items. '
         + '; '.join(f'{n} {c:.2f} versus {i:.2f}{" (statistically significant)" if s else ""}' for n, c, i, s in DATA['behaviour']) + '.')
    out = [f'<svg class="chart" role="img" aria-labelledby="c4t" viewBox="0 0 640 420"><title id="c4t">{esc(t)}</title>']
    for v in range(1, 6):
        out.append(f'<line x1="{sx(v):.1f}" y1="14" x2="{sx(v):.1f}" y2="374" stroke="{GRID}"/><text x="{sx(v):.1f}" y="394" text-anchor="middle" font-size="14" fill="{INK}">{v}</text>')
    out.append(f'<text x="425" y="414" text-anchor="middle" font-size="13" fill="{INK}">Teacher rating: 1 = bad behaviour, 5 = really good behaviour</text>')
    for k, (n, c, i, sig) in enumerate(DATA['behaviour']):
        y = 34 + 50 * k
        out.append(f'<text x="234" y="{y + 5}" text-anchor="end" font-size="15" font-weight="{700 if sig else 400}" fill="{INK}">{esc(n)}{" *" if sig else ""}</text>'
                   f'<line x1="{sx(c):.1f}" y1="{y}" x2="{sx(i):.1f}" y2="{y}" stroke="{LILAC}" stroke-width="6"/>'
                   f'<rect x="{sx(c) - 8:.1f}" y="{y - 8}" width="16" height="16" fill="{BLUE}" transform="rotate(45 {sx(c):.1f} {y})"/>'
                   f'<circle cx="{sx(i):.1f}" cy="{y}" r="9" fill="{PURPLE}"/>')
    return ''.join(out) + '</svg>'

def bnum(n, colour):
    return S.num(n, colour)

# ---- 1. hero -----------------------------------------------------------------------------------------------
hero = S.band('lilac', f'''
<div class="hero">
  <div class="hero-copy">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{LIVE}/teacher-knowledge-hub">Knowledge hub</a> <span aria-hidden="true">›</span> <span aria-current="page">Research and evidence</span></nav>
    <p class="tags"><span class="tag-dark">Independent evaluation</span><span class="tag-light">Sheffield Hallam University · 2018</span></p>
    <h1>Active learning research: what happened when children moved more in lessons</h1>
    <span class="underline" aria-hidden="true"></span>
    <p class="lede">Researchers from Sheffield Hallam University evaluated imoves physically active lessons and classroom movement breaks with Year 4 classes in two Sheffield primary schools. This page explains what they measured, what teachers and pupils told them, and what it means for schools.</p>
    <p class="byline">Dr Gareth Jones, Dr Helen Quirk and Dr Anna Myers, Centre for Sport and Exercise Science · Data collected March to June 2018 · <a href="#sources">Sources</a> · {ph('[Page reviewed by name, date]')}</p>
  </div>
  <p class="hero-stat"><strong>13</strong><span>more minutes of physical activity in a one-hour lesson than comparison classes</span></p>
</div>''', cls='r-hero')

# ---- 2. key findings ------------------------------------------------------------------------------------------
KEYS = [('13.02 min', 'more physical activity in a one-hour lesson', 'than comparison classes at follow-up, with 13.02 fewer sedentary minutes.', 'purple'),
        ('2.92 min', 'more moderate-to-vigorous activity in that lesson', '4.86 minutes in imoves classes, against 1.94 in comparison classes.', 'red'),
        ('+7.72 min', 'school-day MVPA for the least active third', 'of pupils in imoves classes: the biggest increase of any group.', 'orange'),
        ('Higher', 'teacher ratings for learning behaviours', 'Teachers rated imoves classes significantly higher for listening, completing work on time and working neatly.', 'blue')]
ICON_M = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 18 18"><path d="M2 15 L6 9 L10 12 L16 3" stroke="#702F8A" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_R = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 18 18"><path d="M3 4 H15 V12 H8 L4 15 V12 H3 Z" stroke="#702F8A" stroke-width="2" fill="none" stroke-linejoin="round"/></svg>'
keys = f'''<section class="r-keys wrap" aria-labelledby="key-h">
<h2 id="key-h">The key findings</h2>
<p class="kind">{ICON_M}Measured by the researchers</p>
<ul class="keys">{"".join(f'<li class="c-{c}"><p class="kn">{n}</p><p class="kt">{esc(t)}</p><p class="kd">{esc(d)}</p></li>' for n, t, d, c in KEYS)}</ul>
<div class="reported"><p class="kind">{ICON_R}Reported by teachers and pupils</p>
<p><strong>Teacher confidence.</strong> The intervention teachers said the resources increased their confidence and their understanding of how to plan physical activity into curriculum lessons.</p>
<p><strong>Enjoyment.</strong> Pupils described the activities as fun and said moving in lessons made them feel happy, energised and ready to go.</p></div>
</section>'''

# ---- 3. the study ---------------------------------------------------------------------------------------------
STEPS = [('Spring 2018', 'Two schools, four classes', '123 Year 4 pupils in Sheffield. One class in each school used imoves; the other was the comparison.', 'purple'),
         ('March 2018', 'Baseline measures', 'Accelerometers for a school day, a behaviour scale and a wellbeing questionnaire.', 'orange'),
         ('March to May', 'imoves in class', 'Teachers were trained by imoves and used active lessons and movement breaks.', 'red'),
         ('May 2018', 'Follow-up measures', 'The same measures, including the same one-hour lesson.', 'blue'),
         ('June 2018', 'Interviews and focus groups', 'Both intervention teachers and 16 pupils shared their experiences.', 'pink')]
study = f'''<section class="r-study" aria-labelledby="study-h"><div class="wrap">
<h2 id="study-h">What the study involved</h2>
<ol class="study">{"".join(f'<li>{bnum(i + 1, c)}<p class="when">{w}</p><p class="st">{esc(t)}</p><p>{esc(d)}</p></li>' for i, (w, t, d, c) in enumerate(STEPS))}</ol>
</div></section>'''

# ---- 4. same lesson ---------------------------------------------------------------------------------------------
T, M = DATA['total'], DATA['mvpa']
c1 = line_chart('total', 'Line chart. Total physical activity in the measured one-hour lesson. imoves classes rose from 21.47 to 31.79 minutes; comparison classes went from 20.15 to 18.77 minutes. Error bars show 95% confidence intervals.', 40, 10, 'c1t')
c2 = line_chart('mvpa', 'Line chart. Moderate-to-vigorous physical activity in the measured one-hour lesson. imoves classes rose from 1.82 to 4.86 minutes; comparison classes went from 2.68 to 1.94 minutes. Error bars show 95% confidence intervals.', 6, 1, 'c2t')
def row(lbl, d): return f'<tr><th scope="row">{lbl}</th>' + ''.join(f'<td>{v[0]:.2f}</td>' for v in d) + '</tr>'
table = (f'<details class="data"><summary>View the data as a table</summary><table><caption>Minutes in the measured one-hour lesson (means)</caption>'
         f'<thead><tr><th scope="col">Measure and group</th><th scope="col">Baseline (March)</th><th scope="col">Follow-up (May)</th></tr></thead><tbody>'
         + row('Total activity, imoves', T['imoves']) + row('Total activity, comparison', T['comparison'])
         + row('MVPA, imoves', M['imoves']) + row('MVPA, comparison', M['comparison']) + '</tbody></table></details>')
lesson = f'''<section class="r-lesson wrap" aria-labelledby="found-h">
<h2 id="found-h">More movement, less sitting, in the same lesson</h2>
<p class="intro">The researchers compared the same one-hour lesson (Tuesday, 11:30 to 12:30) before and after the imoves classes started using the resources. At follow-up, pupils in imoves classes spent 13.02 minutes more of that hour physically active, and 13.02 minutes less sedentary time, than pupils in the comparison classes. The researchers described both differences as large effects.</p>
<div class="chart-switch" role="group" aria-label="Choose a chart"><button type="button" class="cs-btn" aria-pressed="true" data-show="fig-total">Total activity</button><button type="button" class="cs-btn" aria-pressed="false" data-show="fig-mvpa">MVPA</button></div>
<div class="charts">
  <figure id="fig-total"><figcaption>Total physical activity in the measured lesson</figcaption>{c1}<p>Light, moderate and vigorous activity combined. imoves classes rose from 21.47 to 31.79 minutes; comparison classes went from 20.15 to 18.77.</p></figure>
  <figure id="fig-mvpa"><figcaption>Moderate-to-vigorous activity (MVPA) in the measured lesson</figcaption>{c2}<p>Activity hard enough to raise breathing. At follow-up, imoves classes averaged 4.86 minutes, 2.92 minutes more than comparison classes (1.94).</p></figure>
</div>
<p class="note">Means with 95% confidence intervals, redrawn from Table 2 of the Sheffield Hallam report (2018), as published in Physical Education Matters, Spring 2019. The report shows the same 95% confidence intervals in its Figures 2 and 3; the intervals here are calculated from the reported standard deviations.</p>
{table}
</section>'''

# ---- 5. least active ---------------------------------------------------------------------------------------------
least = S.band('lilac', f'''<div class="least">
  <div class="least-text">
    <h2 id="least-h">Reaching the least active children</h2>
    <p>Within the imoves classes, the researchers compared the least active third of pupils with the most active third. On the measured school day, the least active third increased their moderate-to-vigorous activity by <strong>7.72 minutes</strong>, compared with 2.80 minutes for the most active third.</p>
    <p>The gap between the two groups narrowed from 8.72 to 3.80 minutes and was no longer statistically significant.</p>
    <p class="callout"><strong>In the measured lesson itself,</strong> the least active third's MVPA rose from 0.51 to 4.50 minutes, level with the most active third (4.51).</p>
  </div>
  <figure class="least-fig"><figcaption>School-day MVPA, imoves classes: least active third <span class="k-red" aria-hidden="true">●</span> and most active third <span class="k-purple" aria-hidden="true">●</span></figcaption>
    {thirds_chart()}<p class="note">From Table 3 of the report. School-day figures are from one measured day at each time point.</p></figure>
</div>''', cls='r-least', label='Reaching the least active children')

# ---- 6. behaviour ---------------------------------------------------------------------------------------------------
QUOTES = [('“So much more confident now… They need to be up and out of their seats and it makes the kids more happy, it makes me happy and it ends up being a bit more of a calmer environment.”', 'Teacher, school one', 'interview, June 2018', 'purple'),
          ('“It would make me feel better because I like learning but I hate sitting down.”', 'Year 4 pupil, school one', 'asked to imagine more movement in lessons', 'orange'),
          ('“…I would be actually really excited to come to school, because the lessons would be a lot more fun.”', 'Year 4 pupil, school two', 'asked to imagine more movement in lessons', 'blue')]
DIAMOND = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 14 14"><rect x="3" y="3" width="8" height="8" fill="#0085CA" transform="rotate(45 7 7)"/></svg>'
DOT = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 14 14"><circle cx="7" cy="7" r="6" fill="#702F8A"/></svg>'
behaviour = f'''<section class="r-beh wrap" aria-labelledby="beh-h">
<div class="beh">
  <div class="beh-text">
    <h2 id="beh-h">Classroom behaviour, confidence and enjoyment</h2>
    <p>At follow-up, class teachers rated pupils in imoves classes higher on six of seven behaviour items. Three differences were statistically significant: <strong>listening attentively, completing work on time, and working neatly and carefully.</strong></p>
    <p class="small">Each class was rated by its own teacher. At baseline the comparison classes had been rated higher overall. One item, working autonomously, was rated higher in the comparison classes at follow-up. Pupil wellbeing questionnaire scores did not change significantly.</p>
  </div>
  <figure class="beh-fig"><figcaption>Teacher-rated behaviour at follow-up <span class="key">{DIAMOND}Comparison</span><span class="key">{DOT}imoves</span></figcaption>
    {behaviour_chart()}<p class="note">* Statistically significant difference. From Table 4 of the report.</p></figure>
</div>
<div class="quotes">{"".join(f'<figure class="q c-{c}"><span class="dot" aria-hidden="true"></span><blockquote>{esc(q)}</blockquote><figcaption><strong>{esc(w)}</strong> · {esc(x)}</figcaption></figure>' for q, w, x, c in QUOTES)}</div>
</section>'''

# ---- 7. what it means -------------------------------------------------------------------------------------------------
MEANS = [('Start with short movement breaks', 'Teachers used the 5 to 15 minute movement breaks most, because they fitted easily into the day.', 'red'),
         ('Plan active lessons with support', 'Teachers found active lessons took more planning at first, and asked for clearer curriculum links and support while they adapted.', 'purple'),
         ('Make it work in a normal classroom', 'Teachers asked for shorter introductions and activities that suit limited classroom space.', 'orange')]
means = f'''<section class="r-means" aria-labelledby="means-h"><div class="wrap"><div class="means">
  <div class="means-text">
    <h2 id="means-h">What this means for schools</h2>
    <ul>{"".join(f'<li><span class="mdot c-{c}" aria-hidden="true"></span><p><strong>{esc(t)}</strong>{esc(d)}</p></li>' for t, d, c in MEANS)}</ul>
    <p class="note">This section is imoves' interpretation of the findings, not a conclusion of the study.</p>
  </div>
  <div class="means-visual">
    <div class="mv-media"><img class="deco-fly" src="{B}fly-purple.svg" alt="" aria-hidden="true">
      <figure><picture><source srcset="/video/thumbs/vjk9u7i8b2.webp" type="image/webp"><img src="/video/thumbs/vjk9u7i8b2.jpg" alt="Two imoves presenters leading an active times-tables song" width="1280" height="720" loading="lazy"></picture>
      <figcaption>{ph('[Classroom photo of an active lesson — permission to confirm]')}</figcaption></figure></div>
    <p class="explore">Explore the approach: <a href="/active-learning/">Active Learning</a> · <a href="/active-blasts/">Active Blasts</a> · <a href="{LIVE}/active-school">Active School</a></p>
  </div>
</div></div></section>'''

# ---- 8. sources ---------------------------------------------------------------------------------------------------
sources = f'''<section class="r-src wrap" id="sources" aria-labelledby="src-h">
<h2 id="src-h">About the research and sources</h2>
<div class="src">
  <div><p class="src-k">Original report</p><p>Jones, G., Quirk, H. and Myers, A. (2018). <em>Evaluation of imoves</em>. Centre for Sport and Exercise Science, Sheffield Hallam University. Report submitted to imoves.</p>
    <p class="src-l"><a href="{REPORT_PDF}">Download the full report (PDF, 35 pages, 0.9 MB)</a></p></div>
  <div><p class="src-k">Published summary</p><p>Jones, G. and Pickles, I. (2019). The impact of physically active lessons in the classroom. <em>Physical Education Matters</em>, Spring 2019, pp. 28–30. Association for Physical Education.</p>
    <p class="src-l"><a href="{ARTICLE_PDF}">Read the article (PDF, 3 pages, 3.4 MB)</a></p></div>
  <div><p class="src-k">Funding and independence</p><p>The evaluation was jointly funded by imoves and Sheffield Hallam University. The Sheffield Hallam team designed and carried out the research, analysed the data and wrote the report independently. imoves' only part was to provide the imoves programme, including training for the two intervention teachers. The study had ethical approval from the Sheffield Hallam University Sport Ethics Committee (September 2017).</p>
    <p>The 2019 summary was prepared by <em>Physical Education Matters</em> with input from Dr Gareth Jones and Ian Pickles, Chief Executive of imoves, and is credited to them.</p></div>
  <div><p class="src-k">Limitations</p><ul class="src-list">
    <li>Year 4 pupils (aged 8 to 9) in two Sheffield schools only, so results may differ for other ages.</li>
    <li>Four classes: in each school one class was randomly chosen to use imoves, so the teacher findings come from two teachers.</li>
    <li>Activity across the school day was measured on one day at each point, and follow-up came about ten weeks after the start.</li>
    <li>Behaviour was rated by each class's own teacher. Learning and attainment were not measured.</li></ul></div>
</div>
<p class="note">How to cite this page: imoves (2026). <em>Active learning research: what happened when children moved more in lessons</em>. https://imoves.com/active-learning-research</p>
</section>'''

# ---- 9. related reading ------------------------------------------------------------------------------------------------
READS = [('Active classroom', 'lilac', 'What are the benefits of an active classroom?', 'Why movement during lessons matters, and what it can change.', 'jipdg46d4d', '/what-are-the-benefits-of-an-active-classroom', -1.5),
         ('Getting started', 'peach', 'How can I create a more active classroom?', 'Practical first steps for bringing movement into everyday lessons.', 'vjk9u7i8b2', '/how-can-i-create-a-more-active-classroom', 1.2),
         ('Brain breaks', 'red25', 'Unlock the power of brain breaks', 'Short movement breaks: when to use them and how to start.', 'jgsl8x17nd', '/unlock-the-power-of-brain-breaks', -1),
         ('Whole school', 'pink25', 'Creating an active school', 'Making movement part of the whole school day, beyond PE.', 'qouxxul2uc', '/teacher-knowledge-hub/creating-an-active-school', 1.5)]
CHEV = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 18 18"><path d="M6 3 L12 9 L6 15" stroke="#702F8A" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
reads = ''.join(f'<li><a href="{LIVE}{u}"><picture><source srcset="/video/thumbs/{t}.webp" type="image/webp"><img src="/video/thumbs/{t}.jpg" alt="" width="1280" height="720" loading="lazy" style="--tilt:{tl}deg"></picture>'
                f'<span class="rt" style="--bg:var(--{bg})">{esc(tag)}</span><span class="rh">{esc(h)}</span><span class="rd">{esc(d)}</span></a></li>'
                for tag, bg, h, d, t, u, tl in READS)
related = f'''<section class="r-read" aria-labelledby="read-h"><div class="wrap">
<div class="read-head"><div><p class="eyebrow">Related reading</p><h2 id="read-h">Put the research into practice</h2>
<p class="intro">Practical guides from the imoves Knowledge Hub on bringing movement into lessons and the school day.</p></div>
<a class="browse" href="{LIVE}/teacher-knowledge-hub">Browse the Knowledge Hub{CHEV}</a></div>
<ul class="reads">{reads}</ul>
<p class="note">{ph('[Article images and one-line summaries to confirm against each article]')}</p>
</div></section>'''

# ---- structured data (drafts for the SEO Manager) ------------------------------------------------------------------------
BREAD = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://imoves.com/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'Knowledge hub', 'item': 'https://imoves.com/teacher-knowledge-hub'},
    {'@type': 'ListItem', 'position': 3, 'name': 'Research and evidence', 'item': CANONICAL}]}
ARTICLE = {'@context': 'https://schema.org', '@type': 'Article',
           'headline': 'Active learning research: what happened when children moved more in lessons',
           'description': DESC, 'mainEntityOfPage': CANONICAL,
           'author': {'@type': 'Organization', 'name': 'imoves', 'url': 'https://imoves.com/'},
           'publisher': {'@type': 'Organization', 'name': 'imoves', 'url': 'https://imoves.com/'},
           'datePublished': PUBLISHED, 'dateModified': PUBLISHED,
           'image': 'https://imoves.com/video/thumbs/vjk9u7i8b2.jpg',
           'isBasedOn': 'https://imoves.com' + REPORT_PDF,
           'about': 'Physically active lessons and classroom movement breaks in primary schools',
           'citation': [
               'Jones, G., Quirk, H. and Myers, A. (2018). Evaluation of imoves. Centre for Sport and Exercise Science, Sheffield Hallam University. Report submitted to imoves.',
               'Jones, G. and Pickles, I. (2019). The impact of physically active lessons in the classroom. Physical Education Matters, Spring 2019, pp. 28–30.']}
SCHEMA = ''.join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in (BREAD, ARTICLE))

body = hero + keys + study + lesson + least + behaviour + means + sources + related
head = SCHEMA + f'<link rel="stylesheet" href="{S.bust(f"/{SLUG}/research.css")}">'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(S.page(TITLE, DESC, body, canonical=CANONICAL, extra_head=head,
                                              extra_end=f'<script src="{S.bust(f"/{SLUG}/research.js")}" defer></script>'))
print('wrote', os.path.relpath(OUT, HERE))
