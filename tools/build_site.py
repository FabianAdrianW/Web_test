#!/usr/bin/env python3
"""Generator strony Perfekcyjna Czystość: PL / UA / EN z design/copy.json, brand/brandbook.config.json, brand/images.json.
Użycie: python3 tools/build_site.py  (z katalogu repo). Wynik w site/."""
import json, html, os, shutil
from pathlib import Path

R = Path(__file__).resolve().parent.parent
SITE = R / 'site'
C = json.loads((R / 'design/copy.json').read_text())
B = json.loads((R / 'brand/brandbook.config.json').read_text())
IMG = {i['slot']: i for i in json.loads((R / 'brand/images.json').read_text())}
BASE = os.environ.get('SITE_BASE', 'https://fabianadrianw.github.io/Web_test/')
TOK = B['tokens']['color']
TEL = B['contact']['phone_href']
TEL_TXT = '577 313 847'
MAIL = B['contact']['email']
OFFER = B['offer']
MAPS = 'https://www.google.com/maps/search/?api=1&query=Perfekcyjna+Czysto%C5%9B%C4%87+Ole%C5%9Bnica'
FB = 'https://www.facebook.com/profile.php?id=61564933724421'
e = html.escape

ROOF = '<svg class="roof" viewBox="0 0 60 20" aria-hidden="true"{a}><path pathLength="1" d="M2 18 30 3l28 15" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def roof(attrs=''): return ROOF.format(a=attrs)
STAR = '<svg viewBox="0 0 20 20" aria-hidden="true"><path fill="currentColor" d="M10 1.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L10 14.8l-5.2 2.8 1-5.8L1.5 7.7l5.9-.8z"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h3l1.5 4-2 1.2a11 11 0 0 0 5.3 5.3l1.2-2 4 1.5v3a2 2 0 0 1-2.2 2A16 16 0 0 1 3 6.2 2 2 0 0 1 5 4z"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
XICON = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>'
ICON = {k: (R / f'brand/icons/{k}.svg').read_text().strip() for k in ['punktualnosc', 'sprzet', 'jezyki', 'detal', 'dom', 'zaufanie', 'termin']}

def picture(slot, pre, sizes, cls='', eager=False, alt=None):
    i = IMG[slot]; ws = i['widths']; src = pre + i['src']
    a = e(alt if alt is not None else i['alt'])
    big = ws[-1]; mid = 1600 if 1600 in ws else ws[-1]
    h = round(i['h'] * mid / i['w'])
    def ss(fmt): return ', '.join(f'{src}-{w}.{fmt} {w}w' for w in ws)
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return (f'<picture{(" class=" + chr(34) + cls + chr(34)) if cls else ""}>'
            f'<source type="image/avif" srcset="{ss("avif")}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{ss("webp")}" sizes="{sizes}">'
            f'<img src="{src}-{mid}.webp" width="{mid}" height="{h}" alt="{a}" {load} style="object-position:{i["focal"]}"></picture>')

def price_txt(o, t):
    it = t['offer']['items'][o['id']]
    return f"{t['offer']['from']} {o['price']} {it['unit']}" if o['price'] else it['unit']

def head(t, pre, page, title, desc, og_img=True):
    alts = ''.join(f'<link rel="alternate" hreflang="{C[l]["lang"]}" href="{BASE}{C[l]["path"]}{page}">' for l in C)
    alts += f'<link rel="alternate" hreflang="x-default" href="{BASE}{page}">'
    fonts = ''.join(f'<link rel="preload" href="{pre}assets/fonts/{f}" as="font" type="font/woff2" crossorigin>' for f in (['literata-latin-600-normal.woff2', 'onest-latin-400-normal.woff2'] if t['lang'] != 'uk' else ['literata-cyrillic-600-normal.woff2', 'onest-cyrillic-400-normal.woff2']))
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{t['path']}{page}">
{alts}
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{BASE}{t['path']}{page}">
<meta property="og:image" content="{BASE}assets/img/og-image.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="628">
<meta property="og:locale" content="{t['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{TOK['paper']}" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0E1823" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{pre}favicon.ico" sizes="32x32">
<link rel="icon" href="{pre}assets/img/logo-64.png" type="image/png">
<link rel="apple-touch-icon" href="{pre}assets/img/logo-180.png">
<link rel="manifest" href="{pre}manifest.webmanifest">
{fonts}
<link rel="stylesheet" href="{pre}assets/css/tokens.css">
<link rel="stylesheet" href="{pre}assets/css/base.css">
<link rel="stylesheet" href="{pre}assets/css/layout.css">
<link rel="stylesheet" href="{pre}assets/css/components.css">
<link rel="stylesheet" href="{pre}assets/css/motion.css">
<script>document.documentElement.classList.replace('no-js','js')</script>
<script type="module" src="{pre}assets/js/main.js"></script>
'''

def nav(t, pre, page, home):
    n = t['nav']
    anchors = [('oferta', n['oferta']), ('jak', n['jak']), ('onas', n['onas']), ('opinie', n['opinie']), ('faq', n['faq'])]
    hp = '' if home else f'{pre}{t["path"]}'.replace(pre + t['path'], './' if not t['path'] else './')
    link = (lambda a: f'#{a}') if home else (lambda a: f'./#{a}')
    langs = ''.join(f'<a href="{pre}{C[l]["path"]}{page}" hreflang="{C[l]["lang"]}" lang="{C[l]["lang"]}"{" aria-current=" + chr(34) + "true" + chr(34) if l == t["_k"] else ""}><span aria-hidden="true">{C[l]["label"]}</span><span class="sr-only">{C[l]["name"]}</span></a>' for l in C)
    order = f'{"" if not home else ""}zamow.html'
    return f'''<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="nav" data-nav>
 <div class="nav__in">
  <a class="brand" href="./"><img src="{pre}assets/img/logo-64.png" width="40" height="40" alt=""><span>Perfekcyjna Czystość</span></a>
  <nav class="nav__links" aria-label="{e(n['oferta'])}, {e(n['faq'])}">{''.join(f'<a href="{link(a)}">{e(l)}</a>' for a, l in anchors)}<span class="nav__ind" aria-hidden="true"></span></nav>
  <nav class="langs" aria-label="{e(n['lang'])}">{langs}</nav>
  <a class="nav__tel" href="{TEL}">{PHONE}<span>{TEL_TXT}</span></a>
  <a class="btn btn--primary nav__cta" href="{order}">{e(t['cta_main'])}</a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="menu"><span class="burger-box"><span></span><span></span></span><span class="sr-only">{e(n['menu'])}</span></button>
 </div>
