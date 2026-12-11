#!/usr/bin/env python3
"""Build every proposed final Knowledge Hub page that is not a pilot or example article (P0.102).

    python3 playground/make-kh-hub.py

Ian's brief of 11 Dec 2026, "Build the complete proposed final hub". The page list, each page's editorial
decision and its sources live in kh_pages.py. Each page keeps its existing address, title, description,
videos and downloads, and replaces the older page at that address in the Playground only. Nothing on
main or production changes, and no page is redirected.

Every page follows one presentation approach, not one template: the question as the heading and a short
answer straight underneath (with the page's video beside it), then whatever suits the page (key points,
a "try it in class" activity, a download), then the existing page's own material: shown in full for a
written article, folded away for a video transcript. Pages consolidated into it follow, each folded away
under its own heading and named, so nothing useful is lost. Every page ends with what to read next, one
relevant route into imoves, and (Playground only) the preview notes.

Claims the Knowledge Hub review found unsupported, and every Group B item, are left in place but
highlighted, each with its review marker, so they can be judged in context.
"""
import html, re

import knowledge as K
import legacy as L
import shared as S
from shared import esc, ph
from kh_pages import PAGES, href, SAFEGUARDING, BOUNDARY
from kh_video import GUIDES

DECISION = {'retain': 'Retained', 'improve': 'Improved', 'consolidate': 'Consolidated', 'review': 'Under review'}


def strip_status(p):
    note = {
        'retain': 'Retained as it is, with Knowledge Hub navigation.',
        'improve': 'Improved from the existing page: new short answer and tidier presentation; the original material is kept below.',
        'consolidate': 'Consolidated: this page gathers the useful material of pages that answer the same question.',
        'review': 'Under review: kept in the preview so it can be judged in context; not yet decided.',
    }[p['decision']]
    return K.preview_strip(note)


def status_chip(p):
    cls = ' s-review' if p['decision'] == 'review' else ''
    return f'<span class="kh-status{cls}">{DECISION[p["decision"]]}</span>'


def collapsed(summary, inner):
    return f'<details class="kh-more"><summary>{summary}</summary><div class="kh-legacy">{inner}</div></details>'


def split(blocks, pat):
    """(introduction, transcript): the transcript starts at the first heading or paragraph matching pat."""
    if not pat:
        return [], blocks
    for i, b in enumerate(blocks):
        if b[0] in ('h', 'p') and re.search(pat, html.unescape(re.sub(r'<[^>]+>', '', b[-1])).strip()):
            return blocks[:i], blocks[i:]
    raise SystemExit(f'transcript start not found: {pat}')


def fix(html_, fixes):
    """Light corrections of obvious transcription errors, marked on the page (the source on main is unchanged)."""
    for old, new in fixes or ():
        html_ = html_.replace(html.escape(old, quote=False), f'<span class="kh-fix" title="Transcription corrected; the original reads: {esc(old)}">{esc(new)}</span>')
    return html_


def guide_html(g):
    """The teacher summary under the video: learning points, tips, ideas, then the Knowledge Centre's additions apart."""
    out = ''
    li = lambda xs: '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
    if g.get('learn'):
        out += K.section('Key learning points', '<p class="kh-from">From the video</p>' + li(g['learn']), cls='kh-guide')
    if g.get('tips'):
        out += K.section('Hints and tips', '<p class="kh-from">From the video</p>' + li(g['tips']), cls='kh-guide')
    if g.get('ideas'):
        out += K.section('Ideas to try', '<p class="kh-from">From the video</p>' + li(g['ideas']), cls='kh-guide')
    if g.get('kc'):
        items = ''.join(f'<li>{t} <span class="kh-kc-src">({esc(src)})</span></li>' for t, src in g['kc'])
        out += K.callout('From the imoves Knowledge Centre (not said in the video)', f'<ul>{items}</ul>', 'purple')
    return out


def dedupe(blocks, others):
    """Leave out paragraphs that appear word for word on another page (W8 copies W2 and W3)."""
    seen = set()
    for o in others:
        for b in L.extract(o):
            if b[0] == 'p':
                seen.add(re.sub(r'\W+', '', b[1]).lower())
    return [b for b in blocks if not (b[0] == 'p' and len(b[1]) > 60 and re.sub(r'\W+', '', b[1]).lower() in seen)]


