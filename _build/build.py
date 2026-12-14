#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the ATOMAT LAB shop from content.py into out/.

    python3 _build/build.py           # regenerates the pages in the repo root
    python3 _build/build.py --check   # same, plus verifies every media path and link resolves
"""
from __future__ import annotations

import json
import math
import pathlib
import re
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import content as C  # noqa: E402
from html import escape as E  # noqa: E402

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
OUT = ROOT          # the pages are generated straight into the repo root
MEDIA = "media"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
         'family=Archivo:wdth,wght@62..125,400..800&family=IBM+Plex+Mono:wght@400;500&display=swap">')

NAV = [("index.html", "Home"), ("shop.html", "Shop"), ("about.html", "About"),
       ("contact.html", "Contact")]


# ---------------------------------------------------------------- small helpers
def tag(text: str, kind: str = "") -> str:
    cls = "tag" + (" " + kind if kind else "")
    return f'<span class="{cls}">{text}</span>'


def sm(path: str) -> str:
    """The 800px variant that sits next to every imported photo."""
    p = pathlib.PurePosixPath(path)
    return str(p.with_suffix("")) + ".sm" + p.suffix


def media(path: str, small: bool = False) -> str:
    return f"{MEDIA}/{sm(path) if small else path}"


def ruler(lo: int = 10, hi: int = 17000, light: bool = False) -> str:
    """Logarithmic frequency axis used in place of a plain rule."""
    l0, l1 = math.log10(lo), math.log10(hi)
    parts = []
    labels = {10: "10 Hz", 100: "100", 1000: "1 k", 10000: "10 k"}
    dec = 1
    while True:
        f0 = 10 ** dec
        if f0 > hi:
            break
        for k in range(1, 10):
            f = k * f0
            if f > hi or f < lo:
                continue
            x = (math.log10(f) - l0) / (l1 - l0) * 100
            major = k == 1
            parts.append(f'<i class="{"maj" if major else ""}" style="left:{x:.2f}%"></i>')
            if major and f in labels and x < 88:
                parts.append(f'<b style="left:calc({x:.2f}% + 4px)">{labels[f]}</b>')
        dec += 1
    parts.append('<i class="maj" style="left:calc(100% - 1px)"></i>')
    khz = f"{hi / 1000:g} kHz"
    parts.append(f'<b class="end" style="left:calc(100% - 4px)">{khz}</b>')
    return f'<div class="ruler{" light" if light else ""}" aria-hidden="true">{"".join(parts)}</div>'


def stage(product: dict, cls: str = "", label: bool = True, lazy: bool = False) -> str:
    """Circular turntable: the rotation loop when there is one, otherwise a photo."""
    inner_cls = f"stage {cls}".strip()
    if product.get("loop"):
        poster = media(product["loop"] + ".jpg")
        body = (f'<video src="{media(product["loop"] + ".mp4")}" poster="{poster}" '
                f'autoplay muted loop playsinline preload="{"none" if lazy else "metadata"}" '
                f'aria-label="{product["name"]} rotating"></video>')
        chip = tag("360° ↻", "acc")
    else:
        inner_cls += " fill"
        lz = ' loading="lazy"' if lazy else ""
        body = f'<img src="{media(product["hero"], small=True)}" alt="{C.alt(product, product["hero"])}"{lz}>'
        chip = tag(product["serial"], "acc")
    tag_html = f'<span class="stage-tag">{chip}</span>' if label else ""
    return f'<div class="stage-wrap"><div class="{inner_cls}">{body}</div>{tag_html}</div>'


def thumb(product: dict) -> str:
    """Small circular thumb for index rows and cart lines."""
    if product.get("loop"):
        return (f'<video src="{media(product["loop"] + ".mp4")}" poster="{media(product["loop"] + ".jpg")}" '
                f'autoplay muted loop playsinline preload="none" aria-hidden="true"></video>')
    return f'<img src="{media(product["hero"], small=True)}" alt="{C.alt(product, product["hero"])}" loading="lazy">'


def eur(cents: int) -> str:
    return f"€{cents / 100:.0f}" if cents % 100 == 0 else f"€{cents / 100:.2f}"


# ---------------------------------------------------------------- chrome
def head(title: str, desc: str, canonical: str, *, og_image: str, og_type: str = "website",
         extra: str = "") -> str:
    img = f"{C.SITE}/{og_image}"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{C.SITE}/{canonical}">
<link rel="icon" href="{media('favicon.png')}">
<link rel="apple-touch-icon" href="{media('logo.png')}">
<meta name="theme-color" content="#e4e3dd">
<meta property="og:site_name" content="ATOMAT LAB">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{C.SITE}/{canonical}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{img}">
{FONTS}
<link rel="stylesheet" href="assets/shop.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(active: str) -> str:
    cur = lambda h: ' aria-current="page"' if h == active else ""
    links = "".join(f'<a href="{h}"{cur(h)}>{t}</a>' for h, t in NAV)
    mlinks = "".join(f'<a href="{h}"{cur(h)}>{t}</a>' for h, t in NAV)
    return f"""<header class="head">
  <a class="brand" href="index.html" aria-label="ATOMAT LAB home">
    <img src="{media('logo-rotating.png', small=True)}" alt="" width="40" height="40">
    <span>Atomat Lab</span>
  </a>
  <nav class="nav" aria-label="Main">{links}</nav>
  <a class="cart-link" href="cart.html">
    <span>Cart</span><span class="badge zero" data-cart-count>0</span>
  </a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Open menu">
    <span></span><span></span><span></span>
  </button>
</header>
<div class="menu" id="menu" hidden>
  <div class="menu-top">
    <span class="tag">Atomat Lab</span>
    <button class="menu-close" type="button">Close ×</button>
  </div>
  <nav aria-label="Mobile">{mlinks}<a href="cart.html">Cart <span class="badge zero" data-cart-count style="vertical-align:middle">0</span></a></nav>
  <div class="menu-foot">{ruler()}<p class="note" style="margin-top:14px">{C.TAGLINE} · {C.EMAIL}</p></div>
</div>
"""


def footer() -> str:
    shop = "".join(f'<li><a href="{p["slug"]}.html">{p["name"]}</a></li>' for p in C.PRODUCTS)
    shop += "".join(f'<li><a href="{a["url"]}">{a["name"].title()} <span class="note">app</span></a></li>' for a in C.APPS)
    legal = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in
                    [("termsofservice.html", "Terms of service"), ("privacypolicy.html", "Privacy policy"),
                     ("refundpolicy.html", "Refund policy")])
    social = "".join(f'<li><a href="{u}" rel="me noopener" target="_blank">{n} <span class="note">{h}</span></a></li>'
                     for n, h, u in C.SOCIALS[:4])
    return f"""<footer class="foot wrap">
{ruler()}
<div class="foot-grid">
  <div>
    <img class="mark-big" src="{media('textlogo.png', small=True)}" alt="ATOMAT LAB">
    <p class="note" style="margin-top:14px">Handmade in Bucharest<br>Ships to {len(C.SHIPPING)} countries</p>
  </div>
  <div><h3>Instruments</h3><ul>{shop}</ul></div>
  <div><h3>Elsewhere</h3><ul>{social}</ul></div>
  <div><h3>Legal</h3><ul>{legal}</ul>
    <p style="margin-top:14px"><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p>
  </div>
