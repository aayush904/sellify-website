#!/usr/bin/env python3
"""
Builds every page of the Cartezy site from content/*.html.

Each content file starts with a JSON block inside <!--meta ... -->, then the
page body. Files whose meta has "kind": "guide" become guide articles (their
<h2 id="..."> headings become the table of contents) and are listed on
guides.html. Other files ("kind": "page") are wrapped in the shared header
and footer as they are. {{ICON:name}} placeholders expand to inline SVG icons.

Run:  python3 build.py   (writes *.html, guides.html and sitemap.xml)
"""
import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
BASE = "https://cartezy.store/"
INSTALL = "https://app.cartezy.store/"
FONTS = ("https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600..700"
         "&amp;family=Inter:wght@400..600&amp;display=swap")
TODAY = date.today().isoformat()
INLINE_CSS = (ROOT / "assets/fonts/fonts.css").read_text() + "\n" + (ROOT / "site.css").read_text()
import hashlib
VER = hashlib.md5((ROOT / "site.css").read_bytes() + (ROOT / "main.js").read_bytes()).hexdigest()[:8]

ICONS = {
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    "x": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg>',
    "tag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><circle cx="8" cy="8" r="1.6"/></svg>',
    "layers": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/></svg>',
    "box": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 8l-9-5-9 5v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/></svg>',
    "target": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/></svg>',
    "brush": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4l6 6-8.5 8.5a3 3 0 0 1-2 .9H5v-4.5a3 3 0 0 1 .9-2z"/><path d="M11 7l6 6"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "tee": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M17 8l-9 5 3 8 4-2v21h18V19l4 2 3-8-9-5c-1 3-4 5-7 5s-6-2-7-5z" fill="#5B3DF5"/></svg>',
    "tote": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M10 18h28l-2 22H12z" fill="#12B886"/><path d="M18 18v-4a6 6 0 0 1 12 0v4" fill="none" stroke="#0B7A58" stroke-width="3"/></svg>',
    "mug": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M10 14h22v20a6 6 0 0 1-6 6H16a6 6 0 0 1-6-6z" fill="#14112B"/><path d="M32 19h4a5 5 0 0 1 0 10h-4" fill="none" stroke="#14112B" stroke-width="3.5"/></svg>',
    "cap": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M8 30a16 16 0 0 1 32 0z" fill="#7B63FF"/><path d="M6 30h36v4H6z" fill="#14112B"/></svg>',
    "sock": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M18 6h12v20l-8 12a6 6 0 0 1-10-6l6-8z" fill="#12B886"/></svg>',
    "bottle": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M20 6h8v6l4 5v23a2 2 0 0 1-2 2H18a2 2 0 0 1-2-2V17l4-5z" fill="#5B3DF5"/><rect x="18" y="22" width="12" height="8" rx="1" fill="#EEEBFF"/></svg>',
    "gift": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="8" width="18" height="5" rx="1"/><path d="M5 13v8h14v-8M12 8v13M12 8S10 3 7.5 4.5 9 8 12 8zm0 0s2-5 4.5-3.5S15 8 12 8z"/></svg>',
    "cart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/><path d="M2 3h3l2.7 12.4a1 1 0 0 0 1 .8h9.6a1 1 0 0 0 1-.8L21 7H6"/></svg>',
}


def icons(s):
    return re.sub(r"\{\{ICON:(\w+)\}\}", lambda m: ICONS[m.group(1)], s)


def esc(t):
    return html.escape(t, quote=True)


def strip(t):
    return html.unescape(re.sub(r"<[^>]+>", "", t)).strip()


def load():
    pages = []
    for f in sorted((ROOT / "content").glob("*.html")):
        raw = f.read_text()
        m = re.match(r"<!--meta\s*(\{.*?\})\s*-->\s*(.*)", raw, re.S)
        meta = json.loads(m.group(1))
        meta["body"] = icons(m.group(2))
        pages.append(meta)
    return pages


NAV = [("/features", "Features", "features"), ("/pricing", "Pricing", "pricing"),
       ("/docs", "Docs", "docs"), ("/guides", "Guides", "guides")]


def head(p, jsonld):
    url = BASE + p["path"]
    robots = '<meta name="robots" content="noindex">\n' if p.get("noindex") else ""
    canon = "" if p.get("noindex") else f'<link rel="canonical" href="{url}">\n'
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in jsonld)
    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p["title"])}</title>
<meta name="description" content="{esc(p["description"])}">
{robots}{canon}<meta name="theme-color" content="#14112B">
<link rel="icon" href="/assets/favicon-v2.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon-32-v2.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon-v2.png">
<meta property="og:type" content="{p.get("og_type", "website")}">
<meta property="og:site_name" content="Cartezy">
<meta property="og:title" content="{esc(p.get("og_title", p["title"]))}">
<meta property="og:description" content="{esc(p["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/bricolage-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>{INLINE_CSS}</style>
{ld}<script src="/main.js?v={VER}" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


