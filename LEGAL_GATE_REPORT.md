# Legal gate report: whichcarfit.com (2027-01-01)

Branch: `legal-gate-2027-01` (draft PR only; do not merge or deploy from this sprint).
Operator: Joshua Israel Ventures LLC (Florida LLC), trade name Which Car Fit.
Overlapping open PRs at review time: **#15** (pending; tire/oil/coolant/bulb blocks), #14, #13, #12.

## Live vs repo

Live Cloudflare/GitHub Pages build is **ahead of `main` / this branch** on consent:

- Live loads `gtag/js` immediately; defaults grant `analytics_storage` outside EEA/UK/CH; banner says GA4 loads every visit.
- Live privacy text still claims GA4 loads only after Accept and that the script does not load (contradiction).
- Live AdSense remains detached (empty `ads.txt`, no `adsbygoogle` observed).
- Repo branch keeps conservative gating (Consent Mode denied + `type=text/plain` GA loader until Accept). **Live-only content; fix must be ported** when deploying this branch.

## Issue table

| domain | exact URL | observed issue | priority | current evidence (short quotes, file paths) | fix made | test results | unresolved requirement / owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| whichcarfit.com | `/cars/*/YEAR/` fitment+recall pages (e.g. https://whichcarfit.com/cars/ford/f-150/2022/, https://whichcarfit.com/cars/toyota/rav4/2023/) | Recall/fitment outputs needed stronger VIN/trim verification, official NHTSA warnings, no-guarantee-of-fit, fail-closed when trim unknown | P0 | Pre-fix confirm text was soft (“Confirm every part… guide, not a repair instruction”); trim multi-package rows lacked fail-closed note; park-it flag was a short sentence only. `_build/build.py` `vehicle_page` / `problems_block`. | Added `verify-box` on year + fitment pages; VIN/trim + nhtsa.gov/recalls language; fail-closed notes on ambiguous/unprinted rows; stronger official park-it warning copy; footer/disclaimer/methodology/terms updates. | Build + `check.py` 0 issues; legal_gate 0 HOLD_REVIEW; sample F-150 2022 shows trim fail-closed notes | PR #15 oil/coolant/tire blocks not on this branch; must inherit same verify/fail-closed language before merge — **Joshua / next reviewer**. Car-seat checkers: **no finding** (feature absent). |
| whichcarfit.com | https://whichcarfit.com/privacy/ and live home consent | Contradictory ad/analytics consent wording vs actual behavior | P0 | Privacy claimed “AdSense account meta and script are present sitewide” and “ad storage denied until you accept” while ads are detached; also claimed GA only after Accept while **live** loads GA immediately. `privacy/index.html`, live HTML head, `ads.txt` empty. | Privacy/ad-disclosure rewritten to match branch behavior: AdSense detached; Accept = analytics only; ad signals stay denied; GPC via `navigator.globalPrivacyControl` = Reject; page_location stripped. `assets/consent.js` v3. Banner text aligned. | Consent Playwright local US/EEA-like: 0 tracking before Accept / after Reject; tracking only after Accept. Legal-pages check: 0 issues. | Live still preloads GA — **port required on deploy (Joshua)**. Google-certified CMP: **none** — unresolved for **Joshua** if personalized EEA ads ever enabled. Sec-GPC HTTP header alone not readable by static Pages JS — unresolved for **qualified engineer** if header-only GPC without `navigator.globalPrivacyControl` must be enforced at the edge. |
| whichcarfit.com | https://whichcarfit.com/ad-disclosure/ | Stale claim that AdSense head script/meta are present | P0 | “Pages include the Google AdSense head script and publisher meta…” while `check.py` forbids adsense meta/script and ads.txt is empty. | Ad-disclosure updated 1 Jan 2027: detached; Accept does not enable ads; publisher id reserved only. | Legal-pages check + link check pass | Re-enable path needs policy update first — **Joshua** |
| whichcarfit.com | Sitewide consent UI | Needed equal Accept/Reject, Cookie settings withdraw, conservative defaults | P0 | Banner already had Accept/Reject + Cookie settings; loader already `text/plain` on repo. Gaps: no GPC, no page_location strip, grant did not reaffirm ad denied. | `consent.js` grants analytics only; keeps ad_* denied; strips query/fragment from `page_location`; GPC auto-deny; focus Reject on reopen. | Local consent test pass; Accept/Reject/Cookie settings present | Cloudflare beacon still loads always (cookie-less; disclosed) — leave as necessary analytics unless counsel says otherwise — **counsel / Joshua** |
| whichcarfit.com | N/A car-seat / oil / coolant productized tools | Potential high-risk fitment categories named in brief | monitor | No car-seat checker in repo. Oil/coolant/tire **blocks are only in open PR #15**, not live/main. | Safety language on this branch already covers oil/coolant/tire/car-seat claims if/when shown; does not merge #15. | Inventory of fitment hubs: key/wiper/head/brake/turn only | #15 must adopt legal-gate wording — **Joshua**; counsel review of fluids/tires claims — **counsel** |
| whichcarfit.com | Legal pages inventory | Presence of privacy/terms/disclaimer/copyright/ad-disclosure/contact/about/image-policy/methodology | P1 | All present under `/…/` | No finding beyond privacy/ad-disclosure/disclaimer wording fixes above | `python3 _build/legal_pages_check.py` → issues `[]` | Monitored contact is personal Gmail — counsel review of retention/process — **counsel** |
| whichcarfit.com | Data/IP third-party copy (RCDB/CruiseMapper/F1 etc.) | Portfolio brief P0 data/IP | monitor | WhichCarFit sources are OEM manuals + NHTSA API; no RCDB/CruiseMapper/F1 imports found | `license-manifest.csv` recorded; no feature hold required for those named sources | Grep/inventory | Citation/fair-use scope for manual excerpts — **counsel** |
| whichcarfit.com | Images | AI illustrations + original mark | P1 | `image-policy/` labels AI photos; logos not used | Manifest rows for images; no destructive deletion | Image policy pages + captions | No third-party stock license files found (AI/original claims) — **Joshua** if any prompt/tool ToS proof needed |
| whichcarfit.com | Accessibility (WCAG 2.2 AA target) | Automated scan of home, privacy, year page, fitment | P1 | Year-page related thumbs had nameless image links | Added `aria-label` on `.next-thumb` links | axe-core: 0 violations on `/`, `/privacy/`, `/cars/toyota/rav4/2023/`, `/fitment/` | Automation ≠ conformance — **qualified a11y review** |
| whichcarfit.com | Affiliate / paid checkout | Sales/checkout risk | monitor | No checkout; ad-disclosure says no affiliate links | no finding | Policy + code scan | none for this sprint |
| whichcarfit.com | COPPA / child-directed | Animal-site portfolio item | monitor | Site is vehicle fitment for adults; privacy says not directed to children under 13 | no finding for child-directed games on this domain | Privacy children section present | none specific |

## Tests actually run

| test | command / method | result |
| --- | --- | --- |
| Build | `python3 _build/build.py` | LIVE build; 89 vehicles; 113 sitemap URLs |
| QA | `python3 _build/check.py` | `files 157 issues 0` |
| Legal gate keyword | `python3 _build/legal_gate.py check --no-queue` | `0 HOLD_REVIEW` |
| Legal pages + link check | `python3 _build/legal_pages_check.py` | `issues: []` (all required legal pages present; privacy AdSense claims consistent with detached ads) |
| Consent (Playwright) | `node _build/consent_test.mjs` vs local branch + live | Local US/EEA-like: 0 nonessential tracking before Accept / after Reject / after withdraw+Reject; GA requests only after Accept. Local GPC via `navigator.globalPrivacyControl`: auto-deny, 0 tracking. Live: GA requests on first load (live-ahead). Raw: `_build/consent_test_results.json` |
| Accessibility | `node _build/a11y_scan.mjs` (axe-core) | 0 violations on home, privacy, RAV4 2023, fitment after thumb aria-label fix. Raw: `_build/a11y_scan_results.json` |
| License manifest | `license-manifest.csv` | Written for images, NHTSA JSON, manual citations, analytics/ads IDs |

## Unresolved (owners)

1. **Joshua** — Deploy/port: live consent still preloads GA; privacy on live still contradictory until this branch ships.
2. **Joshua** — Do not merge overlapping PR #15 until its oil/coolant/tire blocks use this branch’s verify/fail-closed/VIN language.
3. **Joshua** — Google-certified CMP if personalized AdSense is enabled for EEA/UK/CH.
4. **Qualified engineer** — Enforce Sec-GPC HTTP header at the edge if required beyond `navigator.globalPrivacyControl` (static Pages cannot read the header in JS alone).
5. **Counsel** — Citation/rights for OEM manual excerpts; whether Cloudflare beacon should remain ungated; monitored-inbox retention.
6. **Qualified a11y review** — Manual WCAG 2.2 AA beyond axe.

This report does **not** claim zero risk or legal compliance.
