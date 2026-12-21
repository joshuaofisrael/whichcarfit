#!/usr/bin/env python3
"""Second pass: add unique depth to pages still under 500 visible words."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

MORE = {}

MORE["cars/chevrolet/index.html"] = '''
<h2>How to use the Chevrolet cards</h2>
<p>Start with the model, not with a shared GM habit. The Silverado and the Sierra print the same 21.7 inch front wiper length on the 2020 and 2021 books we opened, but the NHTSA lists are not copies. The Tahoe rear blade moves from 13.0 inches in the 2020 book to 12 inches in the 2021 book. The Equinox driver part number changes in 2022 even though the inch length still reads 24. The Malibu books print 25.6 and 17.7 inches and no rear blade. If you buy from a Chevrolet shelf tag that only says the make, you can still buy the wrong blade.</p>
<p>None of the Chevrolet year pages we checked prints a halogen headlamp trade number. The books send LED assemblies to the dealer. A clerk who offers an H11 is not quoting the manual we opened. Open the year page and read the LED lighting sentence before you buy a bulb. The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> covers that silence.</p>
<p>Complaint counts and campaign lists sit on the year pages. A 2020 Equinox snapshot is not a 2022 Equinox snapshot. Use the VIN lookup at nhtsa.gov/recalls for one truck or SUV. The <a href="/guides/nhtsa-recalls-and-your-vin/">NHTSA guide</a> explains the difference.</p>
'''

MORE["cars/chevrolet/silverado-1500/index.html"] = '''
<p>These two Silverado books look alike on the fitment lines and still need separate pages. Both print CR2032, 21.7 inch front wipers, no rear wiper, and no halogen headlamp trade number. The campaign lists differ. A 2020 truck can sit in campaigns that a 2021 truck does not share, and the reverse is also true. Open <a href="/cars/chevrolet/silverado-1500/2020/">2020</a> or <a href="/cars/chevrolet/silverado-1500/2021/">2021</a> for the snapshot dated on that page.</p>
<p>The 21.7 inch length is easy to round to 22 at a parts counter. The books we opened print 21.7, not 22. The 2021 Tahoe book does print 22 inches. Those are different manuals. If the truck is a Sierra, use the <a href="/cars/gmc/sierra-1500/">Sierra hub</a>. The wiper length may match. The recall list may not.</p>
<p>LED headlamps on these books go to the dealer. Do not invent an H11 because a 2018 F-150 uses one. The <a href="/guides/wiper-blade-sizes-and-part-numbers/">wiper guide</a> explains why an inch from another GM model is not a substitute.</p>
'''

MORE["cars/chevrolet/tahoe/index.html"] = '''
<p>The Tahoe is the Chevrolet on this site where the rear blade length actually moves. The 2020 maintenance table prints 21.7 inches front and 13.0 inches rear. The 2021 and 2022 tables print 22 inches front and 12 inches rear. A 2020 owner who buys the 2021 rear blade is not following the 2020 book. All three books print CR2032. None prints a halogen headlamp trade number.</p>
<p>Front length also changes in the printed rounding: 21.7 inches in 2020, 22 inches later. That is a small difference, and it is still the figure in the book. Open the year. The <a href="/cars/chevrolet/tahoe/2020/">2020 page</a>, <a href="/cars/chevrolet/tahoe/2021/">2021 page</a>, and <a href="/cars/chevrolet/tahoe/2022/">2022 page</a> each carry that year's NHTSA snapshot.</p>
<p>If you also need the Silverado length, do not assume the Tahoe table. The 2020 Silverado book prints 21.7 inches front and no rear blade. See the <a href="/guides/wiper-blade-sizes-and-part-numbers/">wiper guide</a>.</p>
'''

MORE["cars/dodge/index.html"] = '''
<h2>What the 2023 Durango book actually splits</h2>
<p>The Durango chart is easy to flatten into "LED everywhere." That is wrong for the front turn lamp. The 2023 book lists 7444NA on the bulb reflector front turn signal, and LED on the premium daytime running, turn, and park lamp. Headlamps are LED. Rear stop and turn lamps are LED. The center high mount stop lamp is LED. The back up lamp is 921 (W16W). If the Durango in the driveway has the reflector lamp, a 7444NA is the printed bulb. If it has the premium lamp, the book sends that lamp to the LED row.</p>
<p>The key is one CR2032. The wiper chapter we read does not print an inch length. Do not borrow the Model Y 26 inch driver blade, and do not borrow a Jeep Wrangler H13, because those books belong to other vehicles. The <a href="/cars/dodge/durango/2023/">2023 Durango page</a> has the full chart and the NHTSA snapshot.</p>
<p>There is no second Durango year on this site. A 2022 or 2024 Durango is not covered until that year's manual is opened. The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> is the method for matching the reflector row to the lamp.</p>
'''

MORE["cars/dodge/durango/index.html"] = '''
<p>This hub has one checked year. The useful work is on the 2023 page: CR2032, no printed wiper inches, LED headlamps, and a front turn split between 7444NA and LED. Read the lamp on the vehicle before you buy the bulb. The year page also lists the NHTSA campaigns returned for 2023 Durango. Check the VIN separately.</p>
<p>Do not use a Ram 1500 chart for a Durango. The 2020 and 2023 Ram books print CR2450 and, on halogen reflector trucks, H11LL and 9005LL. The Durango book prints CR2032 and LED headlamps. Those are different manuals. See <a href="/cars/ram/1500/">Ram 1500</a> only if the vehicle is a Ram.</p>
<p>If the wiper streaks, the Durango book we opened does not give you a length. Measure the blade on the arm. The <a href="/guides/wiper-blade-sizes-and-part-numbers/">wiper guide</a> covers books that stay silent.</p>
'''

MORE["cars/ford/e-series/index.html"] = '''
<p>The 2021 E-Series book is a van chart, not an F-150 chart. It prints CR2032, Motorcraft WW-2005, and no rear wiper part. Low and high beams are both H13. The brake, rear, and direction indicator lamp is 3157K. Front direction and park lamps are 3157AK. An F-150 owner who brings H11 and 9005 to an E-Series is reading the wrong book.</p>
<p>NHTSA files these vans as E-350 and E-450. The year page shows both names so the campaign list matches NHTSA's labels. Check the VIN anyway. Open <a href="/cars/ford/e-series/2021/">the 2021 page</a> for the full transcription.</p>
<p>WW-2005 is not an inch length. The <a href="/guides/wiper-blade-sizes-and-part-numbers/">wiper guide</a> explains why Ford numbers stay numbers on this site.</p>
'''

MORE["cars/ford/edge/index.html"] = '''
<p>The Edge hub is a key cell problem more than a wiper problem. Both checked books print WW-2755, WW-2760, and rear WW-1414, and both list H11LL, 9005LL, and D3S headlamp rows. The 2019 passages we searched did not print a coin cell. The 2020 book prints CR2450 for the Intelligent Access key. Buying a CR2450 for a 2019 Edge from this site is not supported.</p>
<p>D3S is a high intensity discharge lamp, not a halogen H11. If the Edge has HID headlamps, the H11LL row is the wrong row. Signature lamps are LED. Rear direction indicators are LED. The license plate lamp is W5W. Open <a href="/cars/ford/edge/2019/">2019</a> or <a href="/cars/ford/edge/2020/">2020</a>.</p>
<p>The 2020 Nautilus is a different Lincoln manual. It prints CR2450 and all LED exterior lamps. Do not use the Edge halogen rows on a Nautilus. See <a href="/cars/lincoln/nautilus/2020/">the Nautilus page</a>.</p>
'''

MORE["cars/ford/escape/index.html"] = '''
<p>Escape wipers stay put across the two years we checked: WW-2502, WW-2051, and rear WW-1112. Keys stay split between CR2032 and CR2450. Base headlamps stay H9 and HB3, with an LED option. The 2022 chart adds fog lamp H8 on the base row, an LED fog option, and a W5W rear side marker. Those additions are why 2022 is not a copy of 2020.</p>
<p>If the Escape has the optional LED headlamp, the H9 row is not your lamp. The chart says to see a dealer. Tail and brake lamps are LED on both books. Front turn on the base headlamp is T20 amber. Open <a href="/cars/ford/escape/2020/">2020</a> or <a href="/cars/ford/escape/2022/">2022</a>.</p>
<p>The <a href="/guides/which-key-fob-battery/">key fob guide</a> covers the CR2032 and CR2450 split that Escape shares with several other Ford books.</p>
'''

MORE["cars/ford/expedition/index.html"] = '''
<p>The 2020 Expedition book prints two key cells, WW-2248 on the windshield, and WW-1107 at the rear. Halogen low beam is H11 55 W. Halogen high beam is HB3 55 W. A separate row lists the LED headlamp. Fog lamps split between 9140 halogen and LED. Rear lamps split between 3057K and LED. The center high mount lamp is LED. The front direction indicator is 7444NA. The watt cell in that row prints 5, which is the figure in the chart, not a guess.</p>
<p>WW-2248 also appears on the 2020 F-150 page. That does not make the Expedition chart an F-150 chart. The F-150 book lists 9005 high beams. The Expedition halogen high beam row prints HB3. Open <a href="/cars/ford/expedition/2020/">the 2020 Expedition page</a>.</p>
<p>Match halogen versus LED on the vehicle. The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> is the method.</p>
'''

MORE["cars/ford/f-150/index.html"] = '''
<p>If you only remember one F-150 habit, remember that the windshield Motorcraft number changes: 2018 prints WW-2242 and WW-2247, 2020 prints WW-2248, and 2022 prints WW-2208. The 2018 book does not say which table belongs to which cab. Front turn numbers also change, from 7444NA in 2018 to 4257NA in 2020 and 2022. Keys stay split between CR2032 and CR2450. The 2022 headlamp chart splits XL and some XLT trucks from Lariat and higher. Open the year, then match the lamp.</p>
'''

MORE["cars/ford/fusion/index.html"] = '''
<p>The 2020 Fusion book is a split chart. High beam is H9 if equipped, with a separate LED high beam row. Low beam is H11LL if equipped, with a separate LED low beam row. Fog lamps are H8. Tail and brake lamps are LED. The front direction indicator is PWY24W. The reverse lamp is 921. A coin cell was not printed in the passages we searched, so this site does not assign a CR number. Wipers are WW-2601 and WW-2700, with no rear part.</p>
<p>Open <a href="/cars/ford/fusion/2020/">the 2020 Fusion page</a> before you buy a cell. The <a href="/guides/which-key-fob-battery/">key fob guide</a> lists the Ford books that stayed silent on the cell.</p>
<p>PWY24W is not the 7444NA used on several F-150 and Expedition front turn rows. Do not swap those numbers because both lamps are amber.</p>
'''

MORE["cars/ford/mustang/index.html"] = '''
<p>The 2020 Mustang chart is mostly a dealer chart. Headlamps, rear lamps, brake lamps, fog lamps, side markers, daytime running lamps, and the center high mount lamp are listed as LED and not serviceable. The reverse lamp is described as a bulb you can rotate out, without a trade number. The key is one CR2450. Wipers are WW-2160 and WW-1964. There is no rear wiper part, because this is a coupe and convertible manual.</p>
<p>Do not buy an H11 for a 2020 Mustang from this site. The book we opened does not print that number. Open <a href="/cars/ford/mustang/2020/">the 2020 page</a> for the NHTSA snapshot and the source note.</p>
<p>The CR2450 is the same cell Ford prints for Intelligent Access keys on several trucks. The Mustang book does not print a second CR2032 remote. The <a href="/guides/which-key-fob-battery/">key fob guide</a> compares those Ford layouts.</p>
'''

MORE["cars/ford/police-interceptor-utility/index.html"] = '''
<p>The 2021 Police Interceptor Utility book prints CR2032, WW-2616, WW-2113, and rear WW-1110. Headlamps, brake lamps, and the center high mount lamp are LED. The rear direction indicator is 3757NAK or PY27/7W. The reversing lamp is W21W. The license plate lamp is W5W. This is not the civilian Explorer chart, and it is not the 2020 Escape chart.</p>
<p>NHTSA's recalls API does not accept the Police Interceptor Utility model name. The year page does not borrow Explorer campaigns. Use the VIN lookup. Open <a href="/cars/ford/police-interceptor-utility/2021/">the 2021 page</a>.</p>
<p>The <a href="/guides/nhtsa-recalls-and-your-vin/">NHTSA guide</a> explains why a guessed model name is worse than a blank campaign table.</p>
'''

MORE["cars/ford/ranger/index.html"] = '''
<p>The 2023 Ranger book prints WW-2615-A and WW-1615-A and no rear wiper part. A coin cell was not printed in the remote section we searched. Headlamps list H11LL 55 W and HB3LL 60 W, plus an LED row. Fog lamps list H11 55 W, plus an LED row. Rear lamps list W21/5W, LED, and 3157K on different rows. Front park and direction lamps list W21/5W clear and 7444NA amber. The front side marker is 194. The license plate lamp is W5W.</p>
<p>Match the row to the lamp. An LED Ranger does not take the H11LL halogen bulb. Open <a href="/cars/ford/ranger/2023/">the 2023 page</a>. Do not fill the missing key cell from an F-150 book.</p>
<p>The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> covers halogen rows that sit beside LED rows.</p>
'''

MORE["cars/gmc/index.html"] = '''
<h2>Why Sierra pages are not Silverado pages</h2>
<p>GMC coverage is the Sierra 1500 for 2020 and 2021. Both books print CR2032, 21.7 inch front wipers, no rear wiper, and no halogen headlamp trade number. Those fitment lines match the Silverado books for the same years. The manuals are still separate files. The 2021 Sierra NHTSA snapshot includes 25V274000, which the 2021 Silverado snapshot on this site does not list. If the tailgate says GMC, open the Sierra year page.</p>
<p>The 21.7 inch length is printed in the maintenance table. Do not round it to the 22 inch figure in the 2021 Tahoe book. Do not convert a Ford WW number onto a Sierra. The <a href="/cars/gmc/sierra-1500/">Sierra hub</a> links the two years.</p>
<p>LED assemblies go to the dealer on these books. A clerk who offers an H11 is not quoting the Sierra manual we opened. See the <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a>.</p>
'''

MORE["cars/gmc/sierra-1500/index.html"] = '''
<p>The 2020 and 2021 Sierra books share the fitment lines and not the campaign lists. Both print CR2032 and 21.7 inch front wipers. Open the year that matches the truck. The 2021 page lists 25V274000 among the campaigns returned on the retrieval date. Check the VIN at nhtsa.gov/recalls.</p>
<p>If you already read the Silverado hub, still open the Sierra page. Shared wiper lengths are not a shared recall list. See <a href="/cars/gmc/sierra-1500/2020/">2020</a> and <a href="/cars/gmc/sierra-1500/2021/">2021</a>.</p>
<p>No rear wiper length is printed. This is a pickup. The <a href="/guides/wiper-blade-sizes-and-part-numbers/">wiper guide</a> notes that habit.</p>
'''

MORE["cars/honda/index.html"] = '''
<h2>Civic, CR-V, and Accord are three charts</h2>
<p>The 2018 Civic sedan book prints CR1620 and CR2032, and it footnotes halogen H11 and HB3 beside LED rows. The 2020 CR-V book prints the same key pair and halogen headlamp rows, with LED options. The later CR-V books drop CR1620 and drop the halogen headlamp rows. The 2023 Accord book prints CR2032 and LED headlights. None of these Honda wiper chapters prints an inch length.</p>
<p>A 2021 CR-V manual was not opened. This site does not assign the 2020 chart or the 2025 chart to 2021. Open <a href="/cars/honda/cr-v/">the CR-V hub</a> if the generation is unclear. Open <a href="/cars/honda/civic/2018/">the Civic page</a> or <a href="/cars/honda/accord/2023/">the Accord page</a> for those single year transcriptions.</p>
<p>The <a href="/guides/which-key-fob-battery/">key fob guide</a> compares Honda's CR1620 split with Ford's CR2450 split.</p>
'''

MORE["cars/honda/civic/index.html"] = '''
<p>The 2018 Civic page is a footnote page. Master keys with a remote take CR1620. The smart entry remote takes CR2032. Each line is marked not available on all models. Halogen headlight models use 55 W H11 low beams and 60 W HB3 high beams. LED headlight models use the LED footnote. Front turn signals follow that split. The high mount brake light is 21 W without sport mode, or LED with sport mode. Rear turn signals are 21 W amber. Back up lights are 16 W.</p>
<p>The wiper chapter describes rubber replacement and prints no inch length. This sedan manual prints no rear wiper length. Open <a href="/cars/honda/civic/2018/">the 2018 page</a> and match the footnotes to the car.</p>
<p>Do not use the 2023 Accord LED chart for a 2018 Civic. Those books are seven years and two models apart.</p>
'''

MORE["cars/honda/accord/index.html"] = '''
<p>The 2023 Accord book prints CR2032. Headlights, brake lights, taillights, rear turn signals, and front turn signals are LED assemblies for a dealer. The wiper chapter prints no inch length. This sedan manual prints no rear wiper length. There is no H11 row on this page, because the book we opened does not print one.</p>
<p>Open <a href="/cars/honda/accord/2023/">the 2023 Accord page</a> for the NHTSA snapshot. A 2018 Civic halogen chart is the wrong chart. A later CR-V chart that still lists a 21 W rear turn is also the wrong chart.</p>
<p>If the fob dies, the Accord cell on this site is CR2032. Confirm the remote chapter in the book if the car has a different key style. The <a href="/guides/which-key-fob-battery/">key fob guide</a> is the method.</p>
'''

MORE["cars/hyundai/index.html"] = '''
<h2>Wattage tables and type rows</h2>
<p>Every Hyundai book we opened prints CR2032 and no wiper inches. The work is in the bulb table. Tucson 2020 and 2021 list H7 55 W low, HB3 60 W high, and H8 35 W fog. Elantra 2020 lists HB3 for both low and high on the halogen rows. Elantra 2022 and 2023 add a headlamp LED row and move some stop and tail positions to LED. Santa Fe books split tail and stop rows between bulb types and LED types.</p>
<p>The 2022 and 2023 Santa Fe headlight rows were not extracted from the wattage table we read. Those year pages do not invent an H7 or HB3. Open the model hub: <a href="/cars/hyundai/tucson/">Tucson</a>, <a href="/cars/hyundai/elantra/">Elantra</a>, <a href="/cars/hyundai/santa-fe/">Santa Fe</a>.</p>
<p>Match Type A, B, or C to the lamp on the car. The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> covers type rows.</p>
'''

MORE["cars/hyundai/tucson/index.html"] = '''
<p>The 2020 and 2021 Tucson books share the chart we transcribed: CR2032, no wiper inches, H7 low, HB3 high, H8 fog, P28/8W tail and stop, and turn signal rows that split by type, including LED Type C. The years still have separate NHTSA snapshots. Open <a href="/cars/hyundai/tucson/2020/">2020</a> or <a href="/cars/hyundai/tucson/2021/">2021</a>.</p>
<p>If the Tucson has Type C LED turn signals, the PY28/8W row is the wrong row. Look at the lamp. The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> is the method.</p>
<p>Do not use an Elantra HB3 low beam row on a Tucson. The Tucson books print H7 for the low beam.</p>
'''

MORE["cars/hyundai/elantra/index.html"] = '''
<p>Elantra charts move between 2020 and 2022. The 2020 book lists HB3 for low and high, W5W tail, and PY28/8W stop and turn. The 2022 and 2023 books add a headlamp LED row, move some stop and tail positions to LED, and list PY21W for the turn signal. All three print CR2032 and no wiper inches. A 2020 bulb is not automatically a 2022 bulb.</p>
<p>Open <a href="/cars/hyundai/elantra/2020/">2020</a>, <a href="/cars/hyundai/elantra/2022/">2022</a>, or <a href="/cars/hyundai/elantra/2023/">2023</a>. The 2022 and 2023 charts are close, and the year pages still keep separate NHTSA lists.</p>
<p>The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> explains why a later LED row does not erase an earlier halogen row.</p>
'''

MORE["cars/hyundai/santa-fe/index.html"] = '''
<p>Santa Fe books print CR2032 and no wiper inches. Tail and stop rows split between bulb types and LED types. The 2020 book lists HB3 headlamp rows. The 2022 and 2023 headlight rows were not extracted from the wattage table we read, so those pages stay silent rather than guess. Turn signal rows on the later books include PY21W and an LED outside mirror lamp.</p>
<p>Open <a href="/cars/hyundai/santa-fe/2020/">2020</a>, <a href="/cars/hyundai/santa-fe/2022/">2022</a>, or <a href="/cars/hyundai/santa-fe/2023/">2023</a>. Match Type A or Type B to the tail lamp on the vehicle.</p>
<p>If a headlight row is blank on the year page, the honest next step is the manual, not a Tucson H7 copied across models.</p>
'''

MORE["cars/jeep/index.html"] = '''
<h2>Wrangler, Cherokee, and Grand Cherokee</h2>
<p>Wrangler books print CR2450. The 2023 Cherokee book prints CR2032. The 2025 Grand Cherokee book prints CR2450. None of the wiper sections we read prints an inch length. Wrangler headlamps are H13, with LED premium lamps. Cherokee headlamps are LED. Grand Cherokee exterior lights are LED and go to a dealer.</p>
<p>The Wrangler Sport front park and turn number is 7442NALL in the 2020 book and 7444NALL in the 2024 and 2026 books. Do not copy 2020 onto 2024. Open <a href="/cars/jeep/wrangler/">Wrangler</a>, <a href="/cars/jeep/cherokee/2023/">Cherokee 2023</a>, or <a href="/cars/jeep/grand-cherokee/2025/">Grand Cherokee 2025</a>.</p>
<p>The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> covers H13 rows that sit beside LED rows.</p>
'''

MORE["cars/jeep/wrangler/index.html"] = '''
<p>Three Wrangler years are on this site, and the front turn numbers are not identical. The 2020 Sport book lists 7442NALL. The 2024 and 2026 Sport books list 7444NALL. All three print CR2450 and H13 headlamps, with LED premium lamps. Base rear lamps use 3157. No wiper inches are printed. Open the year: <a href="/cars/jeep/wrangler/2020/">2020</a>, <a href="/cars/jeep/wrangler/2024/">2024</a>, <a href="/cars/jeep/wrangler/2026/">2026</a>.</p>
<p>Premium LED tail lamps are LED. Base Sahara and Rubicon turn lamps use 7440NA on the 2020 page and 7440NALL or WY21WLL on the later pages. Match the trim. The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> is the method.</p>
<p>A Cherokee CR2032 is the wrong cell for these Wrangler books. The Grand Cherokee CR2450 matches the Wrangler cell and still belongs to a different lamp chart.</p>
'''

MORE["cars/jeep/cherokee/index.html"] = '''
<p>The 2023 Cherokee book prints CR2032, LED headlamps, LED tail and stop lamps, LED turn signals, LED fog lamps, and a W21W back up lamp. The license plate lamp is LED. No wiper inch length is printed. There is no H13 row on this page. That number belongs to the Wrangler books.</p>
<p>Open <a href="/cars/jeep/cherokee/2023/">the 2023 page</a> for the NHTSA snapshot. If a back up lamp fails, the printed bulb is W21W. Most other exterior lamps on this chart are LED.</p>
<p>The <a href="/guides/which-key-fob-battery/">key fob guide</a> notes that Cherokee CR2032 is not the Wrangler CR2450.</p>
'''

MORE["cars/jeep/grand-cherokee/index.html"] = '''
<p>The 2025 Grand Cherokee book prints CR2450 and says the exterior lights are LED, replaced at a dealer. No trade number is printed for the headlamp, the brake lamp, or the turn signal. No wiper inch length is printed. This is a dealer lamp chart, closer to the 2020 Mustang page than to a Wrangler H13 page.</p>
<p>Open <a href="/cars/jeep/grand-cherokee/2025/">the 2025 page</a> for the NHTSA snapshot. Do not buy an H13 because a Wrangler uses one.</p>
<p>The key cell matches the Wrangler CR2450. The lamp chart does not. Keep those two facts separate.</p>
'''

MORE["cars/lincoln/index.html"] = '''
<h2>One Lincoln, one chart</h2>
<p>Lincoln coverage is the 2020 Nautilus. The book prints CR2450. Windshield wipers are Motorcraft WW-2350 driver and WW-1750 passenger. The rear blade is WW-1206. No inch length is printed. The bulb chart says all exterior lamps are LED and are not serviceable. There is no H11 row to shop.</p>
<p>Several NHTSA campaigns on that year page are shared with other Ford family filings, including 20V550000 and 25V442000. The VIN lookup is still the check for one car. Open <a href="/cars/lincoln/nautilus/2020/">the 2020 Nautilus page</a>.</p>
<p>The 2020 Edge book lists halogen and HID headlamp rows. Do not carry those rows onto a Nautilus. The <a href="/guides/wiper-blade-sizes-and-part-numbers/">wiper guide</a> covers Motorcraft numbers without inches.</p>
'''

MORE["cars/lincoln/nautilus/index.html"] = '''
<p>This hub has one checked year. The 2020 book prints CR2450, WW-2350, WW-1750, and rear WW-1206. All exterior lamps are LED. Open <a href="/cars/lincoln/nautilus/2020/">the 2020 page</a> for the NHTSA snapshot and the manual link.</p>
<p>WW numbers are not inches. The Edge uses different Motorcraft numbers. Do not mix them. The <a href="/guides/wiper-blade-sizes-and-part-numbers/">wiper guide</a> lists both sets.</p>
<p>If a lamp fails, the Nautilus book sends you to a dealer. This site will not invent a trade number.</p>
'''

MORE["cars/mazda/index.html"] = '''
<h2>The 2019 cell is the trap</h2>
<p>Mazda coverage is the CX-5 for 2019 through 2022. The 2019 book prints CR2025. The 2020, 2021, and 2022 books print CR2032. Those cells share a diameter and not a thickness. Carrying 2019 forward is how a fob works poorly. The model year on these pages is the edition code printed in the book when Mazda's folder year differs.</p>
<p>None of the wiper sections we read prints an inch length. Headlights are listed with LED lamps replaced as a unit. The 2019 NHTSA snapshot listed campaigns. The later snapshots returned none on the retrieval date. That is a dated API result. Open <a href="/cars/mazda/cx-5/">the CX-5 hub</a>.</p>
<p>The <a href="/guides/which-key-fob-battery/">key fob guide</a> puts CR2025 next to CR2032 so the 2019 change is hard to miss.</p>
'''

MORE["cars/mazda/cx-5/index.html"] = '''
<p>Open 2019 if the car is a 2019. That book prints CR2025. The later books print CR2032. No wiper inches are printed on any of the four years. Headlights are LED units. The year pages keep separate NHTSA snapshots. See <a href="/cars/mazda/cx-5/2019/">2019</a>, <a href="/cars/mazda/cx-5/2020/">2020</a>, <a href="/cars/mazda/cx-5/2021/">2021</a>, and <a href="/cars/mazda/cx-5/2022/">2022</a>.</p>
<p>A CR2032 will not sit correctly in a CR2025 tray. Match the year before you buy the cell. The <a href="/guides/which-key-fob-battery/">key fob guide</a> is the method.</p>
'''

MORE["cars/nissan/index.html"] = '''
<h2>Altima, Rogue, and Sentra</h2>
<p>Every Nissan book on this site prints CR2032. None of the wiper sections we read prints an inch length. Rogue headlights change in 2021 from H11 and H9 to LED. Altima charts also move, and later years often leave the headlight trade number unprinted. Sentra books keep H11 and mark H9 as Canada only. The 2020 Sentra chart adds an H8 fog row on Type A cars.</p>
<p>Sentra 2021 through 2025 share a bulb chart and do not share NHTSA lists. Open the year. See <a href="/cars/nissan/altima/">Altima</a>, <a href="/cars/nissan/rogue/">Rogue</a>, and <a href="/cars/nissan/sentra/">Sentra</a>.</p>
<p>The <a href="/guides/nhtsa-recalls-and-your-vin/">NHTSA guide</a> uses Sentra campaigns as the worked example.</p>
'''

MORE["cars/ram/index.html"] = '''
<h2>2020, 2023, and 2026 are not one chart</h2>
<p>All three Ram 1500 books print CR2450 and no wiper inches. The 2020 and 2023 books list H11LL and 9005LL on halogen reflector headlamps, plus LED rows. Base rear lamps use 7440LL or W21WLL. The center high mount lamp is 921. The 2026 book we opened sends LED lamps to a dealer and does not print those halogen numbers. We do not copy H11LL onto 2026.</p>
<p>Open <a href="/cars/ram/1500/">the 1500 hub</a> and then the year. A Durango CR2032 is the wrong cell for these Ram books.</p>
<p>The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> explains why a later silent book does not inherit an earlier halogen number.</p>
'''

MORE["cars/ram/1500/index.html"] = '''
<p>Pick the year before you pick a bulb. 2020 and 2023 still print halogen reflector numbers. 2026 does not. All three print CR2450. None prints a rear wiper length. Open <a href="/cars/ram/1500/2020/">2020</a>, <a href="/cars/ram/1500/2023/">2023</a>, or <a href="/cars/ram/1500/2026/">2026</a>.</p>
<p>If the truck has LED reflector or LED projector headlamps, the H11LL row is the wrong row even on 2020 and 2023. Match the lamp. The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> is the method.</p>
'''

MORE["cars/tesla/index.html"] = '''
<h2>Two Model Y books</h2>
<p>Tesla does not print a separate owner's manual for each Model Y year. The 2020 to 2024 book is one manual. The 2025 and later North America PDF is a second manual. Both print 26 inch and 20 inch windshield blades and a CR2032 accessory fob, positive side up. The key card section does not print a coin cell. A phone key uses the phone.</p>
<p>The light chapters differ, and NHTSA counts differ by year. 2021 through 2024 are not separate fitment pages here. Use the VIN lookup for those years. Open <a href="/cars/tesla/model-y/">the Model Y hub</a>.</p>
<p>The <a href="/guides/wiper-blade-sizes-and-part-numbers/">wiper guide</a> quotes the Tesla lengths because those books actually print inches.</p>
'''

MORE["cars/toyota/index.html"] = '''
<h2>Gas, hybrid, and Cross are different books</h2>
<p>Toyota pages split manuals on purpose. RAV4 pages are the gas book, not Hybrid or Prime. Camry 2019 through 2024 share a CR2032 and one bulb table. The 2025 Camry Hybrid prints CR2450. Gas Corolla 2020 through 2022 print CR2032. Gas Corolla 2023 can print CR2450 with a smart key. The 2025 Corolla Hybrid prints CR2032. Grand Highlander and Corolla Cross Hybrid print CR2450.</p>
<p>None of the Toyota books we opened prints a wiper inch length. Several bulb tables list only replaceable bulbs, then say unlisted lamps are LED. Open <a href="/cars/toyota/rav4/">RAV4</a>, <a href="/cars/toyota/camry/">Camry</a>, or <a href="/cars/toyota/corolla/">gas Corolla</a>.</p>
<p>The <a href="/guides/which-key-fob-battery/">key fob guide</a> walks through the Camry and Corolla cell changes.</p>
'''

MORE["cars/toyota/grand-highlander/index.html"] = '''
<p>The 2024 Grand Highlander book prints CR2450. The light bulb table lists 7444NA 28/8 W for the front turn and parking lights. Headlights are not given a trade number in that table. No wiper inches are printed. Open <a href="/cars/toyota/grand-highlander/2024/">the 2024 page</a>.</p>
<p>This is not a RAV4 chart. RAV4 books print CR2032. Do not mix the cells. The <a href="/guides/which-key-fob-battery/">key fob guide</a> lists both.</p>
<p>If a lamp is missing from the Grand Highlander table, do not invent a trade number. Read the year page and the manual.</p>
'''

MORE["cars/toyota/corolla-hybrid/index.html"] = '''
<p>The 2025 Corolla Hybrid book prints CR2032. The gas 2023 Corolla book can print CR2450 on a smart key car. Those manuals are not interchangeable. No wiper inches are printed. Rear turn, side marker, and back up rows print wattage, and some print a dash instead of a trade number. Open <a href="/cars/toyota/corolla-hybrid/2025/">the 2025 hybrid page</a>.</p>
<p>A 2025 gas Corolla manual was not opened. Do not use this hybrid page for a gas sedan. See <a href="/cars/toyota/corolla/">the gas Corolla hub</a>.</p>
'''

MORE["cars/toyota/corolla-cross-hybrid/index.html"] = '''
<p>The 2024 Corolla Cross Hybrid book prints CR2450. Several bulb rows print wattage and a dash instead of a trade number, including a 21 W front turn and a 5 W side marker. Back up lights are 16 W. No wiper inches are printed. Open <a href="/cars/toyota/corolla-cross-hybrid/2024/">the 2024 page</a>.</p>
<p>This is not the gas Corolla chart and not the Corolla Hybrid chart. The cell is CR2450, not the CR2032 in the 2025 Corolla Hybrid book. Match the model name on the hatch.</p>
<p>The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> covers tables that print watts and omit the trade number.</p>
'''

MORE["cars/index.html"] = '''
<p>Make hubs now carry the comparison notes that used to live only on year pages. Ford hubs talk about WW numbers. Chevrolet hubs talk about inch tables. Toyota hubs talk about gas versus hybrid books. If you already know the year, skip the hub and use the picker on the home page.</p>
'''

MORE["guides/index.html"] = '''
<h2>How to use a guide with a year page</h2>
<p>Read the guide for the trap, then open the year page for the printed line. The key fob guide will tell you that a 2023 gas Corolla can take CR2450 with a smart key. The 2023 Corolla page is still the transcription, with the manual link and the NHTSA snapshot. The wiper guide will tell you that Ford books print WW numbers. The 2022 F-150 page is still where WW-2208 is quoted. The bulb guide will tell you that a 2022 F-150 chart splits XL from Lariat. The year page still holds both rows.</p>
<p>The NHTSA guide is the one to read before you treat a campaign table as a repair list. A 2022 Sentra page can show a tie rod campaign. Your VIN may already show that campaign as closed. The guide walks through 23V581000, 23V421000, and the later Sentra filings so the year pages stay readable.</p>
<p>If a year is missing, the guides will not invent it. Which Car Fit adds a year only after that year's manual has been opened. See <a href="/methodology/">sources and methods</a> and <a href="/editorial-policy/">the editorial policy</a>.</p>
'''

MORE["image-policy/index.html"] = '''
<h2>Where the photographs appear</h2>
<p>Hub pages, guides, and trust pages use a small set of atmospheric photographs: a coastal road, a wet windshield, and a charge port. The same file can appear on more than one page. That reuse does not mean the vehicles are the same. Captions say the photo is atmospheric. The Source link under the caption opens this policy.</p>
<p>Thumbnails in related reading cards also carry a Source link. The link is small on purpose. It is not a caption that stamps the picture. Readers who want the explanation of how the photographs were made can follow Source to this page.</p>
<h2>What a photograph is not</h2>
<p>A photograph is not a parts diagram. It does not show a bulb, a blade length, or a key fob cell. Those facts live in the owner's manual transcription on the year page. A photograph is also not proof of trim. An unbadged SUV on a coastal road is not a 2024 RAV4 Limited, even if the RAV4 hub uses that file.</p>
<p>We do not use car maker logos. We do not use factory press photos. Make and model names stay in plain text. See <a href="/editorial-policy/">the editorial policy</a> and <a href="/copyright/">the copyright policy</a>.</p>
'''

MORE["methodology/index.html"] = '''
<h2>What a blank cell means</h2>
<p>A blank is a finding. The 2019 Edge, 2020 Fusion, and 2023 Ranger pages say a coin cell was not printed in the passages we searched. The 2026 Ram page does not carry forward the 2023 halogen headlamp numbers. The 2022 and 2023 Santa Fe headlight rows were not extracted from the wattage table we read. In each case the page says so. Filling the blank from a neighboring year would make a cleaner table and a worse page.</p>
<p>Guides on this site explain how to read those blanks. They do not fill them. See <a href="/guides/">the guides index</a>.</p>
'''

MORE["disclaimer/index.html"] = '''
<h2>Fitment is not a repair instruction</h2>
<p>A year page quotes a cell, a wiper line, and a bulb row. It does not tell you how to open a headlamp housing, how to pry a fob, or how to lift a wiper arm. Those steps differ by vehicle, and some lamps are dealer assemblies. If the manual says see a dealer, that sentence is the instruction.</p>
<p>Recall lists are dated snapshots. A campaign can cover only some VINs. The VIN lookup at nhtsa.gov/recalls is the check for one car. See the <a href="/guides/nhtsa-recalls-and-your-vin/">NHTSA guide</a> for how to read a campaign number.</p>
'''

MORE["copyright/index.html"] = '''
<h2>What you may quote</h2>
<p>You may link to a year page. You may quote a short fact with a link back, such as the CR number printed in a named manual. You may not republish a full year page or the compilation of these charts. Manufacturer manuals remain the property of the manufacturers. NHTSA records remain public government filings.</p>
<p>Photographs are covered by the <a href="/image-policy/">image policy</a>. The header mark is an original drawing, not a car maker logo.</p>
'''

MORE["terms/index.html"] = '''
<h2>How to read a year page under these terms</h2>
<p>A year page is general information. It is not a promise that a part will fit a modified car, a car with a replaced lamp assembly, or a car whose manual printing differs from the file we opened. Confirm the part on the vehicle. Confirm an open recall with the VIN. The <a href="/disclaimer/">disclaimer</a> repeats those limits in shorter form.</p>
'''

MORE["ad-disclosure/index.html"] = '''
<h2>What advertising cannot change</h2>
<p>A transcribed line changes only when the owner's manual or the NHTSA record supports the change. An ad, if one appears later, does not buy a different bulb number, a different wiper length, or a quieter recall list. Which Car Fit does not sell parts. There are no affiliate links today.</p>
<p>The <a href="/editorial-policy/">editorial policy</a> is the longer statement of independence. Corrections still go through <a href="/contact/">Contact</a>.</p>
<p>If a future page links to a seller, that link will be labeled, and the compatibility claim will still have to match the manual. We will not invent a fit to earn a fee.</p>
'''


def insert(html, block):
    if "quality-more" in html:
        return html
    wrapped = f'<div class="quality-more">{block}</div>'
    if "<!-- ad-slot" in html:
        return html.replace("<!-- ad-slot", wrapped + "<!-- ad-slot", 1)
    return html


def main():
    for rel, block in MORE.items():
        path = ROOT / rel
        html = path.read_text(encoding="utf-8")
        html = insert(html, block)
        path.write_text(html, encoding="utf-8")
        print("expanded", rel)


if __name__ == "__main__":
    main()
