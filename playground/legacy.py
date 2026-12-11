#!/usr/bin/env python3
"""Read the teaching content of an existing (live) imoves page, for the Knowledge Hub previews (P0.102).

The Knowledge Hub preview pages keep the existing educational material of the live pages: their text,
transcripts, pictures, videos and downloads. This module reads a live page from the `main` branch
(never the working tree, so the preview always shows what imoves.com serves) and returns its content
as clean blocks, without the old page's banner, adverts ("Like this and want even more?" bars),
duplicate trial buttons or layout markup.

    blocks = extract('how-can-i-manage-behaviour-during-active-lessons')
    html   = render(blocks, flags=[(r'bad behaviour hump', 'AC4')])

Nothing here changes the live page, its media or its downloads: links to PDFs and pictures point at the
same files as before. Links to old redirect stubs are pointed at the page they forward to.
Standard library only (the Playground deploy runs check.py, which rebuilds every page).
"""
import html, os, posixpath, re, subprocess
from html.parser import HTMLParser

import shared as S
from shared import esc, ph

HERE = os.path.dirname(os.path.abspath(__file__))

# Old redirect stubs the hub pages link to, and where they forward (tools/redirects.json on main).
STUBS = {
    '/how-can-i-support-emotional-wellbeing-within-my-primary-school': '/empowering-emotional-wellbeing-in-primary-schools',
    '/how-can-i-help-my-primary-school-class-share-their-worries-or-concerns': '/empower-your-primary-school-class-to-share-their-worries-and-concerns',
    '/classroom-layout-for-active-learning': '/how-can-i-set-up-my-classroom-for-active-lessons-with-my-primary-school-class',
    '/how-to-use-standing-in-line-activities-in-a-primary-school': '/how-can-i-use-standing-in-line-activities-in-a-primary-school',
    '/how-can-i-engage-my-primary-class-in-dance': '/how-can-i-engage-my-primary-school-class-in-dance',
    '/page-builder/planning-the-perfect-sports-day': '/resource-hub/primary-pe-and-dance-lesson-planning/planning-the-perfect-sports-day',
}

VOID = {'img', 'br', 'hr', 'source', 'meta', 'link', 'input', 'wbr'}
KEEP_INLINE = {'strong': 'strong', 'b': 'strong', 'em': 'em', 'i': 'em', 'u': None, 'span': None, 'sup': 'sup', 'sub': 'sub'}
SKIP_BLOCKS = {'home-banner', 'page-banner', 'cta-bar', 'team_member_block'}
ADVERT = re.compile(r'free trial|28[- ]day|14 days|no contract|risk free|sign up for free|create your free|'
                    r'get free access|book (a|your) (free )?demo|claim your|special offer|% off|discount code', re.I)


class Node:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs), parent, []

    def text(self):
        return ''.join(k if isinstance(k, str) else k.text() for k in self.kids)

    def find_all(self, pred):
        for k in self.kids:
            if isinstance(k, Node):
                if pred(k):
                    yield k
                yield from k.find_all(pred)


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = self.cur = Node('root', [])

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.kids.append(data)


def live(path):
    return subprocess.run(['git', '-C', HERE, 'show', f'main:{path}/index.html'],
                          capture_output=True, text=True, check=True).stdout


def _abs(url, path):
    """Make a page-relative address absolute (the old pages use ../images/...)."""
    if not url or re.match(r'^(https?:|mailto:|tel:|#|data:)', url):
        u = url or ''
        u = re.sub(r'^https?://(www\.)?imoves\.com(?=/|$)', '', u) or u
        if u.startswith('/') or u == '':
            return STUBS.get(u.rstrip('/'), u or '/')
        return u
    if url.startswith('/'):
        out = url
    else:
        out = posixpath.normpath(posixpath.join('/' + path + '/', url))
    return STUBS.get(out.rstrip('/'), out)


def _inline(n, path):
    """Inline HTML of a node: text, links, strong/em; drops classes and styles."""
    out = []
    for k in n.kids:
        if isinstance(k, str):
            out.append(html.escape(k, quote=False))
            continue
        t = k.tag
        if t in ('script', 'style', 'svg', 'button'):
            continue
        if t == 'br':
            out.append('<br>')
        elif t == 'a':
            href = _abs(k.attrs.get('href', ''), path)
            inner = _inline(k, path)
            if not inner.strip():
                continue
            if href.startswith('chrome-extension://'):          # the broken gymnastics PDF link pattern
                href = re.sub(r'^chrome-extension://[^/]+/', '', href)
            ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
            out.append(f'<a href="{esc(href)}"{ext}>{inner}</a>')
        elif t == 'img':
            out.append(_img(k, path))
        elif t in KEEP_INLINE:
            inner = _inline(k, path)
            tag = KEEP_INLINE[t]
            out.append(f'<{tag}>{inner}</{tag}>' if tag and inner.strip() else inner)
        else:
            out.append(_inline(k, path))
    return ''.join(out)


def _img(k, path):
    src = _abs(k.attrs.get('src', ''), path)
    if not src or 'vimeo-thumbnail' in src:
        return ''
    alt = k.attrs.get('alt', '')
    return f'<img src="{esc(src)}" alt="{esc(alt)}" loading="lazy">'


