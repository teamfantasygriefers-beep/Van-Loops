"""Smoke test for Loops: open each build, visit every leg of every trip, open every tab, and fail on any page error.
Run: python tests/smoke.py [index.html artifact/index.html]"""
import sys, pathlib, threading, functools, http.server
from playwright.sync_api import sync_playwright

# Serve the repo over HTTP so split-off data files (data/more-*.json, data/photos-*.js) load like on GitHub Pages
ROOT = pathlib.Path(__file__).resolve().parent.parent
class _Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(_Q, directory=str(ROOT)))
srv.handle_error = lambda *a: None  # missing artifact photo sprites, closed connections
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = "http://127.0.0.1:%d/" % srv.server_address[1]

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
            pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith(BASE) else r.abort())  # no outside network in CI
            pg.goto(BASE + pathlib.Path(f).as_posix()); pg.wait_for_timeout(1500)
            if pg.evaluate("() => !!(VL.D && VL.D.MORE)"):
                pg.wait_for_function("() => VL.D.moreReady === true", timeout=20000)
            n = pg.evaluate("""() => { let n = 0; for (let i = 0; i < VL.D.plans.length; i++) for (let j = 0; j < VL.D.plans[i].legs.length; j++) {
                VL.pick(i, j); n++; for (const t of %s) document.querySelector('[data-tab=' + t + ']')?.click(); } return n }""" % TABS)
            print(f"{f} @{w}px: {n} legs, {len(errs)} errors")
            for e in errs[:5]: print("   ", e)
            bad += bool(errs) or n < 100
            pg.close()
    b.close()
sys.exit(1 if bad else 0)
