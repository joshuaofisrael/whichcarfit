#!/usr/bin/env python3
"""Write the guides index and four long original guides."""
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


def guide_page(path, title, desc, h1, body, faqs, img, img_alt, img_cap, crumbs_name):
    article = (
        f'<article class="prose"><p class="byline">By Which Car Fit editorial team</p>'
        f"<h1>{h1}</h1><p class=\"sub\">Checked 21 Dec 2026</p>"
        + figure(img, img_alt, img_cap)
        + body
        + faq_html(faqs)
        + '<p>Related: <a href="/guides/">All guides</a> · <a href="/fitment/">How to read a fitment chart</a> · '
        '<a href="/cars/">Cars</a> · <a href="/methodology/">Sources and methods</a> · '
        '<a href="/editorial-policy/">Editorial policy</a></p></article>'
    )
    write(
        path.strip("/") + "/index.html",
        render(
            path,
            title,
            desc,
            article,
            [("/", "Home"), ("/guides/", "Guides"), (path, crumbs_name)],
            faqs=faqs,
            image="https://whichcarfit.com" + img,
            current_nav="/guides/",
        ),
    )


KEYFOB_FAQS = [
    (
        "Is CR2032 the battery for every key fob?",
        "No. On the year pages we have checked, CR2032 is common, but Ford Intelligent Access keys often print CR2450, some Honda master keys print CR1620, the 2019 Mazda CX-5 prints CR2025, and the 2025 Camry Hybrid prints CR2450.",
    ),
    (
        "Can two remotes on the same car take different cells?",
        "Yes. Several Ford books print CR2032 for an integrated keyhead transmitter and CR2450 for an Intelligent Access key. The 2018 Civic prints CR1620 for a master key with a remote and CR2032 for the smart entry remote.",
    ),
    (
        "Where is the cell printed?",
        "In the owner's manual chapter on the remote or the key. The year page on this site quotes that line and links the book.",
    ),
]

WIPER_FAQS = [
    (
        "Why do some Ford pages show WW numbers and no inches?",
        "Those owner's manuals print a Motorcraft wiper part number and do not print an inch length next to it. We do not convert the part number into inches.",
    ),
    (
        "Can I reuse last year's blade length?",
        "Only if that year's book prints the same length. The Equinox books on this site change the printed inch rounding from 2020 to 2021, and the 2022 driver part number changes.",
    ),
    (
        "What if the manual never prints a length?",
        "The year page says the length was not printed. Measure the blade already on the arm, or use a catalog that lists your exact year, and still confirm the fit on the car.",
    ),
]

BULB_FAQS = [
    (
        "Is the bulb chart on the door jamb sticker?",
        "No. The driver's door jamb label is for tire size and cold pressure. Bulb types are in the owner's manual.",
    ),
    (
        "What if the chart lists both halogen and LED?",
        "Match the row to the lamp on the vehicle. A 2022 F-150 book lists H11 and 9005 on XL and some XLT trucks, and LED headlamps on Lariat and higher.",
    ),
    (
        "What does it mean when the book says see a dealer?",
        "The manufacturer is treating that lamp as an assembly, often LED, that the book does not give a trade number for. Do not invent an H11 to fill the gap.",
    ),
]

NHTSA_FAQS = [
    (
        "Does a campaign on a year page mean my car is unrepaired?",
        "No. The list is what NHTSA's API returned for that model year on the retrieval date. Check the VIN at nhtsa.gov/recalls for one specific car.",
    ),
    (
        "Is a complaint count a confirmed defect?",
        "No. A complaint is an owner report. NHTSA publishes the count. It is not a finding that a part failed.",
    ),
    (
        "Why does the Police Interceptor page skip the campaign table?",
        "NHTSA's recalls API does not accept that model name. The page points to the VIN lookup and does not borrow Explorer campaigns.",
    ),
]

