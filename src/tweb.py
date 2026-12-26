# the stand-alone site: first visit, home-screen mode, no network, update keeps the save and downloads only what changed. usage: tweb.py
import http.server,threading,functools,os,time,json,shutil,re
from playwright.sync_api import sync_playwright
R='/tmp/pg';hits=[];V=open('VERSION').read().strip();shutil.rmtree(R,ignore_errors=True);shutil.rmtree('/tmp/prof_web',ignore_errors=True);os.makedirs(R);os.system('python3 web.py '+R+'/zoey-ice-cream-3d')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):hits.append(s.path);super().do_GET()
    def end_headers(s):s.send_header('Cache-Control','max-age=0');super().end_headers()
def serve():
    v=http.server.ThreadingHTTPServer(('localhost',8155),functools.partial(H,directory=R));threading.Thread(target=v.serve_forever,daemon=True).start();return v
U='http://localhost:8155/zoey-ice-cream-3d/'
with sync_playwright() as p:
    srv=serve();b=p.chromium.launch_persistent_context('/tmp/prof_web',viewport=dict(width=1024,height=768),has_touch=True);g=b.new_page();e=[];g.on("pageerror",lambda x:e.append(str(x)[:160]))
    g.goto(U);g.wait_for_function("window.__g",timeout=30000);time.sleep(1);g.evaluate("(()=>{__g.done=12;__g.save()})()");g.wait_for_function("window.__vall",timeout=120000);cn=lambda:g.evaluate("caches.open('zoeyq-site').then(c=>c.keys()).then(k=>k.length)");n=0;t0=time.time()
    while time.time()-t0<150 and n<=g.evaluate('Object.keys(HV).length'):time.sleep(2);n=cn()      # everything is kept
    print('first visit: cached',n,'files, done',g.evaluate("__g.s.done"),e)
    srv.shutdown();srv.server_close();b.set_offline(True);g.reload();g.wait_for_function("window.__g",timeout=30000);g.wait_for_function("window.__vall",timeout=60000);print('no network: runs, done',g.evaluate("__g.s.done"),'speech files loaded',g.evaluate("!!window.__vall"),e)
    # new version: one speech file and the page change
    d=R+'/zoey-ice-cream-3d';s=open(d+'/v07.js').read()+'\n//x\n';open(d+'/v07.js','w').write(s);import hashlib;h=hashlib.sha256(s.encode()).hexdigest()[:10]
    for f in('index.html','sw.js'):
        t=open(d+'/'+f).read();o=re.search(r'"v07.js":"(\w+)"',t)[1];t=t.replace(o,h).replace('const VER=%s'%V,'const VER=%d'%(int(V)+1)).replace('// version %s'%V,'// version %d'%(int(V)+1));open(d+'/'+f,'w').write(t)
    srv=serve();b.set_offline(False);hits.clear();g.reload();g.wait_for_function("window.__g",timeout=30000);g.wait_for_function("window.__vall",timeout=60000);time.sleep(5)
    print('after an update: done',g.evaluate("__g.s.done"),'ver in save',g.evaluate("(__g.save(),JSON.parse(localStorage.getItem('zoeyq.save')).ver)"),'backup of',g.evaluate("JSON.parse(localStorage.getItem('zoeyq.b0')).ver"),'\n  downloaded',sorted({x.split('/')[-1][:24] for x in hits}),e)
    # the changed file has to be kept as well, already on this first visit
    m=g.evaluate("HV['v07.js']");t0=time.time();has=lambda:g.evaluate("m=>caches.open('zoeyq-site').then(c=>c.match('v07.js?'+m)).then(r=>!!r)",m)
    while time.time()-t0<60 and not(has() and cn()>g.evaluate('Object.keys(HV).length')):time.sleep(2)
    print('  kept again',cn(),'files, the new one too:',has());assert has() and cn()>g.evaluate('Object.keys(HV).length')
    g.goto(U+'?s=x');g.wait_for_function("window.__g");print('bad transfer link: done',g.evaluate("__g.s.done"),e);b.close()
