"""The one site-wide header (v0.36): shared by tools/apply-header.py and tools/build-dist.py.

The header block is the phone menu (<nav class="pushy ...">), the menu overlay and the desktop
header (<header data-header ...>). Its single source is partials/header.html. Every published
page carries a full copy between the two marker comments below, with {{ROOT}} filled in for the
page's folder depth, so each page file stays complete and readable on its own.
"""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTIAL = os.path.join(ROOT, 'partials', 'header.html')
START, END = '<!-- site header: partials/header.html -->', '<!-- /site header -->'
# Folders and files that are never published (kept in step with tools/build-dist.py).
EXCLUDE = re.compile(r'^(version-[a-z]|tools|brand|partials|\.github|\.claude|dist|node_modules|\.git)(/|$)'
                     r'|^(README\.md|CLAUDE\.md|CLAUDE\.local\.md|\.nojekyll)$')


def root_for(rel):
    """Relative path from a page to the site root. 404.html is served at any address, so it uses /."""
    rel = rel.replace(os.sep, '/')
    if rel == '404.html': return '/'
    depth = rel.count('/')
    return './' if depth == 0 else '../' * depth


def is_stub(html):
    return 'http-equiv="refresh"' in html[:4000]


def published_pages(base=ROOT):
    """Every published HTML page under base (relative paths), excluding redirect stubs."""
    out = []
    for f in sorted(glob.glob(os.path.join(base, '**', '*.html'), recursive=True)):
        rel = os.path.relpath(f, base).replace(os.sep, '/')
        if EXCLUDE.match(rel): continue
        if is_stub(open(f, encoding='utf-8', errors='surrogateescape').read()): continue
        out.append(rel)
    return out


def render(rel, partial=None):
    """The master header as it must appear in page rel."""
    s = partial if partial is not None else open(PARTIAL, encoding='utf-8').read()
    s = re.sub(r'^\s*<!--.*?-->', '', s, count=1, flags=re.S)  # the file's own notes stay out of pages
    return s.strip().replace('{{ROOT}}', root_for(rel))


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def find_block(html):
    """(start, end) of the marked header block, or None if the markers are missing or repeated."""
    if html.count(START) != 1 or html.count(END) != 1: return None
    a = html.index(START); b = html.index(END) + len(END)
    return (a, b) if a < b else None


def check(base, rel, partial=None):
    """None if the page's header matches the master; otherwise a short reason."""
    html = open(os.path.join(base, rel), encoding='utf-8', errors='surrogateescape').read()
    span = find_block(html)
    if not span: return 'header markers missing or repeated'
    if norm(html[span[0]:span[1]]) != norm(START + render(rel, partial) + END): return 'header differs from partials/header.html'
    rest = html[:span[0]] + html[span[1]:]
    for pat, what in ((r'<header\b', 'a second <header>'), (r'class="pushy\b', 'a second phone menu'),
                      (r'class="site-overlay', 'a second menu overlay'), (r'class="simple-header', 'a simple header')):
        if re.search(pat, rest): return what + ' outside the site header'
    return None