def _clean(s):
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'(<br>\s*)+$', '', s)
    return s


def _blocks(n, path, out):
    """Walk a content node and append clean blocks."""
    for k in n.kids:
        if isinstance(k, str):
            if k.strip():
                out.append(('p', html.escape(k.strip(), quote=False)))
            continue
        t = k.tag
        if t in ('script', 'style', 'svg', 'noscript', 'button', 'form'):
            continue
        if 'cf-video' in k.attrs.get('class', '').split():
            out.append(('video', dict(kind='stream', uid=k.attrs.get('data-uid'), title=k.attrs.get('data-title', ''),
                                       thumb=k.attrs.get('data-wistia', ''))))
            continue
        if t == 'a' and 'data-video-modal' in k.attrs:
            img = next(k.find_all(lambda x: x.tag == 'img'), None)
            out.append(('video', dict(kind='youtube', href=k.attrs.get('href'), title=k.attrs.get('title', ''),
                                       thumb=_abs(img.attrs.get('src'), path) if img is not None else '')))
            continue
        if t == 'iframe':
            src = k.attrs.get('src', '')
            if 'youtube' in src:
                m = re.search(r'embed/([\w-]+)', src)
                out.append(('video', dict(kind='youtube', href=f'https://www.youtube.com/watch?v={m.group(1)}' if m else src,
                                           title=k.attrs.get('title', 'Video'), thumb='')))
            continue
        if re.fullmatch(r'h[1-6]', t):
            s = _clean(_inline(k, path))
            if s:
                out.append(('h', int(t[1]), s))
        elif t == 'p':
            s = _clean(_inline(k, path))
            if re.sub(r'<[^>]+>|&nbsp;|\s', '', s):
                out.append(('p', s))
        elif t in ('ul', 'ol'):
            items = []
            for li in k.kids:
                if isinstance(li, Node) and li.tag == 'li':
                    s = _clean(_inline(li, path))
                    if s:
                        items.append(s)
            if items:
                out.append((t, items))
        elif t == 'table':
            rows = []
            for tr in k.find_all(lambda x: x.tag == 'tr'):
                rows.append([_clean(_inline(c, path)) for c in tr.kids if isinstance(c, Node) and c.tag in ('td', 'th')])
            if rows:
                out.append(('table', rows))
        elif t == 'img':
            s = _img(k, path)
            if s:
                out.append(('img', s))
        elif t == 'blockquote':
            s = _clean(_inline(k, path))
            if s:
                out.append(('quote', s))
        elif t == 'a':
            s = _clean(_inline(Node('x', [], None) if False else _wrap(k), path))
            if s:
                out.append(('p', s))
        else:
            _blocks(k, path, out)


def _wrap(a):
    w = Node('x', [])
    w.kids = [a]
    return w


def extract(path):
    """The content blocks of a live page, in order, without banner, adverts or duplicate trial buttons."""
    src = live(path)
    m1 = src.find('<!-- /site header -->')
    m2 = src.rfind('<footer')
    body = src[m1 if m1 >= 0 else 0: m2 if m2 > 0 else len(src)]
    t = Tree()
    t.feed(body)
    out = []
    blocks = list(t.root.find_all(lambda x: 'data-block' in x.attrs and not _has_block_ancestor(x)))
    if not blocks:
        blocks = [t.root]
    for b in blocks:
        kind = b.attrs.get('data-block', '')
        if kind in SKIP_BLOCKS:
            continue
        _blocks(b, path, out)
    return [b for b in out if not _advert(b)]


def _has_block_ancestor(n):
    p = n.parent
    while p is not None:
        if 'data-block' in p.attrs:
            return True
        p = p.parent
    return False


def _advert(b):
    if b[0] in ('p', 'h'):
        txt = re.sub(r'<[^>]+>', '', b[-1])
        if ADVERT.search(txt) and len(txt) < 400:
            return True
        if re.search(r'platform\.imoves\.com/sign-up', b[-1]) and len(txt) < 200:
            return True
        if re.fullmatch(r'\s*(scroll down|watch the (short )?video|click (on )?(the|this) )[^.]{0,120}\.?\s*', txt, re.I):
            return True
    return False


def h1(path):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', live(path), re.S)
    return html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else ''


def videos(blocks):
    return [b[1] for b in blocks if b[0] == 'video']


def without_videos(blocks):
    return [b for b in blocks if b[0] != 'video']


def text_of(blocks):
    return ' '.join(re.sub(r'<[^>]+>', '', b[-1] if isinstance(b[-1], str) else ' '.join(b[-1]) if b[0] in ('ul', 'ol') else '')
                    for b in blocks if b[0] in ('p', 'h', 'ul', 'ol', 'quote'))


# ---- rendering ---------------------------------------------------------------------------------------
def _flag(s, flags):
    """Highlight each sentence that holds a claim not yet approved, with its review marker after it."""
    if not flags:
        return s
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z"\'‘“<])', s)
    out = []
    for part in parts:
        plain = html.unescape(re.sub(r'<[^>]+>', '', part))
        code = next((c for pat, c in flags if re.search(pat, plain, re.I)), None)
        if code and part.count('<') == part.count('>'):
            part = f'<span class="kh-flag">{part}</span> ' + ph(f'[Review {code}]')
        elif code:
            part = part + ' ' + ph(f'[Review {code}]')
        out.append(part)
    return ' '.join(out)


