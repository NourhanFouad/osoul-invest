# -*- coding: utf-8 -*-
"""Shared layout and helpers for the Osoul site."""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://nourhanfouad.github.io/osoul-invest"
SITE = "أصول للاستثمار العقاري"
SITE_SHORT = "أصول"
TAGLINE = "استثمار عقاري بهيكل واضح"
PHONE_TXT = "0100 000 0000"
ADDR = "التجمع الخامس، القاهرة الجديدة"
FOUNDED = "2009"

NAV = [
    ("الرئيسية", ""),
    ("عن الشركة", "about/"),
    ("نماذج الاستثمار", "invest/"),
    ("المشاريع", "projects/"),
    ("كيف نعمل", "process/"),
    ("الفريق", "team/"),
    ("أسئلة", "faq/"),
    ("تواصل", "contact/"),
]

PAGES = []

def rel(depth):
    return "../" * depth


def head(title, desc, path, depth, og_img="assets/img/hero-compound-1600.jpg", lang="ar"):
    r = rel(depth)
    canon = BASE + "/" + path
    d = "rtl" if lang == "ar" else "ltr"
    return f"""<!doctype html>
<html lang="{lang}" dir="{d}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:locale" content="{'ar_EG' if lang=='ar' else 'en_US'}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}/{og_img}">
<meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e1a26">
<link rel="alternate" hreflang="ar" href="{BASE}/">
<link rel="alternate" hreflang="en" href="{BASE}/en/">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%230e1a26'/%3E%3Cpath d='M16 6.5 25 12v8L16 25.5 7 20v-8z' fill='none' stroke='%23b0873e' stroke-width='1.6'/%3E%3Cpath d='M16 11.5 21 14.4v4.9L16 22l-5-2.7v-4.9z' fill='%23b0873e'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alexandria:wght@300;400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/style.css">
</head>
<body>
"""


def strip(lang="ar"):
    """Above-the-fold demo notice. Every page carries it; it is not dismissible."""
    if lang == "en":
        tag = "Demo"
        txt = ('<strong>A fictional company.</strong> The projects, figures, terms and the intro call are '
               'examples only. No investment is offered or solicited.')
        aria = "Notice: this is a portfolio demo"
    else:
        tag = "عرض تجريبي"
        txt = ('<strong>شركة افتراضية.</strong> المشاريع والأرقام والشروط والمكالمة التعريفية أمثلة للتوضيح، '
               'ولا يوجد عرض أو بيع أو دعوة للاستثمار.')
        aria = "تنبيه: هذا عرض تجريبي"
    return (f'<div class="demo-note" role="note" aria-label="{aria}" lang="{lang}">'
            f'<div class="wrap dn"><span class="dn-tag">{tag}</span>'
            f'<p class="dn-txt">{txt}</p></div></div>\n')


def topbar(path, depth, lang="ar"):
    r = rel(depth)
    other = f'<a href="{r}en/" hreflang="en" lang="en">English</a>' if lang == "ar" else f'<a href="{r}" hreflang="ar">العربية</a>'
    on = "عربي" if lang == "ar" else "English"
    consult = "Intro call · 20 minutes" if lang == "en" else "مكالمة تعريفية · ٢٠ دقيقة"
    place = "Demo company" if lang == "en" else "شركة افتراضية"
    return f"""<div class="topbar">
  <div class="wrap">
    <span class="tb-note">{consult}</span>
    <span class="tb-right">
      <span class="tb-place">{place}</span>
      <span class="lang"><span class="on">{on}</span>{other}</span>
    </span>
  </div>
</div>
"""


