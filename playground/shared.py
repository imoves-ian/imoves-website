#!/usr/bin/env python3
"""imoves shared components for the rebuilt pages (Playground, P0.12).

Import this from a page builder:

    import shared as S
    html = S.page(title=..., description=..., body=S.band('blue25', ...) + S.faq([...]))

Built from "Build handover: shared components" (30 Nov 2026). Styles and behaviour live in
site/shared/shared.css and site/shared/shared.js; the member-benefit wording lives in
member-benefits.json (one place to change or switch it off). Text in [square brackets] is a
placeholder: ph() shows it with a dashed outline, and check-placeholders.py lists them, because no
page may move to staging while it has one.
"""
import hashlib, html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SHARED = '/shared/'           # where site/shared is served
esc = html.escape

# Search engines: the Playground is never indexed. At the staging step this becomes 'index, follow'
# for real pages (one change here), once the SEO Manager has signed the pages off.
ROBOTS = 'noindex, nofollow'

# --- links ------------------------------------------------------------------------------------
LOGIN = 'https://platform.imoves.com/login'
TRIAL = 'https://platform.imoves.com/sign-up'
DEMO = 'https://api.leadconnectorhq.com/widget/bookings/imogen-bp'
PRICING = '/pricing/'

# Header navigation, per the shared-components handover section 3. Targets are today's pages until
# the agreed navigation document says otherwise (see the review notes on /components/).
TOPBAR = [('Knowledge Hub', '/teacher-knowledge-hub/'), ('Resource Hub', '/resource-hub/'), ('Help and support', '/help/')]
OFFER = [('Active Blasts', '/active-blasts/'), ('Active Learning', '/active-learning/'), ('Dance', '/dance/'),
         ('PE', '/primary-pe/'), ('Active School', '/active-school/')]
NAV = [('What we offer', OFFER), ('Teacher training', '/cpd-for-primary-school-teachers/'),
       ('Working across schools', '/mats/'), ('Pricing', PRICING), ('About us', '/about-us/')]
def _monthly_logo():
    """The month's white header logo, read from partials/header.html (the one place it is set; see
    "Monthly header logo" in CLAUDE.md) and copied into site/shared/img/logo/. Returns (file, alt, width)
    for a 42px-high logo."""
    import shutil
    part = open(os.path.join(HERE, '..', 'partials', 'header.html'), encoding='utf-8').read()
    m = re.search(r'<img[^>]*src="\{\{ROOT\}\}([^"]*logo[^"]*)"[^>]*>', part)
    tag = m.group(0)
    w = int(re.search(r'width="(\d+)"', tag).group(1)); h = int(re.search(r'height="(\d+)"', tag).group(1))
    src = os.path.join(HERE, '..', m.group(1)); name = os.path.basename(src)
    dest_dir = os.path.join(HERE, 'site', 'shared', 'img', 'logo'); os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, name)
    if not os.path.exists(dest) or open(dest, 'rb').read() != open(src, 'rb').read():
        shutil.copyfile(src, dest)
    alt = re.search(r'alt="([^"]*)"', tag).group(1)
    return ('logo/' + name, alt, round(w * 42 / h))

LOGO = _monthly_logo()   # the monthly white header logo, from partials/header.html

# --- product facts (content/facts.json): change a fact once, rebuild every page ----------------
F = json.load(open(os.path.join(HERE, 'content', 'facts.json'), encoding='utf-8'))
COUNT = F['counts']

def trial_url(package):
    """The platform sign-up link that starts the trial of one package (the live pages' nid codes)."""
    return f'{TRIAL}?nid={F["packages"][package]["trial_nid"]}'

def afpe_badge(src=None):
    """The afPE badge image (white version, for purple and coloured backgrounds)."""
    a = F['afpe']
    return (f'<img class="afpe-logo" src="{esc(src or a["badge_white"])}" alt="{esc(a["badge_alt"])}" '
            f'width="142" height="100">')

def afpe_line():
    a = F['afpe']
    return f'<p><strong>{esc(a["title"])}</strong><span>{esc(a["caption"])}</span></p>'