KEYFOB_BODY = '''
<p>A key fob battery is a coin cell with a CR number stamped on the metal. The number is not a brand. CR2032 is 20 mm across and 3.2 mm thick. CR2450 is 24 mm across and 5.0 mm thick. CR2025 is the same diameter as CR2032 and thinner. CR1620 is smaller again. Dropping the wrong diameter into a fob is a common Saturday mistake, and it is avoidable if you read the line in that year's owner's manual before you open the case.</p>
<p>This guide uses only cells printed in manuals already transcribed on Which Car Fit. It does not guess a cell for a year we have not opened. Start with the <a href="/">year picker</a> or the <a href="/fitment/key-fob-battery/">key fob battery list</a>, then come back here if the book names two remotes.</p>
<h2>Read the remote in your hand, not just the model name</h2>
<p>Several Ford books print two cells on the same page. The 2018, 2020, and 2022 F-150 manuals we opened print a CR2032 for an integrated keyhead transmitter and a CR2450 for an Intelligent Access key. The 2020 Escape, 2020 Expedition, and 2020 F-150 follow that split. The 2020 Mustang book, by contrast, prints one CR2450. If you buy "an F-150 battery" without looking at the fob, you can easily buy the cell for the other remote.</p>
<p>Honda does the same split with different numbers. The 2018 Civic sedan manual, page 562, prints CR1620 for master keys with a remote transmitter and CR2032 for the smart entry remote, and it marks each one as not available on all models. The 2020 CR-V book prints CR1620 for a master key with a remote and CR2032 for the keyless remote. The 2023, 2024, and 2025 CR-V books we opened print CR2032 only. A 2021 CR-V manual was not opened, so this site does not assign either chart to 2021.</p>
<p>Toyota is not uniform either. The 2019 through 2024 Camry books print CR2032. The 2025 Camry Hybrid book prints CR2450. The 2020 through 2022 gas Corolla books print CR2032 and do not print a CR2450. The 2023 and 2024 gas Corolla books split the key: CR2032 without a smart key system, CR2450 with one. The 2025 Corolla Hybrid book prints CR2032. Using the hybrid book for a gas sedan, or the other way around, is how people buy the wrong cell.</p>
<h2>Cells that show up on this site</h2>
<table class="list"><thead><tr><th scope="col">Cell</th><th scope="col">Where the manuals print it</th><th scope="col">Watch out</th></tr></thead><tbody>
<tr><td>CR2032</td><td>Most Chevrolet, GMC, Nissan, and Hyundai year pages we checked. Toyota RAV4 2019 to 2025. Tesla Model Y accessory fob. 2020 to 2022 Mazda CX-5.</td><td>Common is not universal. Confirm the year page.</td></tr>
<tr><td>CR2450</td><td>Ford Intelligent Access keys on several trucks and SUVs. 2020 Mustang. Jeep Wrangler years on this site. Ram 1500 years on this site. 2025 Camry Hybrid. 2024 Grand Highlander. 2024 Corolla Cross Hybrid.</td><td>Thicker and wider than CR2032. It will not sit in a CR2032 tray.</td></tr>
<tr><td>CR1620</td><td>2018 Civic master key with a remote. 2020 CR-V master key with a remote.</td><td>Easy to confuse with the CR2032 in the other remote.</td></tr>
<tr><td>CR2025</td><td>2019 Mazda CX-5 key transmitter.</td><td>The 2020 CX-5 book prints CR2032 instead. Do not carry 2019 forward.</td></tr>
</tbody></table>
<p>The 2019 Ford Edge, 2020 Fusion, and 2023 Ranger pages say a coin cell type was not printed in the passages we searched. Those pages tell you to open the remote chapter before you buy a cell. That is the honest line. A CR2032 "because Fords use CR2032" would be a guess, and the 2020 Edge book already shows why: it prints CR2450 for the Intelligent Access key.</p>
<h2>How to find the line in the book</h2>
<p>Open the owner's manual for the model year on the registration, not the year you bought the car used. Search the PDF for "battery" together with "remote," "transmitter," or "intelligent access." Ford often puts the line in Keys and Remote Controls. Honda uses Remote Transmitter Care. Toyota uses the electronic key or wireless remote chapter. GM books usually say to replace the remote battery with a CR2032, or equivalent. Nissan books on this site use the same CR2032 wording. Hyundai books we opened do too.</p>
<p>Tesla is a different layout. The Model Y manuals on this site say the accessory key fob takes a CR2032, positive side up. The key card section does not print a coin cell. A phone key uses the phone. If you only have a card or a phone, there is no fob cell to buy.</p>
<p>Worked example. You have a 2023 gas Corolla with a smart key. The 2023 book prints CR2450 for that system. The 2020 Corolla book prints CR2032. The 2025 Corolla Hybrid book prints CR2032. Three Toyota books, three answers. The <a href="/cars/toyota/corolla/2023/">2023 Corolla page</a> is the one that matches the car.</p>
<p>Second example. You have a 2019 CX-5. The book prints CR2025. A 2020 CX-5 book prints CR2032. The cases look similar. The cells are not. Open the <a href="/cars/mazda/cx-5/2019/">2019 CX-5 page</a> rather than the later year.</p>
<h2>What the year page will not do</h2>
<p>The year page quotes the cell. It does not walk you through prying the fob apart. Cases clip differently, and a cracked case is a poor trade for a two dollar battery. If the fob still fails after a fresh cell of the printed type, the next check is the spare remote, then a dealer or a locksmith, not a different CR number.</p>
<p>Equivalent cells exist. Manuals often say "or equivalent." Stay with the CR number the book prints. A CR2032 and a CR2025 share a diameter and not a thickness. Mixing them is how a fob works for a week and then loses range.</p>
<h2>After you match the cell</h2>
<p>Write the CR number on the year page, not on a generic make page. Make hubs on this site exist to compare years, not to sell one battery for every Chevrolet or every Ford. The <a href="/cars/ford/">Ford hub</a> is a good place to see how often CR2032 and CR2450 sit on the same truck. The <a href="/guides/nhtsa-recalls-and-your-vin/">recall guide</a> is the next stop if the fob died and you also want the open campaigns for that model year.</p>
<p>If the year you need is not on the site, the manual for that year is still the source. We add a year only after that book has been opened. We do not fill 2021 CR-V from the 2020 and 2022 books, even though those two books match each other.</p>
'''