</div>
<div class="foot-note">
  <span class="note">© ATOMAT LAB — {C.TAGLINE}</span>
  <div class="pay">
    <img src="{media('pay-stripe.png', small=True)}" alt="Stripe">
  </div>
</div>
</footer>
<script src="assets/shop.js"></script>
</body>
</html>
"""


def lightbox() -> str:
    return """<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="Photo">
  <button class="lb-close" type="button">Close ×</button>
  <button class="lb-prev" type="button" aria-label="Previous">←</button>
  <img src="" alt="">
  <button class="lb-next" type="button" aria-label="Next">→</button>
  <span class="lb-count"></span>
</div>
"""


def buy_button(p: dict, cls: str) -> str:
    slug = p["slug"]
    if p.get("soldout"):
        return f'<button class="{cls} out" type="button" data-add="{slug}">Sold out</button>'
    return f'<button class="{cls}" type="button" data-add="{slug}">Add to cart +</button>'


def row(p: dict, first: bool = False) -> str:
    specs = "<br>".join(p["grid_specs"])
    return f"""<div class="row" data-cat="{p['cat']}">
  <span class="row-serial">{tag(p['serial'])}</span>
  <a class="row-thumb" href="{p['slug']}.html" aria-label="{p['name']}">{thumb(p)}</a>
  <div class="row-name">
    <a class="t" href="{p['slug']}.html">{p['name']}</a>
    <span class="d">{p['tagline']}</span>
  </div>
  <div class="row-specs">{specs}</div>
  <span class="row-price">{eur(p['price'])}</span>
  <span class="row-buy">{buy_button(p, 'btn solid' if first else 'btn')}</span>
</div>"""


def app_row(a: dict) -> str:
    specs = "<br>".join(a["grid_specs"])
    return f"""<div class="row" data-cat="app">
  <span class="row-serial">{tag(a['serial'])}</span>
  <a class="row-thumb app" href="{a['url']}" aria-label="{a['name']}"><img src="{media(a['icon'], small=True)}" alt="Transmit OSC app icon" loading="lazy"></a>
  <div class="row-name">
    <a class="t" href="{a['url']}">{a['name']}</a>
    <span class="d">{a['tagline']}</span>
  </div>
  <div class="row-specs">{specs}</div>
  <span class="row-price">{a['price_label']}<span class="row-price-note">{a['price_note']}</span></span>
  <span class="row-buy"><a class="btn" href="{a['url']}">View app →</a></span>
</div>"""


# ---------------------------------------------------------------- pages
def page_home() -> str:
    rows = "".join(row(p, i == 0) for i, p in enumerate(C.PRODUCTS))
    f5 = C.BY_SLUG["field5"]
    reviews = [(p["review"][0], p["name"]) for p in C.PRODUCTS if p.get("review")][:3]
    quotes = "".join(f"""<figure class="card quote">
  <blockquote>“{text}”</blockquote>
  <figcaption>{name} — verified buyer</figcaption>
</figure>""" for text, name in reviews)
    org = json.dumps({
        "@context": "https://schema.org", "@type": "Organization", "name": "ATOMAT LAB",
        "url": C.SITE + "/", "logo": f"{C.SITE}/{media('logo.png')}", "email": C.EMAIL,
        "description": C.HOME_HERO,
        "sameAs": [u for _n, _h, u in C.SOCIALS],
    }, indent=1)
    return (head("ATOMAT LAB — Handmade Contact Microphones · Tools That Listen",
                 "ATOMAT LAB builds handmade contact microphones, EMF microphones and tools for field "
                 "recording, sound art and experimental music. Handmade in the EU, shipped worldwide.",
                 "", og_image=media("field5-shop.jpg"),
                 extra=f'<script type="application/ld+json">{org}</script>\n')
            + header("index.html") + f"""
<main id="main">
<div class="wrap">
  <section class="hero">
    <div class="hero-copy">
      <div class="tags">{tag('Handmade in Bucharest')}{tag(f'Ships to {len(C.SHIPPING)} countries')}</div>
      <h1>Tools<br>that <span class="mark">listen</span></h1>
      <p class="lead">{C.HOME_HERO}</p>
      <div class="hero-cta">
        <a class="btn big solid" href="#instruments">See the instruments ↓</a>
        <a class="btn big" href="{f5['slug']}.html">Start with FIELD5</a>
      </div>
    </div>
    <div class="hero-stage">{stage(f5)}</div>
  </section>

  <section class="sec" id="instruments">
    <div class="sec-head">
      <h2>Instruments</h2>
      <span class="m" data-rowcount>{len(C.PRODUCTS)} items</span>
    </div>
    <div class="rows">{rows}</div>
    <p class="note" style="margin-top:14px">{C.SHIP_NOTE}</p>
  </section>

  <section class="sec">
    <div class="sec-head"><h2>What they hear</h2><span class="m">Recorded with ATOMAT LAB mics</span></div>
    {ruler()}
    <div class="sc" style="margin-top:20px">
      <iframe title="FIELD5 sound samples on SoundCloud" loading="lazy" scrolling="no" frameborder="no"
        allow="autoplay" src="https://w.soundcloud.com/player/?url=https%3A//api.soundcloud.com/playlists/soundcloud%253Aplaylists%253A{f5['playlist']}&color=%23151515&auto_play=false&hide_related=true&show_comments=false&show_user=true&show_reposts=false&show_teaser=false"></iframe>
      <p class="note" style="margin-top:10px"><a href="https://soundcloud.com/atomat-lab" target="_blank" rel="noopener">ATOMAT LAB on SoundCloud →</a></p>
    </div>
  </section>

  <section class="sec">
    <div class="sec-head"><h2>From the workbench</h2><span class="m">Trial, error, oscilloscopes</span></div>
    <div class="duo">
      <figure style="margin:0"><img src="{media('about-studio.jpg', small=True)}" alt="The ATOMAT LAB workbench" loading="lazy"></figure>
      <div class="card" style="justify-content:space-between">
        <div>
          <h3>Between artistic research and instrument making</h3>
          <p style="margin-top:12px">Every mic is soldered, sealed and tested by hand. Interactive programming,
          electronics, 3D printing and sound research all merge into the same practice.</p>
        </div>
        <a class="btn" href="about.html">Read the story →</a>
      </div>
    </div>
  </section>

  <section class="sec">
    <div class="sec-head"><h2>User feedback</h2><span class="m">★★★★★</span></div>
    <div class="trio">{quotes}</div>
  </section>
</div>
</main>
""" + footer())


def page_shop() -> str:
    rows = "".join(row(p) for p in C.PRODUCTS) + "".join(app_row(a) for a in C.APPS)
    chips = "".join(f'<button type="button" data-filter="{k}" aria-pressed="false">{t}</button>'
                    for k, t in C.FILTERS)
    chips += '<button type="button" class="soon" disabled>Preamps — soon</button>'
    return (head("Shop — Contact Microphones &amp; EMF Mics | ATOMAT LAB",
                 "Shop handmade contact microphones, submersible piezo mics and EMF microphones for field "
                 "recording and experimental sound. In stock, shipped from the EU.",
                 "shop.html", og_image=media("field5-shop.jpg"),
                 extra='<script type="application/ld+json">' + json.dumps({
                     "@context": "https://schema.org", "@type": "ItemList", "name": "ATOMAT LAB instruments",
                     "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{C.SITE}/{p['slug']}.html",
                                          "name": p["name"]} for i, p in enumerate(C.PRODUCTS)]},
                     ensure_ascii=False) + "</script>\n")
            + header("shop.html") + f"""
