#!/usr/bin/env python3
"""Apply additive content-quality edits to existing HTML. Does not rebuild."""
import os, re, sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from write_hub_copy import HUB
from write_model_copy import MODEL

ROOT = Path(__file__).resolve().parents[1]
TODAY = "2026-12-21"

OLD_FOOTER_LINKS = (
    '<a href="/about/">About</a> | <a href="/contact/">Contact</a>'
)
NEW_FOOTER_LINKS = (
    '<a href="/about/">About</a> | <a href="/editorial-policy/">Editorial policy</a> | <a href="/contact/">Contact</a>'
)
OLD_NAV = '<a href="/fitment/key-fob-battery/">Key fob</a><a href="/methodology/">How we check</a>'
NEW_NAV = '<a href="/guides/">Guides</a><a href="/methodology/">How we check</a>'
OLD_NAV_CUR = '<a href="/fitment/key-fob-battery/" aria-current="page">Key fob</a><a href="/methodology/">How we check</a>'
NEW_NAV_CUR = '<a href="/fitment/key-fob-battery/" aria-current="page">Key fob</a><a href="/guides/">Guides</a><a href="/methodology/">How we check</a>'


def fig(src, alt, cap):
    return (
        f'<figure class="thumb"><a href="/image-policy/" class="thumb-link">'
        f'<img src="{src}" alt="{alt}" width="1280" height="720" loading="lazy"></a>'
        f'<figcaption>{cap} <a href="/image-policy/">Source</a></figcaption></figure>'
    )


def patch_sitewide(html, rel):
    html = html.replace("AI-generated image. Image policy.", "Source")
    html = html.replace(">AI-generated image policy<", ">Source<")
    html = re.sub(
        r'(<figcaption><a href="/image-policy/">)AI-generated image\.\s*',
        r"\1",
        html,
    )
    html = html.replace(
        'caption": "AI-generated image. ',
        'caption": "',
    )
    if OLD_FOOTER_LINKS in html and "/editorial-policy/" not in html:
        html = html.replace(OLD_FOOTER_LINKS, NEW_FOOTER_LINKS, 1)
    if 'href="/guides/"' not in html.split("</nav>", 1)[0]:
        if OLD_NAV_CUR in html:
            html = html.replace(OLD_NAV_CUR, NEW_NAV_CUR, 1)
        elif OLD_NAV in html:
            html = html.replace(OLD_NAV, NEW_NAV, 1)
        elif '<a href="/methodology/">How we check</a>' in html:
            html = html.replace(
                '<a href="/methodology/">How we check</a>',
                '<a href="/guides/">Guides</a><a href="/methodology/">How we check</a>',
                1,
            )
        elif '<a href="/methodology/" aria-current="page">How we check</a>' in html:
            html = html.replace(
                '<a href="/methodology/" aria-current="page">How we check</a>',
                '<a href="/guides/">Guides</a><a href="/methodology/" aria-current="page">How we check</a>',
                1,
            )
    if rel != "404.html":
        html = html.replace(
            '<meta name="robots" content="noindex, follow">',
            '<meta name="robots" content="index, follow, max-image-preview:large">',
        )
    # Drop stamped FAQ blocks on make and model hubs.
    if re.match(r"cars/[^/]+/index\.html$", rel) or re.match(r"cars/[^/]+/[^/]+/index\.html$", rel):
        html = re.sub(
            r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
            "",
            html,
            flags=re.S,
        )
        html = re.sub(
            r'<section class="faq".*?</section>',
            "",
            html,
            flags=re.S,
        )
    return html


def insert_after_h1_block(html, block):
    if "quality-insert" in html:
        return html
    wrapped = f'<div class="quality-insert">{block}</div>'
    # After first answer paragraph or after h1
    m = re.search(r'(<p class="answer">.*?</p>)', html, flags=re.S)
    if m:
        return html[: m.end()] + wrapped + html[m.end() :]
    m = re.search(r"(</h1>)", html)
    if m:
        return html[: m.end()] + wrapped + html[m.end() :]
    return html


def insert_before_sources_or_related(html, block):
    if "year-unique" in html:
        return html
    wrapped = f'<div class="year-unique">{block}</div>'
    for marker in ('<section class="sources"', '<p>Related:', "<!-- ad-slot"):
        i = html.find(marker)
        if i != -1:
            return html[:i] + wrapped + html[i:]
    return html


