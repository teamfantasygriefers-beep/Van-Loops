"""Smoke test for Loops: open each build, visit every leg of every trip, open every tab, and fail on any page error.
Run: python tests/smoke.py [index.html artifact/index.html]"""
import sys, pathlib
from playwright.sync_api import sync_playwright

FILES = sys.argv[1:] or ["index.html", "artifact/index.html"]
TABS = ["plan", "todo", "history", "days"]
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for f in FILES:
        for w in (390, 1400):
            pg = b.new_page(viewport={"width": w, "height": 900})
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())  # no network in CI
            pg.goto(pathlib.Path(f).resolve().as_uri()); pg.wait_for_timeout(1500)
            n = pg.evaluate("""() => { let n = 0; for (let i = 0; i < VL.D.plans.length; i++) for (let j = 0; j < VL.D.plans[i].legs.length; j++) {
                VL.pick(i, j); n++; for (const t of %s) document.querySelector('[data-tab=' + t + ']')?.click(); } return n }""" % TABS)
            print(f"{f} @{w}px: {n} legs, {len(errs)} errors")
            for e in errs[:5]: print("   ", e)
            bad += bool(errs) or n < 100
            pg.close()
    b.close()
sys.exit(1 if bad else 0)
