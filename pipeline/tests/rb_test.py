import os
os.makedirs('/tmp/rbt', exist_ok=True)
import sys, threading, functools, http.server, json
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8766), functools.partial(Q, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start()
W = int(sys.argv[1]) if len(sys.argv) > 1 else 1400
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': 1000})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:300]))
    pg.goto('http://127.0.0.1:8766/index.html#route'); pg.wait_for_timeout(2500)
    pg.evaluate("document.querySelector('[data-view=route]') && document.querySelector('[data-view=route]').click()"); pg.wait_for_timeout(3500)
    info = pg.evaluate("""() => { const m = document.getElementById('rbMap'); return { svg: !!m, nwd: m ? m.querySelectorAll('.nwd').length : 0, dots: m ? [...m.querySelectorAll('.nwd')].reduce((a, p) => a + (p.getAttribute('d').match(/M/g) || []).length, 0) : 0, cand: m ? m.querySelectorAll('.cand').length : 0, flags: m ? m.querySelectorAll('.flg').length : 0, summary: (document.querySelector('.rbf summary') || {}).innerText, top: document.querySelectorAll('.rbt').length, list: document.querySelectorAll('.rbc').length } }""")
    print('initial', json.dumps(info))
    pg.screenshot(path=f'/tmp/rbt/rb_{W}.png', full_page=False)
    # open the filter panel and turn off everything but national parks
    pg.evaluate("document.querySelector('.rbf').open = true"); pg.wait_for_timeout(200)
    pg.click('[data-rbfk="*"]'); pg.wait_for_timeout(600); pg.click('[data-rbfk="N"]'); pg.wait_for_timeout(1200)
    info2 = pg.evaluate("""() => { const m = document.getElementById('rbMap'); return { dots: m ? [...m.querySelectorAll('.nwd')].reduce((a, p) => a + (p.getAttribute('d').match(/M/g) || []).length, 0) : 0, cand: m.querySelectorAll('.cand').length, flags: m.querySelectorAll('.flg').length, summary: document.querySelector('.rbf summary').innerText, list: document.querySelectorAll('.rbc').length, rf: localStorage.getItem('vl_rbf') } }""")
    print('NP only', json.dumps(info2))
    pg.screenshot(path=f'/tmp/rbt/rb_np_{W}.png')
    # click a nationwide dot: find a dot's screen position
    pg.evaluate("document.getElementById('rbMap').scrollIntoView({block:'center'})"); pg.wait_for_timeout(400)
    pos = pg.evaluate("""() => { const m = document.getElementById('rbMap'), p = m.querySelector('.nwd'); if (!p) return null; const mt = /M([\\d.-]+) ([\\d.-]+)/.exec(p.getAttribute('d')); const pt = m.createSVGPoint(); pt.x = +mt[1]; pt.y = +mt[2]; const q = pt.matrixTransform(m.getScreenCTM()); return [q.x, q.y]; }""")
    print('dot at', pos)
    if pos:
        pg.mouse.click(pos[0], pos[1]); pg.wait_for_timeout(1500)
        print('panel', pg.evaluate("(() => { const b = document.getElementById('rbSel'); return b && !b.hidden ? b.innerText.slice(0, 200) : 'hidden'; })()"))
        pg.screenshot(path=f'/tmp/rbt/rb_sel_{W}.png')
        add = pg.query_selector('#rbSel [data-nwadd]')
        if add: add.click(); pg.wait_for_timeout(2000); print('after add: pins', pg.evaluate("document.querySelectorAll('#rbMap .pin').length"), 'msg', pg.evaluate("(document.querySelector('#vRoute .notice')||{}).innerText"))
    # reset filters for next run
    pg.evaluate("localStorage.removeItem('vl_rbf'); localStorage.removeItem('vl_route'); localStorage.removeItem('vl_rbx')")
    print('errors', errs[:5])
    b.close()
srv.shutdown()