WIPER_BODY = '''
<p>Wiper shopping looks simple until the owner's manual refuses to print an inch. Chevrolet books on this site often print centimeters, inches, and a GM part number in the maintenance table. Ford books often print a Motorcraft number such as WW-2248 and stop there. Toyota books on this site usually describe a wiper insert and never print a driver or passenger length. Those three habits need three different shopping methods. Mixing them is how a 26 inch blade ends up on a car whose book never said 26.</p>
<p>Every length and part number below is copied from a year page on this site. If your year is missing, the <a href="/fitment/wiper-blades/">wiper list</a> will not invent it.</p>
<h2>When the book prints inches</h2>
<p>Use the printed length. The 2020 Equinox book prints 60 cm (23.6 in) on the driver side, 45.0 cm (17.7 in) on the passenger side, and 30.0 cm (11.8 in) at the rear, with GM parts 84574893, 84574892, and 84215609. The 2021 book keeps the centimeter lengths and the same part numbers, and it prints the inch side as 24, 18, and 12. That is rounding in the book, not a new blade. The 2022 book still prints 24, 18, and 12, but the driver part becomes 84566977 and the rear part becomes 85118765. The passenger part stays 84574892. If you buy from a 2020 shelf tag for a 2022 Equinox, the passenger blade may match and the driver blade may not.</p>
<p>The 2020 Malibu book prints 650 mm (25.6 in) driver, GM part 23353586, and 450 mm (17.7 in) passenger, GM part 23353587. There is no rear wiper line. The 2020 Silverado 1500 and 2020 Sierra 1500 books print 21.7 in on both front sides and no rear length. The 2020 Tahoe book prints 21.7 in front and 13.0 in rear. The 2021 Tahoe book prints 22 in front and 12 in rear. Same nameplate, different printed lengths. Open the year.</p>
<p>Tesla is one of the few books on this site that prints windshield inches in plain language. Both the 2020 to 2024 Model Y manual and the 2025 and later North America PDF print driver side 26 inches (650 mm) and passenger side 20 inches (500 mm). The connector has to match the blade already on the arm. Neither windshield chapter prints a rear blade length. The <a href="/cars/tesla/model-y/">Model Y hub</a> keeps those two books separate because the light chapters differ, even though the wiper lengths match.</p>
<h2>When Ford prints a Motorcraft number</h2>
<p>Ford's pattern on this site is a WW number and no inches. The 2018 F-150 parts tables print WW-2242 and, in another table, WW-2247. The manual does not say which table is which cab, and it does not print a length. The 2020 F-150 prints WW-2248. The 2022 F-150 prints WW-2208. Those are three different numbers across three checked years. Copying 2018 onto 2022 is not supported by the books.</p>
<p>Other Ford examples from the year pages: 2020 Escape WW-2502 driver, WW-2051 passenger, WW-1112 rear. 2020 Edge WW-2755 driver, WW-2760 passenger, WW-1414 rear. 2020 Mustang WW-2160 driver, WW-1964 passenger, no rear part, because that manual is for a coupe and convertible. 2020 Expedition WW-2248 windshield and WW-1107 rear. 2021 E-Series WW-2005 windshield. 2023 Ranger WW-2615-A driver and WW-1615-A passenger. 2020 Lincoln Nautilus WW-2350 driver, WW-1750 passenger, WW-1206 rear. 2021 Police Interceptor Utility WW-2616 driver, WW-2113 passenger, WW-1110 rear.</p>
<p>A Motorcraft number is useful at a Ford parts counter. It is not an inch. Which Car Fit does not convert WW-2248 into a length, because the manual we opened did not print one. If a clerk offers a length, ask which year and which cab the length came from, then confirm the blade on the arm.</p>
<h2>When the book prints neither inches nor a part number</h2>
<p>Honda, Toyota, Nissan, Hyundai, Jeep, Ram, and Mazda year pages on this site often say an inch length is not printed in the wiper section we read. Honda books describe replacing the rubber insert. Toyota RAV4 books have a wiper insert section and still do not print inches. Nissan Sentra, Altima, and Rogue books we opened do the same. That silence is why those year pages refuse to show a length.</p>
<p>In that case you have two honest options. Measure the blade already on the car, including the connector style, or use a catalog that asks for year, make, and model and still test the fit. Do not borrow the Tesla 26 and 20 figures for a RAV4. Do not borrow the Equinox 24 inch driver blade for a Silverado. Those numbers belong to the books that printed them.</p>
<h2>Rear blades and pickups</h2>
<p>A pickup usually has no rear wiper. The Silverado, Sierra, F-150, Ranger, and Ram pages say no rear length or rear part is printed. An SUV or hatch often does have a rear blade, and the length is easy to miss. Equinox rear blades on this site are about 12 inches. Tahoe rear blades move from 13.0 in in the 2020 book to 12 in in the 2021 book. Escape and Edge books print a Motorcraft rear number. If the rear wiper streaks and you only replace the front pair, the glass still smears.</p>
<h2>A short shopping sequence</h2>
<p>First, confirm the model year on the door jamb, not the year you think the redesign started. Second, open that year's page on this site, or the manual itself. Third, copy the length or the Motorcraft number exactly, including driver versus passenger. Fourth, check the rear row. Fifth, match the connector on the arm. Sixth, if the page says the length was not printed, measure. The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> uses the same year first habit, because lamps split by trim the way wipers split by year.</p>
<p>Worked example. A 2021 Equinox owner sees 23.6 inches on a 2020 printout and 24 inches on the 2021 page. Both books print 60 cm. Buy the 60 cm or 24 inch driver blade the 2021 book names, part 84574893, not a random 22 inch blade because it was on sale. A 2022 owner needs the 2022 driver part 84566977 even though the inch length still reads 24.</p>
<p>Second example. A 2022 F-150 owner is handed WW-2248 because that was the 2020 number. The 2022 book prints WW-2208. The year page is the check. The <a href="/cars/ford/f-150/2022/">2022 F-150 page</a> also splits headlamps by trim, which is a separate problem from the wiper number.</p>
<p>Related year pages worth opening if you are comparing GM tables: <a href="/cars/chevrolet/equinox/2020/">Equinox 2020</a>, <a href="/cars/chevrolet/equinox/2022/">Equinox 2022</a>, <a href="/cars/chevrolet/tahoe/2020/">Tahoe 2020</a>, <a href="/cars/chevrolet/tahoe/2021/">Tahoe 2021</a>. Related Ford pages: <a href="/cars/ford/f-150/2018/">F-150 2018</a>, <a href="/cars/ford/escape/2020/">Escape 2020</a>, <a href="/cars/ford/ranger/2023/">Ranger 2023</a>.</p>
'''

