import os
os.makedirs('/tmp/rbt', exist_ok=True)
import sys, threading, http.server, json, functools
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8767), functools.partial(Q, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start()
W = int(sys.argv[1]) if len(sys.argv) > 1 else 1400
PAGE = sys.argv[2] if len(sys.argv) > 2 else 'index.html'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': 1000})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:300]))
    pg.goto(f'http://127.0.0.1:8767/{PAGE}'); pg.wait_for_timeout(2500)
    pg.evaluate("localStorage.removeItem('vl_kit'); localStorage.removeItem('vl_pack'); localStorage.setItem('vl_itin_key', 'Z')")
    pg.goto(f'http://127.0.0.1:8767/{PAGE}#pack'); pg.wait_for_timeout(3000)
    pg.evaluate("document.querySelector('[data-view=pack]') && document.querySelector('[data-view=pack]').click()"); pg.wait_for_timeout(1500)
    print('early errors', errs[:3]); print('draw', pg.evaluate("(() => { try { window.VLDrawPack(); return 'ok'; } catch (e) { return String(e.stack).slice(0, 600); } })()"))
    print('tab', pg.evaluate("(() => { const v = document.getElementById('vPack'); return v && !v.hidden ? v.querySelector('h2').innerText : 'hidden'; })()"))
    pg.click('[data-kitpre="galley"]'); pg.wait_for_timeout(600)
    info = lambda: pg.evaluate("""() => { const v = document.getElementById('vPack'); return { buy: [...v.querySelectorAll('.pkbuy li')].map(l => l.innerText.slice(0, 120)), runs: [...v.querySelectorAll('.pkrun .pkrh')].map(x => x.innerText.slice(0, 90)), auto: (v.querySelector('[data-pkauto]') || {}).innerText, items: v.querySelectorAll('.pkshop .pki').length, groups: [...v.querySelectorAll('.pkcol h4')].map(h => h.innerText), wx: [...v.querySelectorAll('.pkw')].map(w => w.innerText.replace(/\\n/g, ' ').slice(0, 60)).slice(0, 3) } }""")
    print('after preset', json.dumps(info(), indent=0)[:1500])
    if pg.query_selector('[data-pkauto]'): pg.click('[data-pkauto]'); pg.wait_for_timeout(800)
    i2 = info(); print('after auto: runs', i2['runs'], 'shop items', i2['items'], 'msg', pg.evaluate("(document.querySelector('#vPack .tmsg')||{}).innerText"))
    print('run1 sample', pg.evaluate("[...document.querySelectorAll('#vPack .pkrun')[0].querySelectorAll('.pkshop .pki')].slice(0, 8).map(x => x.innerText.replace(/\\n/g, ' | '))"))
    # gear gap: untick the lighter and pick the cobbler for day 3 dinner
    pg.evaluate("""() => { const c = document.querySelector('[data-kit=lighter]'); c.checked = false; c.dispatchEvent(new Event('change', { bubbles: true })); }"""); pg.wait_for_timeout(500)
    pg.evaluate("""() => { const s = [...document.querySelectorAll('.pkrec')].find(x => x.dataset.m === 'd' && [...x.options].some(o => o.value === 'cobbler')); if (s) { s.value = 'cobbler'; s.dispatchEvent(new Event('change', { bubbles: true })); } }"""); pg.wait_for_timeout(600)
    print('buy after cobbler', info()['buy'])
    print('cobbler option text', pg.evaluate("[...document.querySelector('.pkrec').options].filter(o => /cobbler|kebab/i.test(o.text)).map(o => o.text)"))
    pg.screenshot(path=f'/tmp/rbt/pk_{W}.png', full_page=True)
    # itinerary picker marks
    pg.click('[data-view=itin]'); pg.wait_for_timeout(1200)
    print('itin needs marks', pg.evaluate("[...document.querySelectorAll('#vItin .itmrec option')].filter(o => /needs/.test(o.text)).length"), 'pack link', bool(pg.query_selector('#vItin [data-pkgo2]')))
    print('errors', errs[:5])
    b.close()
srv.shutdown()