</header>
<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="{e(n['menu'])}" inert>
 <button class="menu__close" type="button">{XICON}<span class="sr-only">{e(n['close'])}</span></button>
 <ul>{''.join(f'<li><a href="{link(a)}">{e(l)}</a></li>' for a, l in anchors)}</ul>
 <a class="btn btn--primary" href="{order}" style="background:#F5D24A;color:#14263A">{e(t['cta_main'])}</a>
 <nav class="langs" aria-label="{e(n['lang'])}">{langs}</nav>
 <div class="menu__meta"><a href="{TEL}">{TEL_TXT}</a><a href="mailto:{MAIL}">{MAIL}</a></div>
</div>
'''

def footer(t, pre, home):
    f = t['footer']; n = t['nav']
    link = (lambda a: f'#{a}') if home else (lambda a: f'./#{a}')
    return f'''<footer class="footer">
 <div class="grid">
  <div class="footer__grid">
   <div><a class="brand" href="./"><img src="{pre}assets/img/logo-64.png" width="40" height="40" alt=""><span>Perfekcyjna Czystość</span></a><p class="footer__tag">{e(f['tagline'])}</p></div>
   <div><h2>{e(f['contact'])}</h2><ul><li><a href="{TEL}">{TEL_TXT}</a></li><li><a href="mailto:{MAIL}" style="overflow-wrap:anywhere">{MAIL}</a></li><li><a href="{FB}" rel="noopener">Facebook</a></li><li>{e(f['area'])}</li></ul></div>
   <div><h2>{e(f['nav'])}</h2><ul>{''.join(f'<li><a href="{link(a)}">{e(l)}</a></li>' for a, l in [('oferta', n['oferta']), ('jak', n['jak']), ('opinie', n['opinie']), ('faq', n['faq'])])}</ul></div>
   <div><h2>{e(n['lang'])}</h2><ul>{''.join(f'<li><a href="{pre}{C[l]["path"]}" hreflang="{C[l]["lang"]}" lang="{C[l]["lang"]}">{C[l]["name"]}</a></li>' for l in C)}</ul></div>
  </div>
  <div class="footer__legal"><p>{e(f['legal'])}</p><p>{e(f['photos'])} <a class="link" href="polityka-prywatnosci.html">{e(f['privacy'])}</a></p></div>
 </div>