BULB_BODY = '''
<p>A bulb chart is a map of lamp packages, not a single answer for the model name. The same year can list a halogen low beam and an LED headlamp. The same lamp can be a 7444NA on one trim and an LED on another. The door jamb sticker will not help. That label is for tires. The chart lives in the owner's manual, usually in a specifications or maintenance chapter, and the year pages on this site copy those rows.</p>
<p>This guide walks through how to read a chart using books already transcribed here. It does not add a trade number the book left blank.</p>
<h2>Start with the lamp on the car</h2>
<p>Look at the headlamp, the front turn signal, and the rear lamp before you open a catalog. A projector LED lamp and a halogen reflector lamp can sit on the same model year. The 2022 F-150 book lists headlamp low beam H11, 55 W, and high beam 9005, 65 W, on XL and some XLT trucks. It lists LED headlamps on Lariat, Platinum, King Ranch, Limited, and some XLT trucks. Daytime running lamps follow a similar split. If you buy H11 because "F-150s take H11," you may be holding a bulb for a truck you do not own.</p>
<p>The 2018 F-150 book lists low beam H11, 55 W, high beam 9005, 65 W, and LED daytime running lamps. The 2020 book keeps H11 and 9005 and adds a separate LED headlamp row. The front turn number even changes: 2018 prints 7444NA, 21/5 W, and 2020 prints 4257NA, 21/5 W. Year matters as much as trim.</p>
<h2>Halogen rows, LED rows, and dealer rows</h2>
<p>A halogen row usually prints a trade number and a wattage: H11, 9005, HB3, H9, H7, 3157, 7443. An LED row often says LED and tells you to see a dealer. A third pattern is a table that lists only the bulbs you can change, then a footnote that everything else is LED. Toyota uses that footnote on several books. The 2023 Camry table lists front side marker W5W, front turn and parking 7444NA, rear turn WY21W, rear side marker W5W, and back up 921. The footnote says bulbs not listed are LED. Headlights are not in that table.</p>
<p>The 2025 Camry Hybrid book is shorter. It lists front turn and parking 7444NA, rear turn WY21W, and back up W16W. There is no W5W row and no 921 row. The maintenance chapter says lamps other than those three bulb type positions are LEDs, replaced by a Toyota dealer. Using the 2023 chart on a 2025 Camry Hybrid is how a W5W gets bought for a lamp the later book no longer lists.</p>
<p>Honda CR-V books show a clean generation split. The 2020 and 2022 books print halogen low beam 55 W (H11) and halogen high beam 60 W (HB3), plus LED headlights that a dealer replaces as an assembly. Front turn signals are LED. Brake, taillight, rear turn, and rear side marker lights are LED. The back up light is 16 W. The 2023, 2024, and 2025 books drop the H11 and HB3 rows. Headlights are LED. Back up lights are LED. The rear turn signal is 21 W amber. The <a href="/cars/honda/cr-v/">CR-V hub</a> keeps those two charts on separate year pages.</p>
<h2>Canada rows, fog rows, and "if equipped"</h2>
<p>Nissan Sentra books on this site print low beam H11. The high beam H9 row is marked High/Daytime running (Canada only). A US shopper who buys an H9 for a US Sentra may be buying a lamp the US chart did not assign to that position. The 2020 Sentra book also lists a front fog light, Type A, if so equipped, as H8. The 2021 through 2025 charts we transcribed drop that fog row and keep H11 and the Canada H9 line. Open the year, then look at the car for fog lamps.</p>
<p>Hyundai books print wattage tables with Type A, Type B, and Type C rows. The 2020 Tucson book lists low beam H7 55 W, high beam HB3 60 W, and fog lamp H8 35 W. Turn signal rows split by type, including an LED Type C. The 2020 Elantra book lists HB3 for both low and high on the halogen rows. The 2022 Elantra book adds a headlamp LED row and moves some stop and tail positions to LED. Matching "Elantra" without the year and the type row is not enough.</p>
<h2>When the book prints no trade number</h2>
<p>Chevrolet and GMC year pages on this site often say the LED Lighting section sends assemblies to the dealer and does not print a halogen trade number. The 2022 Equinox book shows a bi halogen headlamp procedure and still does not print a trade number. Do not guess an H11 from a parts counter if the book you have does not print one. The <a href="/cars/chevrolet/equinox/2022/">2022 Equinox page</a> is explicit about that gap.</p>
<p>The 2020 Lincoln Nautilus bulb chart says all exterior lamps are LED and are not serviceable. The 2020 Mustang changing a bulb chapter says headlamps are LED and not serviceable, and it lists the rear lamp, brake lamp, fog lamp, side marker, daytime running lamp, and center high mount lamp the same way. Those pages will not show an H11, because the books do not.</p>
<p>The 2026 Ram 1500 book we opened sends LED lamps to a dealer and does not print the halogen numbers used in earlier Ram books. Those earlier numbers are not copied forward. The 2020 and 2023 Ram books still list halogen reflector low beam H11LL and high beam 9005LL, plus LED rows for other lamps. The 2026 page stays silent where the 2026 book is silent.</p>
<h2>A reading sequence that avoids the usual mistakes</h2>
<p>Confirm the model year. Confirm gas, hybrid, or diesel if the maker prints separate books. The gas Corolla and the Corolla Hybrid are different manuals on this site. Confirm the lamp package on the vehicle. Read every row for that lamp, including footnotes. If the row says LED or dealer, stop looking for a trade number. If the row prints a number, match the number and the wattage. If two rows exist, pick the row that matches the lamp, not the first row in the table.</p>
<p>Worked example. A 2018 Civic with halogen headlights uses the halogen footnotes: low beam 55 W (H11), high beam 60 W (HB3). A Civic with LED headlights uses the LED footnote. Front turn signals follow the same split: 21 W amber on halogen headlight models, LED on LED headlight models. The high mount brake light is 21 W without sport mode, or LED with sport mode. One Civic year, several answers. The <a href="/cars/honda/civic/2018/">2018 Civic page</a> keeps the footnotes.</p>
<p>Second example. A 2024 RAV4 book lists headlights, daytime running lights, LED type front turn signals, and several other lamps on the dealer list. The DIY table still prints W5W, 7444NA, WY21W, and W16W for specific bulb type positions, and it splits front turn packages into type A, B, and C. From that year the fog lamp row leaves the DIY table and joins the dealer LED list. The <a href="/cars/toyota/rav4/2024/">2024 RAV4 page</a> spells out those types.</p>
<p>If you also need the fob cell or the wiper line, use the same year page. Charts are not mixed across years. The <a href="/guides/which-key-fob-battery/">key fob guide</a> and the <a href="/guides/wiper-blade-sizes-and-part-numbers/">wiper guide</a> cover those two lookups. Recall campaigns for the same model year are a separate list, explained in the <a href="/guides/nhtsa-recalls-and-your-vin/">NHTSA guide</a>.</p>
'''

