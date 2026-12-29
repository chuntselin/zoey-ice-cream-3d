# every menu pressed by a small finger: about a second, wobbling by up to 9 points. a new menu belongs in here.   twob.py [L|P|LP]
import json,os,socket,subprocess,sys,time
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get('PORT','8123'));which=sys.argv[1] if len(sys.argv)>1 else 'LP';bad=[];k="const hot=window.claude";s=open('game/index.html').read();assert k in s;open('game/_wb.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    for o,w,h in(('L',1133,724),('P',744,1113)):
        if o not in which:continue
        c=b.new_context(viewport=dict(width=w,height=h),has_touch=True);g=c.new_page();E=[];g.on('pageerror',lambda x:E.append(str(x)[:200]));g.goto(f'http://localhost:{PORT}/_wb.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q);cd=c.new_cdp_session(g)
        def tp(k,x=0,y=0):cd.send('Input.dispatchTouchEvent',dict(type=k,touchPoints=[] if k=='touchEnd' else [dict(x=x,y=y,id=1)]))
        def wob(x,y):
            tp('touchStart',x,y)
            for i in range(18):tp('touchMove',x+(-1)**(i//3)*(9-i%3*3),y+(i%4-1.5)*5);time.sleep(.028)
            tp('touchEnd')
        def go(sc,a='undefined',pre='0'):
            ev("(()=>{done=60;PX=okPx({v:2,t:2,own:Object.fromEntries([...Array(12)].map((_,i)=>[i,[0,1,2]])),rd:{},h:LEVELS.map((l,i)=>i).slice(0,60),g:[0,1,2]});SV.cur=null;tr=null;speakQ=[];enter('%s',%s);%s;return 0})()"%(sc,a,pre))
            for _ in range(80):
                if ev(f"worldReady('{sc}',{a})"):break
                g.wait_for_timeout(80)
            g.wait_for_timeout(500)
        def ok(n,v,d=''):
            print(' ','ok ' if v else 'NO ',o,n,'' if v else d,flush=True)
            if not v:bad.append(o+' '+n)
        def till(q,t=7):
            t0=time.time()
            while time.time()-t0<t:
                if ev(q):return True
                g.wait_for_timeout(80)
            return False
        ev("(()=>{done=60;return 0})()");g.mouse.click(3,h-4);g.wait_for_timeout(300)
        for want,q in((('map','bridge'),'homeSpots()[0]'),(('castle','gala'),'homeSpots()[1]'),(('park',),'homeSpots()[2]'),(('clinic',),'(c=>[c.x,c.y-90*c.k])(clinXY())'),(('sleep',),'moonXY()')):
            go('home');x,y=ev(q)[:2];wob(x,y);till("scene!=='home'");ok('home '+want[0],ev("scene") in want,ev("scene"))
        for i,want in enumerate(('garden','closet','gala')):
            go('castle');x,y,r=ev("homeSpots()[%d].slice(0,3)"%i);wob(x,y);ok('castle '+want,till(f"scene==='{want}'"),ev("scene"))
        for i,want in enumerate(('free','corn','bub','ball','slide','caro')):
            go('park');x,y,r=ev("parkSpots()[%d].slice(0,3)"%i);wob(x,y);ok('park '+want,till(f"scene==='{want}'"),ev("scene"))
        for i,want in enumerate(('rain','mole','toss','track','worm','juice')):
            go('park',pre='D.wp=1');x,y,r=ev("park2Spots()[%d].slice(0,3)"%i);wob(x,y);ok('park 2 '+want,till(f"scene==='{want}'"),ev("scene"))
        for i,want in enumerate(ev('PARK3')):
            go('park',pre='D.wp=2');x,y,r=ev("park3Spots()[%d].slice(0,3)"%i);wob(x,y);ok('park 3 '+want,till(f"scene==='{want}'"),ev("scene"))
        for i,k in enumerate(ev('RCK')):go('race');x,y,z=ev("SCN.race.park()[%d]"%i);wob(x,y-60*z);ok('race car '+k,till("!!D&&D.st!=='pick'&&D.car==='%s'"%k),ev("D.st+' '+D.car"))
        go('park');x,y,r=ev("arrXY(0).slice(0,3)");wob(x,y);ok('park arrow',till("D.pg===1"));g.wait_for_timeout(500);x,y,r=ev("arrXY(1,1).slice(0,3)");wob(x,y);ok('park arrow to the third page',till("D.pg===2"));g.wait_for_timeout(500);x,y,r=ev("arrXY(2,-1).slice(0,3)");wob(x,y);ok('park arrow back',till("D.pg===1"))
        go('closet');q0=ev("JSON.stringify(PX.o)");A=ev("SCN.closet.geo().A.map(a=>[a[0],a[1],a[2],a[3]])");a=[z for z in A if z[0]=='d'][1];wob(a[2],a[3]);g.wait_for_timeout(300);ok('closet: a dress',ev("PX.o&&PX.o.d")==a[1],(a,ev("JSON.stringify(PX.o)")))
        x,y,r=ev("SCN.closet.arrow(1)");d0=ev("[D.b,D.h]");wob(x,y);g.wait_for_timeout(300);ok('closet: the arrow',ev("[D.b,D.h]")!=d0)
        go('garden','{b:2}');x,y,r=ev("SCN.garden.arrow(1)");wob(x,y);g.wait_for_timeout(300);ok('garden: the arrow',ev("D.b")==3,ev("D.b"))
        go('map');ev("(()=>{D.sc=NODE(21)[0]+100;return 0})()");g.wait_for_timeout(200);x,y=ev("mXY(...bonusAt(21))");wob(x,y);ok('map: a little stand answers',ev("!!D.bb&&D.bb.i===21&&scene==='map'"),ev("JSON.stringify(D.bb||0)"))
        go('map');x,y=ev("mXY(...NODE(D.cur))");wob(x+5,y+5);ok('map: a level',till("!!D.card||scene!=='map'",2))
        go('map');x,y=ev("btns()[0].slice(1,3)");wob(x,y);ok('home button',till("scene==='home'"),ev("scene"))
        if E:print(E[:2])
        c.close()
    b.close()
os.remove('game/_wb.html');print('PASS' if not bad else 'FAIL '+str(bad));sys.exit(1 if bad else 0)