def subscription_cards(current, featured, variant='lift', tags=None, override=None, order=('blasts', 'learning', 'school')):
    """The "Which subscription is right for you?" cards (shared by every product page).
    current: the package whose page this is (its card links to that package's free trial).
    featured: the package whose card is highlighted. variant: 'lift' (featured card raised on pale
    purple, as Active Learning) or 'tagged' (thick borders with a tag above each name, as Active
    Blasts); tags: {package: tag text}, for 'tagged'. override: {package: {'best':..., 'bullets':[...]}}
    for page-specific wording (avoid: Ian wants the cards the same on every page)."""
    tags, override = tags or {}, override or {}
    out = []
    for k in order:
        p, card = F['packages'][k], dict(F['subscription_cards'][k], **override.get(k, {}))
        link, href = (('Start a free trial', trial_url(k)) if k == current else (f'Explore {p["name"]}', p['page']))
        tag = f'<span class="ctag">{esc(tags[k])}</span>' if k in tags else ''
        out.append(f'<div class="cmp-card{" featured" if k == featured else ""}">{tag}'
                   f'<p class="cname"><span class="dot c-{p["colour"]}" aria-hidden="true"></span><strong>{esc(p["name"])}</strong></p>'
                   f'<p class="best">{esc(card["best"])}</p><ul>{"".join(f"<li>{esc(i.format(**COUNT))}</li>" for i in card["bullets"])}</ul>'
                   f'<a href="{href}">{esc(link)}</a></div>')
    return f'<div class="cmp cmp--{variant}">{"".join(out)}</div>'

# --- 10. placeholders -------------------------------------------------------------------------
PH = re.compile(r'\[[^\[\]<>]+\]')

def ph(text):
    """Escape text and show every [placeholder] in it visibly."""
    return PH.sub(lambda m: f'<mark class="ph">{m.group(0)}</mark>', esc(text, quote=False))

# --- 4. buttons ---------------------------------------------------------------------------------
def btn_trial(label='Start your free 28-day trial', href=TRIAL):
    return f'<a class="btn btn-primary" href="{esc(href)}">{esc(label)}</a>'

def btn_demo(label='Book a demo', href=DEMO, on_dark=False):
    return f'<a class="btn btn-secondary{" on-dark" if on_dark else ""}" href="{esc(href)}">{esc(label)}</a>'

def btn_row(*buttons):
    return '<div class="btn-row">' + ''.join(buttons) + '</div>'

# --- 2. coloured section with brush edges --------------------------------------------------------
BANDS = ('purple', 'lilac', 'peach', 'blue25', 'pink25', 'red25', 'white')

def band(colour, inner, cls='', id=None, label=None):
    assert colour in BANDS, f'no brush edges for {colour}'
    attrs = f' id="{id}"' if id else ''
    attrs += f' aria-label="{esc(label)}"' if label else ''
    return f'<section class="band band--{colour} {cls}"{attrs}><div class="wrap">{inner}</div></section>'

# --- 5. circles, stickers, photos --------------------------------------------------------------
CIRCLES = ('purple', 'red', 'pink', 'orange', 'blue', 'green')

def num(n, colour='purple', large=False):
    assert colour in CIRCLES
    return f'<span class="brush-num c-{colour}{" lg" if large else ""}">{esc(str(n))}</span>'

def sticker(big, small='', colour='pink', tilt=-2):
    assert -2 <= tilt <= 2
    s = f'<small>{esc(small)}</small>' if small else ''
    return f'<span class="sticker c-{colour}" style="--tilt:{tilt}deg">{esc(big)}{s}</span>'

def tilt_photo(src, alt, tilt=1.5, width=None, height=None):
    assert -2 <= tilt <= 2
    wh = f' width="{width}" height="{height}"' if width else ''
    return f'<img class="tilt-photo" style="--tilt:{tilt}deg" src="{esc(src)}" alt="{esc(alt)}"{wh} loading="lazy">'

