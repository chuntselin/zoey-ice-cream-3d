# the second page of the park: ice cream rain, moles, throwing booth, train track, caterpillar. every game is tapped along the finger, dragged along the finger, left alone, hammered at random, pressed long by a
# finger that wobbles, and (caterpillar) pinched with two fingers; also the menu with its two pages, a new player, and the visit between two levels.   the throwing booth is also flicked at random angles, played by touching the targets, and dragged the wrong way.   tbooth.py [L|P|LP] [rain,mole,toss,track,worm,menu]
import json,math,os,random,socket,subprocess,sys,time
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get('PORT','8123'));which=sys.argv[1] if len(sys.argv)>1 else 'LP';GM=(sys.argv[2] if len(sys.argv)>2 else 'menu,rain,mole,toss,track,worm').split(',');HOW=os.environ.get('HOW','tap,drag,slow,alone,wild,pinch,flick,target,side').split(',');bad=[];random.seed(5)
s=open('game/index.html').read();k="const hot=window.claude";assert k in s;fn='_tb%s.html'%which;open('game/'+fn,'w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    for o in which:
        w,h=(1133,724) if o=='L' else (744,1113);cx=b.new_context(viewport=dict(width=w,height=h),has_touch=True);g=cx.new_page();E=[];g.on('pageerror',lambda x:E.append(str(x)[:200]+' '+str(x.stack)[:240]))
        g.goto(f'http://localhost:{PORT}/{fn}');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);g.mouse.click(3,h-3);ev=lambda q:g.evaluate("q=>window.__ev(q)",q);cdp=cx.new_cdp_session(g)
        ev("(()=>{done=100;PX.h=[...Array(100).keys()];window.GO=[];const g0=go;go=(s,a)=>{window.GO.push([s,a&&a.auto!==undefined?a.auto:a]);if(!window.STAY)g0(s,a)};return 0})()")
        def ok(n,v,d=''):
            v=bool(v) and not E;print(' ','ok ' if v else 'NO ',o,n,d,E[:1] if E else '',flush=True)
            if not v:bad.append(o+' '+n)
            E.clear()
        ready=lambda sc:[g.wait_for_timeout(80) for _ in range(140) if not ev(f"worldReady('{sc}')")]
        hint=lambda:json.loads(ev("(()=>{const h=hint();if(!h||h.x===undefined)return'null';const P=[];if(h.path)for(let i=0;i<=12;i++)P.push(h.path(i/12));return JSON.stringify([h.x,h.y,P,h.two?[0,.25,.5,.75,1].map(q=>[h.path(q),h.two(q)]):0])})()"))
        def start(sc,nx='undefined',spd=3,dn=100):
            ev("(()=>{done=%d;SV.cur=null;tr=null;speakQ=[];window.GO=[];enter('%s',%s);SPD=1;return 0})()"%(dn,sc,nx));ready(sc);ev("(()=>{SPD=%d;return 0})()"%spd);return ev("T")
        def play(how,end,lim,spd=3):
            t0=ev("T");off=None;n=0
            while ev("T")-t0<lim and not E and not ev(end):
                if how=='alone':g.wait_for_timeout(200);continue
                if how=='wild':x,y=random.uniform(130,w),random.uniform(110,h);g.mouse.move(x,y);g.mouse.down();g.mouse.move(x+random.uniform(-90,90),y+random.uniform(-60,60),steps=2);g.mouse.up();g.wait_for_timeout(50);continue
                if how in('flick','side'):
                    # the throwing booth: a quick stroke upwards from any ball, up to 30 degrees off; or a drag to the side or down
                    c=json.loads(ev("(()=>{const G=SCN.toss.geo(),i=Math.floor(rnd()*5);return JSON.stringify([SCN.toss.bx(i),G.by])})()"));a=random.uniform(-.52,.52);r=random.uniform(110,240);dx,dy=(r*math.sin(a),-r*math.cos(a)) if how=='flick' else (random.uniform(-150,150),random.uniform(4,40))
                    x,y=c[0]+random.uniform(-26,26),c[1]+random.uniform(-26,26);g.mouse.move(x,y);g.mouse.down()
                    for i in range(1,5):g.mouse.move(x+dx*i/4,y+dy*i/4);g.wait_for_timeout(10)
                    g.mouse.up();g.wait_for_timeout(int(700/spd));continue
                if how=='target':
                    c=json.loads(ev("(()=>{const t=SCN.toss.live()[0];return JSON.stringify(t?SCN.toss.tp(t):null)})()"))
                    if c:g.mouse.click(c[0]+random.uniform(-30,30),c[1]+random.uniform(-30,30))
                    g.wait_for_timeout(int(500/spd));continue
                q=hint();n+=1
                if not q:g.wait_for_timeout(90);continue
                if not(-3<=q[0]<=w+3 and -3<=q[1]<=h+3):off=q[:2]
                x,y=q[0]+random.uniform(-10,10),q[1]+random.uniform(-10,10)
                if how=='pinch' and q[3]:
                    # two fingers: together and apart again, about one and a half centimetres each
                    (a,c)=q[3][0];mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2;r=min(170,abs(a[0]-c[0])/2);T=lambda ty,d:cdp.send('Input.dispatchTouchEvent',dict(type=ty,touchPoints=[] if ty=='touchEnd' else [dict(x=mx-d,y=my,id=0),dict(x=mx+d,y=my+8,id=1)]))
                    T('touchStart',r)
                    for i in range(8):T('touchMove',r-i*9);g.wait_for_timeout(12)
                    for i in range(8):T('touchMove',r-63+i*9);g.wait_for_timeout(12)
                    T('touchEnd',0);g.wait_for_timeout(40);continue
                if how=='drag' and q[2]:
                    g.mouse.move(*q[2][0]);g.mouse.down()
                    for a in q[2][1:]:g.mouse.move(a[0]+random.uniform(-14,14),a[1]+random.uniform(-14,14));g.wait_for_timeout(24)
                    g.mouse.up();g.wait_for_timeout(60);continue
                if how=='slow':
                    g.mouse.move(x,y);g.mouse.down()
                    for _ in range(3):g.wait_for_timeout(int(230/spd));g.mouse.move(x+random.uniform(-9,9),y+random.uniform(-9,9))
                    g.mouse.up();g.wait_for_timeout(int(330/spd));continue
                g.mouse.move(x,y);g.mouse.down();g.wait_for_timeout(16);g.mouse.up();g.wait_for_timeout(int(300/spd))
            return round(ev("T")-t0),off
        if 'menu' in GM:
            start('park',spd=1);g.wait_for_timeout(500);[g.wait_for_timeout(100) for _ in range(80) if not ev("allPic(needOf('park').p)")];ax=json.loads(ev("JSON.stringify([arrXY(0),arrXY(1),park2Spots(),parkSpots()])"))
            ok('menu: every picture is there',ev("allPic(needOf('park').p)"));ok('menu: the arrow is big enough',ax[0][2]*2.7>=128,round(ax[0][2]*2))
            sp=ax[3];ok('menu: the arrow touches no stand',all(((s[0]-ax[0][0])**2+(s[1]-ax[0][1])**2)**.5>ax[0][2]+s[2]*.80 for s in sp))
            g.mouse.click(ax[0][0],ax[0][1]);g.wait_for_timeout(900);ok('menu: arrow opens the second page',ev("D.pg")==1 and ev("scene")=='park')
            g.mouse.click(ax[1][0],ax[1][1]);g.wait_for_timeout(900);ok('menu: arrow goes back',ev("D.pg")==0)
            for a,c,pg in((.75,.35,1),(.35,.75,0)):
                g.mouse.move(w*a,h*.55);g.mouse.down();g.mouse.move(w*c,h*.56,steps=8);g.mouse.up();g.wait_for_timeout(900);ok('menu: swipe to page %d'%(pg+1),ev("D.pg")==pg and ev("scene")=='park' and ev("D.sel===undefined"))
            ok('menu: the arrow back touches no stand',all(((s[0]-ax[1][0])**2+(s[1]-ax[1][1])**2)**.5>ax[1][2]+s[2]*.80 for s in ax[2]));
            for i,n in enumerate(('rain','mole','toss','track','worm')):
                ev("(()=>{PG2=0;return 0})()");start('park',spd=1);ready('park');g.mouse.click(ax[0][0],ax[0][1]);g.wait_for_timeout(700);g.mouse.click(ax[2][i][0]+20,ax[2][i][1]+10);[g.wait_for_timeout(200) for _ in range(40) if ev("scene")!=n];ok('menu: opens '+n,ev("scene")==n,ev("scene"));[g.wait_for_timeout(80) for _ in range(60) if ev('!!tr')]
                q=json.loads(ev("JSON.stringify(btns())"));ok(n+': only the way home in the corner',[x[0] for x in q]==['home']);g.mouse.click(q[0][1],q[0][2]);[g.wait_for_timeout(200) for _ in range(40) if ev("scene")!='home'];ok(n+': the house goes home',ev("scene")=='home',ev("scene"))
            start('park',spd=1);ready('park');g.wait_for_timeout(300);ok('menu: comes back to the page she used last',ev("D.pg")==1);g.mouse.click(ax[1][0],ax[1][1]);g.wait_for_timeout(900);g.mouse.click(sp[4][0],sp[4][1]);[g.wait_for_timeout(200) for _ in range(40) if ev("scene")!='slide'];ok('menu: the first page still works',ev("scene")=='slide',ev("scene"))
        LIM=dict(rain=dict(tap=130,drag=130,slow=130,alone=170,wild=170),mole=dict(tap=90,drag=90,slow=100,alone=240,wild=170),track=dict(tap=130,drag=90,slow=140,alone=200,wild=260),worm=dict(tap=90,drag=110,slow=110,alone=190,wild=170,pinch=110),toss=dict(tap=120,drag=120,slow=130,alone=190,wild=190,flick=130,target=120,side=130))
        for n in('rain','mole','toss','track','worm'):
            if n not in GM:continue
            if n=='toss':
                start(n,spd=1);q=json.loads(ev("(()=>{const G=SCN.toss.geo();return JSON.stringify([H-G.by,SCN.toss.bx(1)-SCN.toss.bx(0),G.bs*92,W-SCN.toss.bx(4)])})()"));ok('toss: the balls lie away from the lower edge (cm)',q[0]/64>=2.5,round(q[0]/64,1));ok('toss: room for a small finger on every ball',min(q[1],q[3]*2)>=116,[round(x) for x in q])
                ev("(()=>{window.TH=[0,0];for(const[k,i]of[['fling',0],['miss',1]]){const f=SCN.toss[k];SCN.toss[k]=function(...a){window.TH[i]++;return f.apply(SCN.toss,a)}}return 0})()")
            for how in HOW:
                if how not in LIM[n]:continue
                sp=6 if how=='alone' else 2 if how in('drag','pinch') else 3;start(n,spd=sp);g.wait_for_timeout(150);t,off=play(how,"scene==='%s'&&(D.rd||0)>=1||!!D.out"%n,LIM[n][how],sp);ok(f'{n}: {how}',ev("!!D.out||(D.rd||0)>=1") and not off,f'{t} s'+(f' finger off the screen {off}' if off else ''))
                if n=='toss':
                    q=json.loads(ev("JSON.stringify(window.TH)"));ev("(()=>{window.TH=[0,0];return 0})()")
                    if how=='flick':ok('toss: even a blind flick mostly hits',q[0]>=.58*(q[0]+q[1]),f'{q[0]} hit, {q[1]} missed')
                if how=='tap':
                    t0=ev("T")
                    while ev("(D.rd||0)")<1 and ev("T")-t0<14:g.wait_for_timeout(80)
                    ok(f'{n}: starts again by itself',ev("scene==='%s'&&D.rd>=1&&!D.out"%n),f"{ev('T')-t0:.1f} s later")
            ev("(()=>{SV.cur=null;return 0})()");start(n,'12',3);q=json.loads(ev("JSON.stringify(btns().map(x=>x[0]))"));t,_=play('tap',"window.GO.length>0",110);ok(f'{n}: between two levels, then on to the map',ev("JSON.stringify(window.GO[0])")=='["map",12]' and q==['home','map'],f"{t} s {ev('JSON.stringify(window.GO[0]||0)')} {q}")
            start(n,spd=3,dn=0);t,_=play('tap',"!!D.out",LIM[n]['tap']);ok(f'{n}: a new player',ev("!!D.out"),f'{t} s')
        cx.close()
    b.close()
os.remove('game/'+fn);print('PASS' if not bad else 'FAIL '+str(bad));sys.exit(1 if bad else 0)