NHTSA_BODY = '''
<p>NHTSA is the National Highway Traffic Safety Administration. Its public site is where US safety recalls and owner complaints are filed. Which Car Fit year pages show two slices of that data: the recall campaigns the recalls API returned for a make, model, and model year, and the complaint count plus the components named most often. Neither slice replaces a VIN check. A campaign can cover only some VINs in a model year. A complaint is a report, not a finding.</p>
<p>This guide explains how to read those lists, using campaigns already cited on the site and NHTSA's own campaign records. It is general safety information, not a repair order.</p>
<h2>What a campaign number is</h2>
<p>A NHTSA campaign number looks like 23V581000. The first two digits are the year the campaign was filed, not the model year of the car. 23V581000 was received on 15 Aug 2023 and covers certain 2020 to 2022 Sentra vehicles. The letter V marks a vehicle recall. The rest is the sequence. Each year page links the campaign number to NHTSA's API record for that campaign.</p>
<p>Read the summary, not just the component label. 23V581000 is filed under STEERING:LINKAGES:TIE ROD ASSEMBLY. NHTSA's summary says the left or right tie rod may bend, and a bent tie rod can break and cause a loss of steering control. The same record says this recall replaces and expands 21V461. A 2020 Sentra page on this site lists both numbers. Seeing two steering campaigns does not mean two unrelated problems. It can mean a later campaign expanded an earlier one. The VIN lookup tells you which remedy still applies to your car.</p>
<h2>Model year lists versus one VIN</h2>
<p>The year page answers "what did NHTSA file for this model year when we checked?" The VIN lookup at <a href="https://www.nhtsa.gov/recalls" rel="nofollow noopener" target="_blank">nhtsa.gov/recalls</a> answers "does this car still have an open recall?" Use the VIN from the driver's door jamb or the windshield base. A 2022 Sentra page lists 23V421000 and 23V581000 as of 16 Nov 2026. Campaign 23V421000 covers certain 2022 Sentra vehicles whose driver's side cowl seal may be missing or improper, which can let water in and corrode electrical components. "Certain" is the important word. Not every 2022 Sentra is in that 230 vehicle filing.</p>
<p>Later Sentra years show how fast a list can change. The 2023 Sentra snapshot on 16 Nov 2026 returned one campaign, 24V154000, a driver's air bag inflator filing that also names other Nissan and Infiniti models. The 2024 Sentra snapshot returned that air bag campaign plus 24V304000, a front left driveshaft seating issue that can leak CVT fluid and cause a loss of drive power, and 24V498000, windshield bubbles that can obscure the VIN. The 2025 Sentra snapshot returned four campaigns, including a windshield visibility filing, 25V807000, and a door striker filing, 26V023000. Those lists are why a 2021 chart cannot stand in for a 2025 car even when the bulb rows look the same.</p>
<h2>How to read the complaint block</h2>
<p>Under the campaign table, a year page prints the complaint count NHTSA's complaints API returned and the components named most often. For the 2022 Sentra, that snapshot was 81 complaints, with STEERING named 31 times, ELECTRICAL SYSTEM 24 times, and UNKNOWN OR OTHER 16 times. That pattern sits next to a steering recall, which is useful context. It is still not proof that every complaint is the recalled part. NHTSA publishes complaints as owner reports. Which Car Fit stores the count and the component names, not the complaint stories.</p>
<p>A low count is not a clean bill of health. The 2023 Sentra snapshot showed 20 complaints. A newer model year has had less time to collect reports. Compare counts only with that limit in mind.</p>
<h2>When the API cannot see the model name</h2>
<p>The 2021 Police Interceptor Utility page does not show a campaign table. NHTSA's recalls API does not accept that model name. Borrowing Explorer campaigns would be a guess, because the vehicles are related and not the same filing. The page points to the VIN lookup instead. Ford E-Series vans are filed as E-350 and E-450. That year page shows both names so the API query matches NHTSA's labels.</p>
<p>Tesla and other makers still use the same VIN lookup. The Model Y pages list the campaigns the API returned for 2020 and for 2025. Those counts differ. Do not copy the 2020 list onto a later car.</p>
<h2>A practical sequence</h2>
<p>Open the year page for the model year on the registration. Read the campaign table and the retrieval date. Click a campaign number and read NHTSA's summary, consequence, and remedy. Then enter the VIN at nhtsa.gov/recalls. If the VIN search shows an open recall, the dealer remedy is the next step, not a parts purchase from this site. If the VIN search is clear, the model year list may still be useful history, but it is not an open repair on that car.</p>
<p>Worked example. You are looking at a used 2022 Sentra. The year page shows the cowl seal campaign and the tie rod campaign. You enter the VIN. If 23V581000 is still open, Nissan's record says dealers replace bent or broken tie rods as an interim repair, and later replace both tie rods with newly designed parts. Vehicles repaired under 21V461 still need the new remedy. That sentence is on NHTSA's campaign record. It is not something a bulb chart can tell you.</p>
<p>Second example. You are looking at a 2020 Sentra with LED headlights. Campaign 22V244000 covers certain 2020 Sentra vehicles equipped with LED headlights whose right hand headlight aim may be misaligned. The owner's manual chart on the <a href="/cars/nissan/sentra/2020/">2020 Sentra page</a> still lists H11 for the low beam on the halogen row. The recall is about aim on LED lamps, not about buying a different bulb. The VIN lookup is how you learn whether that car is in the 5,520 vehicle filing.</p>
<h2>What this site will not do with recall data</h2>
<p>We do not rank vehicles by campaign count. A higher count can mean a model year has been on the road longer, or that a maker filed several small campaigns. We do not tell you a car is unsafe to drive. We do not print repair steps. We do not treat a complaint as a confirmed defect. The <a href="/disclaimer/">disclaimer</a> covers the limits of relying on the site. The <a href="/methodology/">methods page</a> covers how the API snapshot is stored.</p>
<p>Part fit and recalls sit on the same year page because owners look them up together, not because a bulb number is a recall remedy. For the chart itself, use the <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a>. For the fob cell, use the <a href="/guides/which-key-fob-battery/">key fob guide</a>. For blades, use the <a href="/guides/wiper-blade-sizes-and-part-numbers/">wiper guide</a>.</p>
<p>NHTSA's vehicle safety hotline, printed on campaign records, is 1-888-327-4236. That number is NHTSA's, not a Which Car Fit desk. Manufacturer customer service numbers also appear on those records and differ by campaign.</p>
'''


