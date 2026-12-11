#!/usr/bin/env python3
"""Knowledge Hub components (Playground, P0.101).

Shared by the Knowledge Hub landing page (make-knowledge-hub.py) and the article previews
(make-kh-articles.py). Everything that is on more than one Knowledge Hub page lives here, and its
styles live in site/teacher-knowledge-hub/kh.css. The site-wide parts (header, footer, bands,
buttons, video player, placeholders) still come from shared.py.

The six areas agreed in the Knowledge Hub review (11 Dec 2026): Teaching PE, Leading PE, Dance,
Active Classrooms, Active Schools, Wellbeing. Each area takes the brand colour of its nearest
package, so the hub and the product pages read as one family.

Review points (D1, G3, S2 ...) and anything not yet approved are shown with ph(), so they are
highlighted in the Playground and check.py counts them: no article can go to staging while one is open.
"""
import html, os, re, subprocess
import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))
HUB = '/teacher-knowledge-hub/'
CSS = '/teacher-knowledge-hub/kh.css'

AREAS = {
    'teaching-pe': dict(name='Teaching PE', colour='orange', tint='peach',
                        line='Plan and teach confident, enjoyable PE lessons, from gymnastics to Pilates.'),
    'leading-pe': dict(name='Leading PE', colour='purple', tint='lilac',
                       line='Plan a progressive curriculum, support your teachers and improve PE across the school.'),
    'dance': dict(name='Dance', colour='blue', tint='blue25',
                  line='Teach primary dance with confidence, even if you are not a dancer.'),
    'active-classrooms': dict(name='Active Classrooms', colour='red', tint='red25',
                              line='Get children moving during lessons and with short movement breaks.'),
    'active-schools': dict(name='Active Schools', colour='pink', tint='pink25',
                           line='Make physical activity part of the whole school day, from breaktime to Sports Day.'),
    'wellbeing': dict(name='Wellbeing', colour='green', tint='white',
                      line='Help children understand and manage their feelings, build resilience and feel calm.'),
}

TRIAL = 'https://platform.imoves.com/sign-up'


def trial(package, campaign):
    """The package's free-trial link (its live nid code) tagged as coming from the Knowledge Hub."""
    nid = S.F['packages'][package]['trial_nid']
    return f'{TRIAL}?nid={nid}&utm_source=website&utm_medium=knowledge-hub&utm_campaign={campaign}'


def live_head(path):
    """Title, description, social tags, structured data and canonical of the live page on `main`,
    unchanged (they stay until the SEO Manager signs off a change)."""
    live = subprocess.run(['git', '-C', HERE, 'show', f'main:{path}/index.html'],
                          capture_output=True, text=True, check=True).stdout
    head = live[:live.index('</head>')]
    title = html.unescape(re.search(r'<title>(.*?)</title>', head, re.S).group(1)).strip()
    m = re.search(r'<meta content="([^"]*)" name="description"', head) or re.search(r'<meta name="description" content="([^"]*)"', head)
    desc = html.unescape(m.group(1)).strip() if m else ''
    meta = ''.join(x for x in re.findall(r'<meta [^>]*>', head) if re.search(r'property="(og:|article:|fb:)|name="twitter:', x))
    ld = ''.join(re.findall(r'<script type="application/ld\+json">.*?</script>', live, flags=re.S))
    c = re.search(r'<link [^>]*rel="canonical"[^>]*>', head)
    canonical = re.search(r'href="([^"]+)"', c.group(0)).group(1) if c else f'https://imoves.com/{path}'
    return dict(title=title, desc=desc, meta=meta, ld=ld, canonical=canonical)


def page(path, body, head=None):
    h = head or live_head(path)
    extra = f'<link rel="stylesheet" href="{S.bust(CSS)}">' + h['meta'] + h['ld']
    return S.page(h['title'], h['desc'], body, canonical=h['canonical'], extra_head=extra)


def write(path, html_):
    out = os.path.join(HERE, 'site', path, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html_)
    print('wrote', os.path.relpath(out, HERE))


# ---- small parts --------------------------------------------------------------------------------
def rv(code):
    """An inline review marker, e.g. rv('G3') -> highlighted [Review G3]. Detail is in the review panel."""
    return ph(f'[Review {code}]')


def chip(area):
    a = AREAS[area]
    return f'<a class="kh-chip c-{a["colour"]}" href="{HUB}#{area}"><span class="dot" aria-hidden="true"></span>{esc(a["name"])}</a>'


def preview_strip(text):
    """The Playground-only notice at the top of an article preview."""
    return (f'<p class="kh-preview" role="note">{ph("[Provisional preview: not approved for publication]")} '
            f'{text}</p>')