HOME_BLOCK = f'''
{fig("/assets/images/sedan-wiper-rain.png", "Unbadged sedan windshield with wipers on wet glass", "Start with the year on the door jamb, then open that year's manual transcription.")}
<p>Which Car Fit is a year first lookup. The picker above opens a page only when that year's owner's manual has been transcribed. A 2020 chart is not a 2022 chart, even when the body looks the same. Ford books often print a Motorcraft wiper number and no inches. Chevrolet books often print inches and a GM part. Toyota books often print neither, and they split gas and hybrid manuals. Honda books often print two key fob cells, then drop one of them in a later generation.</p>
<p>If you already know the part, skip the make list and open a guide. The <a href="/guides/which-key-fob-battery/">key fob guide</a> covers CR2032, CR2450, CR1620, and CR2025 with named year pages. The <a href="/guides/wiper-blade-sizes-and-part-numbers/">wiper guide</a> separates inch lengths from WW numbers. The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> covers halogen and LED rows. The <a href="/guides/nhtsa-recalls-and-your-vin/">NHTSA guide</a> explains why a model year campaign list is not a VIN check.</p>
<p>New to the site? Read <a href="/about/">About</a> for who the pages are for, and <a href="/editorial-policy/">the editorial policy</a> for what we refuse to guess. Corrections go through <a href="/contact/">Contact</a>.</p>
'''

CARS_BLOCK = f'''
{fig("/assets/images/rav4-coastal-drive.png", "Unbadged SUV on a coastal road in natural daylight", "Each make hub compares the years whose manuals have been opened.")}
<p>This index lists every make with at least one transcribed year. Open the make if you want the comparison, or open the year if you already know the car. Make hubs call out the traps that belong to that maker: Ford WW numbers, Chevrolet inch tables, Toyota LED footnotes, Honda CR1620 keys, Nissan Canada only H9 rows, Hyundai type rows, Jeep H13 versus LED lamps, Ram halogen versus 2026 silence, Mazda's 2019 CR2025, Tesla's two Model Y books.</p>
<p>A missing year is missing on purpose. We do not fill 2021 CR-V from the 2020 and 2022 books. We do not fill a 2025 gas Corolla from the hybrid book. Guides sit at <a href="/guides/">/guides/</a> if you need the method before the chart.</p>
'''

FITMENT_BLOCK = f'''
{fig("/assets/images/sedan-wiper-rain.png", "Unbadged sedan windshield with wipers on wet glass", "Fitment starts in the owner's manual, not on the tire placard.")}
<p>Three lookups bring most readers here. The key fob cell is printed in the remote chapter. The wiper line is printed as inches, as a GM or Motorcraft part, or not at all. The bulb chart is printed in the manual, not on the door jamb tire label. The hubs below list every line we have copied. The year page still wins, because a hub shortens the wording.</p>
<p>Longer walkthroughs: <a href="/guides/which-key-fob-battery/">key fob batteries</a>, <a href="/guides/wiper-blade-sizes-and-part-numbers/">wiper sizes</a>, <a href="/guides/how-to-read-a-bulb-chart/">bulb charts</a>, and <a href="/guides/nhtsa-recalls-and-your-vin/">NHTSA VIN checks</a>.</p>
'''

