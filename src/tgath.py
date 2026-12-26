# every gathering game (first level of each island): tapped, dragged along the finger, left alone, hammered at random, and pressed long by a finger that wobbles; each must end in the kitchen of the same level.   tgath.py [L|P|LP] [levels]
import json,os,random,socket,subprocess,sys,time
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get('PORT','8123'));which=sys.argv[1] if len(sys.argv)>1 else 'LP';LV=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else list(range(0,100,5));HOW=os.environ.get('HOW','tap,drag,alone,wild,slow').split(',');bad=[];random.seed(7)
s=open('game/index.html').read();k="const hot=window.claude";assert k in s;open('game/_tg.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
def ok(n,v,x=''):
    if not v:bad.append(n)
    print(' ','ok ' if v else 'NO ',n,x,flush=True)
with sync_playwright() as p:
    for o in which:
        w,h=(1133,724) if o=='L' else (744,1113);b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);g=b.new_context(viewport=dict(width=w,height=h)).new_page();E=[];g.on('pageerror',lambda x:E.append(str(x)[:300]))
        g.goto(f'http://localhost:{PORT}/_tg.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q);g.mouse.click(3,h-3)
        ev("(()=>{done=100;window.GO=[];const g0=go;go=(s,a)=>{window.GO.push([s,a]);if(D)D.gone=1};SPD=1;return 0})()")      # the next scene is only written down
        for lv in LV:
            k=ev(f"GATH[{lv}]");T={}
            for how in HOW:
                ev(f"(()=>{{tr=null;speakQ=[];window.GO=[];window.GT=0;delete TAU['g_{k}'];enter('gather',{lv});SPD=1;return 0}})()");t0=time.time()
                while not ev(f"worldReady('gather',{lv})") and time.time()-t0<20:g.wait_for_timeout(60)
                a=ev("T");ev("(()=>{SPD=%d;return 0})()"%(3 if how in('drag','slow') else 6));d=0;lim=150 if how=='alone' else 110 if how=='slow' else 90
                while not ev("window.GO.length") and ev("T")-a<lim and not E:
                    q=json.loads(ev("(()=>{const h=hint();if(!h||D.st!=='go')return 'null';const r=[[h.x,h.y]];if(h.path)for(let i=0;i<=10;i++)r.push(h.path(i/10));return JSON.stringify(r)})()"))
                    if how=='alone' or not q:g.wait_for_timeout(80);continue
                    c=lambda z:[min(w-4,max(4,z[0]+random.uniform(-14,14))),min(h-4,max(4,z[1]+random.uniform(-14,14)))]
                    if how=='slow':
                        x,y=c(q[0]);g.mouse.move(x,y);g.mouse.down()
                        for _ in range(3):g.wait_for_timeout(83);g.mouse.move(x+random.uniform(-9,9),y+random.uniform(-9,9))
                        g.mouse.up();g.wait_for_timeout(110);continue
                    if how=='wild' and d<25:q=[[random.uniform(200,w-4),random.uniform(90,h-4)] for _ in range(random.choice((1,1,4)))];d+=1
                    if how=='tap' or len(q)==1:g.mouse.move(*c(q[0]));g.mouse.down();g.wait_for_timeout(30);g.mouse.up();g.wait_for_timeout(70)
                    else:
                        g.mouse.move(*c(q[0]));g.mouse.down()
                        for z in q[1:]:g.mouse.move(*c(z));g.wait_for_timeout(12)
                        g.mouse.up();g.wait_for_timeout(60)
                T[how]=ev("T")-a;r=json.loads(ev("JSON.stringify([window.GO,D.n,D.N,D.st])"));
                if not(r[0] and r[0][0]==['make',lv] and r[1]>=r[2]):ok(f'{o} level {lv} {k} {how}',False,r)
                if E:break
            ok(f'{o} level {lv:2} {k}',not E,' '.join(f'{x} {y:.0f}s' for x,y in T.items())+(' '+E[0] if E else ''))
            if E:break
        m=json.loads(ev("JSON.stringify(Object.keys(window.__todo||{}))"));ok(f'{o} every line and word is recorded',not m,m);b.close()
os.remove('game/_tg.html');print('PASS' if not bad else 'FAIL '+str(bad));sys.exit(1 if bad else 0)
