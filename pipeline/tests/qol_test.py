import os
os.makedirs('/tmp/rbt', exist_ok=True)
import sys, threading, http.server, json, functools, datetime
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8769), functools.partial(Q, directory=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))); threading.Thread(target=srv.serve_forever, daemon=True).start()
W = int(sys.argv[1]) if len(sys.argv) > 1 else 1400
PAGE = sys.argv[2] if len(sys.argv) > 2 else 'index.html'
d0 = (datetime.date.today() - datetime.timedelta(days=5)).isoformat(); d1 = (datetime.date.today() + datetime.timedelta(days=12)).isoformat()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': 1000})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:300]))
    pg.goto(f'http://127.0.0.1:8769/{PAGE}'); pg.wait_for_timeout(2000)
    pg.evaluate(f"localStorage.setItem('vl_itin_key', 'J'); localStorage.setItem('vl_dates', JSON.stringify({{from: '{d0}', to: '{d1}'}})); localStorage.removeItem('vl_booked'); localStorage.removeItem('vl_journal')")
    pg.goto(f'http://127.0.0.1:8769/{PAGE}'); pg.wait_for_timeout(2500)
    pg.click('[data-view=itin]'); pg.wait_for_timeout(1500)
    r = pg.evaluate("""() => { const v = document.getElementById('vItin'); return { plan: document.getElementById('itPlan').selectedOptions[0].text.slice(0, 40), rig: [...v.querySelectorAll('.rigw')].map(x => x.innerText.slice(0, 200)), bk: v.querySelectorAll('.itbk').length, jr: v.querySelectorAll('.itjr').length, cost: (v.querySelector('.itcost summary') || {}).innerText, brk: [...v.querySelectorAll('.itbrk')].slice(0, 2).map(x => x.innerText) } }""")
    print('itin', json.dumps(r, indent=0)[:1200])
    # book the first stop
    pg.evaluate("""() => { const d = document.querySelector('.itbk'); d.open = true; const c = d.querySelector('[data-f=on]'); c.checked = true; c.dispatchEvent(new Event('change', { bubbles: true })); const s = d.querySelector('[data-f=site]'); s.value = '42'; s.dispatchEvent(new Event('change', { bubbles: true })); const x = d.querySelector('[data-f=cancel]'); x.value = '2027-06-01'; x.dispatchEvent(new Event('change', { bubbles: true })); }""")
    pg.evaluate("""() => { const j = document.querySelector('.itjr'); j.open = true; const t = j.querySelector('textarea'); t.value = 'Great first day, the kid loved the beach.'; t.dispatchEvent(new Event('input', { bubbles: true })); j.querySelectorAll('.stars button')[3].click(); }""")
    pg.click('[data-view=pack]'); pg.wait_for_timeout(500); pg.click('[data-view=itin]'); pg.wait_for_timeout(800)
    print('booked summary', pg.evaluate("document.querySelector('.itbk summary').innerText"), '| journal', pg.evaluate("document.querySelector('.itjr summary').innerText"))
    pg.click('[data-itjcopy]'); pg.wait_for_timeout(500); print('jcopy msg', pg.evaluate("(document.querySelector('#vItin .tmsg')||{}).innerText.slice(0, 80)"))
    # home: Today card
    pg.evaluate("document.querySelector('.brand, .logo, [data-home], h1 a') && 0"); pg.goto(f'http://127.0.0.1:8769/{PAGE}#home'); pg.wait_for_timeout(2500)
    print('today', pg.evaluate("(() => { const c = document.querySelector('.tdy'); return c ? c.innerText.replace(/\\n+/g, ' | ').slice(0, 400) : 'none'; })()"))
    # trips leg card road limits (plan J leg 6)
    pg.evaluate("VL.pick(VL.D.plans.findIndex(p => p.key === 'J'), 6)"); pg.wait_for_timeout(1200)
    print('leg card', pg.evaluate("(() => { const w = [...document.querySelectorAll('.rigw')].map(x => x.innerText.slice(0, 120)); return w; })()"))
    # search
    pg.keyboard.press('Escape'); pg.evaluate("document.activeElement && document.activeElement.blur()"); pg.keyboard.press('/'); pg.wait_for_timeout(300); pg.keyboard.type('lamoille'); pg.wait_for_timeout(600)
    print('search', pg.evaluate("[...document.querySelectorAll('.vlsh')].slice(0, 5).map(x => x.innerText.replace(/\\n/g, ' · '))"))
    pg.screenshot(path=f'/tmp/rbt/qol_search_{W}.png')
    pg.keyboard.press('Escape')
    print('errors', errs[:5])
    pg.evaluate("localStorage.removeItem('vl_dates'); localStorage.removeItem('vl_booked'); localStorage.removeItem('vl_journal')")
    b.close()
srv.shutdown()