def header(path, depth, lang="ar"):
    r = rel(depth)
    items = []
    for label, target in NAV:
        cur = (target == "" and path == "") or (target != "" and path.startswith(target))
        attr = ' class="cur" aria-current="page"' if cur else ""
        items.append(f'<a href="{r}{target}"{attr}>{label}</a>')
    cta = "Request a call" if lang == "en" else "اطلب مكالمة"
    menu = "Menu" if lang == "en" else "القائمة"
    return f"""<header class="site" id="top">
  <div class="wrap nav">
    <a class="brand" href="{r}">
      <span class="mark" aria-hidden="true"><svg viewBox="0 0 32 32" width="22" height="22"><path d="M16 5.5 26 11.3v9.4L16 26.5 6 20.7v-9.4z" fill="none" stroke="#b0873e" stroke-width="1.7"/><path d="M16 11 21.5 14.1v5.8L16 23l-5.5-3.1v-5.8z" fill="#b0873e"/></svg></span>
      <span class="bname">{SITE_SHORT}<small>{'Real Estate Investment' if lang=='en' else 'للاستثمار العقاري'}</small></span>
    </a>
    <nav class="nav-links" aria-label="{'Main' if lang=='en' else 'التنقل الرئيسي'}">{"".join(items)}</nav>
    <div class="nav-cta">
      <a class="btn btn-solid btn-sm" href="{r}contact/">{cta}</a>
      <button class="burger" id="burger" aria-label="{menu}" aria-expanded="false" aria-controls="mmenu"><span></span></button>
    </div>
  </div>
  <div class="mobile-menu" id="mmenu">{"".join(items)}<a class="btn btn-solid" href="{r}contact/">{cta}</a></div>
</header>
"""


def crumbs(depth, trail, lang="ar"):
    r = rel(depth)
    home = "Home" if lang == "en" else "الرئيسية"
    parts = [f'<a href="{r}">{home}</a>']
    for label, target in trail:
        parts.append(f'<a href="{r}{target}">{label}</a>' if target else f'<span aria-current="page">{label}</span>')
    return f'<nav class="crumbs" aria-label="{"Breadcrumb" if lang=="en" else "مسار التصفح"}"><div class="wrap">{"<i>/</i>".join(parts)}</div></nav>\n'


def footer(path, depth, lang="ar"):
    r = rel(depth)
    links = "".join(f'<a href="{r}{t}">{l}</a>' for l, t in NAV[1:])
    if lang == "en":
        blurb = "A fictional real estate investment company in New Cairo. Development funds, direct unit investment and managed rental portfolios."
        f_pages, f_contact, f_legal = "Pages", "Contact", "This site"
        phone_lbl, addr_lbl = "Intro call", "Office"
        fine = "Portfolio demo. Names, projects, prices and figures are examples."
        rights = "© 2026 Osoul Real Estate Investment (demo)"
        legal = [("How we invest", "invest/"), ("FAQ", "faq/"), ("Privacy", "faq/"), ("English", "en/")]
    else:
        blurb = "شركة استثمار عقاري افتراضية في القاهرة الجديدة. صناديق تطوير، استثمار مباشر بالوحدات، ومحافظ إيجارية مُدارة."
        f_pages, f_contact, f_legal = "الصفحات", "التواصل", "الموقع"
        phone_lbl, addr_lbl = "مكالمة تعريفية", "المكتب"
        fine = "عرض بورتفوليو. الأسماء والمشاريع والأسعار والأرقام أمثلة للتوضيح."
        rights = "© ٢٠٢٦ أصول للاستثمار العقاري (عرض تجريبي)"
        legal = [("كيف نستثمر", "invest/"), ("الأسئلة الشائعة", "faq/"), ("الخصوصية", "faq/"), ("English", "en/")]
    legal_links = "".join(f'<a href="{r}{t}">{l}</a>' for l, t in legal)
    bar = ('<div class="mbar"><a class="btn btn-line" href="{r}projects/">Projects</a><a class="btn btn-solid" href="{r}contact/">Request a call</a></div>'.format(r=r)
           if lang == "en" else
           '<div class="mbar"><a class="btn btn-line" href="{r}projects/">المشاريع</a><a class="btn btn-solid" href="{r}contact/">اطلب مكالمة</a></div>'.format(r=r))
    return f"""<footer class="site-foot">
  <div class="wrap fgrid">
    <div class="fbrand">
      <div class="flogo"><span class="mark" aria-hidden="true"><svg viewBox="0 0 32 32" width="20" height="20"><path d="M16 5.5 26 11.3v9.4L16 26.5 6 20.7v-9.4z" fill="none" stroke="#b0873e" stroke-width="1.7"/><path d="M16 11 21.5 14.1v5.8L16 23l-5.5-3.1v-5.8z" fill="#b0873e"/></svg></span>{SITE_SHORT}</div>
      <p>{blurb}</p>
      <p class="fine">{fine}</p>
    </div>
    <div><h4>{f_pages}</h4>{links}</div>
    <div><h4>{f_contact}</h4>
      <p><span class="lab">{phone_lbl}</span> <a href="{r}contact/">{PHONE_TXT}</a></p>
      <p><span class="lab">{addr_lbl}</span> {ADDR}</p>
      <p class="dim">{'Demo details' if lang=='en' else 'بيانات تجريبية'}</p>
    </div>
    <div><h4>{f_legal}</h4>{legal_links}</div>
  </div>
  <div class="wrap fend"><span>{rights}</span><span>{'Built as a portfolio sample' if lang=='en' else 'صُمم كنموذج بورتفوليو'}</span></div>
</footer>
{bar}
<script src="{r}assets/js/main.js" defer></script>
</body>
</html>
"""


