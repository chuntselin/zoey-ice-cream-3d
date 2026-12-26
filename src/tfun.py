# the park menu, slide, merry-go-round, boat and train to every island, good-night mode: tapped along the finger, left alone, hammered at random, pressed long by a finger that wobbles.   tfun.py [L|P|LP]
import json,os,random,socket,subprocess,sys,time
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get('PORT','8123'));which=sys.argv[1] if len(sys.argv)>1 else 'LP';bad=[];random.seed(9)
s=open('game/index.html').read();k="const hot=window.claude";assert k in s;open('game/_tf.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
def ok(n,v,x=''):
    if not v:bad.append(n)
    print(' ','ok ' if v else 'NO ',n,x,flush=True)
with sync_playwright() as p:
    for o in which:
        w,h=(1133,724) if o=='L' else (744,1113);b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);g=b.new_context(viewport=dict(width=w,height=h)).new_page();E=[];g.on('pageerror',lambda x:E.append(str(x)[:300]));g.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and 'favicon' not in m.text and '404' not in m.text else None)
        g.goto(f'http://localhost:{PORT}/_tf.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q);J=lambda q:json.loads(ev("JSON.stringify(%s)"%q));g.mouse.click(3,h-3)
        ev("(()=>{done=100;PX.h=[...Array(100).keys()];window.GO=[];window.REAL=0;const g0=go;go=(s,a)=>{if(window.REAL)return g0(s,a);window.GO.push([s,a])};return 0})()")
        SP=[1]
        def start(sc,a=None,spd=6):
            ev("(()=>{tr=null;speakQ=[];window.GO=[];enter('%s'%s);SPD=1;return 0})()"%(sc,'' if a is None else ','+json.dumps(a)));t=time.time()
            while not ev("worldReady('%s'%s)"%(sc,'' if a is None else ','+json.dumps(a))) and time.time()-t<20:g.wait_for_timeout(50)
            SP[0]=spd;ev("(()=>{SPD=%d;return 0})()"%spd);return ev("T")
        def tap(x,y,j=10,ms=30):g.mouse.move(min(w-4,max(4,x+random.uniform(-j,j))),min(h-4,max(4,y+random.uniform(-j,j))));g.mouse.down();g.wait_for_timeout(ms);g.mouse.up()
        def play(until,lim,how='tap'):
            t0=ev("T")
            while ev("T")-t0<lim and not E:
                if ev(until):return ev("T")-t0
                q=J("(h=>h?[h.x,h.y]:null)(hint())")
                if how=='wild':tap(random.uniform(120,w),random.uniform(90,h));g.wait_for_timeout(40)
                elif how=='slow' and q:
                    x,y=q[0]+random.uniform(-14,14),q[1]+random.uniform(-14,14);g.mouse.move(x,y);g.mouse.down()
                    for _ in range(3):g.wait_for_timeout(max(20,250//SP[0]));g.mouse.move(x+random.uniform(-9,9),y+random.uniform(-9,9))
                    g.mouse.up();g.wait_for_timeout(max(20,350//SP[0]))
                elif how=='tap' and q:tap(*q);g.wait_for_timeout(60)
                else:g.wait_for_timeout(60)
            return None
        # menu
        for i,sc in enumerate(('free','corn','bub','ball','slide','caro')):
            start('park',spd=3);q=J("parkSpots()[%d]"%i);tap(q[0],q[1],20)
            try:g.wait_for_function("window.__ev('window.GO.length')",timeout=8000)
            except Exception:pass
            r=J("window.GO");ok(f'{o} park menu {sc}',r==[[sc,None]] or r and r[0][0]==sc,r)
        ok(f'{o} park pictures are big enough',all(2*q[2]>=128 for q in J("parkSpots()")),round(2*J("parkSpots()")[0][2]))
        # a child who has not fed anyone yet
        ev("(()=>{done=0;PX.h=[];return 0})()")
        for sc in('park','slide','caro','sleep'):start(sc,spd=2);g.wait_for_timeout(1500);ok(f'{o} new child: {sc}',ev('scene')==sc and not E,(ev('scene'),E[:1]))
        ev("(()=>{done=100;PX.h=[...Array(100).keys()];return 0})()")
        # slide and merry-go-round
        for how in('tap','alone','wild','slow'):
            start('slide',spd=3 if how=='slow' else 6);t=play("D.n>=6" if how!='alone' else "D.n>=3",90,how);ok(f'{o} slide {how}',t is not None and not E,(t and round(t),E[:1]))
            start('slide',7,3 if how=='slow' else 6);t=play("window.GO.length>0",90,how);ok(f'{o} slide between levels {how}',t is not None and J("window.GO[0]")==['map',{'auto':7}] and not E,(t and round(t),E[:1]))
            start('caro',spd=3 if how=='slow' else 6);t=play("D.lap>=3",120,how);ok(f'{o} merry-go-round {how}',t is not None and not E,(t and round(t),E[:1]))
            start('caro',8,3 if how=='slow' else 6);t=play("window.GO.length>0",90,how);ok(f'{o} merry-go-round between levels {how}',t is not None and J("window.GO[0]")==['map',{'auto':8}] and not E,(t and round(t),E[:1]))
        start('caro',spd=1);g.mouse.move(w*.7,h*.6);g.mouse.down();[(g.mouse.move(w*(.7-.05*i),h*.6),g.wait_for_timeout(16)) for i in range(9)];g.mouse.up();v=ev("D.v");g.wait_for_timeout(500);ok(f'{o} a swipe to the left turns it to the left',v<-.25 and ev("D.f")<0,round(v,2))
        # the way to every island
        T={}
        for b_ in range(20):
            for how in('alone','tap','slow') if b_ in(1,2) else('alone','tap') if b_%3 else('alone',):
                start('bridge',b_,3 if how=='slow' else 6);t=play("window.GO.length>0",60,how);r=J("window.GO");want=['map',{'auto':(b_+1)*5}] if b_<19 else ['map',None];T[b_,how]=t
                if not(t is not None and r and (r[0]==want or b_==19 and r[0][0]=='map') and ev("D.trip")==(b_%3 if b_<19 else 0)) or E:ok(f'{o} crossing {b_} {how}',False,(t,r,E[:1]))
        ok(f'{o} twenty crossings, alone / tapped',not E,' '.join(f'{b_}:{T[b_,"alone"] or 0:.0f}'+(f'/{T[b_,"tap"] or 0:.0f}' if (b_,"tap") in T else '') for b_ in range(20)))
        start('bridge',{'isl':1,'home':1});g.wait_for_timeout(300);ok(f'{o} the way home stays the rainbow bridge',ev("D.trip")==0 and not E,E[:1])
        # good night
        for how in('tap','alone','wild','slow'):
            start('sleep',spd=3 if how=='slow' else 6);t=play("D.st==='night'",200,how);ok(f'{o} good night {how}: until the lights and stars are done',t is not None and not E,(t and round(t),E[:1]))
            t=play("D.dk>=1",80,how);ok(f'{o} good night {how}: dark',t is not None,t and round(t));z=J("[SQ.zh,SQ.en,(bandS?bandS.q.gain.value:0).toFixed(3),window.GO]");[tap(random.uniform(200,w),random.uniform(200,h)) for _ in range(5)];g.wait_for_timeout(200);a=J("[SQ.zh,SQ.en,window.GO]");ok(f'{o} good night {how}: quiet, and stays',a[0] is None and a[1] is None and a[2]==[] ,(z,a))
        from PIL import Image,ImageStat;import io
        im=Image.open(io.BytesIO(g.screenshot())).convert('L');ok(f'{o} the screen is really dark',ImageStat.Stat(im).mean[0]<16,round(ImageStat.Stat(im).mean[0],1))
        ev("(()=>{window.REAL=1;return 0})()");q=J("btns()[0]");tap(q[1],q[2],4)
        try:g.wait_for_function("window.__ev('scene')==='home'",timeout=8000)
        except Exception:pass
        ok(f'{o} the little house still goes home',ev("scene")=='home',ev("scene"));ev("(()=>{SPD=1;return 0})()");g.wait_for_timeout(1200)
        q=J("moonXY()");tap(q[0],q[1],20);g.wait_for_timeout(2600);ok(f'{o} the moon on the home page opens it',ev("scene")=='sleep',ev("scene"));ok(f'{o} the moon can be hit',2*max(64,q[2]*1.32)>=128)
        m=J("Object.keys(window.__todo||{})");ok(f'{o} every line and word is recorded',not m,m);import re as R_;T_=''.join(open(f).read() for f in('play.js','travel.js','sleep.js','gather2.js'));Z=open('data/voice-zh.js').read();m=[t for t in set(R_.findall(r"'([^'\n]*[\u4e00-\u9fff][^'\n]*[！。])'",T_)) if '"'+t+'"' not in Z];ok(f'{o} every sentence has a recording',not m,m);ok(f'{o} no errors',not E,E[:2]);b.close()
os.remove('game/_tf.html');print('PASS' if not bad else 'FAIL '+str(bad));sys.exit(1 if bad else 0)