FITMENT_HUB_INTRO = {
    "fitment/key-fob-battery/index.html": (
        "/assets/images/model-y-charge-port.png",
        "Hand holding a charge plug at an unbadged electric car port",
        "Match the remote in your hand. A phone key has no coin cell.",
        "<p>This list is every key fob line copied from a checked manual. CR2032 is common and still not universal. Ford Intelligent Access keys often print CR2450. The 2018 Civic and 2020 CR-V print CR1620 for one remote. The 2019 CX-5 prints CR2025. The 2025 Camry Hybrid prints CR2450. If a row says the cell was not printed, do not fill it from the next year. The <a href=\"/guides/which-key-fob-battery/\">key fob guide</a> walks through those splits.</p>",
    ),
    "fitment/wiper-blades/index.html": (
        "/assets/images/sedan-wiper-rain.png",
        "Unbadged sedan windshield with wipers on wet glass",
        "Some books print inches. Ford books often print a WW number instead.",
        "<p>Use an inch length only when the manual prints one. Equinox lengths and part numbers change between 2020 and 2022. Tahoe rear blades move from 13.0 inches in 2020 to 12 inches in 2021. Ford rows show Motorcraft numbers with no inches. Many Honda, Toyota, Nissan, and Hyundai rows say the length was not printed. The <a href=\"/guides/wiper-blade-sizes-and-part-numbers/\">wiper guide</a> explains how to shop each of those cases.</p>",
    ),
    "fitment/headlight-bulbs/index.html": (
        "/assets/images/rav4-coastal-drive.png",
        "Unbadged SUV on a coastal road in natural daylight",
        "Headlamp rows split by trim more often than the model name suggests.",
        "<p>A headlight row can be a trade number, an LED note, or a dealer instruction. The 2022 F-150 book lists H11 on XL and some XLT trucks and LED on Lariat and higher. The 2020 Rogue book lists H11 and H9. The 2021 Rogue book marks the beams as LED. If the row says dealer, stop looking for a bulb number. The <a href=\"/guides/how-to-read-a-bulb-chart/\">bulb chart guide</a> covers the footnotes.</p>",
    ),
    "fitment/brake-lights/index.html": (
        "/assets/images/rav4-coastal-drive.png",
        "Unbadged SUV on a coastal road in natural daylight",
        "Brake lamps are often LED even when a turn signal is still a bulb.",
        "<p>Brake rows on this site are often LED, especially on later Honda, Toyota, and Ford charts. Some trucks still print a dual filament bulb, such as 3157 or 3057K, with a separate LED row. Match the lamp on the vehicle. The year page has the full wording. The <a href=\"/guides/how-to-read-a-bulb-chart/\">bulb chart guide</a> is the method.</p>",
    ),
    "fitment/turn-signals/index.html": (
        "/assets/images/sedan-wiper-rain.png",
        "Unbadged sedan windshield with wipers on wet glass",
        "Turn signal numbers change by year even when the fob cell stays the same.",
        "<p>Turn signal rows move more often than key fob cells. The F-150 front turn is 7444NA in 2018 and 4257NA in 2020. The Wrangler Sport front lamp is 7442NALL in 2020 and 7444NALL in 2024. Toyota books often print 7444NA and WY21W on bulb type lamps and LED on other packages. Open the year page before you buy an amber bulb.</p>",
    ),
}

SENTRA = {
    "2022": '''
<p>The 2022 Sentra bulb and key lines match the 2021 transcription: CR2032, low beam H11, H9 on the Canada daytime running row, tail W5W, turn and park 3457NAK, turn WY21W. The year stays on its own page because the NHTSA snapshot does not match 2021. On 16 Nov 2026 the recalls API returned 23V421000 and 23V581000. NHTSA's record for 23V421000 covers certain 2022 Sentra vehicles whose driver's side cowl seal may be missing or improper, which can let water in and corrode electrical components. The record for 23V581000 covers certain 2020 to 2022 Sentra vehicles whose left or right tie rod may bend. That campaign replaces and expands 21V461. The complaint snapshot was 81 reports, with STEERING named most often. Check the VIN at nhtsa.gov/recalls. A model year list is not an open repair on one car. See the <a href="/guides/nhtsa-recalls-and-your-vin/">VIN guide</a>.</p>
''',
    "2023": '''
<p>The 2023 Sentra chart matches the 2021 and 2022 transcriptions. The safety snapshot does not. On 16 Nov 2026 the recalls API returned one campaign, 24V154000. NHTSA's summary says certain 2023 and 2024 Sentra vehicles, among other Nissan and Infiniti models, may have a driver's air bag inflator that can absorb moisture and deploy improperly. The remedy is a dealer replacement of the front driver's air bag assembly. The complaint snapshot was 20 reports, with ELECTRICAL SYSTEM named most often. A newer model year has had less time to collect complaints, so the lower count is not a clean bill of health. Use the VIN lookup. The 2020 to 2022 tie rod campaign does not appear on this 2023 list.</p>
''',
    "2024": '''
<p>The 2024 Sentra chart still matches the 2021 transcription. The NHTSA snapshot on 16 Nov 2026 returned three campaigns. 24V154000 is the driver's air bag inflator filing. 24V304000 covers certain 2024 Sentra vehicles whose front left driveshaft may not be fully seated in the CVT, or may have a loose or missing retaining clip, which can leak transmission fluid and cause a loss of drive power. 24V498000 covers certain 2024 Sentra vehicles whose windshield may have air bubbles that obscure the VIN, a Federal Motor Vehicle Safety Standard number 205 filing. The complaint snapshot was 41 reports. None of those campaigns is a bulb or fob issue. They are why this year is not folded into the 2021 page. Check the VIN.</p>
''',
    "2025": '''
<p>The 2025 Sentra chart still prints CR2032, H11, the Canada H9 line, W5W, 3457NAK, and WY21W. The NHTSA snapshot on 16 Nov 2026 returned four campaigns. 25V153000 covers certain 2025 Sentra vehicles whose driver's seat frame may not be fully secured to the outer side of the seat track. 25V807000 covers certain 2025 Sentra vehicles whose windshield glass may have visible air bubbles that can obscure the driver's view. 26V023000 covers certain 2025 Sentra vehicles, among other Nissan models, whose door strikers may have been improperly welded and break. 26V410000 covers certain 2025 Sentra vehicles whose front left driveshaft may not be fully seated in the CVT. The complaint snapshot was 34 reports. Open the VIN lookup before you treat any of those filings as unfinished on one car. The shared bulb chart is not a reason to reuse the 2022 campaign list.</p>
''',
}


