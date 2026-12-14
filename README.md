# sellify-website

Static marketing site for Cartezy (Shopify bundles and upsells app). No framework, no build step beyond `build.py`.

- **Domain:** `https://cartezy.store` is a **placeholder**. When the real domain is chosen, replace it in `build.py` (`BASE`), `robots.txt`, `llms.txt` and re-run `python3 build.py`.
- **Install link:** `https://apps.shopify.com/sellify` is a placeholder until the listing is live (`INSTALL` in `build.py`, plus guide bodies in `content/`).
- **Support email:** `aayushat902@gmail.com` / `aayushat902@gmail.com` placeholders.

## Edit and build
All HTML pages are generated. Edit `content/*.html`, then run:

```
python3 build.py
```

- `content/page-*.html` → `index.html`, `docs.html`, `privacy.html`, `404.html` (meta block says which file).
- `content/<slug>.html` with `"kind": "guide"` → `<slug>.html`, listed on `guides.html`, with TOC, Article/Breadcrumb/FAQ JSON-LD (`<h3 class="q">` + `<p>` pairs become FAQ entries).
- `sitemap.xml` is regenerated each build.
- `{{ICON:name}}` expands to inline SVG icons defined in `build.py`; `{{INSTALL}}` to the install URL.

Shared files: `site.css`, `main.js` (nav, reveal, offer tabs, hero animation; respects reduced motion), `assets/` (logo, favicons).

## OG image
`og.png` (1200x630) is rendered from `_og/og.html` with headless Chrome:

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --hide-scrollbars --window-size=1200,630 --screenshot=og.png _og/og.html
```

## Preview locally
`python3 -m http.server 8080` then open http://localhost:8080 (clean URLs like `/docs` only work on Vercel; locally use `/docs.html`).

## Deploy
Vercel, static. `vercel.json` sets clean URLs, cache headers and security headers; `404.html` is served for missing pages.
