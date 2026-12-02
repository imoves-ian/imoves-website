#!/usr/bin/env python3
"""Checks every Playground page before a push. Run: python3 playground/check.py

Fails (exit 1) on problems that must never reach a page:
  - an image without an alt attribute
  - a page without exactly one h1, or a heading that skips a level (h2 straight to h4)
  - two elements with the same id on a page
  - a generated page whose header differs from the shared header (one header on every page)
  - a generated page that has been edited by hand (it differs from what its script builds)
Reports, without failing, the [placeholders] still open per page. No page may go to staging while
it has one; set STAGING=1 to make placeholders fail too.
"""
import collections, glob, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, 'site')
sys.path.insert(0, HERE)
import shared as S  # noqa: E402

# Pages that are not built from shared.py (older experiments kept for reference): skip the header check.
OWN_HEADER = {'active-advent', 'active-advent-snowmen', 'homepage'}
PH = re.compile(r'<mark class="ph">\[([^\]]+)\]</mark>')

errors, placeholders = [], collections.Counter()
header = S.header()
for path in sorted(glob.glob(os.path.join(SITE, '**', '*.html'), recursive=True)):
    rel = os.path.relpath(path, SITE)
    if rel.startswith(('default/', 'video/', 'files/')):
        continue
    top = rel.split('/')[0]
    h = open(path, encoding='utf-8').read()
    for img in re.findall(r'<img\b[^>]*>', h):
        if not re.search(r'\salt=', img):
            errors.append(f'{rel}: image without alt: {img[:90]}')
    heads = [int(x) for x in re.findall(r'<h([1-6])\b', h)]
    if rel not in ('404.html', 'components/index.html') and heads.count(1) != 1:   # /components/ shows example headings
        errors.append(f'{rel}: {heads.count(1)} h1 headings (needs exactly one)')
    for a, b in zip(heads, heads[1:]):
        if b - a > 1:
            errors.append(f'{rel}: heading skips from h{a} to h{b}')
            break
    dup = [k for k, v in collections.Counter(re.findall(r'\sid="([^"]+)"', h)).items() if v > 1]
    if dup:
        errors.append(f'{rel}: duplicate ids {dup[:5]}')
    if top not in OWN_HEADER and 'class="site-header"' in h and header not in h:
        errors.append(f'{rel}: header differs from shared.header() (rebuild with make-all.py)')
    for p in PH.findall(h):
        placeholders[rel] += 1
    if 'class="legal-draft"' in h:   # the "draft, not in force" notice on the legal pages blocks staging too
        placeholders[rel] += 1

# Hand edits: rebuild into the working tree and see whether git reports any generated page changed.
before = subprocess.run(['git', 'status', '--porcelain', '--', SITE], capture_output=True, text=True, cwd=HERE).stdout
subprocess.run([sys.executable, os.path.join(HERE, 'make-all.py')], cwd=HERE, capture_output=True)
after = subprocess.run(['git', 'status', '--porcelain', '--', SITE], capture_output=True, text=True, cwd=HERE).stdout
if after != before:
    changed = sorted(set(after.splitlines()) - set(before.splitlines()))
    errors.append('generated pages differ from their scripts (hand-edited, or not rebuilt before committing): '
                  + ', '.join(c[3:] for c in changed[:8]))

# Colours: Ian wants the site to stay close to the brand colours (2 Dec 2026). Every colour in the
# Playground's stylesheets must be one of the tokens in shared.css's :root (brand colours, 25% tints
# and the few agreed extras), or white. Shadows in rgba() are fine. A new colour means a new token,
# agreed with Ian and recorded in docs/DECISIONS.md.
css_shared = open(os.path.join(SITE, 'shared', 'shared.css'), encoding='utf-8').read()
root = re.search(r'^:root\{.*?^\}', css_shared, flags=re.M | re.S).group(0)
allowed = {c.lower() for c in re.findall(r'#[0-9A-Fa-f]{6}\b', root)} | {'#fff', '#ffffff'}
for path in sorted(glob.glob(os.path.join(SITE, '*', '*.css'))):
    rel = os.path.relpath(path, SITE)
    if rel.split('/')[0] in ('default', 'video') or rel.split('/')[0] in OWN_HEADER:
        continue
    text = open(path, encoding='utf-8').read()
    if rel == 'shared/shared.css':
        text = text.replace(root, '')
    off = sorted({c.lower() for c in re.findall(r'#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b', text)} - allowed)
    if off:
        errors.append(f'{rel}: colours that are not brand tokens: {", ".join(off)} (use a var(--token) from shared.css)')

print(f'Open placeholders: {sum(placeholders.values())}')
for rel, n in sorted(placeholders.items()):
    print(f'  {n:3}  {rel}')
if os.environ.get('STAGING') and placeholders:
    errors.append('placeholders remain, so these pages cannot go to staging')
if errors:
    print('\nProblems:')
    for e in errors:
        print('  - ' + e)
    sys.exit(1)
print('\nAll checks passed.')