def expand_legal(html, rel):
    extras = {
        "methodology/index.html": f'''
{fig("/assets/images/sedan-wiper-rain.png", "Unbadged sedan windshield with wipers on wet glass", "A missing inch length stays missing. The photo is atmospheric.")}
<p>This page is the working method. The <a href="/editorial-policy/">editorial policy</a> is the rulebook. The <a href="/about/">About page</a> is the reader facing description. If a year page and this method disagree, the method wins and the page is corrected.</p>
<h2>Which file we open</h2>
<p>The source is the manufacturer's owner's manual for that model year, linked on the year page. We record the publication number when the book prints one. Tesla Model Y uses an online 2020 to 2024 manual and a later North America PDF. Mazda CX-5 pages use the edition code in the book when the folder year differs. We do not use a parts store catalog as the source for a bulb or a blade.</p>
<h2>How NHTSA is stored</h2>
<p>Recall campaigns and complaint counts come from NHTSA's public APIs, with the retrieval date on the page. We store campaign numbers, components, and dates, plus the complaint count and the top component names. We do not store complaint narratives. Police Interceptor Utility is not queried under a guessed Explorer name. E-Series vans are queried as E-350 and E-450.</p>
<h2>Corrections</h2>
<p>A correction needs the page, the line, and the source. If the manual supports a change, the line and the checked date move. The published date does not. See <a href="/contact/">Contact</a>.</p>
''',
        "image-policy/index.html": f'''
{fig("/assets/images/rav4-coastal-drive.png", "Unbadged SUV on a coastal road in natural daylight", "Photographs on this site are atmospheric and unbadged.")}
<p>Last updated 21 Dec 2026.</p>
<h2>Graphics</h2>
<p>The mark in the header and the sharing image are original drawings of a key. They are not photos of a vehicle and they are not a car maker's logo.</p>
<h2>Photographs</h2>
<p>Some pages show a realistic photograph. Those images are AI generated. They are atmospheric and unbadged. They are not factory photos, owner photos, or a claim about a specific trim. Each photograph has a short caption and a small Source link to this page. The picture itself does not carry a visible AI generated stamp. The Source link is how a reader reaches this explanation.</p>
<h2>Names</h2>
<p>Make and model names appear in plain text so you can tell which vehicle a page describes. We do not display car maker logos, and the names do not imply affiliation.</p>
<h2>Questions</h2>
<p>If you believe an image uses your work, see the <a href="/copyright/">copyright policy</a> or <a href="/contact/">contact us</a>.</p>
''',
        "disclaimer/index.html": f'''
{fig("/assets/images/rav4-coastal-drive.png", "Unbadged SUV on a coastal road in natural daylight", "Confirm every part on the vehicle. The photo is atmospheric.")}
<p>This disclaimer sits beside the <a href="/terms/">terms of use</a> and the <a href="/editorial-policy/">editorial policy</a>. It is written so a reader can see the limits before buying a part.</p>
''',
        "copyright/index.html": f'''
{fig("/assets/images/sedan-wiper-rain.png", "Unbadged sedan windshield with wipers on wet glass", "Original text on this site is protected. Facts from manuals are cited.")}
<p>Photographs are described on the <a href="/image-policy/">image policy</a>. Manual PDFs linked from year pages remain the property of the manufacturers.</p>
''',
        "terms/index.html": f'''
{fig("/assets/images/rav4-coastal-drive.png", "Unbadged SUV on a coastal road in natural daylight", "Use of the site is covered by these terms.")}
<p>These terms work with the <a href="/privacy/">privacy policy</a>, the <a href="/disclaimer/">disclaimer</a>, and the <a href="/editorial-policy/">editorial policy</a>.</p>
''',
        "ad-disclosure/index.html": f'''
{fig("/assets/images/sedan-wiper-rain.png", "Unbadged sedan windshield with wipers on wet glass", "Advertising does not change a transcribed chart.")}
<p>Editorial independence is also described on the <a href="/editorial-policy/">editorial policy</a>. A chart line changes only when the owner's manual or NHTSA record supports the change.</p>
''',
    }
    extra = extras.get(rel)
    if not extra:
        return html
    if "quality-insert" in html:
        return html
    # Replace thin image-policy body entirely below h1
    if rel == "image-policy/index.html":
        html = re.sub(
            r"<article class=\"prose\">.*?</article>",
            '<article class="prose"><h1>Image policy</h1>' + extra + "</article>",
            html,
            count=1,
            flags=re.S,
        )
        return html
    return insert_after_h1_block(html, extra)