CUR = ' aria-current="page"'


def header(active):
    items = "\n".join(
        f'        <li><a href="{h}"{CUR if k == active else ""}>{t}</a></li>' for h, t, k in NAV)
    return f"""<header class="site-header">
  <div class="wrap nav">
    <a class="logo" href="/" aria-label="Cartezy home"><img src="/assets/mark-colour-v2.svg" alt="" width="30" height="30">cartezy</a>
    <nav aria-label="Main">
      <ul class="nav-links" id="nav-links">
{items}
        <li class="m-cta"><a href="{INSTALL}">Install on Shopify</a></li>
      </ul>
    </nav>
    <a class="btn btn-primary btn-sm nav-cta" href="{INSTALL}">Install free</a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu"><span></span><span></span></button>
  </div>
</header>
<main id="main">
"""


def footer(guides, cta=True):
    gl = "\n".join(f'          <li><a href="/{g["path"]}">{esc(g["crumb"])}</a></li>' for g in guides)
    box = f"""
<section class="section" aria-labelledby="cta-h">
  <div class="wrap">
    <div class="cta-box reveal">
      <img src="/assets/mark-reversed-v2.svg" alt="" width="56" height="56">
      <h2 class="h1" id="cta-h">Add your first bundle in ten minutes</h2>
      <p class="lead">Start on the free plan. No code, no theme edits, and a price that stays the same however much you sell.</p>
      <a class="btn btn-primary" href="{INSTALL}">Install Cartezy free {ICONS["arrow"]}</a>
    </div>
  </div>
</section>""" if cta else ""
    return f"""{box}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot">
      <div>
        <a class="logo" href="/" aria-label="Cartezy home"><img src="/assets/mark-colour-v2.svg" alt="" width="30" height="30">cartezy</a>
        <p>Bundles, quantity breaks and upsells for Shopify that never break your cart. Flat pricing that never rises with your sales.</p>
      </div>
      <div>
        <h4>Product</h4>
        <ul>
          <li><a href="/features">Offer types</a></li>
          <li><a href="/features#compare">Why Cartezy</a></li>
          <li><a href="/pricing">Pricing</a></li>
          <li><a href="/pricing#faq">FAQ</a></li>
          <li><a href="{INSTALL}">Shopify App Store</a></li>
        </ul>
      </div>
      <div>
        <h4>Guides</h4>
        <ul>
{gl}
          <li><a href="/guides">All guides</a></li>
        </ul>
      </div>
      <div>
        <h4>Help</h4>
        <ul>
          <li><a href="/docs">Setup docs</a></li>
          <li><a href="mailto:aayushat902@gmail.com">aayushat902@gmail.com</a></li>
          <li><a href="/privacy">Privacy policy</a></li>
          <li><a href="/terms">Terms of service</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-base"><span>&copy; {date.today().year} Cartezy. Made for Shopify merchants.</span><span>Shopify is a trademark of Shopify Inc. Cartezy is an independent app.</span></div>
  </div>
</footer>
</body>
</html>
"""


ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Cartezy", "url": BASE,
       "logo": BASE + "assets/mark-colour-v2.svg", "email": "aayushat902@gmail.com"}


def guide_page(p, guides):
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', p["body"])
    toc = "\n".join(f'        <li><a href="#{i}">{esc(strip(t))}</a></li>' for i, t in heads)
    url = BASE + p["path"]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["description"],
           "datePublished": p.get("date", TODAY), "dateModified": TODAY, "mainEntityOfPage": url,
           "author": {"@type": "Organization", "name": "Cartezy"}, "publisher": ORG, "image": BASE + "og.png"},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
              {"@type": "ListItem", "position": 2, "name": "Guides", "item": BASE + "guides"},
              {"@type": "ListItem", "position": 3, "name": p["crumb"], "item": url}]}]
    faqs = re.findall(r'<h3 class="q">(.*?)</h3>\s*<p>(.*?)</p>', p["body"], re.S)
    if faqs:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]})
    p = dict(p, og_type="article")
    return head(p, ld) + header("guides") + f"""<section class="page-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/guides">Guides</a> / <span aria-current="page">{esc(p["crumb"])}</span></nav>
    <h1 class="h1" style="max-width:860px">{esc(p["h1"])}</h1>
    <p class="lead">{esc(p["intro"])}</p>
    <p class="muted" style="font-size:14px;margin:0">Updated {date.today().strftime("%-d %B %Y")} &middot; {p.get("read", 8)} min read</p>
  </div>
</section>
<div class="wrap article-grid">
  <aside class="toc" aria-label="On this page">
    <h2>On this page</h2>
    <ol>
{toc}
    </ol>
  </aside>
  <article class="prose">
{p["body"]}
  </article>
</div>
""" + footer(guides)


