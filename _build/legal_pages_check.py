#!/usr/bin/env python3
"""Legal-pages presence and consistency check for Which Car Fit."""
import os, re, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REQUIRED = [
    "privacy", "terms", "disclaimer", "copyright", "ad-disclosure",
    "contact", "about", "image-policy", "methodology",
]
issues = []
rows = []

def read(rel):
    p = os.path.join(ROOT, rel)
    return open(p, encoding="utf-8").read() if os.path.exists(p) else None

for slug in REQUIRED:
    rel = f"{slug}/index.html"
    h = read(rel)
    if not h:
        issues.append(f"missing:{rel}")
        rows.append({"page": f"/{slug}/", "status": "missing"})
        continue
    status = "ok"
    notes = []
    if "Joshua Israel Ventures LLC" not in h and slug in {"privacy", "terms", "disclaimer", "copyright", "ad-disclosure"}:
        issues.append(f"llc-missing:{rel}")
        notes.append("LLC operator line missing")
        status = "issue"
    if 'id="cookie-settings"' not in h or "Cookie settings" not in h:
        issues.append(f"cookie-settings:{rel}")
        notes.append("Cookie settings link missing")
        status = "issue"
    if 'id="consent-accept"' not in h or 'id="consent-reject"' not in h:
        issues.append(f"consent-buttons:{rel}")
        notes.append("Accept/Reject missing")
        status = "issue"
    rows.append({"page": f"/{slug}/", "status": status, "notes": "; ".join(notes) or "present"})

# Policy consistency: privacy must not claim AdSense is loaded if adsbygoogle absent.
privacy = read("privacy/index.html") or ""
index = read("index.html") or ""
ads = read("ads.txt")
if "adsbygoogle" in index or 'name="google-adsense-account"' in index:
    issues.append("adsense-loaded-on-index")
if ads is not None and "pub-5681559774142917" in ads.strip():
    issues.append("ads-txt-still-lists-publisher")
if "AdSense account meta and script are present sitewide" in privacy:
    issues.append("privacy-stale-adsense-present-claim")
if "Third-party vendors, including Google, use cookies to serve ads" in privacy:
    issues.append("privacy-stale-active-ad-cookie-claim")
if "AdSense is detached" not in privacy:
    issues.append("privacy-missing-adsense-detached")
if "nhtsa.gov/recalls" not in (read("disclaimer/index.html") or ""):
    issues.append("disclaimer-missing-nhtsa-link")

# Link check for changed legal/fitment pages.
for rel in ["privacy/index.html", "ad-disclosure/index.html", "disclaimer/index.html",
            "fitment/index.html", "cars/toyota/rav4/2023/index.html", "index.html"]:
    h = read(rel) or ""
    for href in re.findall(r'href="(/[^"#?]*)"', h):
        target = os.path.join(ROOT, href.lstrip("/"))
        if not (os.path.isfile(target) or os.path.isfile(os.path.join(target, "index.html"))):
            issues.append(f"broken:{rel}:{href}")

out = {"pages": rows, "issues": issues}
print(json.dumps(out, indent=2))
open(os.path.join(ROOT, "_build", "legal_pages_check_results.json"), "w").write(json.dumps(out, indent=2))
sys.exit(1 if issues else 0)
