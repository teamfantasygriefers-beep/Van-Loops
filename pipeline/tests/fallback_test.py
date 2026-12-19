import os
import threading, functools, http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Q,directory=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + "/artifact")); threading.Thread(target=srv.serve_forever,daemon=True).start()
B="http://127.0.0.1:%d/"%srv.server_address[1]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_context(service_workers='block').new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    def route(r):
        u = r.request.url
        if u.endswith('.glb'): return r.fulfill(status=415, body='not served')
        return r.continue_() if u.startswith(B) else r.abort()
    pg.route('**/*', route)
    pg.goto(B+'index.html'); pg.wait_for_timeout(1200)
    for base in ["transit","sprinter","promaster","suv"]:
      print(base, pg.evaluate("""async (base) => { const T = await VLRig._loadThree(); await VLRig._glb({ base, roof: "high" }); const g = VLRig._build3D(T, { base, roof: "high", color: "#2e5d8a" }); let tex = 0; g.traverse(o => { if (o.isMesh && o.material && o.material.map) tex++; }); return 'children ' + g.children.length + ', textured meshes ' + tex; }""", base))
    print('top image', len(pg.evaluate("async () => (await VLRig._top3D({ base: 'sprinter', roof: 'high', color: '#fff' })).length")) if False else pg.evaluate("async () => (await VLRig._top3D({ base: 'sprinter', roof: 'high', color: '#ffffff' })).length"))
    print('errors', errs[:3]); b.close()