def page(path, title, desc, depth, body, trail=None, og_img="assets/img/hero-compound-1600.jpg", lang="ar", base=False):
    out = head(title, desc, path, depth, og_img, lang) + strip(lang) + topbar(path, depth, lang) + header(path, depth, lang)
    if base:
        out = out.replace("<head>", '<head><base href="%s/">' % BASE, 1)
    if trail:
        out += crumbs(depth, trail, lang)
    out += body + footer(path, depth, lang)
    if path.endswith(".html"):
        dest = os.path.join(ROOT, path)
    else:
        dest = os.path.join(ROOT, path, "index.html") if path else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(out)
    PAGES.append(path)
    return dest


IMG_DIR = os.path.join(ROOT, "assets", "img")
_AVAIL = {}
from PIL import Image

def _sizes(name):
    if name not in _AVAIL:
        ws = []
        for f in os.listdir(IMG_DIR):
            if f.startswith(name + "-") and f.endswith(".jpg"):
                ws.append(int(f[len(name) + 1:-4]))
        _AVAIL[name] = sorted(ws)
    return _AVAIL[name]


def img(name, alt, sizes, depth, w=None, h=None, cls="", lazy=True, w2=None):
    r = rel(depth)
    ws = _sizes(name)
    if not ws:
        raise SystemExit("missing image: " + name)
    if w is None or w not in ws:
        fit = [x for x in ws if w is None or x <= w]
        w = fit[-1] if fit else ws[0]
    small = [x for x in ws if x < w]
    if w2 not in small:
        w2 = small[-1] if small else None
    with Image.open(os.path.join(IMG_DIR, "%s-%d.jpg" % (name, w))) as im:
        W, H = im.size
    hh = round(H * w / W)
    srcset = (f'{r}assets/img/{name}-{w2}.jpg {w2}w, ' if w2 else "") + f'{r}assets/img/{name}-{w}.jpg {w}w'
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img src="{r}assets/img/{name}-{w}.jpg" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{hh}" alt="{alt}"{extra}{c}>')


def kicker(num, text):
    """Eyebrow label. The number is intentionally dropped: the client asked for
    no numbered gold labels anywhere on this site."""
    return f'<p class="kicker">{text}</p>'


def stat_strip(items, note="أرقام توضيحية للعرض"):
    cells = "".join(f'<div class="stat"><b data-count="{v}">{v}</b><span>{l}</span></div>' for v, l in items)
    return f'<div class="stats"><div class="wrap sgrid">{cells}</div><p class="snote">{note}</p></div>'


def verify(root=None):
    """Guard rails: a demo never ships a live contact route or a real form post."""
    import glob, re
    root = root or ROOT
    bad = []
    for f in glob.glob(os.path.join(root, "**", "*.html"), recursive=True):
        s = open(f, encoding="utf-8").read()
        if "tel:" in s: bad.append((f, "tel:"))
        if "wa.me" in s: bad.append((f, "wa.me"))
        if re.search(r'<form[^>]*action=', s): bad.append((f, "form action"))
        if re.search(r'<form[^>]*method="post"', s): bad.append((f, "form post"))
        if 'class="demo-note"' not in s: bad.append((f, "missing demo notice"))
        if not ("شركة افتراضية" in s or "A fictional company" in s): bad.append((f, "notice wording"))
    return bad
