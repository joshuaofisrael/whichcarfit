"""Shared chrome for additive pages. Does not rebuild the site.

Head analytics tags, the consent banner, and the Cloudflare beacon are copied
from the live launch markup so new pages match existing pages.
"""
from html import escape

NAV = (
    ("/", "Home"),
    ("/cars/", "Cars"),
    ("/fitment/", "Part fit"),
    ("/guides/", "Guides"),
    ("/methodology/", "How we check"),
)

LOGO = (
    '<svg width="34" height="34" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
    '<rect width="64" height="64" rx="14" fill="#0b3954"/>'
    '<circle cx="24" cy="26" r="10" fill="none" stroke="#ffb347" stroke-width="4"/>'
    '<circle cx="24" cy="26" r="3" fill="#e6f4f1"/>'
    '<path d="M32 26 h20 v6 h-6 v6 h-5 v-6 h-9 z" fill="#087e8b"/></svg>'
)

HEAD_ANALYTICS = (
    "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
    "gtag('consent','default',{'ad_storage':'denied','ad_user_data':'denied',"
    "'ad_personalization':'denied','analytics_storage':'denied','wait_for_update':500});</script>"
    '<script type="text/plain" data-ga4-loader="1" data-ga4-id="G-D1K0454SBE" '
    'src="https://www.googletagmanager.com/gtag/js?id=G-D1K0454SBE"></script>'
)

FOOTER = """<footer class="site"><div class="wrap"><p class="fbrand"><strong>Which Car Fit</strong>: key fob battery, wiper parts, bulb sizes, and NHTSA recalls by make, model, and year. Independent, and not affiliated with any car maker. Confirm every part on the vehicle and in the owner's manual.</p>
<p class="flinks"><a href="/about/">About</a> | <a href="/editorial-policy/">Editorial policy</a> | <a href="/contact/">Contact</a> | <a href="/privacy/">Privacy</a> | <a href="/terms/">Terms of use</a> | <a href="/disclaimer/">Disclaimer</a> | <a href="/copyright/">Copyright and DMCA</a> | <a href="/ad-disclosure/">Advertising disclosure</a> | <a href="/image-policy/">Image policy</a> | <a href="/methodology/">Sources and methods</a> | <a href="#consent-banner" id="cookie-settings">Cookie settings</a></p>
{legal}</div></footer>
<div id="consent-banner" class="consent" hidden><p>Google Analytics 4 stays off unless you accept. Cloudflare Web Analytics counts visits and does not use cookies. <a href="/privacy/">Privacy</a></p><button type="button" class="btn" id="consent-accept">Accept</button><button type="button" class="btn alt" id="consent-reject">Reject</button></div><script src="/assets/site.js?v=1" defer></script><script src="/assets/consent.js?v=1" defer></script><!-- Cloudflare Web Analytics --><script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "eac63f2b5dbc4539a2d95249baab6472"}}'></script><!-- End Cloudflare Web Analytics -->
</body></html>"""

LEGAL_LINE = (
    '<p class="legal-line">© 2026 Joshua Israel Ventures LLC. All rights reserved. '
    "Which Car Fit is a trade name of Joshua Israel Ventures LLC, a Florida limited liability company.</p>"
)


def figure(src, alt, caption):
    return (
        f'<figure class="thumb"><a href="/image-policy/" class="thumb-link">'
        f'<img src="{src}" alt="{escape(alt)}" width="1280" height="720" loading="lazy"></a>'
        f"<figcaption>{escape(caption)} <a href=\"/image-policy/\">Source</a></figcaption></figure>"
    )


def crumbs_html(crumbs):
    items = []
    for i, (href, name) in enumerate(crumbs):
        if i < len(crumbs) - 1:
            items.append(f'<li><a href="{href}">{escape(name)}</a></li>')
        else:
            items.append(f'<li aria-current="page">{escape(name)}</li>')
    return '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + "".join(items) + "</ol></nav>"


def breadcrumb_ld(crumbs, canonical):
    els = []
    for i, (href, name) in enumerate(crumbs):
        item = "https://whichcarfit.com" + (href if href != "/" else "/")
        if href == "/":
            item = "https://whichcarfit.com/"
        elif not href.startswith("http"):
            item = "https://whichcarfit.com" + href
        els.append({"@type": "ListItem", "position": i + 1, "name": name, "item": item})
    # last item should be the page itself
    els[-1]["item"] = canonical
    import json
    return json.dumps(
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": els},
        ensure_ascii=False,
    )


def article_ld(title, canonical, published, modified, image):
    import json
    return json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": title,
            "datePublished": published,
            "dateModified": modified,
            "image": image,
            "author": {"@type": "Organization", "name": "Which Car Fit", "url": "https://whichcarfit.com/"},
            "publisher": {
                "@type": "Organization",
                "name": "Which Car Fit",
                "url": "https://whichcarfit.com/",
                "logo": {"@type": "ImageObject", "url": "https://whichcarfit.com/logo.png"},
            },
            "mainEntityOfPage": canonical,
        },
        ensure_ascii=False,
    )


def faq_ld(pairs):
    import json
    return json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in pairs
            ],
        },
        ensure_ascii=False,
    )


def faq_html(pairs, heading="Questions readers actually ask"):
    bits = [f'<section class="faq" aria-labelledby="faq-h"><h2 id="faq-h">{escape(heading)}</h2>']
    for q, a in pairs:
        bits.append(f"<details><summary>{escape(q)}</summary><p>{a}</p></details>")
    bits.append("</section>")
    return "".join(bits)


def render(
    path,
    title,
    desc,
    body,
    crumbs,
    published="2026-12-21",
    modified="2026-12-21",
    image="https://whichcarfit.com/og.png",
    faqs=None,
    legal=False,
    current_nav=None,
):
    canonical = "https://whichcarfit.com" + path
    nav = []
    for href, name in NAV:
        cur = ' aria-current="page"' if current_nav == href or (current_nav is None and href == path) else ""
        nav.append(f'<a href="{href}"{cur}>{name}</a>')
    ld = [
        f'<script type="application/ld+json">{breadcrumb_ld(crumbs, canonical)}</script>',
        f'<script type="application/ld+json">{article_ld(title, canonical, published, modified, image)}</script>',
    ]
    if faqs:
        ld.append(f'<script type="application/ld+json">{faq_ld(faqs)}</script>')
    legal_html = LEGAL_LINE if legal else ""
    footer = FOOTER.format(legal=legal_html)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="{canonical}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="article"><meta property="og:site_name" content="Which Car Fit"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{image}"><meta property="og:image:alt" content="Which Car Fit key mark"><meta property="og:locale" content="en_US"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(title)}"><meta name="twitter:description" content="{escape(desc)}"><meta name="twitter:image" content="{image}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css?v=4">{HEAD_ANALYTICS}{''.join(ld)}
</head><body><a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap"><a class="brand" href="/">{LOGO}<span>Which Car Fit</span></a><nav class="main" aria-label="Main">{''.join(nav)}</nav></div></header>
<main id="main" class="wrap">{crumbs_html(crumbs)}{body}<!-- ad-slot: below-content (reserved; no ad code) --></main>
{footer}
"""