# --- 6. video ------------------------------------------------------------------------------------
def video(uid, title, thumb_jpg, thumb_webp=None, pink=False, colour='purple', tag=''):
    """The site's Cloudflare Stream player (video/cf-player.js) with the painted play button.
    The aria-label names the video. colour: the painted circle (dark triangle on pink and orange)."""
    if pink:
        colour = 'pink'
    assert colour in CIRCLES
    src = f'<source srcset="{esc(thumb_webp)}" type="image/webp">' if thumb_webp else ''
    t = f'<span class="clip-tag">{esc(tag)}</span>' if tag else ''
    return (f'<div class="cf-video cf-video--brush c-{colour}" data-uid="{esc(uid)}" data-title="{esc(title)}">'
            f'<button type="button" class="cf-video-thumb" aria-label="Play video: {esc(title)}">'
            f'<picture>{src}<img src="{esc(thumb_jpg)}" alt="" width="1280" height="720" loading="lazy"></picture>'
            f'{t}<span class="cf-video-play" aria-hidden="true"></span></button></div>')

# --- 7. FAQ accordion ---------------------------------------------------------------------------
_faq_n = [0]

def faq(items, heading=None):
    """items: list of (question, answer_html). The first starts open. Answers are HTML, so pass text
    through ph() first."""
    out = [f'<h2>{esc(heading)}</h2>'] if heading else []
    out.append('<div class="faq">')
    for i, (q, a) in enumerate(items):
        _faq_n[0] += 1
        n = _faq_n[0]
        open_ = i == 0
        out.append(f'<div class="faq-item"><h3><button type="button" class="faq-q" id="faq-q{n}" aria-expanded="{str(open_).lower()}" '
                   f'aria-controls="faq-a{n}">{ph(q)}</button></h3>'
                   f'<div class="faq-a" id="faq-a{n}" role="region" aria-labelledby="faq-q{n}"{"" if open_ else " hidden"}>{a}</div></div>')
    out.append('</div>')
    return ''.join(out)

def cost_faq():
    """The cost question every product page carries: points to /pricing, ends with the member benefit."""
    a = (f'<p>Prices depend on your school type and are listed on our pricing page. <a href="{PRICING}">See prices</a></p>'
         + (f'<p>{member_faq_sentence()}</p>' if MB['enabled'] else ''))
    return ('How much does it cost?', a)

# --- 8. testimonials ----------------------------------------------------------------------------
def testimonials(video_card, quotes):
    """video_card: (uid, title, thumb_jpg, thumb_webp, caption) or None.
    quotes: list of (quote, name, role). Consent is held for all (Ian, 26 Nov 2026), so no
    permission notes; quote wording still to come stays a [placeholder]."""
    colours = ['var(--pink)', 'var(--orange)', 'var(--blue)', 'var(--green)']
    v = ''
    if video_card:
        uid, title, jpg, webp, cap = video_card
        cap_ = f'<figcaption>{ph(cap)}</figcaption>' if cap else ''
        v = f'<figure class="t-video">{video(uid, title, jpg, webp)}{cap_}</figure>'
    q = ''.join(f'<figure class="t-quote" style="--q:{colours[i % 4]}"><blockquote><p>{ph(text)}</p></blockquote>'
                f'<figcaption>{ph(name)}<span>{ph(role)}</span></figcaption></figure>'
                for i, (text, name, role) in enumerate(quotes))
    return f'<div class="testimonials">{v}<div class="t-quotes">{q}</div></div>'

# --- 11. final call-to-action band and phone trial bar (P0.55, first used on Active School) -------------
def final_band(heading, line, buttons, visual='', label=None, note='', id=None):
    """The purple band at the foot of a product page that runs straight into the footer: heading, one
    line, the buttons (the first carries id="final-cta", which the phone trial bar watches), an optional
    note under the buttons (HTML; the homepage's "Not ready yet?" line) and an optional picture on the
    right (pass the HTML). Styles: .final-band in shared.css. Active School and the homepage use it; the
    older pages still build their own and move to this one when they are next changed."""
    vis = f'<div class="fb-visual">{visual}</div>' if visual else ''
    nt = f'<p class="fb-note">{note}</p>' if note else ''
    return band('purple', f'<div class="fb-grid"><div class="fb-copy"><h2>{esc(heading)}</h2><p class="fb-line">{ph(line)}</p>'
                f'<div class="btn-row" id="final-cta">{"".join(buttons)}</div>{nt}</div>{vis}</div>',
                cls='final-band into-footer', label=label or heading, id=id)

