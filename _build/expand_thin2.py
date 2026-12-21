#!/usr/bin/env python3
"""Third pass for pages still under 500 words."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

MORE = {
"ad-disclosure/index.html": '''
<h2>How a reader can tell</h2>
<p>Every year page cites the owner's manual and the NHTSA retrieval date. If a figure is missing, the page says the figure was not printed. That habit is the check. A page that suddenly listed a bulb the manual does not print would be a reason to write to Contact, whether or not ads are on the page.</p>
<p>Google's publisher tools, if they are attached later, do not get a vote on a chart. The advertising disclosure will be updated if ad units are placed. Until then, the reserved slot on each page stays empty of ad code.</p>
''',
"cars/dodge/durango/index.html": '''
<h2>What to open next</h2>
<p>Open the 2023 year page and read the turn signal row before you buy a 7444NA. Then read the NHTSA table and check the VIN. If the wiper length is the question, measure the blade. The Durango book we opened does not print inches. The Ford hub is the wrong place for this SUV, even though some Stellantis and Ford trucks share a CR number with other models. Stay on the Durango page.</p>
<p>Related reading: <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a>, <a href="/cars/dodge/">Dodge hub</a>, <a href="/fitment/turn-signals/">turn signal list</a>.</p>
''',
"cars/dodge/index.html": '''
<h2>A short Durango checklist</h2>
<p>Confirm the model year is 2023 if you are using this site. Confirm the key is the fob the book describes. Confirm whether the front turn lamp is the reflector lamp or the premium LED lamp. Confirm the back up lamp is 921 if that is the failed lamp. Then check the VIN for recalls. If any of those checks fails, stop and open the manual linked on the year page.</p>
<p>Which Car Fit does not yet have a second Durango year. A used 2021 Durango is outside the transcribed set. The year picker on the home page will not invent that page.</p>
''',
"cars/ford/e-series/index.html": '''
<h2>Van lamps versus truck lamps</h2>
<p>H13 for both beams is the E-Series habit on this site. F-150 books print H11 and 9005. Escape books print H9 and HB3. If a parts catalog offers an F-150 bulb for an E-Series because both say Ford, ignore the catalog and open the van page. The 3157K rear lamp and the 3157AK front lamps are the other numbers to match.</p>
<p>NHTSA's E-350 and E-450 labels matter when you search recalls. A search for E-Series may miss the filing. The year page uses NHTSA's names. Then check the VIN.</p>
''',
"cars/ford/expedition/index.html": '''
<h2>Rear blade and rear lamp</h2>
<p>The Expedition is one of the Ford SUVs on this site with a printed rear wiper part, WW-1107. The windshield part WW-2248 is shared with the 2020 F-150 page, and the lamp chart is not. Rear lamps split between 3057K and LED. If the Expedition has LED rear lamps, the 3057K row is the wrong row. Open the year page and match both the wiper row and the lamp row.</p>
''',
"cars/ford/fusion/index.html": '''
<h2>Silent key cell</h2>
<p>The Fusion page is one of the few Ford pages that refuses a CR number. That refusal is the useful part. A 2020 Escape book prints CR2032 and CR2450. A 2020 Mustang book prints CR2450. Neither fact belongs on a Fusion until the Fusion book prints it. Open the remote battery steps in the 2020 Fusion manual before you buy a cell. The year page links that manual.</p>
''',
"cars/ford/mustang/index.html": '''
<h2>What you can still shop</h2>
<p>Even on a mostly LED Mustang, the reverse lamp is described as a bulb you can rotate out. The book does not print the trade number, so this site does not invent one. Wiper blades can still be shopped by the Motorcraft numbers WW-2160 and WW-1964. The key cell is CR2450. Those three facts are the shopping list. Everything else on the lamp list is a dealer assembly according to the book we opened.</p>
''',
"cars/ford/police-interceptor-utility/index.html": '''
<h2>Fleet check</h2>
<p>A fleet buyer often has the VIN on the work order. Use that VIN at nhtsa.gov/recalls rather than a model year table this site cannot query. For parts, the year page still quotes CR2032, the three Motorcraft wiper numbers, LED headlamps, and the rear turn numbers 3757NAK or PY27/7W. Match the rear lamp on the vehicle. The civilian Edge and Escape charts are the wrong charts.</p>
''',
"cars/ford/ranger/index.html": '''
<h2>Clear versus amber front lamps</h2>
<p>The Ranger chart lists both a clear W21/5W front park and direction lamp and an amber 7444NA lamp. Those are different rows. Look at the lamp before you buy. The rear direction indicator is WY21W. The side marker is 194. The silent key cell stays silent. Open the Keys and Remote Controls chapter in the 2023 book if the fob is the job.</p>
''',
"cars/gmc/index.html": '''
<h2>Shopping a Sierra without mixing makes</h2>
<p>If a clerk says the Silverado and Sierra take the same 21.7 inch blade, that length matches the books we opened. Still open the Sierra year page for the recall list and the manual link. LED headlamps go to the dealer on both books. A shared wiper length is not a shared VIN. The GMC hub exists so a Sierra owner does not have to pretend the truck is a Chevrolet.</p>
''',
"cars/gmc/sierra-1500/index.html": '''
<h2>Two years, two snapshots</h2>
<p>Open 2020 or 2021, not both charts at once. The fitment lines match. The campaign lists do not. After you copy the CR2032 and the 21.7 inch length, check the VIN. The Sierra hub will not tell you whether a campaign is still open on one truck.</p>
''',
"cars/honda/accord/index.html": '''
<h2>Dealer lamps</h2>
<p>The 2023 Accord page is short on trade numbers because the book is short on trade numbers. LED headlights, LED brake lights, and LED turn signals are dealer assemblies. The useful owner jobs on this chart are the CR2032 cell and the wiper rubber, and the book still does not print a wiper inch length. Measure the blade. Check the VIN for the Accord campaigns listed on the year page.</p>
''',
"cars/honda/civic/index.html": '''
<h2>Sport mode and the high mount lamp</h2>
<p>The 2018 Civic footnote that splits the high mount brake light by sport mode is easy to miss. A 21 W bulb is not the answer on every 2018 Civic. The same is true of the front turn signal, which follows the halogen versus LED headlight split. Read the footnotes on the year page. Then match the car.</p>
''',
"cars/honda/index.html": '''
<h2>Do not skip the generation</h2>
<p>A CR-V owner who buys H11 from the 2020 chart for a 2024 CR-V is using the wrong book. A Civic owner who buys CR2032 for a master key with a remote may need CR1620. An Accord owner who looks for an H11 will not find one on the 2023 page. Open the model that matches the badge, then the year that matches the door jamb.</p>
''',
"cars/hyundai/elantra/index.html": '''
<h2>PY28 versus PY21</h2>
<p>The 2020 Elantra turn signal row prints PY28/8W. The 2022 and 2023 rows print PY21W. Those are different bulbs. If you buy from a 2020 memory for a 2022 car, you can buy the wrong amber lamp. Open the year. The LED headlamp row on the later books is a separate check.</p>
''',
"cars/hyundai/index.html": '''
<h2>Open the model hub</h2>
<p>Hyundai pages are close enough that a Tucson H7 can get copied onto an Elantra by mistake. The 2020 Elantra book prints HB3 for the low beam. The Tucson books print H7. Santa Fe later years may not show a headlight trade number at all. Open the model hub, then the year, then the type row.</p>
''',
"cars/hyundai/tucson/index.html": '''
<h2>Fog lamps and Type C turns</h2>
<p>The Tucson books print H8 35 W for the fog lamp. That number is not on every Hyundai page. The turn signal Type C row is LED. If the Tucson has that lamp, do not buy PY28/8W for it. The year pages keep those rows. The hub is the reminder to match them.</p>
''',
"cars/jeep/cherokee/index.html": '''
<h2>One bulb on an LED chart</h2>
<p>Most 2023 Cherokee exterior lamps are LED. The back up lamp is the W21W exception on the chart we transcribed. If a reverse lamp fails, that is the printed bulb. If a headlamp fails, the book says LED. Do not buy an H13 from a Wrangler page. Check the VIN for the Cherokee campaign listed on the year page.</p>
''',
"cars/jeep/grand-cherokee/index.html": '''
<h2>Dealer lamps, printed cell</h2>
<p>The Grand Cherokee page is useful because it refuses a trade number. The cell is CR2450. The lamps are LED. The wiper length is not printed. Those three sentences are the chart. The year page adds the NHTSA snapshot. A Wrangler H13 is the wrong shopping list.</p>
''',
"cars/jeep/index.html": '''
<h2>Match the Jeep first</h2>
<p>Wrangler, Cherokee, and Grand Cherokee do not share a key cell or a headlamp row. CR2450 and H13 belong to the Wrangler books. CR2032 and LED belong to the 2023 Cherokee book. CR2450 and dealer LED lamps belong to the 2025 Grand Cherokee book. Open the model that matches the badge.</p>
''',
"cars/jeep/wrangler/index.html": '''
<h2>2020 versus later front lamps</h2>
<p>If the Wrangler is a 2020 Sport, the front park and turn number on the year page is 7442NALL. If it is a 2024 or 2026 Sport, the number is 7444NALL. That one character change is enough to buy the wrong lamp. Open the year. Premium lamps are LED on all three books.</p>
''',
"cars/lincoln/index.html": '''
<h2>No halogen row</h2>
<p>The Nautilus chart will disappoint anyone looking for an H11. The book says the exterior lamps are LED and not serviceable. The useful shopping list is CR2450 and the three Motorcraft wiper numbers. Open the year page for the NHTSA snapshot, then check the VIN.</p>
''',
"cars/lincoln/nautilus/index.html": '''
<h2>Rear blade included</h2>
<p>The Nautilus book prints a rear wiper number, WW-1206, which a sedan chart often lacks. Buy the rear blade with the front pair if the rear glass streaks. The front numbers are WW-2350 and WW-1750. None of those numbers is an inch. The year page is the transcription.</p>
''',
"cars/mazda/index.html": '''
<h2>Four CX-5 years</h2>
<p>Open the year. The only cell change on this hub is 2019 versus later. Everything else on the fitment lines is similar, and the NHTSA snapshots are not. A 2019 CX-5 can have campaigns that a 2021 snapshot did not return. Check the VIN either way.</p>
''',
"cars/nissan/index.html": '''
<h2>Canada only H9</h2>
<p>Sentra books mark H9 as High/Daytime running (Canada only). A US Sentra owner who buys an H9 from that row may be shopping a lamp the US chart did not assign. Rogue 2019 and 2020 books list H9 as the high beam without that Canada note. Read the year page for the model you own. Altima later years may not print a headlight trade number at all.</p>
''',
"cars/ram/1500/index.html": '''
<h2>Halogen reflector versus LED</h2>
<p>On 2020 and 2023, H11LL and 9005LL belong to the halogen reflector headlamp. LED reflector and LED projector lamps are separate rows. A 2026 owner should not use those halogen numbers from this site, because the 2026 book we opened does not print them. Open the year that matches the truck.</p>
''',
"cars/ram/index.html": '''
<h2>Pickup habits</h2>
<p>Ram 1500 pages print no rear wiper length. That matches a pickup. The key is CR2450, not the Durango CR2032. Headlamp shopping depends on the year and on halogen versus LED. Open the 1500 hub, then the year, then the VIN lookup.</p>
''',
"cars/tesla/index.html": '''
<h2>Phone key versus accessory fob</h2>
<p>If you only use a phone key or a key card, there is no coin cell to buy. The CR2032 line is for the accessory key fob, positive side up. The windshield lengths are 26 and 20 inches in both books. The lamp chapters differ, and neither prints a trade number. Open the Model Y hub for the two book comparison.</p>
''',
"cars/toyota/corolla-cross-hybrid/index.html": '''
<h2>Dashes in the table</h2>
<p>A dash in the Corolla Cross Hybrid bulb table is not a missing page. The book printed wattage and left the trade number blank. Buy by the wattage and the lamp position, or read the manual procedure, and do not invent a 7444NA because a Camry uses one. The cell is CR2450.</p>
''',
"cars/toyota/corolla-hybrid/index.html": '''
<h2>Hybrid badge, hybrid book</h2>
<p>The Corolla Hybrid page exists so a hybrid owner does not land on the gas Corolla chart. The 2025 hybrid cell is CR2032. A 2023 gas Corolla with a smart key can be CR2450. Confirm the badge and the year. Then open the hybrid page, not the gas hub.</p>
''',
"cars/toyota/grand-highlander/index.html": '''
<h2>One replaceable front bulb</h2>
<p>The Grand Highlander table we transcribed lists a replaceable bulb for the front turn and parking lights. Other lamps are not given trade numbers in that table. If a headlamp fails, do not invent an H11. Open the year page and the manual. The cell is CR2450, unlike the RAV4 CR2032.</p>
''',
"cars/toyota/index.html": '''
<h2>Start with the badge</h2>
<p>RAV4, Camry, gas Corolla, Corolla Hybrid, Corolla Cross Hybrid, and Grand Highlander are six different hubs on this site. The cells and the bulb tables do not travel across those names. Open the hub that matches the badge, then the year.</p>
''',
"copyright/index.html": '''
<h2>Manuals and NHTSA</h2>
<p>Linking a manufacturer PDF is not a claim that Which Car Fit owns that PDF. Linking a NHTSA campaign is not a claim that Which Car Fit wrote the recall. The original writing, the page design, and the compilation of the charts are the protected work. Questions go to the email on this page.</p>
''',
"disclaimer/index.html": '''
<h2>Used car shoppers</h2>
<p>A used car can have a replaced headlamp, a different fob, or a closed recall. The year page describes the book and the model year snapshot. It does not inspect the car in front of you. Look at the lamp, the fob, and the VIN before you buy a part or skip a dealer visit.</p>
''',
"image-policy/index.html": '''
<h2>Alt text</h2>
<p>Each photograph has alt text that describes the scene, such as a wet windshield or a coastal road. The alt text does not name a trim or a model year. That is deliberate. The photograph is not evidence of which car a page describes. The heading and the year table do that work.</p>
<p>If a photograph fails to load, the alt text and the caption still explain that the image is atmospheric. The Source link remains available.</p>
''',
}

def main():
    for rel, block in MORE.items():
        path = ROOT / rel
        html = path.read_text(encoding="utf-8")
        if "quality-more2" in html:
            continue
        wrapped = f'<div class="quality-more2">{block}</div>'
        html = html.replace("<!-- ad-slot", wrapped + "<!-- ad-slot", 1)
        path.write_text(html, encoding="utf-8")
        print("more", rel)

if __name__ == "__main__":
    main()