def build(p):
    path, area = p['path'], p['area']
    colour = K.AREAS[area]['colour']
    vcolour = colour if colour in S.CIRCLES else 'purple'
    m = p.get('main', {})
    blocks = L.tidy(L.extract(path), cut=p.get('cut'))
    if m.get('dedupe'):
        blocks = dedupe(blocks, m['dedupe'])
    flags = p.get('flags', [])

    # The first video goes beside the answer; the rest stay where they are in the material.
    vids = L.videos(blocks)
    aside = ''
    if vids:
        aside = L.video_html(vids[0], vcolour)
        first = next(i for i, b in enumerate(blocks) if b[0] == 'video')
        blocks = blocks[:first] + blocks[first + 1:]

    hero = K.article_hero(area, esc(p['h1']), p['answer'], p['crumb'], meta=status_chip(p), aside=aside)
    g = GUIDES.get(path)

    body = ''
    if p.get('safeguarding') and p.get('safeguarding_first'):
        body += K.callout(ph('[Review B1]') + ' Before you start', SAFEGUARDING, 'green')
    secs = ''.join(K.section(esc(h2), inner) for h2, inner in p.get('sections', []))
    if p.get('sections_first'):
        # P0.109: an article page with a video (X7): the article comes first, the video's summary and transcript after it.
        body += secs
    if g:
        body += guide_html(g)
    elif p.get('points'):
        title = p.get('points_title', 'In short')
        body += f'<section class="kh-points"><h2>{esc(title)}</h2>{"<ul>" + "".join(f"<li>{x}</li>" for x in p["points"]) + "</ul>"}</section>'
    if not p.get('sections_first'):
        body += secs
    for t, h, what in p.get('downloads', []):
        body += K.download(t, h, what)

    legacy = L.render(blocks, flags=flags, youtube_colour=vcolour)
    heading = m.get('heading', 'From the original page')
    words = len(L.text_of(blocks).split())
    if g:
        if g.get('note'):
            body += K.section('The original page text',
                              f'<p class="kh-source">{esc(g["note"])} {ph("[Review: no transcript]")}</p>'
                              + collapsed(f'Read the original page text ({words:,} words)', legacy))
        else:
            intro, tr = split(blocks, g.get('starts'))
            tw = len(L.text_of(tr).split())
            note = ('<p class="kh-source">The complete transcript, as published on the live page. Obvious transcription errors are corrected '
                    'and marked; nothing else is changed.</p>' if g.get('fixes') else
                    '<p class="kh-source">The complete transcript, as published on the live page.</p>')
            sec = note + collapsed(f'Read the full transcript ({tw:,} words)', fix(L.render(tr, flags=flags, youtube_colour=vcolour), g.get('fixes')))
            iw = len(L.text_of(intro).split())
            if iw > 40:
                sec += collapsed(f'Other text from the original page ({iw:,} words)', fix(L.render(intro, flags=flags, youtube_colour=vcolour), g.get('fixes')))
            body += K.section('Full video transcript', sec)
    elif m.get('transcript') or (not m.get('article') and words > 900):
        inner = collapsed(f'Read the full text ({words:,} words)', legacy)
        intro = '<p class="kh-source">This is the original page’s text, kept in full. The answer above is the short version.</p>'
        body += K.section(esc(heading), intro + inner)
    else:
        body += K.section(esc(heading), f'<div class="kh-legacy">{legacy}</div>')

    for a in p.get('absorb', []):
        ab = L.tidy(L.extract(a['src']))
        n = len(L.text_of(ab).split())
        title = L.h1(a['src']) or a['heading']
        note = (f'<p class="kh-source">Brought in from <a href="/{a["src"]}/">{esc(title)}</a>, '
                f'which is proposed to redirect here later. Nothing has been redirected. {ph("[Consolidation: check what to keep]")}</p>')
        body += K.section(esc(a['heading']), note + collapsed(f'Show this material ({n:,} words)', fix(L.render(ab, flags=flags, youtube_colour=vcolour), (g or {}).get('fixes'))))

    if p.get('safeguarding') and not p.get('safeguarding_first'):
        body += K.callout(ph('[Review B1]') + ' Safeguarding', SAFEGUARDING + f'<p>{BOUNDARY}</p>', 'green')
    elif p.get('boundary'):
        body += K.callout('Where a teacher’s role ends', f'<p>{BOUNDARY}</p>', 'green')

    body += K.read_next(p['related'] + [('Back to the Knowledge Hub', K.HUB + '#' + area)])
    nh, nb = p['next']
    body += K.next_step(p['package'], esc(nh), f'<p>{esc(nb)}</p>', campaign=path.split('/')[-1][:60], extra=p.get('next_extra', ''))

    kept = ['The address, page title, description and social tags.']
    if vids:
        kept.append(f'{"All " + str(len(vids)) + " videos" if len(vids) > 1 else "The video"}, unchanged.')
    if re.search(r'\.pdf', legacy) or p.get('downloads'):
        kept.append('Every download, at its existing address.')
    kept.append('The original text, in full' + (' (folded away)' if m.get('transcript') else '') + '.')
    changed = list(p.get('changed', [])) + ['Old “free trial” adverts in the middle of the text are left out; one next step at the end instead.']
    review = list(p['review'])
    if g:
        review.insert(0, ('Teacher summary', 'Key learning points, hints and tips and ideas are written for this preview from the transcript '
                          '(or the page text where there is none). The Knowledge Centre box is kept apart and names its sources. Not yet reviewed by imoves.'))
        if g.get('fixes'):
            review.append(('Transcript corrections', 'Corrected in the displayed transcript only: '
                           + '; '.join(f'“{esc(a)}” to “{esc(b)}”' for a, b in g['fixes']) + '.'))
        changed.insert(0, 'A teacher summary under the video; the full transcript kept in an expandable section.')
    notes = K.review_panel(review, kept, changed)
    K.write(path, K.page(path, K.article(hero, body, notes, strip_status(p))))


for p in PAGES:
    if not p.get('built'):
        build(p)
