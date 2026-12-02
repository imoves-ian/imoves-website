"""A small text format for the legal pages, so the wording can be read and edited as text.

Blocks are separated by a blank line:
  ### Heading           -> h3
  - item               -> bulleted list (one item per line)
  | a | b |            -> table; the first row is the header row
  anything else        -> paragraph
Inline: **bold**, {link text>>https://address}, and [anything in square brackets] shows as a
highlighted placeholder (it blocks staging until it is resolved).
"""
import re
from shared import ph

LINK = re.compile(r'\{([^{}]+?)&gt;&gt;([^{}]+)\}')   # applied after escaping
BOLD = re.compile(r'\*\*(.+?)\*\*')

def inline(text):
    out = ph(text)
    out = BOLD.sub(r'<strong>\1</strong>', out)
    def link(m):
        label, href = m.group(1), m.group(2).strip()
        ext = href.startswith('http') and 'imoves.com' not in href.split('/')[2]
        rel = ' rel="noreferrer"' if ext else ''
        return f'<a href="{href}"{rel}>{label}</a>'
    return LINK.sub(link, out)

def md(text):
    html = []
    for block in [b.strip('\n') for b in re.split(r'\n\s*\n', text.strip('\n')) if b.strip()]:
        lines = [l.strip() for l in block.split('\n')]
        if lines[0].startswith('### '):
            html.append(f'<h3>{inline(lines[0][4:])}</h3>')
            lines = lines[1:]
            if not lines:
                continue
        if all(l.startswith('- ') for l in lines):
            html.append('<ul>' + ''.join(f'<li>{inline(l[2:])}</li>' for l in lines) + '</ul>')
        elif all(l.startswith('|') for l in lines):
            rows = [[c.strip() for c in l.strip('|').split('|')] for l in lines]
            head = ''.join(f'<th scope="col">{inline(c)}</th>' for c in rows[0])
            body = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
            html.append(f'<div class="legal-table"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        else:
            html.append(f'<p>{inline(" ".join(lines))}</p>')
    return ''.join(html)
