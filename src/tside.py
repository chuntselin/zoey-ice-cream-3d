# the first game and this one at the same address: neither may see, change or remove anything of the other. usage: tside.py [docs of the first game]
import http.server,threading,functools,os,sys,time,json,shutil,subprocess
from playwright.sync_api import sync_playwright
R='/tmp/pg2';OLD=sys.argv[1] if len(sys.argv)>1 else '/tmp/old_game';bad=[]
def ok(n,v,x=''):
    print(' ','ok ' if v else 'NO ',n,x,flush=True)
    if not v:bad.append(n)
shutil.rmtree(R,ignore_errors=True);shutil.rmtree('/tmp/prof_side',ignore_errors=True);os.makedirs(R);shutil.copytree(OLD,R+'/zoey-ice-cream');subprocess.run([sys.executable,'web.py',R+'/zoey-ice-cream-3d'],check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def end_headers(s):s.send_header('Cache-Control','max-age=0');super().end_headers()
open(R+'/plain.txt','w').write('x')
v=http.server.ThreadingHTTPServer(('localhost',8156),functools.partial(H,directory=R));threading.Thread(target=v.serve_forever,daemon=True).start()
A='http://localhost:8156/zoey-ice-cream/';B='http://localhost:8156/zoey-ice-cream-3d/'
KEYS="JSON.stringify(Object.fromEntries(Object.keys(localStorage).sort().filter(k=>k.startsWith(%r)).map(k=>[k,localStorage.getItem(k)])))"
with sync_playwright() as p:
    b=p.chromium.launch_persistent_context('/tmp/prof_side',viewport=dict(width=1024,height=768));e=[]
    def page(u):
        g=b.new_page();g.on('pageerror',lambda x:e.append(u[-16:]+str(x)[:160]));g.goto(u);g.wait_for_function('window.__g',timeout=60000);return g
    n=lambda g,c:g.evaluate("c=>caches.has(c).then(h=>h?caches.open(c).then(c=>c.keys()).then(k=>k.length):0)",c)
    def peek(k):      # read the browser's store from a page that runs neither game
        q=b.new_page();q.goto('http://localhost:8156/plain.txt');z=q.evaluate(KEYS%k);q.close();return z
    g=page(A);g.evaluate('(()=>{__g.done=12;__g.save()})()');g.wait_for_function('window.__vall',timeout=120000);time.sleep(5);c0=n(g,'zoey-site');g.close();time.sleep(.5);a0=peek('zoey.');ok('first game saved and cached',json.loads(json.loads(a0)['zoey.save'])['done']==12 and c0>20,c0)
    h=page(B);time.sleep(1);ok('this game starts with a copy of that progress',h.evaluate('__g.s.done')==12,h.evaluate('__g.s.done'));h.evaluate('(()=>{__g.done=15;__g.save()})()');h.wait_for_function('window.__vall',timeout=120000);c1=0;t0=time.time()
    while time.time()-t0<150 and c1<=h.evaluate('Object.keys(HV).length'):time.sleep(2);c1=n(h,'zoeyq-site')
    ok('this game has its own cache',c1>20,c1);ok('first game: progress untouched, letter by letter',peek('zoey.')==a0,[(k,json.loads(a0).get(k,'')[:150],json.loads(peek('zoey.')).get(k,'')[:150]) for k in json.loads(peek('zoey.')) if json.loads(a0).get(k)!=json.loads(peek('zoey.')).get(k)]);ok('first game: cache untouched',n(h,'zoey-site')==c0,n(h,'zoey-site'))
    ck=h.evaluate('document.cookie');ok('own cookie name','zoeyq=' in ck and ' zoey=' not in ' '+ck,ck[:40]);h.close();time.sleep(.5);b1=peek('zoeyq.')
    g=page(A);time.sleep(3);ok('first game again: still its own 12 levels',g.evaluate('__g.s.done')==12,g.evaluate('__g.s.done'));ok('first game is the old one',g.evaluate("!!window.ART&&!window.ZART"));g.evaluate('(()=>{__g.done=13;__g.save()})()');ok('this game: progress untouched',peek('zoeyq.')==b1);ok('this game: cache untouched',n(g,'zoeyq-site')==c1);g.close()
    v.shutdown();v.server_close();b.set_offline(True);h=page(B);ok('no network: this game opens, 15 levels',h.evaluate('__g.s.done')==15 and h.evaluate('!!window.ZART'));h.close();g=page(A);ok('no network: first game opens, 13 levels',g.evaluate('__g.s.done')==13 and g.evaluate('!!window.ART'));ok('no page error',not e,e[:2]);b.close()
print('PASS' if not bad else 'FAIL '+str(bad));sys.exit(bool(bad))
