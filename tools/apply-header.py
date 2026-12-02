#!/usr/bin/env python3
"""Write partials/header.html into every published page (v0.36).

Any change to the header, the menu or the monthly logo is an edit to partials/header.html followed
by a run of this script. It replaces each page's phone menu, menu overlay and desktop header (the
marked block, or on a page not yet converted, whatever header form it has) with the master copy,
with {{ROOT}} filled in for the page's folder depth. Nothing else on the page changes.

Usage: python3 tools/apply-header.py          (writes the pages)
       python3 tools/apply-header.py --check  (reports, changes nothing; exit 1 if any page differs)
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from header import ROOT, START, END, published_pages, render, find_block, check


def balanced_end(s, start, tag):
    depth = 0
    for m in re.compile(r'<(/?)%s\b[^>]*>' % tag).finditer(s, start):
        depth += -1 if m.group(1) else 1
        if depth == 0: return m.end()
    raise ValueError('unbalanced <%s>' % tag)


def legacy_span(s):
    """Locate an unconverted header: phone menu, optional overlay, then <header> or simple header."""
    if s.count('<nav class="pushy') != 1: raise ValueError('expected one phone menu')
    a = s.index('<nav class="pushy'); e = balanced_end(s, a, 'nav')
    m = re.compile(r'\s*(<(div|h1) class="site-overlay"></\2>)?\s*').match(s, e); k = m.end()
    if s.startswith('<header', k): return a, balanced_end(s, k, 'header')
    if s.startswith('<div class="simple-header', k): return a, balanced_end(s, k, 'div')
    raise ValueError('no header after the phone menu')


def main():
    check_only = '--check' in sys.argv
    changed, problems, pages = [], [], published_pages()
    for rel in pages:
        path = os.path.join(ROOT, rel)
        s = open(path, encoding='utf-8', errors='surrogateescape').read()
        try:
            span = find_block(s) or legacy_span(s)
        except ValueError as e:
            problems.append(f'{rel}: {e}'); continue
        new = s[:span[0]] + START + render(rel) + END + s[span[1]:]
        if new != s:
            changed.append(rel)
            if not check_only:
                open(path, 'w', encoding='utf-8', errors='surrogateescape').write(new)
    if not check_only:
        problems += [f'{rel}: {r}' for rel in pages if (r := check(ROOT, rel))]
    print(f'{len(pages)} pages, {len(changed)} {"differ" if check_only else "updated"}')
    for p in problems: print('PROBLEM', p)
    if check_only and changed:
        for rel in changed: print('DIFFERS', rel)
    sys.exit(1 if problems or (check_only and changed) else 0)


if __name__ == '__main__':
    main()