<main id="main">
<div class="wrap">
  <section style="padding:clamp(34px,5vw,72px) 0 0">
    <div class="tags" style="margin-bottom:18px">{tag('Ready to ship')}{tag('14-day EU returns')}</div>
    <h1 style="font-size:clamp(38px,6vw,84px)">Instruments</h1>
    <p class="lead" style="max-width:52ch;margin-top:18px">Handmade contact microphones and EMF microphones
    for field recording and experimental sound.</p>
  </section>

  <section class="sec">
    <div class="sec-head">
      <div class="filters">{chips}</div>
      <span class="m" data-rowcount>{len(C.PRODUCTS) + len(C.APPS)} items</span>
    </div>
    <div class="rows">{rows}</div>
    <p class="note" style="margin-top:14px">{C.SHIP_NOTE}</p>
  </section>

  <section class="sec">
    {ruler()}
    <div class="trio" style="margin-top:24px">
      <div class="card"><span class="m">01</span><h3>Pick a mic</h3><p>CRT1 to start, CRT2 for water and
      velcro attachment, ERT for electromagnetic fields, FIELD5 when you want a Swiss Army knife for contact
      recording and experiments, powered by 48V phantom over XLR.</p></div>
      <div class="card"><span class="m">02</span><h3>It ships fast</h3><p>Every mic is already built, sealed
      and tested, so your order goes out quickly.</p>
      <p class="note" style="margin-top:10px">CRT1 — 10 Hz–17 kHz · waterproof piezo · 6.3 mm TS · 1 m · 13 g<br>
      CRT2 — 10 Hz–15 kHz · submersible, copper-shielded · 6.3 mm TS · 1.5 m · 55 g<br>
      ERT — 10 Hz–18 kHz · double inductors · 6.3 mm jack · 1 m<br>
      FIELD5 — 10 Hz–17 kHz · 48V phantom · Neutrik XLR · 2 m · 87 g</p></div>
      <div class="card"><span class="m">03</span><h3>Plug in and listen</h3><p>Straight into any recorder or
      interface.</p></div>
    </div>
  </section>
</div>
</main>
""" + footer())


def product_schema(p: dict) -> dict:
    """schema.org Product for Google (rich results, Shopping): every photo, per-country shipping, returns."""
    import datetime
    countries = [code for code, _n, _c in C.SHIPPING]
    return {
        "@context": "https://schema.org", "@type": "Product", "name": p["name"],
        "sku": p["serial"], "mpn": p["serial"],
        "image": [f"{C.SITE}/{media(g)}" for g in dict.fromkeys([p["hero"]] + p["gallery"])],
        "description": p["schema_desc"], "brand": {"@type": "Brand", "name": "ATOMAT LAB"},
        "category": "Electronics > Audio > Audio Components > Microphones" if p["cat"] == "mic"
                    else "Electronics > Audio > Audio Accessories",
        "url": f"{C.SITE}/{p['slug']}.html",
        "offers": {
            "@type": "Offer", "url": f"{C.SITE}/{p['slug']}.html", "priceCurrency": "EUR",
            "price": f"{p['price'] / 100:.2f}",
            "priceValidUntil": f"{datetime.date.today().year + 1}-12-31",
            "availability": "https://schema.org/" + ("OutOfStock" if p.get("soldout") else "InStock"),
            "itemCondition": "https://schema.org/NewCondition",
            "seller": {"@type": "Organization", "name": "ATOMAT LAB SRL", "url": C.SITE + "/"},
            "shippingDetails": [{
                "@type": "OfferShippingDetails",
                "shippingRate": {"@type": "MonetaryAmount", "value": f"{cents / 100:.2f}", "currency": "EUR"},
                "shippingDestination": {"@type": "DefinedRegion", "addressCountry": code},
            } for code, _name, cents in C.SHIPPING],
            "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy", "applicableCountry": countries,
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 14, "returnMethod": "https://schema.org/ReturnByMail",
            },
        },
    }


def page_product(p: dict) -> str:
    specs = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in p["specs"])
    values = "".join(f'<div class="card"><span class="m">{i + 1:02d}</span><h3>{t}</h3><p>{d}</p></div>'
                     for i, (t, d) in enumerate(p["values"]))
    gal = "".join(f"""<figure><img src="{media(g, small=True)}" data-full="{media(g)}"
      alt="{C.alt(p, g, i)}" loading="lazy"></figure>""" for i, g in enumerate(p["gallery"]))
    thumbs = "".join(f"""<button type="button" data-thumb="{media(g)}" data-alt="{C.alt(p, g, i)}"
      aria-label="Show photo {i + 1}"><img src="{media(g, small=True)}" alt="{C.alt(p, g, i)}" loading="lazy"></button>"""
                     for i, g in enumerate(p["gallery"][:4]))
    quote = ""
    if p.get("review"):
        quote = f"""<figure class="quote">
  <blockquote>“{p['review'][0]}”</blockquote><figcaption>{p['review'][1]}</figcaption></figure>"""
    if p.get("playlist"):
        samples = f"""<div class="sc">
  <iframe title="{p['name']} sound samples on SoundCloud" loading="lazy" scrolling="no" frameborder="no"
    allow="autoplay" src="https://w.soundcloud.com/player/?url=https%3A//api.soundcloud.com/playlists/soundcloud%253Aplaylists%253A{p['playlist']}&color=%23151515&auto_play=false&hide_related=true&show_comments=false&show_user=true&show_reposts=false&show_teaser=false"></iframe>
  <p class="note" style="margin-top:10px"><a href="{p['playlist_url']}" target="_blank" rel="noopener">ATOMAT LAB · {p['playlist_name']} →</a></p>
</div>"""
    else:
        samples = '<div class="soon-box"><span class="m">Sound samples — coming soon</span></div>'
    schema = json.dumps(product_schema(p), indent=1, ensure_ascii=False)
    spec_ruler = ruler(*p["freq"]) if p.get("freq") else ""
    return (head(p["seo_title"], p["seo_desc"], f"{p['slug']}.html",
                 og_image=media(p["gallery"][0]), og_type="product",
                 extra=f'<script type="application/ld+json">{schema}</script>\n')
            + header("shop.html") + f"""
