import os
import threading, http.server, functools, json
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8768), functools.partial(Q, directory=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.goto('http://127.0.0.1:8768/index.html'); pg.wait_for_timeout(2500)
    pg.click('[data-view=itin]'); pg.wait_for_timeout(1500)
    print(pg.evaluate("""() => { const sel = document.getElementById('itPlan'); return { plan: sel.options[sel.selectedIndex].text, days: [...document.querySelectorAll('#vItin .itday .itdh')].map(x => x.innerText.replace(/\\n/g, ' ').slice(0, 70)) }; }"""))
    b.close()
srv.shutdown()