def article_hero(area, h1, answer, crumb, meta='', aside=''):
    """Area chip, breadcrumb, the question as the h1 and the short answer straight underneath."""
    a = AREAS[area]
    crumbs = (f'<nav class="kh-crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">›</span> '
              f'<a href="{HUB}">Knowledge Hub</a> <span aria-hidden="true">›</span> <a href="{HUB}#{area}">{esc(a["name"])}</a> '
              f'<span aria-hidden="true">›</span> <span aria-current="page">{esc(crumb)}</span></nav>')
    m = f'<p class="kh-meta">{meta}</p>' if meta else ''
    side = f'<div class="kh-hero-aside">{aside}</div>' if aside else ''
    tint = a['tint'] if a['tint'] != 'white' else 'lilac'
    return S.band(tint, f'''
<div class="kh-hero{" has-aside" if aside else ""}">
  <div class="kh-hero-copy">{crumbs}{chip(area)}
    <h1>{h1}</h1>
    <div class="kh-answer">{answer}</div>{m}
  </div>{side}
</div>''', cls='kh-hero-band')


def video(uid, title, thumb, caption='', colour='purple'):
    jpg, webp = f'/video/thumbs/{thumb}.jpg', f'/video/thumbs/{thumb}.webp'
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    return f'<figure class="kh-video">{S.video(uid, title, jpg, webp, colour=colour)}{cap}</figure>'


def download(title, href, what, cta='Download free', note=''):
    n = f'<p class="kh-dl-note">{note}</p>' if note else ''
    return (f'<div class="kh-download"><span class="kh-dl-icon" aria-hidden="true">'
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M12 3v12M7 10l5 5 5-5M5 20h14"/></svg></span>'
            f'<div><p class="kh-dl-title">{esc(title)}</p><p class="kh-dl-what">{what}</p>{n}</div>'
            f'<a class="btn btn-primary" href="{esc(href)}">{esc(cta)}</a></div>')


def callout(label, body, colour='purple'):
    return f'<aside class="kh-callout c-{colour}"><p class="kh-callout-label">{label}</p>{body}</aside>'


def section(h2, body, id=None, cls=''):
    i = f' id="{id}"' if id else ''
    return f'<section class="kh-sec {cls}"{i}><h2>{h2}</h2>{body}</section>'


def table(head, rows, cls=''):
    th = ''.join(f'<th scope="col">{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join((f'<th scope="row">{c}</th>' if k == 0 else f'<td>{c}</td>') for k, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="kh-table {cls}"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def steps(items, colour='purple'):
    """Numbered steps on the painted number circles: [(heading, body_html), ...]."""
    out = ''.join(f'<li>{S.num(k, colour)}<div><h3>{h}</h3>{b}</div></li>' for k, (h, b) in enumerate(items, 1))
    return f'<ol class="kh-steps">{out}</ol>'


def cards(items, cls=''):
    """Simple cards: [(title, body_html), ...]."""
    out = ''.join(f'<li><h3>{t}</h3>{b}</li>' for t, b in items)
    return f'<ul class="kh-cards {cls}">{out}</ul>'


def next_step(package, heading, body, campaign, extra=''):
    """One calm, relevant route into imoves at the end of an article: the package page and its trial."""
    p = S.F['packages'][package]
    return (f'<aside class="kh-next c-{p["colour"]}" aria-label="Take it further with imoves">'
            f'<p class="kh-next-kicker"><span class="dot" aria-hidden="true"></span>Take it further with imoves</p>'
            f'<h2>{heading}</h2>{body}'
            + S.btn_row(f'<a class="btn btn-secondary" href="{p["page"]}">Explore {esc(p["name"])}</a>',
                        S.btn_trial('Start a 28-day free trial', trial(package, campaign)))
            + extra + '</aside>')


def read_next(links):
    lis = ''.join(f'<li><a href="{esc(h)}">{esc(t)}</a></li>' for t, h in links)
    return f'<nav class="kh-readnext" aria-label="What to read next"><h2>What to read next</h2><ul>{lis}</ul></nav>'


def review_panel(items, kept, changed, seo=None):
    """The preview notes at the foot of an article: what needs approval (each a placeholder), what was
    kept and what changed. Playground only; removed before staging."""
    rev = ''.join(f'<li>{ph("[" + code + "]")} {text}</li>' for code, text in items)
    k = ''.join(f'<li>{x}</li>' for x in kept)
    c = ''.join(f'<li>{x}</li>' for x in changed)
    s = ''
    if seo:
        s = ('<h3>Title and description</h3><p>The page keeps the live title, description and address until the SEO Manager signs off a change. Proposed in the draft:</p>'
             f'<ul><li><strong>Title:</strong> {esc(seo[0])}</li><li><strong>Description:</strong> {esc(seo[1])}</li></ul>')
    return (f'<section class="kh-review" aria-label="Preview notes for review"><div class="wrap kh-narrow">'
            '<p class="kh-review-kicker">Preview notes (Playground only)</p>'
            '<h2>For review before publication</h2>'
            f'<ul class="kh-review-list">{rev}</ul>'
            f'<div class="kh-review-cols"><div><h3>Kept from the live page</h3><ul>{k}</ul></div>'
            f'<div><h3>Changed</h3><ul>{c}</ul></div></div>{s}</div></section>')


def article(hero, body, end='', note=''):
    """Hero (with the preview note above the breadcrumb), the article column, then anything full width (review notes)."""
    if note:
        hero = hero.replace('<nav class="kh-crumbs"', note + '<nav class="kh-crumbs"', 1)
    return f'{hero}<article class="wrap kh-article"><div class="kh-narrow">{body}</div></article>{end}'
