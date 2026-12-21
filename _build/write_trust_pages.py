#!/usr/bin/env python3
"""Write About, Contact, Privacy, Editorial policy, and related trust pages."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from page_chrome import figure, faq_html, render

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_SUV = "/assets/images/rav4-coastal-drive.png"
IMG_SEDAN = "/assets/images/sedan-wiper-rain.png"
IMG_EV = "/assets/images/model-y-charge-port.png"


def write(rel, html):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", rel)


ABOUT_FAQS = [
    (
        "Who is Which Car Fit for?",
        "Owners and used car shoppers who need the key fob cell, wiper part, or bulb type printed in a specific year's owner's manual, plus the NHTSA campaigns filed for that model year.",
    ),
    (
        "Do you copy a chart from last year's book?",
        "No. A year page exists only after that year's manual has been opened. If a figure is missing from the book, the page says so.",
    ),
    (
        "Is this a repair shop or a parts store?",
        "No. Which Car Fit is an independent lookup. Confirm every part on the vehicle and in the owner's manual before you buy or install anything.",
    ),
]

ABOUT = f'''<article class="prose"><p class="byline">By Which Car Fit editorial team</p>
<h1>About Which Car Fit</h1>
<p class="sub">Last updated 21 Dec 2026</p>
{figure(IMG_SEDAN, "Unbadged sedan windshield with wipers resting on wet glass in daylight", "A wet windshield is a common reason people look up a blade. The photo is atmospheric, not a factory shot of one model.")}
<p>Which Car Fit is a lookup for three small parts that still send people to the wrong aisle: the coin cell in a key fob, the wiper blade or Motorcraft number, and the bulb or LED row in that year's owner's manual. Each year page also lists the NHTSA recall campaigns and complaint counts returned for that make, model, and model year. The site is written for a driver who already knows the car in the driveway and wants the printed figure, not a generic "fits most" claim.</p>
<h2>Who the pages are for</h2>
<p>The typical reader is replacing a dead fob battery on a Saturday, buying wipers before a storm, or trying to match a burned out turn signal without guessing from a neighbor's car. Used car shoppers use the same pages to see whether a 2020 CR-V book still prints an H11 halogen low beam, or whether a later CR-V book dropped that row and sent headlights to the dealer. Fleet buyers and small shops sometimes need the same check when a truck arrives with a missing manual.</p>
<p>The site is not a substitute for the book in the glove box. Lamp packages change by trim. A 2022 F-150 XL can take an H11 low beam while a Lariat of the same year is listed as LED. If you are shopping from a photo of the headlamp, stop and open the year page, then match the row to the lamp on the vehicle.</p>
<h2>What we publish</h2>
<p>Coverage is high volume models sold in the United States. A model year gets a page only after that year's owner's manual has been opened. The lead table is transcribed from that book: the key chapter, the wiper section or maintenance parts table, and the bulb chart. NHTSA's public recalls and complaints APIs supply the campaign list and the complaint count. A figure that is not in the manual is left unstated. We do not turn a Motorcraft wiper part number into an inch length unless the book prints the inches.</p>
<p>Some years share a chart. The 2019 through 2024 Camry books we opened print one exterior bulb table and a CR2032 key, so those years live on the <a href="/cars/toyota/camry/2023/">2023 Camry page</a> rather than as six copies. The 2025 Camry Hybrid book is a different car, with a CR2450, and it has its own page. The same rule applies to the gas Corolla: 2020 through 2022 share one chart, and 2023 splits the key between CR2032 and CR2450 depending on the smart key system.</p>
<h2>How a fact gets on a page</h2>
<p>Research starts with the manufacturer's owner's manual for that model year, linked on the year page. We copy the wording of the cell, the wiper line, and the bulb rows, including footnotes that send a lamp to the dealer. If the book lists halogen and LED packages, both stay on the page. Tesla is a special case: the 2020 to 2024 Model Y uses one online manual, and the 2025 and later North America PDF is a second book. Those two books print the same windshield lengths and the same accessory fob cell, and they describe the exterior lights differently.</p>
<p>NHTSA data is retrieved from the public API and dated on the page. A campaign number links to NHTSA's record. A complaint count is an owner report, not a finding that a defect exists. The VIN lookup at <a href="https://www.nhtsa.gov/recalls" rel="nofollow noopener" target="_blank">nhtsa.gov/recalls</a> is the check for one specific car. Police Interceptor Utility is filed in a way the recalls API does not accept under that name, so that page points to the VIN lookup and does not borrow Explorer campaigns. Ford E-Series vans are filed as E-350 and E-450, and the page shows both names.</p>
<p>The longer method notes live on <a href="/methodology/">sources and methods</a>. The rules for what we will and will not publish live on the <a href="/editorial-policy/">editorial policy</a>.</p>
<h2>Update policy</h2>
<p>The published date is the day a page was first written. The modified date changes when a fact on the page changes, not when the site is rebuilt. If a later printing of a manual changes a cell or a part number, we reopen the book, correct the line, and note the check date. Recall lists are snapshots. A campaign filed after the retrieval date will not appear until the page is checked again. Readers who spot a mismatch can send the page address, the line, and a link to the manual or the NHTSA campaign through the <a href="/contact/">contact page</a>.</p>
<p>We add a year when the book is in hand. We do not fill a missing year with a neighboring year's chart. If a PDF host blocks the file, or a folder year cannot be tied to a specific manual, that year stays off the site. Mazda CX-5 pages use the edition code printed in the book when Mazda's folder year differs.</p>
<h2>Independence</h2>
<p>Which Car Fit is not affiliated with, endorsed by, or sponsored by any car maker or parts seller. Make and model names appear in plain text so you can tell which vehicle a page describes. We do not display car maker logos. No car maker pays for a change to a chart. Advertising, if it appears later, is disclosed on the <a href="/ad-disclosure/">advertising disclosure</a> and does not buy a different bulb number.</p>
<h2>What we leave out</h2>
<p>We do not print step by step repair procedures. Opening a headlamp housing or an airbag circuit is outside this site. We do not rank cars. We do not invent a part number to fill a blank cell. We do not use another website's bulb chart as the source. Health, legal, and money advice are outside the beat. A recall note is general safety information from NHTSA, not a repair order.</p>
<p>Guides that explain how to read a chart, without replacing the year pages, start at <a href="/guides/">the guides index</a>. The year picker is on the <a href="/">home page</a>.</p>
{faq_html(ABOUT_FAQS, "About this site")}
<p>Related: <a href="/methodology/">Sources and methods</a> · <a href="/editorial-policy/">Editorial policy</a> · <a href="/contact/">Contact</a> · <a href="/guides/">Guides</a> · <a href="/cars/">Cars</a></p>
</article>'''

CONTACT_FAQS = [
    (
        "What should a correction include?",
        "The page address, the line that looks wrong, and a link to the owner's manual or the NHTSA campaign that shows the printed figure.",
    ),
    (
        "Can you look up a car that is not on the site?",
        "Not as a custom report. A year is added only after that year's manual has been opened and checked.",
    ),
    (
        "Do you sell parts?",
        "No. Which Car Fit does not sell batteries, blades, or bulbs, and it does not book dealer appointments.",
    ),
]

CONTACT = f'''<article class="prose"><p class="byline">By Which Car Fit editorial team</p>
<h1>Contact Which Car Fit</h1>
<p class="sub">Last updated 21 Dec 2026</p>
{figure(IMG_SUV, "Unbadged SUV on a coastal road in natural daylight", "Readers usually write after a parts counter suggestion did not match the car. The photo is atmospheric.")}
<p>Questions and corrections go to <a href="mailto:joshuaofisrael@gmail.com">joshuaofisrael@gmail.com</a>. That inbox is the contact path for this site. There is no phone desk and no chat widget.</p>
<h2>Corrections</h2>
<p>If a line on a year page does not match the owner's manual, send four things: the page address, the sentence or table cell, the publication number or PDF link if you have it, and the page or chapter in the book. A photo of the chart helps when the PDF is hard to share. We reopen the cited manual. If the book supports a change, we correct the line and update the checked date. If the book does not support the change, we leave the line and say why.</p>
<p>NHTSA corrections work the same way. Campaign lists on this site are what the public API returned on the retrieval date printed on the page. If a campaign is missing, send the campaign number and the model year. We do not add a campaign from a forum post.</p>
<h2>What we can answer</h2>
<p>We can explain how a page was built, where a figure was copied from, and why a year is missing. We can point you to the year page, the <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a>, or the VIN lookup at NHTSA. We cannot diagnose a car, tell you a lamp is safe to drive with, or confirm a part for a vehicle whose manual we have not opened.</p>
<p>We do not provide legal, medical, or financial advice. A recall note on a year page is a pointer to NHTSA's filing, not a repair authorization.</p>
<h2>What we will not do by email</h2>
<p>We will not invent a wiper length from a Motorcraft number. We will not copy a 2020 chart onto a 2022 car because the body looks the same. We will not quote a price, a labor time, or a dealer promise. Parts counters can be useful, but the owner's manual and the vehicle win when they disagree with a shelf tag.</p>
<h2>Privacy of a message</h2>
<p>If you email, we receive your address and the message so we can reply. We keep them only as long as needed for that reply and for a correction log. Details are on the <a href="/privacy/">privacy policy</a>.</p>
<p class="note">The address above is the inbox for this site. See the privacy policy for what we do with a message.</p>
{faq_html(CONTACT_FAQS, "Contact questions")}
<p>Related: <a href="/about/">About</a> · <a href="/editorial-policy/">Editorial policy</a> · <a href="/methodology/">Sources and methods</a> · <a href="/privacy/">Privacy</a></p>
</article>'''

EDITORIAL_FAQS = [
    (
        "Who decides what goes on a year page?",
        "The owner's manual for that model year decides the part lines. NHTSA's public API decides the recall and complaint snapshot. Editors do not fill blanks from memory.",
    ),
    (
        "Do you publish a year before the manual is opened?",
        "No. A missing year stays missing until that year's book has been read.",
    ),
    (
        "How do corrections work?",
        "A reader sends the page, the line, and the source. If the source supports a change, the line and the checked date are updated.",
    ),
]

EDITORIAL = f'''<article class="prose"><p class="byline">By Which Car Fit editorial team</p>
<h1>Editorial policy</h1>
<p class="sub">Last updated 21 Dec 2026</p>
{figure(IMG_EV, "Hand holding a charge plug at an unbadged electric car port", "Even an electric car still has a printed wiper length and a fob cell. The photo is atmospheric.")}
<p>This policy is the rulebook for Which Car Fit. It sits beside <a href="/methodology/">sources and methods</a>, which describes the files we open, and <a href="/about/">About</a>, which describes who the site is for. If a page and this policy disagree, the policy wins and the page is corrected.</p>
<h2>Purpose</h2>
<p>The site exists to quote published fitment facts and public safety filings. It does not exist to sell a part, rank a brand, or walk a reader through a repair. A useful page lets a reader see what the owner's manual printed, what it did not print, and where to confirm a recall on one VIN.</p>
<h2>Sources we accept</h2>
<p>Part lines come from the manufacturer's owner's manual for that model year, or from a manufacturer parts table printed inside that book. The year page links the file we opened. NHTSA recall campaigns and complaint counts come from NHTSA's public APIs, with the retrieval date on the page. We may link NHTSA's VIN lookup. We do not treat a parts store catalog, a forum thread, or another website's chart as a source for a bulb number or a wiper length.</p>
<p>If two printings of the same model year disagree, we cite the printing we opened and name the publication number when the book prints one. We do not average the two.</p>
<h2>Sources we refuse</h2>
<p>We refuse a figure that is only "what usually fits." We refuse an inch length converted from a Motorcraft number when the Ford book does not print inches. We refuse a bulb number copied from a neighboring year because the lamp looks the same. We refuse a complaint story rewritten as a defect finding. We refuse quotes, prices, or study results we cannot tie to a public source.</p>
<h2>How pages are written</h2>
<p>A year page leads with the transcribed lines, then the table, then the NHTSA snapshot, then the source list. Hub pages compare the years we have checked and point to the year pages. Guides explain how to read a chart. They do not replace the year page. When a manual is silent, the page says the figure was not printed. Silence is a fact. Filling it would be a guess.</p>
<p>Trim splits stay visible. If a 2022 F-150 book lists H11 on XL and some XLT trucks and LED on Lariat and higher, both rows stay. A single "the F-150 takes H11" sentence would be wrong for a large share of those trucks.</p>
<h2>Independence and money</h2>
<p>No car maker, dealer, or parts seller pays for coverage or for a change to a chart. Which Car Fit is not affiliated with any of them. Names are used only to identify vehicles. Advertising and affiliate status are described on the <a href="/ad-disclosure/">advertising disclosure</a>. An ad, if one is shown later, does not change a transcribed line.</p>
<h2>Updates and corrections</h2>
<p>The published date stays put. The modified date moves when a fact moves. Recall snapshots are dated because NHTSA adds campaigns after a page is written. Readers can request a correction through the <a href="/contact/">contact page</a>. We correct verified mistakes. We do not quietly rewrite a line to match a parts counter.</p>
<h2>Images</h2>
<p>Photographs on the site are atmospheric. They are not factory shots of a specific year or trim. Each photograph carries a short caption and a small Source link to the <a href="/image-policy/">image policy</a>. We do not put a visible "AI generated" stamp on the picture itself. The image policy explains how the photographs were made.</p>
<h2>Out of scope</h2>
<p>Repair steps, torque values, airbag work, and wiring diagrams are out of scope. So are political endorsements, and so is advice that belongs with a lawyer, a doctor, or a financial adviser. Recall text is limited to what NHTSA published, plus a pointer to the VIN lookup.</p>
<h2>Accountability</h2>
<p>Pages are published under the Which Car Fit name. The editorial team is responsible for the transcription and for leaving blanks blank. The <a href="/disclaimer/">disclaimer</a> and <a href="/terms/">terms of use</a> cover the legal limits of relying on the site.</p>
{faq_html(EDITORIAL_FAQS, "Editorial questions")}
<p>Related: <a href="/about/">About</a> · <a href="/methodology/">Sources and methods</a> · <a href="/image-policy/">Image policy</a> · <a href="/contact/">Contact</a> · <a href="/guides/">Guides</a></p>
</article>'''

PRIVACY = f'''<article class="prose"><h1>Privacy Policy</h1>
<p>Last updated 21 Dec 2026. This policy explains how Which Car Fit (whichcarfit.com), a trade name of Joshua Israel Ventures LLC, a Florida limited liability company, handles information.</p>
{figure(IMG_SUV, "Unbadged SUV on a coastal road in natural daylight", "This policy covers visits to the lookup pages. The photo is atmospheric.")}
<p>Which Car Fit is a public lookup. You can read year pages without creating an account. We do not run a login, a comment system, or a newsletter. The notes below cover analytics, email, advertising tags, cookies, hosting, and the choices you have.</p>
<h2>Analytics</h2>
<p>We use Cloudflare Web Analytics on every page to count visits. It does not use cookies and does not track you across sites. We use Google Analytics 4 only after you accept the cookie banner. Consent Mode v2 keeps ad storage, ad user data, ad personalization, and analytics storage denied until then, and the Google Analytics script does not load. If you accept, analytics storage is granted and Google Analytics 4 may set a cookie to measure visits. Accepting this banner does not grant ad storage. Use Cookie settings in the footer to change your choice. Choosing reject after an accept sets analytics storage back to denied. A hit may already have been sent.</p>
<p>Cloudflare Web Analytics is used to see which pages are read, not to build a profile of a named person. Google Analytics 4, after Accept, is used for the same kind of visit measurement. We do not use either tool to sell a list of readers.</p>
<h2>Email</h2>
<p>If you email joshuaofisrael@gmail.com, we receive your address and your message so we can reply. We keep them only as long as needed for that reply and for a correction log. Do not send a VIN, a payment card, or a password. We do not need those to check a chart.</p>
<h2>Advertising</h2>
<p>To keep Which Car Fit free, pages may load Google AdSense. The AdSense account meta and script are present sitewide. Ad units are not placed on pages yet. Google and its partners may use cookies or similar technologies to serve and measure ads once units are enabled. See <a href="https://policies.google.com/technologies/ads" rel="nofollow noopener" target="_blank">how Google uses cookies in advertising</a>. You can opt out of personalized advertising at <a href="https://www.google.com/settings/ads" rel="nofollow noopener" target="_blank">Google Ads Settings</a> and <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a>. Consent Mode on this site keeps ad storage denied until you accept.</p>
<h2>Google advertising cookies and your choices</h2>
<p>Third-party vendors, including Google, use cookies to serve ads based on a user's prior visits to this website or other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visit to this site and/or other sites on the Internet. You may opt out of personalized advertising by visiting <a href="https://adssettings.google.com/" rel="nofollow noopener">Google Ads Settings</a>. Alternatively, you can opt out of a third-party vendor's use of cookies for personalized advertising at <a href="https://www.aboutads.info/choices/" rel="nofollow noopener">aboutads.info/choices</a>. For more information, see <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow noopener">how Google uses information from sites or apps that use its services</a>.</p>
<h2>Cookies and local storage</h2>
<p>Cloudflare Web Analytics does not use cookies. Google Analytics 4 may set a cookie only after you accept. The accept or reject choice is stored in local storage in your browser so the banner can stay dismissed. It stays on your device. Which Car Fit does not sell personal information.</p>
<p>You can clear local storage in the browser if you want the banner to appear again. Blocking all storage may also block the consent choice, in which case analytics stays off.</p>
<h2>Hosting</h2>
<p>The site is hosted on GitHub Pages, which may log IP addresses for security and operations. Those logs are controlled by the host, not by a Which Car Fit account system.</p>
<h2>Links to manuals and NHTSA</h2>
<p>Year pages link to manufacturer owner's manuals and to NHTSA. Those sites have their own privacy practices. Opening a PDF on Toyota, Honda, Ford, or another maker's host is a visit to that host.</p>
<h2>Your rights</h2>
<p>You can ask us to access, correct, or delete personal information we hold. Email joshuaofisrael@gmail.com. Residents of some states may have additional rights, which we will honor. Because we do not run accounts, the personal information we are likely to hold is an email thread you started.</p>
<h2>Children</h2>
<p>The site is not directed to children under 13. We do not knowingly collect personal information from children.</p>
<h2>Changes</h2>
<p>We will post changes on this page with a new date. The analytics and consent behavior described above matches the banner on the site.</p>
<p>Related: <a href="/contact/">Contact</a> · <a href="/terms/">Terms of use</a> · <a href="/ad-disclosure/">Advertising disclosure</a> · <a href="/about/">About</a></p>
<p class="legal-line">© 2026 Joshua Israel Ventures LLC. All rights reserved. Which Car Fit is a trade name of Joshua Israel Ventures LLC, a Florida limited liability company.</p></article>'''


def main():
    write(
        "about/index.html",
        render(
            "/about/",
            "About Which Car Fit",
            "Who Which Car Fit is for, how year pages are researched, and when a chart is updated.",
            ABOUT,
            [("/", "Home"), ("/about/", "About Which Car Fit")],
            faqs=ABOUT_FAQS,
            image="https://whichcarfit.com/assets/images/sedan-wiper-rain.png",
        ),
    )
    write(
        "contact/index.html",
        render(
            "/contact/",
            "Contact Which Car Fit",
            "Email a correction or a question. Include the page address and the owner's manual line.",
            CONTACT,
            [("/", "Home"), ("/contact/", "Contact")],
            faqs=CONTACT_FAQS,
            image="https://whichcarfit.com/assets/images/rav4-coastal-drive.png",
        ),
    )
    write(
        "editorial-policy/index.html",
        render(
            "/editorial-policy/",
            "Editorial policy | Which Car Fit",
            "The rules Which Car Fit uses for sources, blanks, corrections, and independence.",
            EDITORIAL,
            [("/", "Home"), ("/editorial-policy/", "Editorial policy")],
            faqs=EDITORIAL_FAQS,
            image="https://whichcarfit.com/assets/images/model-y-charge-port.png",
        ),
    )
    write(
        "privacy/index.html",
        render(
            "/privacy/",
            "Privacy Policy | Which Car Fit",
            "Privacy Policy for Which Car Fit (whichcarfit.com).",
            PRIVACY,
            [("/", "Home"), ("/privacy/", "Privacy Policy")],
            legal=True,
            published="2026-11-16",
            image="https://whichcarfit.com/assets/images/rav4-coastal-drive.png",
        ),
    )


if __name__ == "__main__":
    main()