<main id="main">
<div class="wrap">
  <nav class="crumb" aria-label="Breadcrumb">
    <a href="shop.html">Instruments</a><span>/</span><span>{p['name']}</span>
    <span style="margin-left:auto">{tag(p['serial'])}</span>
  </nav>

  <section class="prod">
    <div class="prod-media">
      <div data-main-media>{stage(p, label=True)}</div>
      <div class="prod-thumbs">{thumbs}</div>
    </div>
    <div class="prod-copy">
      <div class="tags">{tag(p['tagline'])}</div>
      <h1>{p['name']}</h1>
      <p class="lead">{p['claim']}</p>
      <p>{p['body']}</p>
      <div class="buy">
        <span class="price">{eur(p['price'])}</span>{tag('Sold out — coming back soon', 'ghost') if p.get('soldout') else ''}
        {buy_button(p, 'btn big solid')}
        <a class="btn big" href="cart.html">Cart →</a>
      </div>
      {'' if p.get('soldout') else f'<p class="note">{C.SHIP_NOTE}</p>'}
      {quote}
    </div>
  </section>

  <section class="sec">
    <div class="duo">
      <div>
        <div class="sec-head"><h2>Specifications</h2></div>
        {spec_ruler}
        <table class="spec-table">{specs}</table>
        <h3 style="margin-top:28px">What’s included</h3>
        <p style="margin-top:8px">{p['included']}</p>
      </div>
      <div>
        <div class="sec-head"><h2>Sound samples</h2></div>
        {samples}
      </div>
    </div>
  </section>

  <section class="sec">
    <div class="trio">{values}</div>
  </section>

  <section class="sec">
    <div class="sec-head"><h2>Gallery</h2><span class="m">{len(p['gallery'])} photos · click to enlarge</span></div>
    <div class="gal">{gal}</div>
  </section>

  <section class="sec">
    {ruler()}
    <div class="sec-head" style="margin-top:18px"><h2>More instruments</h2><a class="btn" href="shop.html">All →</a></div>
    <div class="rows">{"".join(row(o) for o in C.PRODUCTS if o['slug'] != p['slug'])}</div>
  </section>
</div>
</main>
""" + lightbox() + footer())


def page_cart() -> str:
    opts = "".join(f'<option value="{c}">{n} — {eur(f)}</option>' for c, n, f in C.SHIPPING)
    return (head("Cart — ATOMAT LAB", "Your ATOMAT LAB cart: handmade contact and EMF microphones, "
                                      "handmade and shipped from Romania.",
                 "cart.html", og_image=media("field5-shop.jpg"))
            + header("cart.html") + f"""
<main id="main">
<div class="wrap">
  <section style="padding:clamp(34px,5vw,64px) 0 0">
    <h1 style="font-size:clamp(38px,6vw,78px)">Cart</h1>
  </section>
  <section class="sec">
    <div class="cart-grid">
      <div>
        <div class="rows" id="cartList"></div>
        <p class="note" style="margin-top:16px">{C.SHIP_NOTE}</p>
      </div>
      <aside class="totals">
        <div class="field">
          <label for="country">Shipping country</label>
          <select id="country" name="country">
            <option value="">Select a country…</option>
            {opts}
          </select>
          <p class="err" id="shipErr" hidden>Please choose a shipping country.</p>
        </div>
        <dl>
          <dt>Subtotal</dt><dd id="sub">€0.00</dd>
          <dt>Shipping</dt><dd id="fee">—</dd>
        </dl>
        <div class="grand"><span class="m">Total</span><b id="grand">€0.00</b></div>
        <button class="btn big solid block" type="button" id="checkout" disabled>Checkout →</button>
        <p class="note">Payments handled by Stripe. Prices and shipping are confirmed on the
        server, so what you see here is what you pay.</p>
      </aside>
    </div>
  </section>
</div>
</main>
""" + footer())


def page_about() -> str:
    paras = "".join(f"<p>{t}</p>" for t in C.ABOUT)
    return (head("About — ATOMAT LAB | Handmade Listening Tools",
                 "The story of ATOMAT LAB: handmade microphones and listening tools born from interactive "
                 "sound installations, texture recording and DIY electronics.",
                 "about.html", og_image=media("about-studio.jpg"))
            + header("about.html") + f"""
<main id="main">
<div class="wrap">
  <section style="padding:clamp(34px,5vw,72px) 0 0">
    <div class="tags" style="margin-bottom:18px">{tag('Since 2020')}{tag('Bucharest')}</div>
    <h1 style="font-size:clamp(38px,6vw,84px)">Listening to<br>what <span class="mark">vibrates</span></h1>
  </section>

  <section class="sec">
    <div class="duo">
      <div class="prose">{paras}</div>
      <div style="display:flex;flex-direction:column;gap:var(--gap)">
        <figure style="margin:0">
          <img src="{media('about-studio.jpg', small=True)}" alt="Hand-stencilled ATOMAT LAB FIELD5 sign" loading="lazy">
          <figcaption class="note" style="margin-top:8px">Stencilled by hand</figcaption>
        </figure>
        <figure style="margin:0">
          <video src="{media('loop-trt.mp4')}" poster="{media('loop-trt.jpg')}" autoplay muted loop playsinline
            preload="none" aria-label="TRT aural prototype"></video>
          <figcaption class="note" style="margin-top:8px">TRT — recording texture rather than sound</figcaption>
        </figure>
        <figure style="margin:0">
          <video src="{media('loop-osc.mp4')}" poster="{media('loop-osc.jpg')}" autoplay muted loop playsinline
            preload="none" aria-label="Oscilloscope reading a preamp"></video>
          <figcaption class="note" style="margin-top:8px">Seeing the signal before hearing it</figcaption>
        </figure>
        <figure style="margin:0">
          <img src="{media('about-beyondthenoise.jpg', small=True)}" alt="Beyond the Noise" loading="lazy">
          <figcaption class="note" style="margin-top:8px">Beyond the Noise</figcaption>
        </figure>
      </div>
    </div>
  </section>

  <section class="sec">
    {ruler()}
    <div class="sec-head" style="margin-top:18px"><h2>The instruments</h2><a class="btn" href="shop.html">Shop →</a></div>
    <div class="rows">{"".join(row(p) for p in C.PRODUCTS)}</div>
  </section>
</div>
</main>
""" + footer())


def page_contact() -> str:
    items = "".join(f"""<div class="card">
  <span class="m">{n}</span>
  <a class="x" style="font-size:22px" href="{u}" target="_blank" rel="noopener">{h}</a>
</div>""" for n, h, u in C.SOCIALS)
    return (head("Contact — ATOMAT LAB",
                 "Contact ATOMAT LAB about handmade contact microphones, EMF mics, custom builds and workshops.",
                 "contact.html", og_image=media("about-studio.jpg"))
            + header("contact.html") + f"""
<main id="main">
<div class="wrap">
  <section style="padding:clamp(34px,5vw,72px) 0 0">
    <h1 style="font-size:clamp(38px,6vw,84px)">Say <span class="mark">hello</span></h1>
    <p class="lead" style="max-width:48ch;margin-top:20px">{C.CONTACT_INTRO}</p>
    <p style="margin-top:24px"><a class="btn big solid" href="mailto:{C.EMAIL}">{C.EMAIL}</a></p>
  </section>
  <section class="sec">
    {ruler()}
    <div class="trio" style="margin-top:24px">{items}</div>
  </section>
</div>
</main>
""" + footer())


def page_success() -> str:
    return (head("Order confirmed — ATOMAT LAB", "Your ATOMAT LAB order is confirmed.",
                 "success.html", og_image=media("field5-shop.jpg"))
            + header("index.html") + f"""
<main id="main">
<div class="wrap">
  <section style="padding:clamp(40px,7vw,110px) 0 0;max-width:62ch">
    <div class="tags" style="margin-bottom:18px">{tag('Paid', 'acc')}</div>
    <h1 style="font-size:clamp(38px,6vw,84px)">Thank <span class="mark">you</span></h1>
    <p class="lead" style="margin-top:22px">Your order is in. A confirmation is on its way to your inbox from
    Stripe, and your instrument is packed and on its way within a few days.</p>
    <p style="margin-top:8px">If anything looks wrong, or you want to add to the order before it ships,
    write to <a href="mailto:{C.EMAIL}" style="text-decoration:underline">{C.EMAIL}</a>.</p>
    <div class="hero-cta" style="margin-top:28px">
      <a class="btn big solid" href="shop.html">Back to the instruments</a>
      <a class="btn big" href="index.html">Home</a>
    </div>
  </section>
  <section class="sec">{ruler()}</section>
