# Unique hub copy. Inserted into existing pages. Not a site rebuild.
# Facts come from year pages already on this site.

HUB = {}

HUB["cars/ford"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/rav4-coastal-drive.png" alt="Unbadged SUV on a coastal road in natural daylight" width="1280" height="720" loading="lazy"></a><figcaption>Ford pages on this site split trucks, vans, and cars by year. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>Ford is the make where a parts counter guess fails most often. Several books print two key fob cells on one page, a Motorcraft wiper number with no inches, and a bulb chart that splits halogen and LED by trim. The year pages below quote those books. This hub is the map, not a single Ford chart.</p>
<h2>Keys: CR2032 and CR2450 on the same truck</h2>
<p>The 2018 and 2020 F-150 books print CR2032 for an integrated keyhead transmitter and CR2450 for an Intelligent Access key. The 2022 F-150 book still prints both cells. The 2020 Escape and 2020 Expedition books use the same split. The 2020 Mustang book prints one CR2450. The 2020 Edge book prints CR2450 for the Intelligent Access key. The 2019 Edge, 2020 Fusion, and 2023 Ranger pages say a coin cell was not printed in the passages we searched. Do not fill those blanks with the F-150 cells.</p>
<h2>Wipers: WW numbers, not inches</h2>
<p>Ford manuals on this site print Motorcraft numbers and do not print inch lengths. The F-150 windshield number changes across the years we checked: WW-2242 or WW-2247 in 2018, WW-2248 in 2020, WW-2208 in 2022. The 2018 book does not say which of the two 2018 tables belongs to which cab. Escape, Edge, Mustang, Expedition, Ranger, E-Series, and Police Interceptor Utility each have their own WW numbers on the year pages. We do not convert those numbers into inches.</p>
<h2>Lamps: trim decides the row</h2>
<p>The 2022 F-150 book lists H11 and 9005 on XL and some XLT trucks, and LED headlamps on Lariat and higher. The 2020 Mustang book says headlamps are LED and not serviceable. The 2020 Fusion book lists H11LL and H9 on some rows and LED on others. The 2021 E-Series book lists H13 for both low and high beams. Open the model, then the year, then match the lamp on the vehicle. The <a href="/guides/how-to-read-a-bulb-chart/">bulb chart guide</a> walks through that habit.</p>
<p>Best starting pages if you already know the model: <a href="/cars/ford/f-150/">F-150 years</a>, <a href="/cars/ford/escape/">Escape years</a>, <a href="/cars/ford/edge/">Edge years</a>. Police Interceptor Utility has no NHTSA model name the recalls API accepts, so that year page points to the VIN lookup. E-Series campaigns are filed as E-350 and E-450.</p>
'''

HUB["cars/chevrolet"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/rav4-coastal-drive.png" alt="Unbadged SUV on a coastal road in natural daylight" width="1280" height="720" loading="lazy"></a><figcaption>GM books on this site often print wiper lengths in the maintenance table. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>Chevrolet books on this site are kinder about wiper lengths than Ford books, and quieter about bulb trade numbers. The 2020, 2021, and 2022 Equinox, Malibu, Silverado 1500, and Tahoe pages quote a CR2032 remote cell. The useful differences sit in the maintenance parts tables.</p>
<h2>Wiper lengths that move by year</h2>
<p>The 2020 Equinox book prints 23.6, 17.7, and 11.8 inches, with GM parts 84574893, 84574892, and 84215609. The 2021 book keeps those centimeter lengths and prints 24, 18, and 12 inches. The 2022 book keeps 24, 18, and 12, changes the driver part to 84566977, and changes the rear part to 85118765. The 2020 Malibu book prints 25.6 and 17.7 inches and no rear blade. The 2020 Silverado book prints 21.7 inches on both front sides. The 2020 Tahoe book prints 21.7 inches front and 13.0 inches rear. The 2021 Tahoe book prints 22 inches front and 12 inches rear.</p>
<h2>Lamps</h2>
<p>The Chevrolet year pages we checked usually say the LED lighting section sends assemblies to the dealer and does not print a halogen trade number. The 2022 Equinox book shows a bi halogen headlamp procedure and still does not print a trade number. Do not invent an H11 to fill that gap. Open the year page for the exact wording.</p>
<p>Start with <a href="/cars/chevrolet/equinox/">Equinox</a> if you need a worked example of a part number change, or <a href="/cars/chevrolet/tahoe/">Tahoe</a> if the rear blade length is the question. Silverado and Sierra share a 21.7 inch front length on the 2020 and 2021 books we opened, but they are still separate manuals. See the <a href="/cars/gmc/sierra-1500/">Sierra 1500 hub</a> rather than copying a Chevrolet line onto a GMC.</p>
'''

HUB["cars/toyota"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/rav4-coastal-drive.png" alt="Unbadged SUV on a coastal road in natural daylight" width="1280" height="720" loading="lazy"></a><figcaption>Toyota books often list only the bulbs an owner can change. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>Toyota pages on this site split gas, hybrid, and Cross models on purpose. A Corolla Hybrid book is not a gas Corolla book. A Camry Hybrid 2025 book is not the 2023 Camry book. RAV4 pages cover the gas book only, not Hybrid or Prime.</p>
<h2>Keys that change with the book</h2>
<p>RAV4 books from 2019 through 2025 print CR2032. The 2019 through 2024 Camry books print CR2032. The 2025 Camry Hybrid book prints CR2450. The 2020 through 2022 gas Corolla books print CR2032. The 2023 gas Corolla book prints CR2032 without a smart key and CR2450 with one. The 2025 Corolla Hybrid book prints CR2032. The 2024 Grand Highlander and 2024 Corolla Cross Hybrid books print CR2450.</p>
<h2>Bulbs and the LED footnote</h2>
<p>Several Toyota tables list only replaceable bulbs, then say unlisted lamps are LED. The 2023 Camry table includes W5W, 7444NA, WY21W, and 921. The 2025 Camry Hybrid table drops W5W and 921 and lists W16W for the back up lamp. RAV4 books send headlights to the dealer and still print turn signal numbers, with type A, B, and C splits on later years. None of the Toyota books we opened prints a wiper inch length.</p>
<p>Open <a href="/cars/toyota/rav4/">RAV4</a>, <a href="/cars/toyota/camry/">Camry</a>, or <a href="/cars/toyota/corolla/">gas Corolla</a> for the year tables. Hybrid pages sit beside those hubs, not inside them.</p>
'''

HUB["cars/honda"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/sedan-wiper-rain.png" alt="Unbadged sedan windshield with wipers on wet glass" width="1280" height="720" loading="lazy"></a><figcaption>Honda books often split halogen and LED with footnotes. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>Honda year pages on this site cover the 2018 Civic sedan, the 2020 CR-V chart that also matches the 2022 book, the 2025 CR-V chart that also matches 2023 and 2024, and the 2023 Accord. A 2021 CR-V manual was not opened, so 2021 is not given either CR-V chart.</p>
<h2>Two remotes, two cells, then one cell</h2>
<p>The 2018 Civic book prints CR1620 for a master key with a remote and CR2032 for the smart entry remote. The 2020 CR-V book prints the same pair. The later CR-V books print CR2032 only. The 2023 Accord book prints CR2032.</p>
<h2>Headlamps</h2>
<p>The 2018 Civic and 2020 CR-V books still list halogen H11 and HB3 rows beside LED rows. The later CR-V books drop those halogen rows. The 2023 Accord book says headlights are LED and a dealer replaces the assembly. None of these Honda wiper chapters prints an inch length. They describe replacing the rubber.</p>
<p>Start at <a href="/cars/honda/cr-v/">the CR-V hub</a> if you are not sure which generation you have. The Civic and Accord pages are single year transcriptions. The <a href="/guides/which-key-fob-battery/">key fob guide</a> compares the CR1620 and CR2032 split with Ford's CR2032 and CR2450 split.</p>
'''

HUB["cars/nissan"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/sedan-wiper-rain.png" alt="Unbadged sedan windshield with wipers on wet glass" width="1280" height="720" loading="lazy"></a><figcaption>Nissan books on this site print CR2032 and often skip wiper inches. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>Nissan coverage here is Altima 2018 through 2025, Rogue 2019 through 2025, and Sentra 2020 through 2025. Every one of those books prints a CR2032 remote cell. None of the wiper sections we read prints an inch length. The differences sit in the bulb charts and in the NHTSA lists.</p>
<h2>Rogue headlights change in 2021</h2>
<p>The 2019 and 2020 Rogue books list high beam H9, low beam H11, and fog H8 if equipped. From 2021 the books we opened mark the high and low beams as LED and send replacement to a dealer. Altima charts also move: 2018 lists halogen H11 and H9, while later years drop some of those rows. Sentra books keep low beam H11 and mark H9 as High/Daytime running (Canada only). The 2020 Sentra book also lists an H8 fog lamp on Type A cars.</p>
<h2>Sentra years that share a chart</h2>
<p>The 2021 through 2025 Sentra transcriptions share CR2032, H11, the Canada H9 line, tail W5W, and turn numbers 3457NAK and WY21W. The 2020 chart is different because of the fog row and a slightly different turn listing. The later year pages stay separate because the NHTSA campaigns are not the same. A 2022 Sentra snapshot listed a cowl seal campaign and a tie rod campaign. A 2025 snapshot listed seat, windshield, door striker, and driveshaft campaigns. See the <a href="/cars/nissan/sentra/">Sentra hub</a> and the <a href="/guides/nhtsa-recalls-and-your-vin/">VIN guide</a>.</p>
'''

HUB["cars/hyundai"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/sedan-wiper-rain.png" alt="Unbadged sedan windshield with wipers on wet glass" width="1280" height="720" loading="lazy"></a><figcaption>Hyundai books print wattage tables with type rows. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>Hyundai pages cover Tucson 2020 and 2021, Elantra 2020, 2022, and 2023, and Santa Fe 2020, 2022, and 2023. The remote cell on every one of those books is CR2032. The wiper sections we read do not print an inch length. The bulb wattage tables are the reason to open the year.</p>
<h2>Tucson versus Elantra</h2>
<p>The 2020 and 2021 Tucson books list low beam H7 55 W, high beam HB3 60 W, and fog H8 35 W. Turn signal rows split by type, including an LED Type C. The 2020 Elantra book lists HB3 60 W for both low and high on the halogen rows. The 2022 and 2023 Elantra books add a headlamp LED row and move some stop and tail positions to LED. Santa Fe books list Type A and Type B tail and stop rows, with LED on Type B. The 2022 and 2023 Santa Fe headlight rows were not extracted from the wattage table we read, so those year pages do not invent an H7 or HB3.</p>
<p>Open the model hub for the years we checked: <a href="/cars/hyundai/tucson/">Tucson</a>, <a href="/cars/hyundai/elantra/">Elantra</a>, <a href="/cars/hyundai/santa-fe/">Santa Fe</a>. Match Type A, B, or C to the lamp on the car before you buy a bulb.</p>
'''

HUB["cars/jeep"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/rav4-coastal-drive.png" alt="Unbadged SUV on a coastal road in natural daylight" width="1280" height="720" loading="lazy"></a><figcaption>Jeep books on this site mix H13 halogen lamps and LED premium lamps. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>Jeep pages cover Wrangler 2020, 2024, and 2026, Cherokee 2023, and Grand Cherokee 2025. The Wrangler books print CR2450. The 2023 Cherokee book prints CR2032. The 2025 Grand Cherokee book prints CR2450. None of the wiper sections we read prints an inch length.</p>
<h2>Wrangler lamp packages</h2>
<p>The Wrangler books list H13 headlamps and a separate LED premium headlamp row. Base rear lamps use a 3157 bulb. Premium LED tail lamps are LED. Front park and turn numbers change between 2020 and the later books: 2020 Sport lists 7442NALL, while 2024 and 2026 Sport list 7444NALL. Do not copy the 2020 front turn number onto a 2024 Wrangler.</p>
<p>The 2023 Cherokee book lists LED headlamps, LED tail and stop lamps, and a W21W back up lamp. The 2025 Grand Cherokee book says the exterior lights are LED and to see a dealer. Start at <a href="/cars/jeep/wrangler/">Wrangler</a> if you need the year table, or open the single year Cherokee and Grand Cherokee pages.</p>
'''

HUB["cars/ram"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/rav4-coastal-drive.png" alt="Unbadged pickup on a coastal road in natural daylight" width="1280" height="720" loading="lazy"></a><figcaption>Ram 1500 books split halogen reflector lamps and LED lamps. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>Ram coverage is the 1500 for 2020, 2023, and 2026. All three books print CR2450. None prints a wiper inch length. None prints a rear wiper length, which matches a pickup.</p>
<p>The 2020 and 2023 books list halogen reflector low beam H11LL and high beam 9005LL, plus LED reflector and LED projector rows. Base rear lamps use 7440LL or W21WLL. Premium rear lamps are LED. The center high mount stop lamp is 921. The 2026 book we opened sends LED lamps to a dealer and does not print those halogen numbers. We do not copy H11LL forward onto 2026. Open <a href="/cars/ram/1500/">the 1500 hub</a> and then the year.</p>
'''

HUB["cars/gmc"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/rav4-coastal-drive.png" alt="Unbadged pickup on a coastal road in natural daylight" width="1280" height="720" loading="lazy"></a><figcaption>Sierra books print the same 21.7 inch front wiper length as the Silverado books we opened. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>GMC coverage is the Sierra 1500 for 2020 and 2021. Both books print CR2032, 21.7 inch front wipers, no rear wiper length, and an LED lighting section that does not print a halogen trade number. Those lines match the Silverado 1500 books for the same years, but the manuals are still separate files and the NHTSA lists are not identical. The 2021 Sierra snapshot includes 25V274000, which the 2021 Silverado snapshot on this site does not list. Open the Sierra year page, not the Silverado page, when the truck says GMC.</p>
<p>See <a href="/cars/gmc/sierra-1500/">Sierra 1500 years</a> and the <a href="/cars/chevrolet/silverado-1500/">Silverado 1500 hub</a> if you are comparing the two.</p>
'''

HUB["cars/mazda"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/rav4-coastal-drive.png" alt="Unbadged SUV on a coastal road in natural daylight" width="1280" height="720" loading="lazy"></a><figcaption>The CX-5 key cell changes between the 2019 and 2020 books. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>Mazda coverage is the CX-5 for 2019, 2020, 2021, and 2022. The model year on these pages is the edition code printed in the book when Mazda's folder year differs. The 2019 book prints CR2025. The 2020, 2021, and 2022 books print CR2032. That one cell change is enough reason not to carry 2019 forward. None of the wiper sections we read prints an inch length. The maintenance chapters say exterior lights have either LEDs or normal bulbs, and headlights are listed with the LED lamps that are replaced as a unit.</p>
<p>The 2019 CX-5 NHTSA snapshot listed campaigns. The 2020, 2021, and 2022 snapshots returned no campaigns on the retrieval date. That is a dated API result, not a promise. Open <a href="/cars/mazda/cx-5/">the CX-5 hub</a> and then the year.</p>
'''

HUB["cars/tesla"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/model-y-charge-port.png" alt="Hand holding a charge plug at an unbadged electric car port" width="1280" height="720" loading="lazy"></a><figcaption>Model Y books print windshield lengths even though the lamps are LED. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>Tesla coverage is the Model Y. Tesla does not print a separate owner's manual for each year. The 2020 to 2024 book is one manual. The 2025 and later North America PDF is a second manual. Both print driver side 26 inches (650 mm), passenger side 20 inches (500 mm), and a CR2032 in the accessory key fob, positive side up. The key card section does not print a coin cell. A phone key uses the phone.</p>
<p>The light chapters differ. The earlier book describes LED signature lights along the headlight rim. The later book describes a front lightbar and a tail lightbar. Neither book prints a bulb trade number. NHTSA campaign counts differ by year, so 2021 through 2024 are not separate fitment pages here. Open <a href="/cars/tesla/model-y/">the Model Y hub</a>.</p>
'''

HUB["cars/dodge"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/rav4-coastal-drive.png" alt="Unbadged SUV on a coastal road in natural daylight" width="1280" height="720" loading="lazy"></a><figcaption>The Durango page is a 2023 transcription, not a generic Dodge chart. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>Dodge coverage on this site is the 2023 Durango. The book prints CR2032. It does not print a wiper inch length. Headlamps are LED. Rear stop and turn lamps are LED. The center high mount stop lamp is LED. The front turn signal on the bulb reflector lamp is 7444NA. The premium daytime running, turn, and park lamp is LED. The back up lamp is 921 (W16W). Match the lamp package before you buy a 7444NA.</p>
<p>Open <a href="/cars/dodge/durango/2023/">the 2023 Durango page</a> for the full chart and the NHTSA snapshot. There is no second Durango year on this site yet, so there is no year comparison table beyond that one transcription.</p>
'''

HUB["cars/lincoln"] = '''
<figure class="thumb"><a href="/image-policy/" class="thumb-link"><img src="/assets/images/rav4-coastal-drive.png" alt="Unbadged SUV on a coastal road in natural daylight" width="1280" height="720" loading="lazy"></a><figcaption>The Nautilus book lists LED exterior lamps and Motorcraft wiper numbers. The photo is atmospheric. <a href="/image-policy/">Source</a></figcaption></figure>
<p>Lincoln coverage is the 2020 Nautilus. The book prints CR2450. Windshield wipers are Motorcraft WW-2350 driver and WW-1750 passenger. The rear blade is WW-1206. No inch length is printed. The bulb chart says all exterior lamps are LED and are not serviceable. There is no H11 row to shop. Several NHTSA campaigns on that year page are shared with other Ford family filings, including 20V550000 and 25V442000. The VIN lookup is still the check for one car.</p>
<p>Open <a href="/cars/lincoln/nautilus/2020/">the 2020 Nautilus page</a>. The Edge pages are a different manual, even though some Motorcraft habits look similar.</p>
'''
