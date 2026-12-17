#!/usr/bin/env python3
"""Photos of the best-site picks, from Recreation.gov's open data (RIDB).

Reads tools/best_sites.json ({facility id: [site numbers]}, written by the page build), lists each
facility's campsites through the RIDB API (key in the RIDB_API_KEY secret) and keeps, for every
best site, the address of its photo on Recreation.gov's image CDN. Writes data/site_photos.json:
  {"<facility>": {"<site>": {"u": "<image url>", "c": "<campsite id>"}}}
Only addresses are stored; the images themselves load from Recreation.gov when someone views a page.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://ridb.recreation.gov/api/v1"
UA = "Mozilla/5.0 (compatible; LoopsData/1.0; +https://teamfantasygriefers-beep.github.io/Van-Loops/)"
KEY = os.environ.get("RIDB_API_KEY", "").strip()
OUT = os.path.join(ROOT, "data", "site_photos.json")
PACE = 1.2            # seconds between API calls (RIDB allows about 50 a minute)


def norm_site(s):
    s = re.sub(r"\s+", "", str(s or "")).upper()
    s = re.sub(r"^SITE[:#.\-]?(?=[A-Z]{0,3}\d)", "", s)       # 'SITE:10' -> '10' (how some campgrounds name sites)
    return re.sub(r"(?<![0-9])0+(?=[0-9])", "", s)


last = [0.0]


def get(path, params=None):
    wait = PACE - (time.time() - last[0])
    if wait > 0:
        time.sleep(wait)
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    for i in range(4):
        last[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={"apikey": KEY, "accept": "application/json", "User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            print(f"  HTTP {e.code} {path}", flush=True)
            if e.code in (401, 403):
                raise SystemExit("RIDB refused the key (check the RIDB_API_KEY secret).")
        except Exception as e:
            print(f"  {type(e).__name__} {path}", flush=True)
        time.sleep(10 * (i + 1))
    return None


def pick(media):
    imgs = [m for m in media or [] if str(m.get("MediaType", "")).lower() == "image" and str(m.get("URL", "")).startswith("https://")]
    imgs.sort(key=lambda m: (not m.get("IsPrimary"), not m.get("IsPreview")))
    return imgs[0]["URL"] if imgs else None


def main():
    if not KEY:
        print("No RIDB_API_KEY secret; nothing to do.")
        return 0
    want = json.load(open(os.path.join(ROOT, "tools", "best_sites.json")))
    try:
        out = json.load(open(OUT))
    except (OSError, ValueError):
        out = {}
    found = calls = 0
    for fac, sites in sorted(want.items()):
        need = {norm_site(s) for s in sites}
        if not need:
            continue
        got, offset, listed, named, names = {}, 0, 0, 0, []
        while True:
            page = get(f"/facilities/{urllib.parse.quote(fac)}/campsites", {"limit": 50, "offset": offset, "full": "true"})
            calls += 1
            rows = (page or {}).get("RECDATA") or []
            for c in rows:
                n = norm_site(c.get("CampsiteName"))
                listed += 1
                if len(names) < 6:
                    names.append(n)
                if n not in need:
                    continue
                named += 1
                url = pick(c.get("ENTITYMEDIA"))
                if not url and c.get("CampsiteID"):
                    media = get(f"/campsites/{urllib.parse.quote(str(c['CampsiteID']))}/media", {"limit": 10})
                    calls += 1
                    url = pick((media or {}).get("RECDATA"))
                if url:
                    got[n] = {"u": url, "c": str(c.get("CampsiteID") or "")}
            total = int(((page or {}).get("METADATA") or {}).get("RESULTS", {}).get("TOTAL_COUNT") or 0)
            offset += 50
            if not rows or offset >= total or offset > 2000:
                break
        if got:
            out[fac] = got
        found += len(got)
        why = "" if got else (f" ({listed} sites listed, {named} matched by number, none with a photo)" if named else f" ({listed} sites listed, none matched; names look like {', '.join(names) or 'nothing'})")
        print(f"{fac}: {len(got)}/{len(need)} best sites with a photo{why}", flush=True)
    out = {k: out[k] for k in sorted(out) if k in want}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, separators=(",", ":"), sort_keys=True)
    print(f"Done: {found} photos for {len(out)} campgrounds, {calls} API calls.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