</div>
</main>
""" + '<script>try { localStorage.removeItem("atomat_cart"); } catch (e) {}</script>\n' + footer())


POLICIES = [("privacypolicy.html", "Privacy policy", "Privacy Policy — ATOMAT LAB",
             "How ATOMAT LAB collects, uses and protects your personal information."),
            ("refundpolicy.html", "Refund policy", "Refund Policy — ATOMAT LAB",
             "Returns, refunds and the 14-day EU withdrawal period for ATOMAT LAB orders."),
            ("termsofservice.html", "Terms of service", "Terms of Service — ATOMAT LAB",
             "The terms that apply when you buy from ATOMAT LAB.")]


def page_policy(fname: str, label: str, title: str, desc: str) -> str:
    src = HERE / "policy" / fname
    body = src.read_text(encoding="utf-8").strip() if src.exists() else "<p>—</p>"
    # the extracted body carries its own <h1>; drop it, the page supplies one
    body = re.sub(r"<h1[^>]*>.*?</h1>", "", body, count=1, flags=re.S)
    return (head(title, desc, fname, og_image=media("field5-shop.jpg"))
            + header("index.html") + f"""
<main id="main">
<div class="wrap">
  <section style="padding:clamp(34px,5vw,64px) 0 0">
    <div class="tags" style="margin-bottom:16px">{tag('Legal')}</div>
    <h1 style="font-size:clamp(32px,4.6vw,60px)">{label}</h1>
  </section>
  <section class="sec">
    {ruler()}
    <div class="prose" style="margin-top:28px">{body}</div>
  </section>
</div>
</main>
""" + footer())


# ---------------------------------------------------------------- app pages
# Served at clean nested URLs (/transmit, /transmit/privacy …) as transmit/index.html,
# transmit/privacy/index.html …, so every local link on them is made root-absolute.
def rootify(html: str) -> str:
    return re.sub(r'((?:href|src|data-full|data-thumb)=")(?!https?:|mailto:|tel:|#|/|data:)', r"\1/", html)


def app_nav(a: dict, current: str) -> str:
    items = [("", "Overview"), ("/guide", "How to use"), ("/privacy", "Privacy"), ("/terms", "Terms")]
    out = []
    for sub, t in items:
        on = sub == current
        out.append(f'<a class="btn{" solid" if on else ""}" href="{a["url"]}{sub}"'
                   + (' aria-current="page"' if on else "") + f">{t}</a>")
    return "".join(out)


def store_buttons(a: dict) -> str:
    out = []
    for key, label in (("appstore_url", "App Store"), ("play_url", "Google Play")):
        if a.get(key):
            out.append(f'<a class="btn big solid" href="{a[key]}" rel="noopener" target="_blank">{label} ↗</a>')
        else:
            out.append(f'<span class="btn big out" aria-disabled="true">{label} — soon</span>')
    return "".join(out)


def page_app(a: dict) -> str:
    shots = "".join(f'<figure class="shot"><img src="{media(f)}" alt="{E(c)}" loading="lazy" width="660" height="1434">'
                    f'<figcaption class="note">{E(c)}</figcaption></figure>' for f, c in a["shots"])
    sends = [("Motion", "Acceleration, gyroscope, tilt, shake energy"),
             ("Audio", "Loudness, pitch, onsets, 8 bands — no sound leaves the phone"),
             ("Camera", "Face, body (13 points), hands, colour"),
             ("Place", "Compass, air pressure, location, outside temperature"),
             ("Controls", "16 faders, 16 pads, multitouch XY, keys, sequencer"),
             ("Gamepads", "Any Bluetooth game controller")]
    send_rows = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in sends)
    schema = json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Transmit OSC",
        "operatingSystem": "iOS, Android", "applicationCategory": "MultimediaApplication",
        "description": "Send your phone's sensors, camera tracking and controls as OSC to Max or TouchDesigner.",
        "url": f"{C.SITE}{a['url']}", "image": f"{C.SITE}/{media(a['icon'])}",
        "author": {"@type": "Person", "name": "Denis Flueraru"},
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
    }, indent=1)
    return (head("Transmit OSC — Your Phone's Sensors as OSC | ATOMAT LAB",
                 "Transmit OSC sends your phone's motion, audio, camera tracking, faders and pads as OSC to "
                 "Max/MSP, TouchDesigner and any OSC app. For workshops, performances and installations.",
                 a["url"].lstrip("/"), og_image=media("transmit-feature.jpg"),
                 extra=f'<script type="application/ld+json">{schema}</script>\n')
            + header("shop.html") + f"""
<main id="main">
<div class="wrap">
  <nav class="crumb" aria-label="Breadcrumb">
    <a href="shop.html">Shop</a><span>/</span><span>Apps</span><span>/</span><span>Transmit OSC</span>
    <span style="margin-left:auto">{tag(a['serial'])}</span>
  </nav>

  <section class="app-hero">
    <img class="app-icon" src="{media(a['icon'])}" alt="Transmit OSC app icon" width="512" height="512">
    <div class="prod-copy">
      <div class="tags">{tag('iPhone')}{tag('Android')}{tag('Free · full version €4.99', 'acc')}</div>
      <h1>Transmit OSC</h1>
      <p class="lead">Turn every phone in the room into an instrument. Motion, sound, face, body and hand tracking,
      faders and pads — sent as OSC over Wi-Fi to Max/MSP, TouchDesigner, Pure Data, Ableton or anything that speaks OSC.</p>
      <p>Made by atomat lab for workshops, performances and installations. Everyone types a name, scans a code,
      and every phone gets its own addresses — <code>/anna/motion/tilt</code> — so twelve phones never get mixed up.</p>
      <div class="buy">{store_buttons(a)}</div>
      <div class="app-nav">{app_nav(a, "")}</div>
    </div>
  </section>

  <section class="sec">
    <div class="sec-head"><h2>Screens</h2><span class="m">link · sense · play</span></div>
    <div class="shots">{shots}</div>
  </section>

  <section class="sec">
    <div class="duo">
      <div>
        <div class="sec-head"><h2>What it sends</h2></div>
        <table class="spec-table">{send_rows}</table>
      </div>
      <div>
        <div class="sec-head"><h2>Built for workshops</h2></div>
        <ul class="app-list">
          <li>Scan a QR code to connect in seconds</li>
          <li>Switch every sensor, and every part of it, on or off</li>
          <li>The computer talks back: rename faders, send messages, colour the screen, vibrate, flash</li>
          <li>Lock the screen — sensors keep sending</li>
          <li>Scenes, smoothing, record and loop, several receivers</li>
          <li>MIDI out over the network, USB or Bluetooth (full version)</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="sec">
    <div class="trio">
      <div class="card"><span class="m">Free</span><h3>Everything works</h3><p>All sensors and controls.
      Sending pauses for 10 seconds every 30 seconds, and MIDI out is off.</p></div>
      <div class="card"><span class="m">Full version · €4.99</span><h3>One time, for good</h3><p>No pauses, MIDI out.
      No subscription. Restore it on a new phone with the same store account.</p></div>
      <div class="card"><span class="m">Private</span><h3>No accounts, no tracking</h3><p>Your data only goes to the computer you
      choose. Camera and microphone are analysed on the phone. <a href="{a['url']}/privacy">Privacy policy →</a></p></div>
    </div>
  </section>

  <section class="sec">
    {ruler()}
    <div class="sec-head" style="margin-top:18px"><h2>Support</h2><a class="btn" href="{a['url']}/guide">How to use →</a></div>
    <p class="prose">Questions, a workshop setup, or something not working? Write to
    <a href="mailto:{C.EMAIL}">{C.EMAIL}</a> with your phone model and what you’re sending to.</p>
  </section>