def main():
    index_faqs = [
        (
            "Which guide should I open first?",
            "Open the guide that matches the part in your hand. The year page is still the place for the printed figure.",
        ),
        (
            "Do the guides replace year pages?",
            "No. Guides explain how to read a chart. Year pages quote the manual for one make, model, and year.",
        ),
    ]
    index_body = f'''<article class="prose"><p class="byline">By Which Car Fit editorial team</p>
<h1>Guides for key fobs, wipers, bulbs, and recalls</h1>
<p class="sub">Checked 21 Dec 2026</p>
{figure(IMG_SEDAN, "Unbadged sedan windshield with wipers on wet glass", "These guides explain how to read a chart. The year page still holds the printed figure.")}
<p>The year pages quote a manual. These guides explain the traps that sit around those quotes: two remotes with two cells, a Ford wiper number with no inches, a bulb chart that splits halogen and LED, and a NHTSA list that is not the same thing as a VIN check. Each guide uses figures already transcribed on this site. None of them invents a part for a year we have not opened.</p>
<h2>The four guides</h2>
<p><a href="/guides/which-key-fob-battery/">Which key fob battery fits</a> walks through CR2032, CR2450, CR1620, and CR2025 with named year pages, including the 2019 CX-5 cell that changes in 2020 and the 2025 Camry Hybrid cell that is not the 2023 Camry cell.</p>
<p><a href="/guides/wiper-blade-sizes-and-part-numbers/">Wiper blade sizes and part numbers</a> separates books that print inches, Ford books that print Motorcraft WW numbers, and books that print neither. Equinox part numbers change in 2022 even when the inch length still reads 24.</p>
<p><a href="/guides/how-to-read-a-bulb-chart/">How to read a bulb chart</a> covers trim splits, Canada only rows, Toyota LED footnotes, and the CR-V halogen to LED change. It also says when a dealer row means stop looking for a trade number.</p>
<p><a href="/guides/nhtsa-recalls-and-your-vin/">NHTSA recalls and your VIN</a> explains campaign numbers, complaint counts, and why the Police Interceptor page does not borrow Explorer filings. Sentra campaigns from 2022 through 2025 show how a model year list moves even when the bulb chart stays still.</p>
<h2>Where to go after a guide</h2>
<p>Use the <a href="/">year picker</a> or the <a href="/cars/">cars index</a> to open the manual transcription. Part lists live under <a href="/fitment/key-fob-battery/">key fob battery</a>, <a href="/fitment/wiper-blades/">wiper blades</a>, <a href="/fitment/headlight-bulbs/">headlight bulbs</a>, <a href="/fitment/brake-lights/">brake lights</a>, and <a href="/fitment/turn-signals/">turn signals</a>. How a page is checked is on <a href="/methodology/">sources and methods</a>.</p>
{faq_html(index_faqs, "Guide questions")}
</article>'''
    write(
        "guides/index.html",
        render(
            "/guides/",
            "Fitment guides | Which Car Fit",
            "Guides for key fob batteries, wiper sizes, bulb charts, and NHTSA VIN checks.",
            index_body,
            [("/", "Home"), ("/guides/", "Guides")],
            faqs=index_faqs,
            image="https://whichcarfit.com/assets/images/sedan-wiper-rain.png",
            current_nav="/guides/",
        ),
    )
    guide_page(
        "/guides/which-key-fob-battery/",
        "Which key fob battery fits?",
        "How to match a CR2032, CR2450, CR1620, or CR2025 to the remote named in that year's manual.",
        "Which key fob battery fits this remote?",
        KEYFOB_BODY,
        KEYFOB_FAQS,
        IMG_EV,
        "Hand holding a charge plug at an unbadged electric car port",
        "A phone key has no coin cell. An accessory fob still does. The photo is atmospheric.",
        "Key fob battery",
    )
    guide_page(
        "/guides/wiper-blade-sizes-and-part-numbers/",
        "Wiper sizes and part numbers",
        "When a manual prints inches, when Ford prints a Motorcraft number, and when the book is silent.",
        "Wiper blade sizes and part numbers",
        WIPER_BODY,
        WIPER_FAQS,
        IMG_SEDAN,
        "Unbadged sedan windshield with wipers on wet glass",
        "Blade shopping starts with the year page, not with a generic length. The photo is atmospheric.",
        "Wiper blades",
    )
    guide_page(
        "/guides/how-to-read-a-bulb-chart/",
        "How to read a bulb chart",
        "How to match halogen, LED, and dealer rows in an owner's manual without guessing a trade number.",
        "How to read a bulb chart",
        BULB_BODY,
        BULB_FAQS,
        IMG_SUV,
        "Unbadged SUV on a coastal road in natural daylight",
        "Headlamp packages split by trim more often than the model name suggests. The photo is atmospheric.",
        "Bulb charts",
    )
    guide_page(
        "/guides/nhtsa-recalls-and-your-vin/",
        "NHTSA recalls and your VIN",
        "How to read a model year recall list, a complaint count, and the VIN lookup at nhtsa.gov.",
        "NHTSA recalls and your VIN",
        NHTSA_BODY,
        NHTSA_FAQS,
        IMG_SUV,
        "Unbadged SUV on a coastal road in natural daylight",
        "A model year campaign list is a starting point. The VIN lookup is the check for one car.",
        "NHTSA recalls",
    )


if __name__ == "__main__":
    main()