CUT = [r'^what to read next', r'^how i?moves can help', r'^what teachers say', r'^packages and prices', r'^related (articles|questions)',
       r'^transcript from the video']


JUMP = re.compile(r'\s*Click a link to jump to that section\.?', re.I)


def tidy(blocks, cut=None):
    """Turn paragraph-length 'headings' into paragraphs, drop old breadcrumbs ("Home > ..."), and leave out
    whole sections whose heading matches CUT (old 'What to read next' lists and product adverts, which the
    hub page replaces with its own)."""
    out, skipping = [], None
    for b in blocks:
        if b[0] == 'h':
            txt = re.sub(r'<[^>]+>', '', html.unescape(b[2])).strip()
            if len(txt) > 140:
                b = ('p', b[2])
            else:
                skipping = None      # a cut section ends at the next heading of any level
                if any(re.search(c, txt, re.I) for c in CUT + (cut or [])):
                    if not re.search(r'^transcript', txt, re.I):
                        skipping = b[1]
                    continue
        if skipping is not None:
            continue
        if b[0] == 'p' and re.match(r'^\s*Home\s*>', html.unescape(re.sub(r'<[^>]+>', '', b[1]))):
            continue
        # old "Click a link to jump to that section" contents lists: in-page links that only repeat the
        # headings below (and whose targets no longer exist). Dropped, with the instruction (P0.108).
        if b[0] in ('ul', 'ol') and b[1] and all(re.search(r'href="#', i) and len(re.findall(r'<a ', i)) == 1 for i in b[1]):
            continue
        if b[0] == 'p' and JUMP.search(b[1]):
            p = JUMP.sub('', b[1]).strip()
            if not re.sub(r'<[^>]+>', '', p).strip():
                continue
            b = ('p', p)
        out.append(b)
    return out


def render(blocks, flags=None, top=3, drop=None, youtube_colour='purple'):
    """Clean HTML for blocks. Headings are renumbered so the first level used becomes h{top} and every
    deeper level one below it (keeps the page's heading order valid under the article's h2s).
    `drop`: regexes; a block whose text matches one is left out (recorded in the page's review notes)."""
    levels = sorted({b[1] for b in blocks if b[0] == 'h'})
    lv = {l: min(top + i, top + 1) for i, l in enumerate(levels)}
    out, prev = [], top - 1
    for b in blocks:
        kind = b[0]
        raw = b[-1] if isinstance(b[-1], str) else ' '.join(b[-1]) if kind in ('ul', 'ol') else ''
        if drop and any(re.search(d, re.sub(r'<[^>]+>', '', raw), re.I) for d in drop):
            continue
        if kind == 'h':
            n = min(lv[b[1]], prev + 1)
            prev = n
            out.append(f'<h{n}>{_flag(b[2], flags)}</h{n}>')
        elif kind == 'p':
            out.append(f'<p>{_flag(b[1], flags)}</p>')
        elif kind == 'quote':
            out.append(f'<blockquote>{_flag(b[1], flags)}</blockquote>')
        elif kind in ('ul', 'ol'):
            out.append(f'<{kind}>' + ''.join(f'<li>{_flag(i, flags)}</li>' for i in b[1]) + f'</{kind}>')
        elif kind == 'table':
            rows = ''.join('<tr>' + ''.join(f'<td>{_flag(c, flags)}</td>' for c in r) + '</tr>' for r in b[1])
            out.append(f'<div class="kh-table"><table><tbody>{rows}</tbody></table></div>')
        elif kind == 'img':
            out.append(f'<figure class="kh-legacy-img">{b[1]}</figure>')
        elif kind == 'video':
            out.append(video_html(b[1], youtube_colour))
    return '\n'.join(out)


def video_html(v, colour='purple', caption=''):
    """The site's own Stream player for Stream videos. YouTube videos stay on YouTube: a picture link that
    opens the video there (no new embed), as the live page's pop-up does."""
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    if v['kind'] == 'stream':
        t = v['thumb']
        return (f'<figure class="kh-video">{S.video(v["uid"], v["title"] or "Video", f"/video/thumbs/{t}.jpg", f"/video/thumbs/{t}.webp", colour=colour)}'
                f'{cap}</figure>')
    title = v.get('title') or 'Video'
    if title.lower() in ('play video', 'video'):
        title = 'the video'
    thumb = v.get('thumb')
    pic = f'<img src="{esc(thumb)}" alt="" loading="lazy">' if thumb else ''
    return (f'<figure class="kh-video kh-yt"><a class="kh-yt-link" href="{esc(v["href"])}" target="_blank" rel="noopener">'
            f'{pic}<span class="kh-yt-label">Watch {esc(title) if title != "the video" else "the video"} on YouTube'
            f'<span class="sr-only"> (opens in a new tab)</span></span></a>{cap}</figure>')