</div>
</main>
""" + footer())


APP_DOCS = [("guide", "How to use Transmit OSC", "How to use",
             "Set up Transmit OSC: connect to Max or TouchDesigner, choose sensors, play, and the full list of OSC addresses."),
            ("privacy", "Transmit OSC — Privacy Policy", "Privacy policy",
             "What Transmit OSC does with motion, audio, camera and location data: it stays on your phone or goes only to your computer."),
            ("terms", "Transmit OSC — Terms of Use", "Terms of use",
             "The terms for using the Transmit OSC app and its one-time full version.")]


def page_app_doc(a: dict, key: str, title: str, label: str, desc: str) -> str:
    body = (HERE / "transmit" / f"{key}.html").read_text(encoding="utf-8").strip()
    dated = "" if key == "guide" else f'<p class="note" style="margin-top:14px">Last updated: {a["updated"]}</p>'
    return (head(f"{title} | ATOMAT LAB", desc, f"{a['url'].lstrip('/')}/{key}",
                 og_image=media("transmit-feature.jpg"))
            + header("shop.html") + f"""
<main id="main">
<div class="wrap">
  <nav class="crumb" aria-label="Breadcrumb">
    <a href="shop.html">Shop</a><span>/</span><a href="{a['url']}">Transmit OSC</a><span>/</span><span>{label}</span>
  </nav>
  <section style="padding:0">
    <div class="tags" style="margin-bottom:16px">{tag('Transmit OSC')}</div>
    <h1 style="font-size:clamp(32px,4.6vw,60px)">{label}</h1>
    {dated}
    <div class="app-nav" style="margin-top:22px">{app_nav(a, "/" + key)}</div>
  </section>
  <section class="sec">
    {ruler()}
    <div class="prose" style="margin-top:28px">{body}</div>
  </section>
</div>
</main>
""" + footer())


# ---------------------------------------------------------------- assets
def js_catalog() -> str:
    return json.dumps({p["slug"]: {"name": p["name"], "serial": p["serial"], "price": p["price"],
                                   "thumb": media(p["hero"], small=True),
                                   "soldout": bool(p.get("soldout"))}
                       for p in C.PRODUCTS}, indent=2)


def js_shipping() -> str:
    return json.dumps({c: f for c, _n, f in C.SHIPPING}, indent=2)


def api_catalog() -> str:
    return json.dumps({p["slug"]: {"name": p["name"], "tagline": p["tagline"], "serial": p["serial"],
                                   "price": p["price"], "image": media(p["gallery"][0], small=True),
                                   "soldout": bool(p.get("soldout"))}
                       for p in C.PRODUCTS}, indent=2)


def api_shipping() -> str:
    return json.dumps({c: {"name": n, "amount": f} for c, n, f in C.SHIPPING}, indent=2)


def lastmod(page: str) -> str:
    """Date the page last changed: today if the build just changed it, else its last commit."""
    import datetime, subprocess
    today = datetime.date.today().isoformat()
    try:
        if subprocess.run(["git", "diff", "--quiet", "HEAD", "--", page], cwd=OUT).returncode != 0:
            return today
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", page], cwd=OUT,
                             capture_output=True, text=True).stdout.strip()
        return out or today
    except OSError:
        return today


def sitemap() -> str:
    """(url, file, images) for every public page; cart and success pages stay out."""
    entries = [("", "index.html", [media("field5-shop.jpg")]),
               ("shop.html", "shop.html", []),
               ("about.html", "about.html", [media("about-studio.jpg")]),
               ("contact.html", "contact.html", [])]
    entries += [(f"{p['slug']}.html", f"{p['slug']}.html", [media(g) for g in p["gallery"]])
                for p in C.PRODUCTS]
    for a in C.APPS:
        base = a["url"].strip("/")
        entries.append((base, f"{base}/index.html", [media(a["icon"])] + [media(f) for f, _ in a["shots"]]))
        entries += [(f"{base}/{k}", f"{base}/{k}/index.html", []) for k, *_ in APP_DOCS]
    entries += [(f, f, []) for f in ("termsofservice.html", "privacypolicy.html", "refundpolicy.html")]

    rows = []
    for url, page, images in entries:
        imgs = "".join(f"\n    <image:image><image:loc>{C.SITE}/{i}</image:loc></image:image>"
                       for i in dict.fromkeys(images))
        rows.append(f"  <url>\n    <loc>{C.SITE}/{url}</loc>\n    <lastmod>{lastmod(page)}</lastmod>{imgs}\n  </url>\n")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
            '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
            + "".join(rows) + "</urlset>\n")


# ---------------------------------------------------------------- fair kiosk
# An iPad page for fairs at /fair: an attract screen, recordings to play, how contact and EMF
# mics work, the mics, and QR codes. Everything is root-absolute and cached by fair/sw.js, so
# once opened on good Wi-Fi it keeps working with no connection at all.
FAIR = ROOT / "fair"
FAIR_STATIC = ["fair/fair.css", "fair/fair.js", "fair/qr-instagram.svg"]
FONTS_CSS = ("https://fonts.googleapis.com/css2?"
             "family=Archivo:wdth,wght@62..125,400..800&family=IBM+Plex+Mono:wght@400;500&display=swap")
CACHE_SLOT = "__FAIR_CACHE__"

FAIR_KINDS = {
    "contact": ("Contact", "Vibration inside things"),
    "emf": ("EMF", "Electromagnetic fields"),
}

def fair_sounds() -> tuple[list[dict], list[str]]:
    """Sounds whose file is in fair/sounds/, as page data, plus the names of the missing ones."""
    found, missing = [], []
    for s in C.FAIR_SOUNDS:
        if not (FAIR / "sounds" / s["file"]).exists():
            missing.append(s["file"])
            continue
        p = C.BY_SLUG[s["mic"]]
        img = s.get("image") or p["hero"]
        if not (ROOT / media(img, small=True)).exists():
            print(f"  fair: no photo media/{img} for \"{s['title']}\", using the {p['name']} photo")
            img = p["hero"]
        found.append({"src": f"/fair/sounds/{s['file']}", "title": s["title"], "where": s["where"],
                      "kind": s["kind"], "kindLabel": FAIR_KINDS[s["kind"]][0],
                      "mic": p["slug"], "micName": p["name"],
                      "img": "/" + media(img, small=True)})
    return found, missing


def fair_video(p: dict) -> str:
    if p.get("loop"):
        return (f'<video src="/{media(p["loop"] + ".mp4")}" poster="/{media(p["loop"] + ".jpg")}" '
                'muted loop playsinline preload="none" aria-hidden="true"></video>')
    return f'<img src="/{media(p["hero"], small=True)}" alt="">'


def page_fair(sounds: list[dict]) -> str:
    field5 = C.BY_SLUG["field5"]
    has = {s["mic"] for s in sounds}
    kinds = {s["kind"] for s in sounds}

    filters = "".join(f'<button type="button" class="chip" data-filter="{k}"{" aria-pressed=\"true\"" if k == "all" else ""}>{t}</button>'
                      for k, t in [("all", "All")] + [(k, FAIR_KINDS[k][0]) for k in FAIR_KINDS if k in kinds])

    def how(key: str, title: str, hears: str, text: str, tryon: list[str], mics: list[str], ours: bool,
            photo: str = "") -> str:
        names = " · ".join(C.BY_SLUG[m]["name"] for m in mics)
        btn = (f'<button type="button" class="btn solid big" data-go="listen" data-filter="{key}">Hear {FAIR_KINDS[key][0]} recordings →</button>'
               if key in kinds else "")
        foot = (f'<p class="m how-mics">Our {title.lower()}s: {names}</p>{btn}' if ours else
                '<p class="m how-mics">Microphones you already know</p>')
        return f"""<article class="how{' ours' if ours else ''}">
  {f'<div class="how-art"><img src="/{media(photo, small=True)}" alt=""></div>' if photo else ''}
  <p class="m">{'A normal mic' if not ours else 'A ' + title.lower()} hears</p>
  <h2>{hears}</h2>
  <p>{text}</p>
  <div class="tags">{''.join(tag(t, 'ghost') for t in tryon)}</div>
  {foot}