def hub(guides):
    cards = "\n".join(f"""      <a class="card reveal" href="/{g["path"]}">
        <div class="icon">{ICONS[g.get("icon", "box")]}</div>
        <h2>{esc(g["h1"])}</h2>
        <p>{esc(g["description"])}</p>
        <span class="more">Read the guide &rarr;</span>
      </a>""" for g in guides)
    p = {"path": "guides", "title": "Shopify bundle and upsell guides | Cartezy",
         "description": "Practical guides to product bundles, quantity breaks, free gifts and upsells on Shopify: what to offer, how to price it and how to set it up."}
    return head(p, [ORG]) + header("guides") + f"""<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Guides</span>
    <h1 class="h1">Bundles and upsells on Shopify, explained</h1>
    <p class="lead">How to choose an offer, price it so it still makes money, and set it up without breaking your cart, your discounts or your fulfilment.</p>
  </div>
</section>
<section class="section" style="padding-top:24px">
  <div class="wrap"><div class="cards">
{cards}
  </div></div>
</section>
""" + footer(guides)


def sitemap(pages, guides):
    urls = [("", "1.0")] + [(p["path"], "0.6") for p in pages if not p.get("noindex") and p["path"] != ""] \
        + [("guides", "0.7")] + [(g["path"], "0.8") for g in guides] \
        + [("docs", "0.7")] + [("docs/" + d["slug"], "0.6") for d in DOCS]
    rows = "\n".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>" for u, pr in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}\n</urlset>\n'


# ---------------------------------------------------------------- docs: one page and one film per function
import sys
sys.path.insert(0, str(ROOT / "content"))
from docs_pages import DOCS  # noqa: E402

SIZES = json.loads((ROOT / "assets/img/docs/sizes.json").read_text())
VID = ROOT / "assets/video/docs"


def has_film(d):
    return bool(d.get("film")) and (VID / f'{d["film"]}.mp4').exists()


def shot(m):
    name, alt = m.group(1), m.group(2)
    w, h = SIZES[name]
    small = f"/assets/img/docs/{name}-720.webp 720w, " if (ROOT / f"assets/img/docs/{name}-720.webp").exists() else ""
    return (f'<figure class="doc-shot"><a href="/assets/img/docs/{name}.webp"><img src="/assets/img/docs/{name}.webp" '
            f'srcset="{small}/assets/img/docs/{name}.webp {w}w" sizes="(max-width: 760px) 100vw, 720px" '
            f'width="{w}" height="{h}" alt="{esc(alt)}" loading="lazy" decoding="async"></a></figure>')


def film_tag(f, title, small=False):
    poster = f"/assets/video/docs/{f}-640.webp" if small else f"/assets/video/docs/{f}.jpg"
    return (f'<video class="doc-film" controls playsinline preload="none" poster="{poster}" '
            f'width="1280" height="720" aria-label="{esc(title)}"><source src="/assets/video/docs/{f}.mp4" type="video/mp4">'
            f'<track kind="captions" src="/assets/video/docs/{f}.vtt" srclang="en" label="English" default></video>')


def first_shot(d):
    m = re.search(r"SHOT:([\w-]+)", "".join(x[2] for x in d["sections"]))
    return BASE + (f"assets/img/docs/{m.group(1)}.webp" if m else "og.png")


