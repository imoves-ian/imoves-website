#!/usr/bin/env python3
"""Staging gate: list every [placeholder] left on Playground pages.

    python3 playground/check-placeholders.py [page-folder ...]

With no arguments it checks every page under playground/site. Exits with 1 if any placeholder is
found, so a page cannot move to staging (main) while it has one. Counts the visible <mark class="ph">
markers and any bare [bracketed] text in the page body.
"""
import glob, os, re, sys

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')
dirs = sys.argv[1:] or [os.path.dirname(p) for p in glob.glob(os.path.join(SITE, '**', 'index.html'), recursive=True)]
found = 0
for d in sorted(dirs):
    page = os.path.join(d, 'index.html') if not d.endswith('.html') else d
    s = open(page, encoding='utf-8').read()
    body = re.sub(r'<(script|style)\b.*?</\1>', '', s.split('<body', 1)[-1], flags=re.S)
    text = re.sub(r'<[^>]+>', ' ', body)
    hits = sorted(set(re.findall(r'\[[^\[\]]{2,200}\]', text)))
    if hits:
        found += len(hits)
        print(f'{os.path.relpath(page, SITE)}: {len(hits)}')
        for h in hits:
            print('   ', h)
print(f'{found} placeholder(s)' if found else 'no placeholders')
sys.exit(1 if found else 0)