</article>"""

    how_html = (
        how("air", "Mic", "The air",
            "Sound travelling through the room. Voices, music, traffic: everything at once.",
            ["Voices", "Music", "The room"], [], False)
        + how("contact", "Contact mic", "The material",
              "Stuck onto a surface, it picks up the vibration travelling inside it. "
              "No air, no room: just what the object itself is doing.",
              ["Fences", "Trees", "Water", "Ice", "Strings", "Machines"], ["field5", "crt2", "crt1"], True,
              "field5-3.jpg")
        + how("emf", "EMF mic", "Electricity",
              "A coil turns the invisible electromagnetic fields around electronics into sound. "
              "Every device has its own voice.",
              ["Phones", "Chargers", "Routers", "Screens", "Motors"], ["ert"], True, "ert-1.jpg"))

    mic_cards = []
    for p in C.PRODUCTS:
        price = tag("Sold out — back soon", "ghost") if p.get("soldout") else f'<span class="price">{eur(p["price"])}</span>'
        hear = (f'<button type="button" class="btn" data-go="listen" data-mic="{p["slug"]}">Hear it →</button>'
                if p["slug"] in has else "")
        mic_cards.append(f"""<article class="mic">
  <div class="stage sm">{fair_video(p)}</div>
  <div class="mic-txt">
    <span class="m">{p['serial']}</span>
    <h2>{p['name']}</h2>
    <p>{E(p['tagline'])}</p>
    <p class="m dim">{E(p['short'])}</p>
    <div class="mic-buy">{price}{hear}</div>
  </div>
</article>""")

    data = {"sounds": sounds, "idle": C.FAIR_IDLE_SECONDS, "cache": CACHE_SLOT}
    no_sounds = ('<p class="empty">No recordings yet. Put your clips in <b>fair/sounds/</b> '
                 '(names are in <b>_build/content.py</b>) and re-run the build.</p>') if not sounds else ""

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no">
<title>ATOMAT LAB — Listen</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#e4e3dd">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Atomat Lab">
<link rel="manifest" href="/fair/manifest.webmanifest">
<link rel="icon" href="/{media('favicon.png')}">
<link rel="apple-touch-icon" href="/{media('logo.png')}">
{FONTS}
<link rel="stylesheet" href="/assets/shop.css">
<link rel="stylesheet" href="/fair/fair.css">
</head>
<body>

<section class="attract" id="attract" aria-label="Start">
  <div class="attract-copy">
    <span class="tag acc">Put the headphones on</span>
    <h1>Hear the <span class="mark">inside</span> of things.</h1>
    <p class="lead">Contact and electromagnetic microphones, handmade in Bucharest.</p>
    <span class="btn big solid attract-go">Touch to listen →</span>
  </div>
  <div class="attract-stage">
    <div class="stage">{fair_video(field5).replace('preload="none"', 'preload="auto" autoplay')}</div>
  </div>
  <div class="attract-foot">{ruler()}<div class="attract-brand"><img src="/{media('textlogo.png', small=True)}" alt="ATOMAT LAB"><span class="m">{C.TAGLINE}</span></div></div>
</section>

<div class="app" id="app" hidden>
  <header class="k-head">
    <button type="button" class="k-brand" id="brand" aria-label="ATOMAT LAB">
      <img src="/{media('logo-rotating.png', small=True)}" alt="" width="44" height="44"><span>Atomat Lab</span>
    </button>
    <nav class="k-tabs" role="tablist">
      <button type="button" role="tab" data-tab="listen">Listen</button>
      <button type="button" role="tab" data-tab="how">How it works</button>
      <button type="button" role="tab" data-tab="mics">The mics</button>
      <button type="button" role="tab" data-tab="home">Take it home</button>
    </nav>
    <button type="button" class="k-restart" id="restart">↺ Start</button>
  </header>

  <main class="k-main">
    <section class="panel" data-panel="listen" role="tabpanel">
      <div class="panel-head">
        <h2>Tap a sound</h2>
        <div class="chips">{filters}</div>
      </div>
      <div class="grid" id="grid"></div>{no_sounds}
    </section>

    <section class="panel" data-panel="how" role="tabpanel" hidden>
      <div class="panel-head"><h2>What does it hear?</h2></div>
      <div class="hows">{how_html}</div>
    </section>

    <section class="panel" data-panel="mics" role="tabpanel" hidden>
      <div class="panel-head"><h2>The mics</h2><span class="m dim">Handmade in Bucharest · ask at the table</span></div>
      <div class="mics">{''.join(mic_cards)}</div>
    </section>

    <section class="panel" data-panel="home" role="tabpanel" hidden>
      <div class="panel-head"><h2>Take it home</h2></div>
      <div class="qrs">
        <div class="qr"><img src="/fair/qr-instagram.svg" alt="QR code for Instagram @atomatlab"><h3>Follow the lab</h3><p class="m">Instagram @atomatlab</p></div>
      </div>
    </section>
  </main>

  <div class="player" id="player" hidden>
    <button type="button" class="pp" id="pp" aria-label="Play"><span></span></button>
    <div class="p-txt"><b id="p-title"></b><span class="m" id="p-meta"></span></div>
    <canvas class="wave" id="wave" aria-label="Waveform, tap to jump"></canvas>
    <span class="m p-time" id="p-time">0:00</span>
  </div>
</div>

<div class="admin" id="admin" hidden role="dialog" aria-label="Setup">
  <div class="admin-box">
    <h2>Setup</h2>
    <p id="admin-status" class="lead">Checking…</p>
    <p class="m dim" id="admin-detail"></p>
    <div class="admin-btns">
      <button type="button" class="btn solid big" id="admin-save">Save everything for offline</button>
      <button type="button" class="btn big" id="admin-reload">Reload page</button>
      <button type="button" class="btn big" id="admin-close">Close</button>
    </div>
  </div>
</div>

<script type="application/json" id="fair-data">{json.dumps(data, ensure_ascii=False)}</script>
<script src="/fair/fair.js"></script>
</body>
</html>
"""