</footer>
<div class="toast" role="status" aria-live="polite"></div>
'''

def jsonld(t):
    d = {"@context": "https://schema.org", "@type": "LocalBusiness", "additionalType": "https://www.wikidata.org/wiki/Q1185290",
         "name": "Perfekcyjna Czystość", "legalName": B['contact']['legal'], "description": t['meta_desc'],
         "url": BASE + t['path'], "image": BASE + "assets/img/og-image.jpg", "logo": BASE + "assets/img/logo-512.png",
         "telephone": "+48577313847", "email": MAIL, "priceRange": "od 50 zł",
         "address": {"@type": "PostalAddress", "streetAddress": "ul. Ignacego Paderewskiego 4c/5", "addressLocality": "Oleśnica", "postalCode": "56-400", "addressCountry": "PL"},
         "areaServed": {"@type": "City", "name": "Oleśnica"}, "knowsLanguage": ["pl", "uk", "en"], "sameAs": [FB],
         "makesOffer": [{"@type": "Offer", "name": t['offer']['items'][o['id']]['name'], **({"priceSpecification": {"@type": "PriceSpecification", "minPrice": o['price'], "priceCurrency": "PLN"}} if o['price'] else {})} for o in OFFER]}
    return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'

def home(k):
    t = C[k]; t['_k'] = k; pre = '' if not t['path'] else '../'
    h = t['hero']; of = t['offer']; x = t['x']
    tick = '<svg viewBox="0 0 60 20" aria-hidden="true"><path d="M2 18 30 3l28 15" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    hangers = ''
    for i, o in enumerate(OFFER):
        it = of['items'][o['id']]
        pr = f"<small>{e(of['from'])}</small>{o['price']}<small>{e(it['unit'])}</small>" if o['price'] else f"<small>{e(it['unit'])}</small>"
        hangers += f"""<div class="hw"><span class="knob" aria-hidden="true"></span><article class="hanger" aria-labelledby="hg-{o['id']}">
   <h3 id="hg-{o['id']}">{e(it['name'])}</h3><p class="hanger__price">{pr}</p>
   <div class="hanger__img">{picture('offer-' + o['id'], pre, '(min-width:819px) 18rem, 80vw', alt='')}</div>
   <p>{e(it['short'])}</p><ul>{''.join(f'<li>{tick}<span>{e(d)}</span></li>' for d in it['details'][:3])}</ul>
   <button class="btn btn--secondary" type="button" data-offer="{o['id']}" aria-haspopup="dialog" aria-controls="drawer">{e(x['hanger_more'])}<span class="sr-only">: {e(it['name'])}</span></button>
  </article></div>"""
    hangers += f"""<div class="hw"><span class="knob" aria-hidden="true"></span><article class="hanger hanger--dark" aria-labelledby="hg-cta"><h3 id="hg-cta">{e(x['hanger_cta_t'])}</h3><p style="margin:.7rem 0 1.1rem">{e(x['hanger_cta_d'])}</p><a class="btn btn--primary" href="zamow.html">{e(t['cta_main'])}</a></article></div>"""
    offer_data = {o['id']: {"name": of['items'][o['id']]['name'], "price": price_txt(o, t), "details": of['items'][o['id']]['details'],
                            "href": f"zamow.html?usluga={o['id']}", "picture": picture('offer-' + o['id'], pre, '(min-width:614px) 32rem, 100vw', alt='')} for o in OFFER}
    steps = ''.join(f'<li><div><h3>{e(st["t"])}</h3><p>{e(st["d"])}</p></div></li>' for st in t['process']['steps'])
    pts = ''.join(f'<li>{ICON[pp["icon"]]}<div><b>{e(pp["t"])}</b><span>{e(pp["d"])}</span></div></li>' for pp in t['about']['points'])
    rv = t['reviews']
    src_note = e(rv['src']) + ('' if k == 'pl' else ', ' + e(rv['orig']).lower())
    small = ''.join(f'<figure><blockquote lang="pl"><p>„{e(q)}”</p></blockquote><figcaption>{src_note}</figcaption></figure>' for q in rv['items'][1:])
    faq = ''.join(f'<details id="faq-{i+1}"><summary>{e(q["q"])}{roof()}</summary><div class="faq__a" id="faq-a-{i+1}"><div><p>{e(q["a"])}</p></div></div></details>' for i, q in enumerate(t['faq']['items']))
    hero_srcs = lambda slot, fmt: ', '.join(f"{pre}assets/img/{slot}-{w}.{fmt} {w}w" for w in IMG[slot]['widths'])
    giant = '<svg class="offer2__giant" viewBox="0 0 600 420" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 210 300 12l290 198"/><path d="M80 162v250h440V162"/><path d="M455 120V40h45v112"/><rect x="236" y="250" width="128" height="128"/><path d="M300 250v128M236 314h128"/></svg>'
    out = head(t, pre, '', t['meta_title'], t['meta_desc']) + f"""<link rel="stylesheet" href="{pre}assets/css/sections.css">
<link rel="preload" as="image" type="image/avif" imagesrcset="{hero_srcs('hero-desktop','avif')}" imagesizes="55vw" media="(min-width:819px)">
<link rel="preload" as="image" type="image/avif" imagesrcset="{hero_srcs('hero-mobile','avif')}" imagesizes="100vw" media="(max-width:818px)">
{jsonld(t)}
</head>
<body>
{nav(t, pre, '', True)}
<main id="main">
<section class="hero2 sec" aria-labelledby="h1">
 <div class="hero2__text">
  <h1 id="h1">{roof()}<span>{e(h['h1'])}</span></h1>
  <p class="hero2__line">{e(h['line'])}</p>
  <p class="hero2__lead">{e(h['lead'])}</p>
  <div class="hero2__ctas"><a class="btn btn--primary" href="zamow.html">{e(t['cta_main'])}</a><a class="btn btn--secondary" href="{TEL}">{PHONE}{TEL_TXT}</a></div>
  <a class="hero2__proof" href="{MAPS}" rel="noopener"><q>{e(x['hero_quote'])}</q><span class="stars" aria-hidden="true">{STAR*5}</span><small>{e(h['rating'])}, {e(x['hero_quote_src'])}</small></a>
 </div>
 <div class="hero2__media">
  <picture><source media="(min-width:819px)" type="image/avif" srcset="{hero_srcs('hero-desktop','avif')}" sizes="55vw"><source media="(min-width:819px)" type="image/webp" srcset="{hero_srcs('hero-desktop','webp')}" sizes="55vw"><source type="image/avif" srcset="{hero_srcs('hero-mobile','avif')}" sizes="100vw"><source type="image/webp" srcset="{hero_srcs('hero-mobile','webp')}" sizes="100vw"><img src="{pre}assets/img/hero-mobile-1024.webp" width="1024" height="1280" alt="{e(IMG['hero-desktop']['alt'])}" fetchpriority="high" decoding="async" style="object-position:{IMG['hero-desktop']['focal']}"></picture>
  <div class="glass" aria-hidden="true"><div class="fog"></div><div class="cloth"></div></div>
  <div class="hw tag-price"><span class="knob" aria-hidden="true"></span><div class="hanger"><p class="hanger__price" style="margin:0 0 .2rem">{e(h['price'])}</p><p>{e(t['offer']['items']['dom']['name'])} {e(of['from'])} 250 {e(of['items']['dom']['unit'])}</p></div></div>
 </div>
</section>

<section class="offer2 sec" id="oferta" aria-labelledby="h-oferta">
 {giant}
 <div class="offer2__head"><p class="kicker">{roof()}{e(of['eyebrow'])}</p><h2 class="h-sec" id="h-oferta">{e(of['h2'])}</h2><p class="lead">{e(of['lead'])}</p></div>
 <div class="hangers">{hangers}</div>
</section>

<section class="process2 sec" id="jak" aria-labelledby="h-jak">
 <div class="process2__in">
  <div class="process2__media">{picture('process-02', pre, '(min-width:819px) 50vw, 100vw')}</div>
  <div class="process2__body"><p class="kicker">{roof()}{e(t['process']['eyebrow'])}</p><h2 class="h-sec" id="h-jak">{e(t['process']['h2'])}</h2><ol class="steps2">{steps}</ol></div>
 </div>
</section>
<div class="tape-wrap"><div class="tape" role="note"><p>{e(x['tape'])}</p></div></div>

<section class="about2 sec" id="onas" aria-labelledby="h-onas">
 <div class="about2__in">
  <div class="about2__small">{picture('about-02', pre, '25vw')}</div>
  <div class="about2__media">{picture('about-01', pre, '(min-width:819px) 66vw, 100vw')}</div>
  <div class="about2__card"><h2 class="h-sec" id="h-onas">{e(t['about']['h2'])}</h2><p class="lead">{e(t['about']['lead'])}</p><ul class="about2__points">{pts}</ul></div>
 </div>
</section>

<section class="reviews2 sec" id="opinie" aria-labelledby="h-opinie">
 <h2 class="kicker" id="h-opinie">{roof()}{e(rv['h2'])}</h2>
 <figure style="margin:0"><blockquote class="reviews2__big" lang="pl"><p style="display:inline">{e(rv['items'][0])}</p></blockquote>
  <figcaption class="reviews2__meta"><span class="stars" role="img" aria-label="5/5">{STAR*5}</span><span>{src_note}</span><a class="link" href="{MAPS}" rel="noopener">{e(rv['more'])}</a></figcaption></figure>
 <div class="reviews2__row">{small}</div>
</section>

<section class="faq2 sec" id="faq" aria-labelledby="h-faq">
 <h2 class="h-sec" id="h-faq">{e(t['faq']['h2'])}</h2>
 <div class="faq faq__list">{faq}</div>
</section>

<section class="close2 sec" aria-labelledby="h-close">
 <div class="close2__in">
  <div class="close2__text"><h2 class="h-sec" id="h-close">{e(t['close']['h2'])}</h2><p>{e(t['close']['lead'])}</p>
   <a class="close2__tel" href="{TEL}">{TEL_TXT}</a>
   <div class="hero2__ctas"><a class="btn btn--primary" href="zamow.html">{e(t['cta_main'])}</a><a class="btn btn--ghost-light" href="mailto:{MAIL}">E-mail</a></div></div>
  <div class="close2__media">{picture('cta-bg', pre, '(min-width:819px) 58vw, 100vw', alt='')}</div>
 </div>
</section>
</main>

<dialog class="drawer" id="drawer" aria-labelledby="drawer-title">
 <div class="drawer__grip" aria-hidden="true"></div>
 <button class="drawer__close" type="button">{XICON}<span class="sr-only">{e(of['close'])}</span></button>
 <div class="drawer__img" data-d="img"></div>
 <div class="drawer__body"><h2 id="drawer-title" data-d="name"></h2><p class="drawer__price" data-d="price"></p><ul class="drawer__list" data-d="list"></ul><a class="btn btn--primary" data-d="cta" href="zamow.html">{e(of['choose'])}</a></div>
</dialog>
<script type="application/json" id="offer-data">{json.dumps(offer_data, ensure_ascii=False).replace('</', '<\\/')}</script>

<div class="sticky" role="region" aria-label="{e(t['cta_main'])}"><a class="btn btn--primary" href="zamow.html">{e(t['sticky']['order'])}</a><a class="btn btn--secondary" href="{TEL}">{PHONE}{e(t['sticky']['call'])}</a></div>
{footer(t, pre, True)}
</body>
</html>
"""
    return out

def order(k):
    t = C[k]; t['_k'] = k; pre = '' if not t['path'] else '../'; f = t['form']
    svc = ''.join(f'''<div class="choice"><input type="radio" name="service" id="s-{o['id']}" value="{o['id']}" data-name="{e(t['offer']['items'][o['id']]['name'])}" data-price="{o['price'] or ''}" data-unit="{e(t['offer']['items'][o['id']]['unit'])}" aria-describedby="e-service"><label for="s-{o['id']}">{e(t['offer']['items'][o['id']]['name'])}<small>{e(price_txt(o, t))}</small></label></div>''' for o in OFFER)
    ex = ''.join(f'<label class="check"><input type="checkbox" name="extras" value="{kk}" data-name="{e(v)}"><span>{e(v)}</span></label>' for kk, v in f['extras_list'].items())
    times = ''.join(f'<option value="{kk}">{e(v)}</option>' for kk, v in f['times'].items())
    langs = ''.join(f'<option value="{C[l]["lang"]}"{" selected" if l == k else ""}>{C[l]["name"]}</option>' for l in C)
    def fld(name, lab, typ='text', req=True, hint='', extra=''):
        hid = f' h-{name}' if hint else ''
        return f'''<div class="field"><label for="f-{name}">{e(lab)}</label>{f'<p class="hint" id="h-{name}">{e(hint)}</p>' if hint else ''}<input class="input" id="f-{name}" name="{name}" type="{typ}"{' required' if req else ''} aria-describedby="e-{name}{hid}" {extra}><p class="err" id="e-{name}" aria-live="polite"></p></div>'''
    i18n = {kk: f[kk] for kk in ['step', 'of', 'steps', 'sending', 'estimate', 'ok_title', 'ok_text', 'build_title', 'build_text', 'err_net', 'err']}
    return head(t, pre, 'zamow.html', f['title'], f['desc']) + f'''</head>