def trial_bar(name, href, button=None):
    """Phone only: a slim trial bar at the foot of the screen once the element with id="hero-cta" has
    scrolled away; hidden while a video plays and from the final band (id="final-cta") down. Behaviour
    in shared.js, styles in shared.css (.trial-bar).
    button: a page whose main action is not the trial (Working Across Schools, P0.58) passes its own
    label; the bar then shows that one full-width button and no trial line. Without it, the bar is the
    trial bar exactly as before."""
    if button:
        return (f'<div class="trial-bar trial-bar--action" id="trial-bar" hidden>'
                f'<a class="btn btn-primary" href="{esc(href)}">{esc(button)}</a></div>')
    return (f'<div class="trial-bar" id="trial-bar" hidden><span><strong>{esc(name)}</strong> Free for 28 days</span>'
            f'<a class="btn btn-primary" href="{esc(href)}">Start free trial</a></div>')

# --- 9. member benefits (Davies Sports) ---------------------------------------------------------
MB = json.load(open(os.path.join(HERE, 'member-benefits.json'), encoding='utf-8'))

def _mb_attrs():
    return f' data-member-benefit data-expires="{esc(MB["expires"])}"' if MB.get('expires') else ' data-member-benefit'

def member_faq_sentence():
    link = f'<a href="{esc(MB["link"])}">{esc(MB["partner_name"])}</a>'
    return ph(MB['faq_sentence']).replace('{partner_link}', link)

def member_shop_link(shop='packs'):
    """The secondary link to a Davies Sports product page (P0.62): 'pe' (Primary PE), 'dance' (Dance) or
    'packs' (every other page), from shop_links in member-benefits.json. Opens in a new tab."""
    l = MB.get('shop_links', {}).get(shop)
    if not l:
        return ''
    return (f'<a class="mb-shop" href="{esc(l["url"])}" target="_blank" rel="noopener">{esc(l["text"])}'
            f'<span class="sr-only"> (opens in a new tab)</span></a>')

def member_benefits(shop='packs'):
    """The member-benefits section (one layout for every page since P0.44), as the V4 product-page boards: text on the
    left; the photo card with the painted discount circle and the partner card on the right. On phones:
    offer card, photo, then the text. Wording from member-benefits.json. Placed after the testimonials and
    before the FAQs on the product pages; on the homepage after the testimonials, before "More from imoves".
    Never shows a discount code; never ties the discount to the free trial."""
    if not MB['enabled']:
        return ''
    shimg = '/shared/img/'
    cols = ['orange', 'pink', 'purple']
    savings = ''.join(f'<li class="c-{cols[i % 3]}"><span>Spend {esc(s["spend"])}</span><strong><span class="sv">Save </span>{esc(s["save"])}</strong></li>'
                      for i, s in enumerate(MB['savings']))
    offer = MB.get('offer_card') or re.sub(r'^\s*' + re.escape(MB['discount']) + r'\s+off\s+', '', MB['offer_line'])
    disc = (f'<span class="mb-disc" aria-hidden="true">{esc(MB["discount"])}<small>off</small></span>')
    card = (f'<div class="mb-offer">{disc}<p><span>{ph(offer)}</span><img src="{shimg}{esc(MB["partner_logo"])}" '
            f'alt="{esc(MB["partner_logo_alt"])}" width="640" height="276" loading="lazy"></p></div>')
    return (f'<section class="band band--blue25 member-benefits mb-v4"{_mb_attrs()} aria-labelledby="benefit-h"><div class="wrap"><div class="mb-grid">'
            f'<div class="mb-text"><p class="eyebrow">{ph(MB["eyebrow"])}</p><h2 id="benefit-h">{ph(MB["headline"])}</h2>'
            f'<p class="mb-copy">{ph(MB["copy"])}</p><h3>{ph(MB["savings_heading"])}</h3><ul class="savings">{savings}</ul>'
            f'<p class="closing">{ph(MB["closing_line"])}</p>'
            f'<p class="mb-foot"><a href="{esc(MB["link"])}">{esc(MB["link_text"])}</a> {member_shop_link(shop)} '
            f'<span class="terms">{ph(MB["eligibility"])} {ph(MB["terms"])} {ph(MB.get("expiry_note", ""))}</span></p></div>'
            f'<div class="mb-visual"><div class="mb-photo"><img src="{shimg}{esc(MB["image"])}" alt="{esc(MB["image_alt"])}" width="800" height="502" loading="lazy"></div>'
            f'{card}</div></div></div></section>')

