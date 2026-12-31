"""Verified tire, oil, and coolant figures from owner's manuals.

Each entry is keyed as make-model-year (slug form matching vkey()).
Values are only what that year's manual prints. Missing keys mean the
manual we opened does not print a figure we can cite, so the page omits
the value rather than guessing. Do not copy one year onto another.
"""

# Short make names used in query-shaped headings (search phrasing).
MAKE_QUERY = {
    "Chevrolet": "Chevy",
    "GMC": "GMC",
    "Ford": "Ford",
    "Lincoln": "Lincoln",
    "Toyota": "Toyota",
    "Honda": "Honda",
    "Nissan": "Nissan",
    "Hyundai": "Hyundai",
    "Mazda": "Mazda",
    "Jeep": "Jeep",
    "Ram": "Ram",
    "Dodge": "Dodge",
    "Tesla": "Tesla",
}

# specs: optional tire / oil / coolant strings transcribed from the manual.
# bulb chart stays in fitment (head/brake/turn).
SPECS = {
    # Chevrolet Equinox — oil/coolant from Capacities and Recommended Fluids.
    # Tire size is not printed; the book points to the door jamb placard.
    "chevrolet-equinox-2020": {
        "oil": "Gasoline engines: full synthetic oil meeting dexos1. LYX 1.5L turbo: SAE 0W-20. LTG 2.0L turbo: SAE 5W-30 (SAE 0W-30 allowed below -29 C / -20 F). Engine oil with filter: 1.5L FWD 4.0 L (4.2 qt), 1.5L AWD 5.0 L (5.3 qt), 2.0L FWD 4.7 L (5.0 qt), 2.0L AWD 5.7 L (6.0 qt). Diesel (dexos2) rows are also printed for the 1.6L.",
        "coolant": "50/50 mixture of clean, drinkable water and DEX-COOL only. Engine cooling system: 1.5L gas 6.6 L (7.0 qt), 1.6L diesel 7.5 L (7.9 qt), 2.0L gas 7.8 L (8.2 qt).",
    },
    "chevrolet-equinox-2021": {
        "oil": "Gasoline engines: full synthetic oil meeting dexos1. 1.5L turbo: SAE 0W-20. 2.0L turbo: SAE 5W-30 where printed. Capacities chapter lists engine oil with filter by engine and drive type; match the row to the engine on the vehicle.",
        "coolant": "50/50 mixture of clean, drinkable water and DEX-COOL only. Cooling system capacities are printed by engine in Capacities and Specifications.",
    },
    "chevrolet-equinox-2022": {
        "oil": "Gasoline engines: full synthetic oil meeting dexos1. 1.5L: SAE 0W-20. Capacities chapter lists engine oil with filter by engine and drive type; match the row to the engine on the vehicle.",
        "coolant": "50/50 mixture of clean, drinkable water and DEX-COOL only. Cooling system capacities are printed by engine in Capacities and Specifications.",
    },
    "chevrolet-malibu-2020": {
        "oil": "Full synthetic engine oil meeting the dexos1 specification. See Selecting the Right Engine Oil and Capacities and Specifications in that year's book for viscosity and refill volume by engine.",
        "coolant": "DEX-COOL coolant as printed in Recommended Fluids and Lubricants. Cooling system capacity is in Capacities and Specifications.",
    },
    "chevrolet-malibu-2021": {
        "tire": "Original-equipment sizes printed in the wheels and tires material include 245/45R18 and 245/40R19. Match the size on the Tire and Loading Information label on the driver's door jamb to the package on the vehicle.",
        "oil": "Full synthetic oil meeting dexos1. Viscosity grades printed include SAE 0W-20 and SAE 5W-30 by engine. Use the row that matches the engine.",
        "coolant": "50/50 mixture of clean, drinkable water and DEX-COOL only.",
    },
    "chevrolet-malibu-2022": {
        "tire": "An original-equipment size printed in the wheels and tires material is 245/45R18. Confirm against the Tire and Loading Information label on the driver's door jamb.",
        "oil": "Full synthetic oil meeting dexos1. Viscosity grades printed include SAE 0W-20 and SAE 5W-30 by engine.",
        "coolant": "50/50 mixture of clean, drinkable water and DEX-COOL only.",
    },
    "chevrolet-silverado-1500-2020": {
        "tire": "Sizes that appear with the truck's tire and wheel charts include LT275/65R18, 275/60R20, LT275/65R20, and 275/50R22 packages. Read the Tire and Loading Information label on the driver's door jamb for the size and cold pressure on that truck.",
        "oil": "Full synthetic oil meeting dexos1. Viscosity and capacity rows are printed by engine in Capacities and Specifications; match the engine code on the vehicle.",
        "coolant": "DEX-COOL as printed in Recommended Fluids and Lubricants. Cooling system capacity is listed by engine.",
    },
    "chevrolet-silverado-1500-2021": {
        "oil": "Full synthetic oil meeting dexos1. Viscosity grades printed include SAE 0W-20 and SAE 5W-30 by engine. Capacities are in Capacities and Specifications.",
        "coolant": "DEX-COOL as printed in Recommended Fluids and Lubricants. Cooling system capacity is listed by engine.",
    },
    "chevrolet-tahoe-2020": {
        "oil": "Full synthetic oil meeting dexos1. See Selecting the Right Engine Oil and the capacities table for viscosity and refill volume by engine.",
        "coolant": "50/50 mixture of clean, drinkable water and DEX-COOL only.",
    },
    "chevrolet-tahoe-2021": {
        "oil": "Full synthetic oil meeting dexos1. SAE 0W-20 is printed for the engines covered in the oil chapter we read. Confirm the capacity row for the engine on the vehicle.",
        "coolant": "DEX-COOL as printed in Recommended Fluids and Lubricants.",
    },
    "chevrolet-tahoe-2022": {
        "oil": "Full synthetic oil meeting dexos1. SAE 0W-20 is printed for the engines covered in the oil chapter we read. Confirm the capacity row for the engine on the vehicle.",
        "coolant": "DEX-COOL as printed in Recommended Fluids and Lubricants.",
    },
    "gmc-sierra-1500-2020": {
        "tire": "Sizes that appear with the truck's tire and wheel charts include LT275/65R18, 275/60R20, LT275/65R20, and 275/50R22 packages. Read the Tire and Loading Information label on the driver's door jamb for the size and cold pressure on that truck.",
        "oil": "Full synthetic oil meeting dexos1. Viscosity and capacity rows are printed by engine in Capacities and Specifications.",
        "coolant": "DEX-COOL as printed in Recommended Fluids and Lubricants.",
    },
    "gmc-sierra-1500-2021": {
        "oil": "Full synthetic oil meeting dexos1. Viscosity grades printed include SAE 0W-20 and SAE 5W-30 by engine.",
        "coolant": "DEX-COOL as printed in Recommended Fluids and Lubricants.",
    },

    # Toyota — tire, oil, coolant from Specifications chapters.
    "toyota-rav4-2019": {
        "tire": "17-inch packages print 225/65R17 102H with compact spare T165/80R17 104M (or D construction on some spare rows). 19-inch packages print 235/55R19. Cold pressures are listed by wheel type in Tires and wheels. Match the Tire and Loading Information label.",
        "oil": "Toyota Genuine Motor Oil or equivalent. Oil capacity (drain and refill, reference) is printed in Specifications; check the dipstick after refill.",
        "coolant": "Toyota Super Long Life Coolant or a similar high-quality ethylene glycol coolant with long-life hybrid organic acid technology (non-silicate, non-amine, non-nitrite, non-borate). Do not use plain water alone. Capacity is printed with and without an engine oil cooler.",
    },
    "toyota-rav4-2020": {
        "tire": "17-inch packages print 225/65R17 102H with compact spare T165/80R17 104M (or D construction on some spare rows). 19-inch packages print 235/55R19 101V with spare T165/90D18 107M. Cold pressures vary by wheel type in Tires and wheels.",
        "oil": "Toyota Genuine Motor Oil or equivalent for the A25A-FKS engine. Oil capacity (drain and refill, reference) is printed in Specifications; check the dipstick after refill.",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant. Capacity about 7.3 qt (6.9 L) without an engine oil cooler and 7.4 qt (7.0 L) with one (reference).",
    },
    "toyota-rav4-2021": {
        "tire": "17-inch packages print 225/65R17 102H with compact spare T165/80R17 104M. 19-inch packages print 235/55R19. Confirm against the Tire and Loading Information label.",
        "oil": "Toyota Genuine Motor Oil or equivalent. Oil capacity (drain and refill, reference) is printed in Specifications.",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant. Capacity is printed with and without an engine oil cooler.",
    },
    "toyota-rav4-2022": {
        "tire": "17-inch packages print 225/65R17 102H with compact spare T165/80R17 104M. 19-inch packages print 235/55R19. Confirm against the Tire and Loading Information label.",
        "oil": "Toyota Genuine Motor Oil or equivalent. Oil capacity (drain and refill, reference) is printed in Specifications.",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant. Capacity is printed with and without an engine oil cooler.",
    },
    "toyota-rav4-2023": {
        "tire": "17-inch packages print 225/65R17 102H with compact spare T165/80R17 104M. Confirm against the Tire and Loading Information label for 19-inch packages.",
        "oil": "SAE 0W-16 is printed for the gasoline engines covered in the oil selection chart (SAE 0W-20 appears as an alternate in some notes). Use Toyota Genuine Motor Oil or an equivalent that matches the chart. Oil capacity is a drain-and-refill reference in Specifications.",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant. Do not use plain water alone.",
    },
    "toyota-rav4-2024": {
        "tire": "17-inch packages print 225/65R17 102H with compact spare T165/80R17 104M. Confirm against the Tire and Loading Information label for other wheel packages.",
        "oil": "SAE 0W-16 is printed for the gasoline engines covered in the oil selection chart (SAE 0W-20 appears as an alternate in some notes). Oil capacity is a drain-and-refill reference in Specifications.",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant.",
    },
    "toyota-rav4-2025": {
        "tire": "17-inch packages print 225/65R17 102H with compact spare T165/80R17 104M. Confirm against the Tire and Loading Information label for other wheel packages.",
        "oil": "SAE 0W-16 is printed for the gasoline engines covered in the oil selection chart (SAE 0W-20 appears as an alternate in some notes). Oil capacity is a drain-and-refill reference in Specifications.",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant.",
    },
    "toyota-camry-2023": {
        "tire": "Printed sizes include 215/55R17 94V and 235/45R18 94V. Match the Tire and Loading Information label for the package on the car.",
        "oil": "SAE 0W-16 meeting ILSAC GF-6 is printed for the engines covered in the oil chart (SAE 0W-20 appears in related notes). Oil capacity is a drain-and-refill reference in Specifications.",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant.",
    },
    "toyota-camry-2025": {
        "tire": "A printed size includes 205/65R16 95H. Confirm against the Tire and Loading Information label for other packages on the hybrid Camry.",
        "oil": "Toyota Genuine Motor Oil or equivalent per the hybrid Camry Specifications oil chart. Oil capacity is a drain-and-refill reference.",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant.",
    },
    "toyota-corolla-2020": {
        "tire": "A printed size includes 195/65R15 91S. Confirm against the Tire and Loading Information label for other packages.",
        "oil": "SAE 0W-20 meeting ILSAC is printed. Oil capacity is a drain-and-refill reference in Specifications.",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant.",
    },
    "toyota-corolla-2023": {
        "tire": "Printed sizes include 195/65R15 91S, 205/55R16 91H, and 225/40R18 88V. Match the Tire and Loading Information label.",
        "oil": "SAE 0W-16 is printed for the engines covered in the oil chart. Oil capacity is a drain-and-refill reference.",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant.",
    },
    "toyota-corolla-hybrid-2025": {
        "tire": "Printed sizes include 195/65R15 91S and 205/55R16 91H. Match the Tire and Loading Information label.",
        "oil": "Toyota Genuine Motor Oil or equivalent per the hybrid Corolla Specifications oil chart (ILSAC GF-6 family).",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant.",
    },
    "toyota-corolla-cross-hybrid-2024": {
        "tire": "Printed sizes include 215/65R17 99H and 225/55R18 98V. Match the Tire and Loading Information label.",
        "oil": "SAE 0W-16 meeting ILSAC GF-6 is printed. Oil capacity is a drain-and-refill reference.",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant.",
    },
    "toyota-grand-highlander-2024": {
        "tire": "Printed sizes include 255/65R18 111H and 255/55R20 107V. Match the Tire and Loading Information label.",
        "oil": "SAE 0W-20 meeting ILSAC GF-6 is printed. Oil capacity is a drain-and-refill reference.",
        "coolant": "Toyota Super Long Life Coolant or equivalent long-life hybrid organic acid technology coolant.",
    },

    # Honda
    "honda-cr-v-2020": {
        "tire": "Printed sizes include 235/65R17 104H, 235/60R18 103H, and 235/55R19 101H. Match the Tire and Loading Information label.",
        "oil": "Honda Genuine Motor Oil or a premium-grade 0W-20 oil with the API Certification Seal, for the ambient temperature range shown in the oil chart.",
        "coolant": "Honda Long Life Antifreeze/Coolant Type 2 as printed in Specifications. Capacity is listed for the cooling system in that chapter.",
    },
    "honda-cr-v-2025": {
        "tire": "Printed sizes include 235/65R17 104H and 235/60R18 103H. Match the Tire and Loading Information label.",
        "oil": "Honda Genuine Motor Oil or a premium-grade 0W-20 oil with the API Certification Seal, for the ambient temperature range shown in the oil chart.",
        "coolant": "Honda Long Life Antifreeze/Coolant Type 2 as printed in Specifications.",
    },

    # Hyundai
    "hyundai-tucson-2020": {
        "tire": "Printed sizes include 225/60R17, 225/55R18, and 245/45R19. Match the Tire and Loading Information label and the inflation table in Specifications.",
        "oil": "2.0 GDI: about 4.23 US qt (4.0 L), SAE 5W-20 / API latest (ILSAC latest). 2.4 GDI: about 5.07 US qt (4.8 L), same viscosity family. Use the engine row that matches the vehicle.",
        "coolant": "Ethylene glycol based coolant as printed in Recommended lubricants and capacities. Cooling system volume is listed by engine in that table.",
    },
    "hyundai-elantra-2020": {
        "tire": "Printed sizes include 195/65R15, 205/55R16, 225/45R17, and 225/40R18. Match the Tire and Loading Information label.",
        "oil": "SAE 5W-20 or SAE 5W-30 meeting ILSAC / ACEA as printed for the engine. Capacity is in Recommended lubricants and capacities.",
        "coolant": "Ethylene glycol based coolant as printed in Recommended lubricants and capacities.",
    },
    "hyundai-elantra-2022": {
        "oil": "SAE 0W-20 meeting API SN and ILSAC GF-6 (or the latest printed API/ILSAC line). Capacity is in Recommended lubricants and capacities.",
        "coolant": "Phosphate-based ethylene glycol coolant as printed for the cooling system. Do not mix coolant chemistries the book warns against.",
    },
    "hyundai-elantra-2023": {
        "oil": "0W-20 meeting API SN and ILSAC GF-6 (or the latest printed API/ILSAC line). Capacity is in Recommended lubricants and capacities.",
        "coolant": "Phosphate-based ethylene glycol coolant as printed for the cooling system.",
    },
    "hyundai-santa-fe-2020": {
        "tire": "Printed sizes include 235/65R17, 235/60R18, 235/55R19, and a spare size 165/90R17. Match the Tire and Loading Information label.",
        "oil": "SAE 5W-20 / SAE 5W-30 meeting ILSAC as printed for the engine. Capacity is in Recommended lubricants and capacities.",
        "coolant": "Ethylene glycol based coolant as printed in Recommended lubricants and capacities.",
    },
    "hyundai-santa-fe-2022": {
        "oil": "0W-20 meeting API SN and ILSAC as printed. Capacity is in Recommended lubricants and capacities.",
        "coolant": "Coolant type and capacity are printed in Recommended lubricants and capacities.",
    },
    "hyundai-santa-fe-2023": {
        "oil": "SAE 0W-20 (SAE 0W-30 appears in related cold-temperature notes) meeting API SN and ILSAC as printed.",
        "coolant": "Phosphate-based ethylene glycol coolant as printed for the cooling system.",
    },

    # Nissan — capacities tables.
    "nissan-sentra-2020": {
        "oil": "Genuine NISSAN motor oil as printed in Recommended fluids/lubricants and capacities. Viscosity and drain-and-refill volume are in that table; match the engine row.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-sentra-2021": {
        "oil": "Genuine NISSAN Motor Oil 0W-20 (or equivalent) is recommended. With oil filter change, about 4.1 L (4-3/8 qt US) appears in the capacities table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-sentra-2022": {
        "oil": "Genuine NISSAN Motor Oil 0W-20 (or equivalent) meeting GF-6. With oil filter change, about 4.1 L appears in the capacities table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-sentra-2023": {
        "oil": "Genuine NISSAN Motor Oil 0W-20 (or equivalent) meeting GF-6. With oil filter change, about 4.1 L appears in the capacities table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-sentra-2024": {
        "oil": "Genuine NISSAN Motor Oil 0W-20 SP (or equivalent) is recommended. With oil filter change: 4.1 L (4-3/8 qt US / 3-5/8 qt Imperial).",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-sentra-2025": {
        "oil": "Genuine NISSAN motor oil as printed in Recommended fluids/lubricants and capacities. Viscosity and drain-and-refill volume are in that table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-altima-2018": {
        "oil": "0W-20 as printed for the engines covered in Recommended fluids/lubricants and capacities. Capacity is in that table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-altima-2019": {
        "oil": "0W-20 is the primary viscosity printed (5W-30 appears in related notes). Capacity is in Recommended fluids/lubricants and capacities.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-altima-2020": {
        "oil": "0W-20 is the primary viscosity printed (5W-30 appears in related notes). Capacity is in Recommended fluids/lubricants and capacities.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-altima-2021": {
        "oil": "0W-20 is the primary viscosity printed (5W-30 appears in related notes). Capacity is in Recommended fluids/lubricants and capacities.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-altima-2022": {
        "oil": "0W-20 meeting GF-6 is the primary viscosity printed (5W-30 appears in related notes). Capacity is in Recommended fluids/lubricants and capacities.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-altima-2023": {
        "oil": "0W-20 meeting GF-6 is the primary viscosity printed (5W-30 appears in related notes). Capacity is in Recommended fluids/lubricants and capacities.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-altima-2024": {
        "oil": "0W-20 meeting GF-6 is the primary viscosity printed (5W-30 appears in related notes). Capacity is in Recommended fluids/lubricants and capacities.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-altima-2025": {
        "oil": "Genuine NISSAN motor oil as printed in Recommended fluids/lubricants and capacities. Viscosity and capacity are in that table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-rogue-2019": {
        "oil": "Genuine NISSAN motor oil as printed in Recommended fluids/lubricants and capacities. Viscosity and capacity are in that table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-rogue-2020": {
        "oil": "Genuine NISSAN motor oil as printed in Recommended fluids/lubricants and capacities. Viscosity and capacity are in that table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-rogue-2021": {
        "oil": "Genuine NISSAN motor oil as printed in Recommended fluids/lubricants and capacities. Viscosity and capacity are in that table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-rogue-2022": {
        "oil": "Genuine NISSAN motor oil as printed in Recommended fluids/lubricants and capacities. Viscosity and capacity are in that table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-rogue-2023": {
        "oil": "Genuine NISSAN motor oil as printed in Recommended fluids/lubricants and capacities. Viscosity and capacity are in that table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-rogue-2024": {
        "oil": "Genuine NISSAN motor oil as printed in Recommended fluids/lubricants and capacities. Viscosity and capacity are in that table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },
    "nissan-rogue-2025": {
        "oil": "Genuine NISSAN motor oil as printed in Recommended fluids/lubricants and capacities. Viscosity and capacity are in that table.",
        "coolant": "Genuine NISSAN Engine Coolant or equivalent as printed in Recommended fluids/lubricants and capacities.",
    },

    # Mazda CX-5
    "mazda-cx-5-2019": {
        "tire": "Printed sizes include P225/65R17 100H and P225/55R19 99V. Match the Tire and Loading Information label.",
        "oil": "Engine oil viscosity and capacity are printed in Specifications. Use the grade shown for the ambient temperature range in that book.",
        "coolant": "FL22 or equivalent as printed in Specifications for the cooling system.",
    },
    "mazda-cx-5-2020": {
        "tire": "Printed sizes include P225/65R17 100H and P225/55R19 99V. Match the Tire and Loading Information label.",
        "oil": "Engine oil viscosity and capacity are printed in Specifications. Use the grade shown for the ambient temperature range in that book.",
        "coolant": "FL22 or equivalent as printed in Specifications for the cooling system.",
    },
    "mazda-cx-5-2021": {
        "tire": "Printed sizes include P225/65R17 100H and P225/55R19 99V. Match the Tire and Loading Information label.",
        "oil": "Engine oil viscosity and capacity are printed in Specifications. Use the grade shown for the ambient temperature range in that book.",
        "coolant": "FL22 or equivalent as printed in Specifications for the cooling system.",
    },
    "mazda-cx-5-2022": {
        "tire": "Printed sizes include P225/65R17 100H and P225/55R19 99V. Match the Tire and Loading Information label.",
        "oil": "Engine oil viscosity and capacity are printed in Specifications. Use the grade shown for the ambient temperature range in that book.",
        "coolant": "FL22 or equivalent as printed in Specifications for the cooling system.",
    },

    # Stellantis
    "jeep-wrangler-2020": {
        "oil": "Viscosity grades printed include 0W-20, 5W-20, and 0W-30 meeting API SN (or the API line printed for that engine). Use the engine oil chart for the engine on the vehicle. Capacity is in Fluids, Lubricants, and Genuine Parts.",
        "coolant": "Mopar Antifreeze/Coolant OAT (Organic Additive Technology) meeting MS.90032, or equivalent, as printed.",
    },
    "jeep-wrangler-2024": {
        "oil": "2.0L engine: Mopar API SP/GF-6A certified SAE 5W-30 full synthetic meeting MS-13340 (or equivalent full synthetic 5W-30 API SP with the API donut). Other engines have their own rows; match the engine. Capacity is in Fluids, Lubricants, and Genuine Parts.",
        "coolant": "Mopar Antifreeze/Coolant 10 Year/150,000 Mile Formula OAT meeting MS.90032, or equivalent, as printed for engine coolant.",
    },
    "jeep-wrangler-2026": {
        "oil": "API SP/GF-6A SAE 5W-30 full synthetic is printed for the engines covered in the oil chart we read. Match the engine row. Capacity is in Fluids, Lubricants, and Genuine Parts.",
        "coolant": "Mopar Antifreeze/Coolant OAT meeting MS.90032, or equivalent, as printed.",
    },
    "jeep-cherokee-2023": {
        "oil": "API SP/GF-6 SAE 5W-30 is printed for the engines covered in the oil chart. Capacity is in Fluids, Lubricants, and Genuine Parts.",
        "coolant": "Mopar Antifreeze/Coolant OAT, or equivalent, as printed for engine coolant.",
    },
    "jeep-grand-cherokee-2025": {
        "oil": "API SP/GF-6 SAE 5W-30 and SAE 0W-20 rows are printed by engine. Match the engine. Capacity is in Fluids, Lubricants, and Genuine Parts.",
        "coolant": "Mopar Antifreeze/Coolant OAT, or equivalent, as printed for engine coolant.",
    },
    "ram-1500-2020": {
        "oil": "SAE 0W-20 and SAE 5W-20 rows are printed by engine. Match the engine oil chart. Capacity is in Fluids, Lubricants, and Genuine Parts.",
        "coolant": "Mopar Antifreeze/Coolant OAT meeting the Material Standard printed in Fluids, Lubricants, and Genuine Parts.",
    },
    "ram-1500-2023": {
        "oil": "Engine oil viscosity and capacity are printed by engine in Fluids, Lubricants, and Genuine Parts. Match the engine on the truck.",
        "coolant": "Mopar Antifreeze/Coolant OAT, or equivalent, as printed for engine coolant.",
    },
    "ram-1500-2026": {
        "oil": "SAE 0W-20 is printed for the engines covered in the oil chart we read (SAE 0W-40 appears in related notes). Match the engine row. Capacity is in Fluids, Lubricants, and Genuine Parts.",
        "coolant": "Mopar Antifreeze/Coolant OAT, or equivalent, as printed for engine coolant.",
    },
    "dodge-durango-2023": {
        "oil": "Engine oil viscosity and capacity are printed by engine in Fluids, Lubricants, and Genuine Parts. Match the engine on the vehicle.",
        "coolant": "Mopar Antifreeze/Coolant OAT, or equivalent, as printed for engine coolant.",
    },
}


def query_make(make):
    return MAKE_QUERY.get(make, make)


def attach_specs(vehicles, key_fn):
    """Copy verified specs onto each vehicle dict in place."""
    for v in vehicles:
        spec = SPECS.get(key_fn(v))
        if spec:
            v["specs"] = dict(spec)