<body>
{nav(t, pre, 'zamow.html', False)}
<main id="main" class="grid quote-page">
 <div class="s-head"><p class="eyebrow">{roof()}{e(f['eyebrow'])}</p><h1 class="h2">{e(f['h1'])}</h1><p class="lead">{e(f['lead'])}</p></div>
 <div class="wizard">
  <div><div class="progress" role="progressbar" aria-valuemin="1" aria-valuemax="4" aria-valuenow="1" aria-labelledby="pl-label"><span></span><span></span><span></span><span></span></div><p class="progress-label" id="pl-label" aria-live="polite"></p></div>
  <div data-result hidden></div>
  <form data-wizard action="/api/orders" method="post" novalidate>
   <div class="hp" aria-hidden="true"><label for="f-company">Company</label><input id="f-company" name="company" tabindex="-1" autocomplete="off"></div>
   <fieldset class="fs"><legend tabindex="-1">{e(f['service'])}</legend><div class="choices" role="radiogroup" aria-describedby="e-service">{svc}</div><p class="err" id="e-service" aria-live="polite"></p></fieldset>
   <fieldset class="fs" hidden><legend tabindex="-1">{e(f['steps'][1])}</legend>
    <div class="row2">{fld('area', f['area'], 'number', True, f['area_hint'], 'inputmode="numeric" min="10" max="1000" step="1"')}<div class="field"><label for="f-rooms">{e(f['rooms'])}</label><select class="select" id="f-rooms" name="rooms" aria-describedby="e-rooms"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5+</option></select><p class="err" id="e-rooms"></p></div></div>
    <div class="row2"><div class="field"><label for="f-baths">{e(f['baths'])}</label><select class="select" id="f-baths" name="baths" aria-describedby="e-baths"><option selected>1</option><option>2</option><option>3+</option></select><p class="err" id="e-baths"></p></div>{fld('town', f['town'], 'text', True, f['town_hint'], 'autocomplete="street-address"')}</div>
    <div class="field"><span class="label">{e(f['extras'])}</span><div class="choices">{ex}</div></div>
   </fieldset>
   <fieldset class="fs" hidden><legend tabindex="-1">{e(f['steps'][2])}</legend>
    <div class="row2">{fld('date', f['date'], 'date', True)}<div class="field"><label for="f-time">{e(f['time'])}</label><select class="select" id="f-time" name="time" aria-describedby="e-time">{times}</select><p class="err" id="e-time"></p></div></div>
    <div class="field"><label for="f-notes">{e(f['notes'])}</label><p class="hint" id="h-notes">{e(f['notes_hint'])}</p><textarea class="textarea" id="f-notes" name="notes" maxlength="800" aria-describedby="h-notes e-notes"></textarea><p class="err" id="e-notes"></p></div>
   </fieldset>
   <fieldset class="fs" hidden><legend tabindex="-1">{e(f['steps'][3])}</legend>
    <div class="row2">{fld('name', f['name'], 'text', True, '', 'autocomplete="given-name" maxlength="80"')}{fld('phone', f['phone'], 'tel', True, '', 'autocomplete="tel" inputmode="tel" maxlength="20"')}</div>
    <div class="row2">{fld('email', f['email'], 'email', False, '', 'autocomplete="email" maxlength="120"')}<div class="field"><label for="f-lang">{e(f['langpref'])}</label><select class="select" id="f-lang" name="contact_lang" aria-describedby="e-lang">{langs}</select><p class="err" id="e-lang"></p></div></div>
    <div class="cf-turnstile" data-sitekey="" aria-hidden="true"></div>
    <div class="field"><label class="check"><input type="checkbox" name="consent" id="f-consent" required aria-describedby="e-consent"><span>{e(f['consent'])} <a class="link" href="polityka-prywatnosci.html">{e(f['consent_link'])}</a>.</span></label><p class="err" id="e-consent" aria-live="polite"></p></div>
   </fieldset>
   <p class="err" data-neterr role="alert"></p>
   <div class="wizard__nav"><button class="btn btn--secondary" type="button" data-prev hidden>{e(f['back'])}</button><button class="btn btn--primary" type="button" data-next>{e(f['next'])}</button><button class="btn btn--primary" type="submit" data-send hidden>{e(f['send'])}</button></div>
  </form>
 </div>
 <aside class="summary" data-summary aria-labelledby="sum-h"><h2 id="sum-h">{e(f['summary'])}</h2><dl><dt>{e(f['steps'][0])}</dt><dd data-s="service">—</dd><dt>{e(f['area'])}</dt><dd data-s="area">—</dd><dt>{e(f['extras'])}</dt><dd data-s="extras">—</dd><dt>{e(f['date'])}</dt><dd data-s="date">—</dd><dt>{e(f['time'])}</dt><dd data-s="time">—</dd></dl><p class="summary__price" data-s="price">—</p><p class="hint">{e(f['estimate_note'])}</p><p><a class="link" href="{TEL}">{e(t['cta_call'])}: {TEL_TXT}</a></p></aside>