def member_pricing_line(full=False):
    """Pricing page (v3): the "Plus 15% off ..." line on a package card. full: the longer offer line
    (the Active School card); otherwise the short one (the other four cards)."""
    if not MB['enabled']:
        return ''
    return f'<p class="mb-line"{_mb_attrs()}><span class="mb-dot" aria-hidden="true"></span>Plus {ph(MB["offer_line" if full else "offer_short"])}</p>'

def member_pricing_strip():
    """Pricing page (v3): the Davies Sports strip under the package cards."""
    if not MB['enabled']:
        return ''
    s = MB['pricing_strip']
    return (f'<div class="mb-strip"{_mb_attrs()}><img src="/shared/img/{esc(MB["partner_logo"])}" alt="{esc(MB["partner_logo_alt"])}" width="640" height="276" loading="lazy">'
            f'<p><strong>Every subscription includes {ph(MB["offer_line"])}</strong>'
            f'<span>{ph(s["copy"])} <a href="{esc(MB["link"])}">{esc(s["link_text"])}</a> {member_shop_link("packs")}</span>'
            f'<small>{ph(s["small_print"])} {ph(MB.get("expiry_note", ""))}</small></p></div>')

def member_table_row(n_products):
    """Pricing page: the row in the comparison table (included with every package)."""
    if not MB['enabled']:
        return ''
    return (f'<tr{_mb_attrs()}><td>{ph(MB["offer_line"])}</td>'
            + '<td class="y" aria-label="Included">✓</td>' * n_products + '</tr>')

# --- 3. header and footer -----------------------------------------------------------------------
CHEV = '<svg viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M5.3 7.3a1 1 0 0 1 1.4 0L10 10.6l3.3-3.3a1 1 0 1 1 1.4 1.4l-4 4a1 1 0 0 1-1.4 0l-4-4a1 1 0 0 1 0-1.4z"/></svg>'
BURGER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'

def header(logo=LOGO):
    top = '<div class="topbar"><ul>' + ''.join(f'<li><a href="{h}">{esc(t)}</a></li>' for t, h in TOPBAR) + '</ul></div>'
    items, mob = [], []
    for label, target in NAV:
        if isinstance(target, list):
            sub = ''.join(f'<li><a href="{h}">{esc(t)}</a></li>' for t, h in target)
            items.append(f'<li><button type="button" data-toggle="sub" aria-expanded="false" aria-controls="nav-offer">{esc(label)}{CHEV}</button>'
                         f'<ul class="sub" id="nav-offer">{sub}</ul></li>')
            mob.append(f'<li><span class="group-label">{esc(label)}</span><ul class="sub group">{sub}</ul></li>')
        else:
            items.append(f'<li><a href="{target}">{esc(label)}</a></li>')
            mob.append(f'<li><a href="{target}">{esc(label)}</a></li>')
    hub = ''.join(f'<li class="hub"><a href="{h}">{esc(t)}</a></li>' for t, h in TOPBAR)
    src, alt, w = logo
    return (top + '<header class="site-header"><div class="bar">'
            f'<a class="logo" href="/"><img src="{SHARED}img/{esc(src)}" alt="{esc(alt)}" width="{w}" height="42"></a>'
            f'<nav aria-label="Main"><ul class="menu">{"".join(items)}</ul></nav>'
            f'<div class="actions"><a class="login" href="{LOGIN}">Log in</a>'
            f'<a class="btn btn-white" href="{TRIAL}">Start free trial</a>'
            f'<button type="button" class="menu-toggle" data-toggle="panel" aria-expanded="false" aria-controls="mobile-menu">{BURGER}<span>Menu</span></button></div></div>'
            f'<nav class="mobile-panel" id="mobile-menu" aria-label="Main" hidden><ul>{"".join(mob)}{hub}</ul>'
            f'<a class="btn btn-primary" href="{TRIAL}">Start your free 28-day trial</a></nav></header>')