def add_image_if_missing(html, rel):
    if "<img " in html or rel == "404.html":
        return html
    src = "/assets/images/rav4-coastal-drive.png"
    alt = "Unbadged vehicle on a coastal road in natural daylight"
    cap = "Atmospheric photo for this lookup page, not a factory shot of one trim."
    if "wiper" in rel or "sentra" in rel or "corolla" in rel or "civic" in rel:
        src = "/assets/images/sedan-wiper-rain.png"
        alt = "Unbadged sedan windshield with wipers on wet glass"
    if "tesla" in rel or "key-fob" in rel:
        src = "/assets/images/model-y-charge-port.png"
        alt = "Hand holding a charge plug at an unbadged electric car port"
    return insert_after_h1_block(html, fig(src, alt, cap))


def related_guides(html):
    if 'href="/guides/"' in html and "Related guides" in html:
        return html
    block = (
        '<p class="related-guides">Related guides: <a href="/guides/">All guides</a> · '
        '<a href="/guides/which-key-fob-battery/">Key fob battery</a> · '
        '<a href="/guides/wiper-blade-sizes-and-part-numbers/">Wiper sizes</a> · '
        '<a href="/guides/how-to-read-a-bulb-chart/">Bulb charts</a> · '
        '<a href="/guides/nhtsa-recalls-and-your-vin/">NHTSA and your VIN</a></p>'
    )
    if "<!-- ad-slot" in html:
        return html.replace("<!-- ad-slot", block + "<!-- ad-slot", 1)
    return html


def main():
    for path in sorted(ROOT.glob("**/*.html")):
        if "_build" in path.parts:
            continue
        rel = str(path.relative_to(ROOT))
        html = path.read_text(encoding="utf-8")
        html = patch_sitewide(html, rel)
        key = rel[: -len("/index.html")] if rel.endswith("/index.html") else rel
        if key in HUB:
            html = insert_after_h1_block(html, HUB[key])
        if key in MODEL:
            html = insert_after_h1_block(html, MODEL[key])
        if rel == "index.html":
            html = insert_after_h1_block(html, HOME_BLOCK)
        if rel == "cars/index.html":
            html = insert_after_h1_block(html, CARS_BLOCK)
        if rel == "fitment/index.html":
            html = insert_after_h1_block(html, FITMENT_BLOCK)
        if rel in FITMENT_HUB_INTRO:
            src, alt, cap, para = FITMENT_HUB_INTRO[rel]
            html = insert_after_h1_block(html, fig(src, alt, cap) + para)
        m = re.match(r"cars/nissan/sentra/(202[2-5])/index\.html$", rel)
        if m:
            html = insert_before_sources_or_related(html, SENTRA[m.group(1)])
        html = expand_legal(html, rel)
        html = add_image_if_missing(html, rel)
        if rel != "404.html":
            html = related_guides(html)
        # bump dateModified in JSON-LD when we touched the page
        html = re.sub(r'"dateModified": "2026-11-\d+"', f'"dateModified": "{TODAY}"', html)
        path.write_text(html, encoding="utf-8")
        print("patched", rel)


if __name__ == "__main__":
    main()