</main>
<script type="application/json" id="form-i18n">{json.dumps(i18n, ensure_ascii=False)}</script>
{footer(t, pre, False)}
</body>
</html>
'''

PRIV = {
 'pl': ['<!-- do weryfikacji przez klienta: szablon RODO, nie porada prawna -->', 'Administratorem danych jest Perfekcyjna Czystość Yuliia Vulko, ul. Ignacego Paderewskiego 4c/5, 56-400 Oleśnica, NIP: [DO UZUPEŁNIENIA], e-mail: perfekcyjnaczystoscz@gmail.com, tel. 577 313 847.',
        [('Jakie dane i po co', ['Imię, telefon, e-mail (opcjonalnie), miejscowość i ulica, szczegóły usługi: przygotowanie wyceny i kontakt (art. 6 ust. 1 lit. b RODO).', 'Dane potrzebne do realizacji i rozliczenia usługi (art. 6 ust. 1 lit. b i c RODO).', 'Płatność online, jeśli zostanie uruchomiona, obsługuje Stripe (art. 6 ust. 1 lit. b RODO).']),
         ('Jak długo', ['Zapytania bez zamówienia: do 12 miesięcy.', 'Dane z zamówień: przez okres wymagany przepisami podatkowymi.']),
         ('Odbiorcy', ['Cloudflare (hosting strony i bazy zamówień), Stripe (płatności), dostawca poczty e-mail. [DO UZUPEŁNIENIA: lista po wdrożeniu]']),
         ('Twoje prawa', ['Dostęp do danych, sprostowanie, usunięcie, ograniczenie przetwarzania, przeniesienie, sprzeciw.', 'Skarga do Prezesa UODO.']),
         ('Pliki cookies', ['Strona używa tylko niezbędnych mechanizmów (zapis szkicu formularza w pamięci sesji przeglądarki). Nie używamy analityki ani reklam.'])]],
 'uk': ['', 'Адміністратор даних: Perfekcyjna Czystość Yuliia Vulko, ul. Ignacego Paderewskiego 4c/5, 56-400 Oleśnica, NIP: [DO UZUPEŁNIENIA], e-mail: perfekcyjnaczystoscz@gmail.com, тел. 577 313 847. Обов’язковою є польська версія політики.',
        [('Які дані й навіщо', ['Ім’я, телефон, e-mail (необов’язково), місто й вулиця, деталі послуги: для розрахунку та зв’язку (ст. 6 п. 1 літ. b GDPR).']), ('Твої права', ['Доступ, виправлення, видалення, обмеження обробки, перенесення, заперечення, скарга до UODO.']), ('Cookies', ['Лише необхідні механізми (чернетка форми в пам’яті сесії браузера). Без аналітики й реклами.'])]],
 'en': ['', 'The data controller is Perfekcyjna Czystość Yuliia Vulko, ul. Ignacego Paderewskiego 4c/5, 56-400 Oleśnica, NIP: [DO UZUPEŁNIENIA], email: perfekcyjnaczystoscz@gmail.com, phone 577 313 847. The Polish version of this policy is binding.',
        [('What data and why', ['First name, phone, email (optional), town and street, service details: to prepare a quote and contact you (Art. 6(1)(b) GDPR).']), ('Your rights', ['Access, rectification, erasure, restriction, portability, objection, and a complaint to the Polish DPA (UODO).']), ('Cookies', ['Only strictly necessary mechanisms (a form draft in the browser session storage). No analytics or advertising.'])]],
}
def privacy(k):
    t = C[k]; t['_k'] = k; pre = '' if not t['path'] else '../'; p = PRIV[k]
    body = ''.join(f'<h2>{e(h)}</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul>' for h, xs in p[2])
    return head(t, pre, 'polityka-prywatnosci.html', t['privacy']['title'], t['meta_desc']) + f'''<meta name="robots" content="noindex">
