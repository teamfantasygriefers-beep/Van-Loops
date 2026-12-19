import os
import threading, functools, http.server, sys, json, base64
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Q,directory=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))); srv.handle_error=lambda *a:None; threading.Thread(target=srv.serve_forever,daemon=True).start()
B="http://127.0.0.1:%d/"%srv.server_address[1]
cfgs = json.loads(sys.argv[1]); out = sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_context(service_workers='block', viewport={'width': 900, 'height': 600}).new_page()
    errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith(B) else r.abort())
    pg.goto(B+'index.html'); pg.wait_for_timeout(1500)
    for i, cfg in enumerate(cfgs):
        r = pg.evaluate("""async ([c, yaw]) => { const T = await VLRig._loadThree(); await VLRig._glb(c.base); const host = document.createElement('div'); host.style.cssText = 'position:fixed;left:0;top:0;width:640px;height:400px;z-index:99999;background:#dfe7ea'; document.body.appendChild(host);
          const v = VLRig._makeViewer(T); host.appendChild(v.el); v.el.style.cssText = 'width:640px;height:400px;display:block'; await new Promise(r => setTimeout(r, 100)); v.set(c); v.view(yaw, .18); await new Promise(r => setTimeout(r, 400)); const u = v.snapshot(); v.dispose(); host.remove(); return u; }""", [cfg, cfg.get('_yaw', .62)])
        if r.startswith('data:image'):
            open(f'{out}_{i}.png', 'wb').write(base64.b64decode(r.split(',')[1])); print(i, cfg.get('base'), cfg.get('roof'), 'saved')
        else: print(i, r[:200])
    print('errors', errs[:3])
    b.close()