def footer(joined=False):
    """The current live footer (Ian: keep it for now), copied from the live homepage on main, with the
    same links and wording; only the styling classes are new."""
    path = os.path.join(HERE, 'live-footer.html')
    html_ = open(path, encoding='utf-8').read()
    return html_.replace('class="site-footer"', 'class="site-footer joined"', 1) if joined else html_

def bust(url):
    """Add a content stamp to a site file's address (/shared/shared.css?v=1a2b3c4d), so browsers and
    Cloudflare fetch the new copy as soon as the file changes."""
    path = os.path.join(HERE, 'site', url.lstrip('/'))
    return f'{url}?v={hashlib.sha1(open(path, "rb").read()).hexdigest()[:8]}' if os.path.exists(path) else url

# --- page shell ---------------------------------------------------------------------------------
def page(title, description, body, canonical=None, extra_head='', logo=LOGO, footer_joined=False, extra_end=''):
    """A whole page. Title, description and canonical are passed through unchanged: keep today's
    values (SEO Manager sign-off needed for any change). Playground pages stay noindex."""
    can = f'<link rel="canonical" href="{esc(canonical)}">' if canonical else ''
    return ('<!doctype html><html lang="en-GB"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<meta name="robots" content="{ROBOTS}">'
            f'<title>{esc(title)}</title><meta name="description" content="{esc(description)}">{can}'
            '<link rel="icon" href="/favicon.png">'
            f'<link rel="preload" href="{SHARED}fonts/BalooPrimary-Regular.woff" as="font" type="font/woff" crossorigin>'
            f'<link rel="stylesheet" href="{bust(SHARED + "shared.css")}"><link rel="stylesheet" href="{bust("/video/cf-player.css")}">'
            f'{extra_head}</head><body>'
            '<a class="sr-only" href="#main">Skip to content</a>'
            f'{header(logo)}<main id="main">{body}</main>{footer(footer_joined)}{extra_end}'
            f'<script src="{bust("/video/cf-player.js")}" defer></script><script src="{bust(SHARED + "shared.js")}" defer></script>'
            '</body></html>\n')



# --- legal documents (Privacy Policy, Terms and Conditions) ---------------------------------------
def legal_doc(title, meta, sections, intro='', summary='', draft=''):
    """A plain legal information page: title, revision line, optional Playground draft notice,
    a contents list linking to numbered sections, and the sections themselves.
    sections: list of (id, heading, body_html); numbers are added here, so the contents and the
    headings always agree. Styles: .legal in shared.css."""
    # A section whose heading starts "Schedule" is not numbered (it carries its own name).
    num, n = [], 0
    for sid, h, _ in sections:
        if h.startswith('Schedule'):
            num.append('')
        else:
            n += 1
            num.append(f'<span class="n">{n}.</span>')
    toc = ''.join(f'<li><a href="#{sid}">{k}<span>{esc(h)}</span></a></li>'
                  for k, (sid, h, _) in zip(num, sections))
    secs = ''.join(f'<section id="{sid}" aria-labelledby="{sid}-h"><h2 id="{sid}-h">{k}'
                   f'<span>{esc(h)}</span></h2>{body}<p class="legal-top"><a href="#contents">Back to contents</a></p></section>'
                   for k, (sid, h, body) in zip(num, sections))
    d = f'<div class="legal-draft" role="note">{draft}</div>' if draft else ''
    return ('<div class="wrap legal"><div class="legal-head">'
            f'<h1>{esc(title)}</h1><p class="legal-meta">{meta}</p></div>{d}'
            '<div class="legal-layout"><nav class="legal-toc" aria-label="Contents" id="contents">'
            f'<details open><summary>Contents{CHEV}</summary><ol>{toc}</ol></details></nav>'
            f'<div class="legal-body">{intro}{summary}{secs}</div></div></div>'
            # contents start closed on phones, where the list would push the text a long way down
            '<script>(function(){var d=document.querySelector(".legal-toc details");'
            'if(d&&window.matchMedia("(max-width:900px)").matches)d.open=false;})();</script>')

member_benefits_v4 = member_benefits   # the name used by pages built before P0.44