def doc_page(i, d, guides):
    path = "docs/" + d["slug"]
    url = BASE + path
    nxt = DOCS[(i + 1) % len(DOCS)]
    body = ""
    for sid, h, html_ in d["sections"]:
        html_ = re.sub(r"\{\{SHOT:([\w-]+)\|([^}]+)\}\}", shot, html_).replace("{{INSTALL}}", INSTALL)
        body += f'\n<h2 id="{sid}">{esc(h)}</h2>{html_}\n'
    toc = "\n".join(f'      <li><a href="#{sid}">{esc(h)}</a></li>' for sid, h, _ in d["sections"])
    film = ""
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": d["title"], "description": d["desc"],
           "dateModified": TODAY, "mainEntityOfPage": url, "author": {"@type": "Organization", "name": "Cartezy"}, "publisher": ORG,
           "image": first_shot(d)},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
              {"@type": "ListItem", "position": 2, "name": "Docs", "item": BASE + "docs"},
              {"@type": "ListItem", "position": 3, "name": d["nav"], "item": url}]}]
    if has_film(d):
        film = film_tag(d["film"], d["title"])
        ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": d["title"], "description": d["desc"],
                   "thumbnailUrl": f'{BASE}assets/video/docs/{d["film"]}.jpg', "contentUrl": f'{BASE}assets/video/docs/{d["film"]}.mp4',
                   "uploadDate": "2026-12-14"})
    side = "\n".join(f'      <li><a href="/docs/{o["slug"]}"{CUR if o is d else ""}>{esc(o["nav"])}</a></li>' for o in DOCS)
    p = {"path": path, "title": f'{d["title"]} | Cartezy docs', "description": d["desc"], "og_type": "article"}
    return head(p, ld) + header("docs") + f"""
<section class="page-hero doc-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/docs">Docs</a> / <span aria-current="page">{esc(d["nav"])}</span></nav>
    <h1 class="h1" style="max-width:860px">{esc(d["title"])}</h1>
    <p class="lead">{esc(d["lede"])}</p>
  </div>
</section>
<div class="wrap article-grid">
  <aside class="toc" aria-label="On this page">
    <h2>On this page</h2>
    <ol>
{toc}
    </ol>
    <h2 class="toc-more">All docs</h2>
    <ol>
{side}
    </ol>
  </aside>
  <article class="prose docs-prose">
{film}{body}
    <p class="doc-next">Next: <a href="/docs/{nxt["slug"]}">{esc(nxt["nav"])} &rarr;</a></p>
  </article>
</div>
""" + footer(guides)


def docs_hub(guides):
    films = [d for d in DOCS if has_film(d)]
    desc = "Step-by-step Cartezy setup with real screenshots and short videos: getting started, every offer type, the cart drawer, offer A/B tests and analytics."
    ld = [ORG, {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Cartezy docs", "url": BASE + "docs", "description": desc}] + [
        {"@context": "https://schema.org", "@type": "VideoObject", "name": d["title"], "description": d["desc"],
         "thumbnailUrl": f'{BASE}assets/video/docs/{d["film"]}.jpg', "contentUrl": f'{BASE}assets/video/docs/{d["film"]}.mp4',
         "uploadDate": "2026-12-14"} for d in films]
    cards = "\n".join(f"""      <a class="card doc-card" href="/docs/{d["slug"]}">
        <h2>{esc(d["nav"])}</h2>
        <p>{esc(d["lede"])}</p>
        <span class="more">Read the steps &rarr;</span>
      </a>""" for d in DOCS)
    vids = "\n".join(f"""      <figure class="film-card">{film_tag(d["film"], d["title"], small=True)}
        <figcaption><a href="/docs/{d["slug"]}">{esc(d["nav"])}</a></figcaption></figure>""" for d in films)
    vsec = f"""
<section class="section" aria-labelledby="films-h" style="padding-top:0">
  <div class="wrap">
    <h2 class="h2" id="films-h">Watch how each one works</h2>
    <div class="film-grid">
{vids}
    </div>
  </div>
</section>""" if films else ""
    p = {"path": "docs", "title": "Cartezy docs: set up bundles, quantity breaks, gifts and upsells", "description": desc}
    return head(p, ld) + header("docs") + f"""
<section class="page-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span aria-current="page">Docs</span></nav>
    <h1 class="h1">Set up Cartezy</h1>
    <p class="lead">Every page uses screenshots of the real app, and most have a short video. Start with getting started, then open the offer you want.</p>
  </div>
</section>
<section class="section" style="padding-top:24px">
  <div class="wrap"><div class="cards doc-cards">
{cards}
  </div></div>
</section>{vsec}
""" + footer(guides)


def main():
    allp = load()
    guides = sorted([p for p in allp if p.get("kind") == "guide"], key=lambda p: p.get("order", 99))
    pages = [p for p in allp if p.get("kind") != "guide"]
    for g in guides:
        (ROOT / f'{g["path"]}.html').write_text(guide_page(g, guides))
    for p in pages:
        out = head(p, p.get("jsonld", [ORG])) + header(p.get("active", "")) + p["body"].replace("{{INSTALL}}", INSTALL) \
            + footer(guides, cta=p.get("cta", True))
        (ROOT / p["file"]).write_text(out)
    (ROOT / "guides.html").write_text(hub(guides))
    (ROOT / "docs").mkdir(exist_ok=True)
    for i, d in enumerate(DOCS):
        (ROOT / f'docs/{d["slug"]}.html').write_text(doc_page(i, d, guides))
    hub_html = docs_hub(guides)
    (ROOT / "docs.html").write_text(hub_html)
    (ROOT / "docs/index.html").write_text(hub_html)  # GitHub Pages may send /docs to the folder
    (ROOT / "sitemap.xml").write_text(sitemap(pages, guides))
    print(f"built {len(pages)} pages, {len(guides)} guides, guides.html, sitemap.xml")


if __name__ == "__main__":
    main()