</head>
<body>
{nav(t, pre, 'polityka-prywatnosci.html', False)}
{p[0]}
<main id="main" class="grid"><article class="prose"><h1 class="h2">{e(t['privacy']['h1'])}</h1><p>{e(p[1])}</p>{body}</article></main>
{footer(t, pre, False)}
</body>
</html>
'''

def notfound(k):
    t = C[k]; t['_k'] = k; pre = BASE  # 404 może być serwowane z dowolnej ścieżki → absolutne
    n = t['notfound']
    h = head(t, BASE, '404.html', n['title'], t['meta_desc'])
    return h + f'''<meta name="robots" content="noindex">
</head>
<body>
{nav(t, BASE, '', False).replace('href="./"', f'href="{BASE}"').replace('href="./#', f'href="{BASE}#').replace('href="zamow.html"', f'href="{BASE}zamow.html"')}
<main id="main" class="grid"><article class="prose"><h1 class="h2">{e(n['h1'])}</h1><p class="lead">{e(n['lead'])}</p><p style="display:flex;gap:.75rem;flex-wrap:wrap"><a class="btn btn--primary" href="{BASE}zamow.html">{e(t['cta_main'])}</a><a class="btn btn--secondary" href="{BASE}">{e(n['home'])}</a></p></article></main>
</body>
</html>
'''

def tokens():
    c = TOK; ts = B['tokens']['type_scale']; m = B['motion']
    return f''':root{{
  --z:.8;
  /* kolory (brandbook.config.json) */
  --sky:{c['sky']};--sun:{c['sun']};--accent:{c['accent']};--paper:{c['paper']};--ink:{c['ink']};--muted:{c['muted']};--white:{c['white']};--line:{c['line']};--surface:{c['surface']};
  --paper-raised:#FFFFFF;--on-accent:#FFFFFF;--accent-deep:#164E84;--sun-line:#E0B820;--error:#B42318;
  --shadow:0 18px 40px -24px rgba(20,38,58,.35);--shadow-l:0 30px 80px -30px rgba(20,38,58,.45);
  /* typografia */
  --font-display:'Literata',Georgia,'Times New Roman',serif;--font-body:'Onest',system-ui,-apple-system,'Segoe UI',sans-serif;
  --fs-display:clamp(2.6rem,5.4vw,5rem);--fs-h2:{ts['h2']};--fs-h3:{ts['h3']};--fs-body:{ts['body']};--fs-lead:clamp(1.1rem,1.4vw,1.3rem);--fs-label:{ts['label']};
  /* geometria */
  --radius:{B['tokens']['radius']};--max:75rem;--col:calc(var(--max)/12);--gap:clamp(1rem,2vw,1.5rem);--gutter:clamp(1.25rem,4vw,2.5rem);
  --space-s:clamp(3.5rem,6vw,6rem);--space-m:clamp(4.5rem,8vw,7.5rem);--space-l:clamp(5.5rem,10vw,10rem);
  --nav-h:4.5rem;--nav-h-s:3.75rem;
  /* ruch */
  --ease:{m['easing']};--ease-out:{m['easing_out']};--t-micro:{m['duration_micro_ms']}ms;--t-in:560ms;
  color-scheme:light dark;
}}
@media (prefers-color-scheme:dark){{
  :root{{--paper:#0E1823;--paper-raised:#13212F;--surface:#182B40;--ink:#EAF0F6;--muted:#A9B6C4;--line:#29405A;--accent:#8CC4F5;--accent-deep:#B5DAFA;--on-accent:#0E1823;--sun-line:#F5D24A;--error:#FF8A80;--shadow:0 18px 40px -24px rgba(0,0,0,.6);--shadow-l:0 30px 80px -30px rgba(0,0,0,.7)}}
}}
@font-face{{font-family:'Literata';font-weight:600;font-display:swap;src:url(../fonts/literata-latin-600-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}}
@font-face{{font-family:'Literata';font-weight:600;font-display:swap;src:url(../fonts/literata-latin-ext-600-normal.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}}
@font-face{{font-family:'Literata';font-weight:600;font-display:swap;src:url(../fonts/literata-cyrillic-600-normal.woff2) format('woff2');unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}}
''' + ''.join(f"@font-face{{font-family:'Onest';font-weight:{w};font-display:swap;src:url(../fonts/onest-{s}-{w}-normal.woff2) format('woff2');unicode-range:{ur}}}\n" for w in (400, 500, 600) for s, ur in [('latin', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'), ('latin-ext', 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF'), ('cyrillic', 'U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116')])

def statics():
    from PIL import Image
    lg = Image.open(R / 'brand/logo/logo-badge.png')
    for s in (64, 180, 192, 512):
        lg.resize((s, s), Image.LANCZOS).save(SITE / f'assets/img/logo-{s}.png', optimize=True)
    lg.resize((32, 32), Image.LANCZOS).save(SITE / 'favicon.ico', sizes=[(32, 32), (16, 16)])
    (SITE / 'manifest.webmanifest').write_text(json.dumps({"name": "Perfekcyjna Czystość", "short_name": "Perfekcyjna", "start_url": "./", "display": "browser", "background_color": TOK['paper'], "theme_color": TOK['paper'], "icons": [{"src": "assets/img/logo-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "assets/img/logo-512.png", "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False))
    (SITE / 'robots.txt').write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    urls = ''
    for page in ['', 'zamow.html']:
        for l in C:
            alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{C[x]["lang"]}" href="{BASE}{C[x]["path"]}{page}"/>' for x in C)
            urls += f'<url><loc>{BASE}{C[l]["path"]}{page}</loc>{alts}</url>'
    (SITE / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
    (SITE / 'llms.txt').write_text(f"""# Perfekcyjna Czystość

> Sprzątanie mieszkań, domów, biur i mieszkań po remoncie w Oleśnicy i okolicy. Obsługa po polsku, ukraińsku i angielsku. Własny sprzęt i środki.

## Oferta (ceny od, cennik firmy 2026)
""" + ''.join(f"- {C['pl']['offer']['items'][o['id']]['name']}: {price_txt(o, C['pl'])}\n" for o in OFFER) + f"""
## Kontakt
- Telefon: {TEL_TXT}
- E-mail: {MAIL}
- Adres: ul. Ignacego Paderewskiego 4c/5, 56-400 Oleśnica
- Opinie: 5,0 w Google (21 opinii, 12.2026)
- Wycena: {BASE}zamow.html
- Wersje: PL {BASE}, UA {BASE}ua/, EN {BASE}en/
""")
    (SITE / '_headers').write_text("""/assets/*
  Cache-Control: public, max-age=31536000, immutable
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()
  Content-Security-Policy: default-src 'self'; img-src 'self' data:; script-src 'self' 'unsafe-inline' https://challenges.cloudflare.com; style-src 'self' 'unsafe-inline'; font-src 'self'; connect-src 'self'; frame-src https://challenges.cloudflare.com; base-uri 'self'; form-action 'self'
""")
    (SITE / '_redirects').write_text("/zamowienie /zamow.html 301\n/wycena /zamow.html 301\n/ua/zamowienie /ua/zamow.html 301\n/uk/* /ua/:splat 301\n")
    (SITE / '.nojekyll').write_text('')

def main():
    (SITE / 'assets/css/tokens.css').write_text(tokens())
    for k in C:
        d = SITE / C[k]['path']; d.mkdir(parents=True, exist_ok=True)
        (d / 'index.html').write_text(home(k))
        (d / 'zamow.html').write_text(order(k))
        (d / 'polityka-prywatnosci.html').write_text(privacy(k))
    (SITE / '404.html').write_text(notfound('pl'))
    statics()
    print('built', [str(p.relative_to(SITE)) for p in SITE.rglob('*.html')])

if __name__ == '__main__':
    main()
