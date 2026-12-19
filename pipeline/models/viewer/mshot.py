import threading, functools, http.server, base64, sys, json, io, os
from playwright.sync_api import sync_playwright
from PIL import Image
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Q,directory=os.path.dirname(os.path.abspath(__file__)))); threading.Thread(target=srv.serve_forever,daemon=True).start()
B="http://127.0.0.1:%d/"%srv.server_address[1]
jobs=json.loads(sys.argv[1]); out=sys.argv[2]; cols=int(sys.argv[3]) if len(sys.argv)>3 else 2
ims=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':900,'height':560}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)[:300])); pg.on('console', lambda m: m.type=='error' and errs.append(m.text[:300]))
    pg.goto(B+'index.html'); pg.wait_for_function('window.ready', timeout=20000)
    for j in jobs:
        u=pg.evaluate('o => window.render(o)', j); ims.append(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'))
    b.close()
if errs: print('errors', errs[:3])
w,h=ims[0].size; w2,h2=w*2//3,h*2//3; rows=(len(ims)+cols-1)//cols
s=Image.new('RGB',(w2*cols,h2*rows),'white')
for i,im in enumerate(ims): s.paste(im.resize((w2,h2)),((i%cols)*w2,(i//cols)*h2))
s.save(out); print('saved', out, s.size)