def fair_manifest() -> str:
    return json.dumps({
        "name": "ATOMAT LAB — Listen", "short_name": "Atomat Lab",
        "start_url": "/fair/", "scope": "/fair/", "display": "fullscreen", "orientation": "any",
        "background_color": "#e4e3dd", "theme_color": "#e4e3dd",
        "icons": [{"src": "/" + media("logo.png"), "sizes": "1294x1105", "type": "image/png"}],
    }, indent=2) + "\n"


def fair_build() -> dict:
    """Write fair/index.html, manifest and sw.js. Returns {page: html} for the link check."""
    import hashlib
    sounds, missing = fair_sounds()
    html = page_fair(sounds)
    manifest = fair_manifest()

    # Every local file the page can ask for, so the service worker can save them all up front.
    files = ["/fair/", "/fair/manifest.webmanifest", "/assets/shop.css", FONTS_CSS]
    files += ["/" + f for f in FAIR_STATIC]
    files += sorted(set(re.findall(r'"(/(?:media|fair/sounds)/[^"]+)"', html)))
    files = list(dict.fromkeys(files))

    h = hashlib.sha1(html.encode() + manifest.encode())
    for f in files:
        local = ROOT / f.lstrip("/")
        if f.startswith("/") and local.is_file():
            h.update(local.read_bytes())
    cache = "fair-" + h.hexdigest()[:10]
    html = html.replace(CACHE_SLOT, cache)

    sw = (HERE / "fair-sw.js.tpl").read_text(encoding="utf-8")
    sw = sw.replace("__CACHE__", json.dumps(cache)).replace("__FILES__", json.dumps(files, indent=2))

    (FAIR / "index.html").write_text(html, encoding="utf-8")
    (FAIR / "manifest.webmanifest").write_text(manifest, encoding="utf-8")
    (FAIR / "sw.js").write_text(sw, encoding="utf-8")

    print(f"fair: {len(sounds)} of {len(C.FAIR_SOUNDS)} sounds, {len(files)} files cached offline ({cache})")
    for m in missing:
        print(f"  fair: no fair/sounds/{m} yet, left off the page")
    return {"fair/index.html": html}


# ---------------------------------------------------------------- invoice generator
# A hidden page (/invoice) that fills in the ATO invoice layout in the browser and prints it to PDF.
# Client details never leave the device; the products and shipping come from content.py.
def invoice_build() -> dict:
    data = {
        "company": C.COMPANY, "invoice": C.INVOICE,
        "products": [{"name": p["name"], "price": f"{p['price'] / 100:.2f}"} for p in C.PRODUCTS],
        "shipping": [{"code": code, "label": label, "price": f"{cents / 100:.2f}"} for code, label, cents in C.SHIPPING],
    }
    html = (HERE / "invoice.html.tpl").read_text(encoding="utf-8")
    html = html.replace("__FONTS__", FONTS).replace("__DATA__", json.dumps(data, ensure_ascii=False))
    (ROOT / "invoice").mkdir(exist_ok=True)
    (ROOT / "invoice" / "index.html").write_text(html, encoding="utf-8")
    print("invoice: invoice/index.html")
    return {"invoice/index.html": html}


# ---------------------------------------------------------------- student codes
# A hidden page (/humansthatlisten.html) that hands out one Transmit OSC unlock code per
# student. The codes are NOT in this repo: they live in the Upstash store behind
# api/transmit-code.js. Add new codes at /humansthatlisten.html#admin.
def students_build() -> dict:
    html = (HERE / "students.html.tpl").read_text(encoding="utf-8").replace("__FONTS__", FONTS)
    (ROOT / "humansthatlisten.html").write_text(html, encoding="utf-8")
    print("students: humansthatlisten.html")
    return {"humansthatlisten.html": html}


# ---------------------------------------------------------------- driver
def build() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "assets").mkdir(exist_ok=True)
    (OUT / "api").mkdir(exist_ok=True)

    pages = {
        "index.html": page_home(),
        "shop.html": page_shop(),
        "cart.html": page_cart(),
        "about.html": page_about(),
        "contact.html": page_contact(),
        "success.html": page_success(),
    }
    for p in C.PRODUCTS:
        pages[f"{p['slug']}.html"] = page_product(p)
    for fname, label, title, desc in POLICIES:
        pages[fname] = page_policy(fname, label, title, desc)
    for a in C.APPS:
        base = a["url"].strip("/")
        pages[f"{base}/index.html"] = rootify(page_app(a))
        for key, title, label, desc in APP_DOCS:
            pages[f"{base}/{key}/index.html"] = rootify(page_app_doc(a, key, title, label, desc))

    for name, html in pages.items():
        (OUT / name).parent.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(html, encoding="utf-8")

    js = (HERE / "shop.js.tpl").read_text(encoding="utf-8")
    js = js.replace("__CATALOG__", js_catalog()).replace("__SHIPPING__", js_shipping())
    (OUT / "assets" / "shop.js").write_text(js, encoding="utf-8")

    api = (HERE / "checkout.js.tpl").read_text(encoding="utf-8")
    api = api.replace("__CATALOG__", api_catalog()).replace("__SHIPPING__", api_shipping())
    (OUT / "api" / "create-checkout-session.js").write_text(api, encoding="utf-8")

    (OUT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {C.SITE}/sitemap.xml\n", encoding="utf-8")

    print(f"{len(pages)} pages + assets/shop.css, assets/shop.js, api/create-checkout-session.js")
    pages.update(fair_build())
    pages.update(invoice_build())
    pages.update(students_build())
    return pages


def check(pages: dict, media_dir: pathlib.Path | None) -> int:
    """Verify every local href/src resolves, and every media file exists if we can see them."""
    bad = 0
    names = set(pages) | {"assets/shop.css", "assets/shop.js", "sitemap.xml", "robots.txt",
                          "fair/manifest.webmanifest", *FAIR_STATIC}
    for name, html in pages.items():
        refs = re.findall(r'(?:href|src|data-full|data-thumb)="([^"]+)"', html)
        for r in refs:
            if r.startswith(("http", "mailto:", "#", "data:", "/api/")):
                continue
            target, _, frag = r.partition("#")
            if not target:
                continue
            target = target.lstrip("/")
            if target.rstrip("/") + "/index.html" in names:
                continue
            if target.startswith(MEDIA + "/"):
                if media_dir is None:
                    continue
                if not (media_dir / target[len(MEDIA) + 1:]).exists():
                    print(f"  MISSING MEDIA  {name} -> {target}")
                    bad += 1
                continue
            if target not in names:
                print(f"  DEAD LINK      {name} -> {target}")
                bad += 1
        for frag in re.findall(r'href="#([^"]+)"', html):
            if f'id="{frag}"' not in html:
                print(f"  DEAD ANCHOR    {name} -> #{frag}")
                bad += 1
    print("check: " + ("ok" if not bad else f"{bad} problem(s)"))
    return bad


if __name__ == "__main__":
    pages = build()
    if "--check" in sys.argv:
        md = OUT / MEDIA
        sys.exit(1 if check(pages, md if md.exists() else None) else 0)
