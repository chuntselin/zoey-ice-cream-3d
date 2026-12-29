# the third page of the park, the games where she does what she likes: painting, racing, instruments, blocks.   tfree.py [L|P|LP] [menu,paint,race,tune,block]
# painting: taps only, strokes, long wobbly presses, two fingers, a resting palm, nobody at all, random taps, changing the picture and coming back, turning the tablet, what is kept after a reload, a full or broken storage, the wardrobe and the home page
# racing: every car, taps only, following the fruit, long wobbly presses, a resting palm, nobody at all, random taps, turning the tablet, a new player, the finish with three medals and the next race
# instruments: every key, sliding, all fingers at once, a long wobbly press, shaking, the band playing her notes in her order, tapping the musicians, a resting palm, nobody at all, random taps
# blocks: a tap on each kind, dragging, long presses, moving a room, two hands, a resting palm, what is kept after a reload, rubbish in the storage, the sneeze, a full castle, random fingers; after each one everything must stand on something
import json,math,os,random,socket,subprocess,sys,time
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get('PORT','8123'));which=sys.argv[1] if len(sys.argv)>1 else 'LP';GM=(sys.argv[2] if len(sys.argv)>2 else 'menu,paint,race,tune,block').split(',');bad=[];random.seed(5)
s=open('game/index.html').read();k="const hot=window.claude";assert k in s;fn='_tf%s%d.html'%(which,os.getpid());open('game/'+fn,'w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
TN_=('xylo','drum','harp','shak')
PRE="(()=>{done=100;PX.h=[...Array(100).keys()];window.GO=[];const g0=go;go=(s,a)=>{window.GO.push([s,a&&a.auto!==undefined?a.auto:a]);if(!window.STAY)g0(s,a)};window.SAID=[];const e0=en,s0=say;en=(k,g)=>{window.SAID.push(k);return e0(k,g)};say=t=>{window.SAID.push(t);return s0(t)};return 0})()"
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    for o in which:
        w,h=(1133,724) if o=='L' else (744,1113);cx=b.new_context(viewport=dict(width=w,height=h),has_touch=True);g=cx.new_page();E=[];g.on('pageerror',lambda x:E.append(str(x)[:200]+' '+str(x.stack)[:240]));ev=lambda q:g.evaluate("q=>window.__ev(q)",q);J=lambda q:json.loads(ev("JSON.stringify(%s)"%q))
        def load():
            g.goto(f'http://localhost:{PORT}/{fn}');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);g.mouse.click(3,h-3);ev(PRE)
        load();cdp=cx.new_cdp_session(g)
        def ok(n,v,d=''):
            v=bool(v) and not E;print(' ','ok ' if v else 'NO ',o,n,d,E[:1] if E else '',flush=True)
            if not v:bad.append(o+' '+n)
            E.clear()
        ready=lambda sc:[g.wait_for_timeout(80) for _ in range(140) if not ev(f"worldReady('{sc}')")]
        def until(q,t=10,step=60):
            for _ in range(int(t*1000/step)):
                if ev(q):return True
                g.wait_for_timeout(step)
            return False
        hint=lambda:json.loads(ev("(()=>{const h=hint();if(!h||h.x===undefined)return'null';const P=[];if(h.path)for(let i=0;i<=12;i++)P.push(h.path(i/12));return JSON.stringify([h.x,h.y,P])})()"))
        def start(sc,a='undefined',spd=1,dn=100):ev("(()=>{done=%d;SV.cur=null;tr=null;speakQ=[];window.GO=[];window.SAID=[];enter('%s',%s);SPD=1;return 0})()"%(dn,sc,a));ready(sc);ev("(()=>{SPD=%d;return 0})()"%spd)
        def stroke(P,ms=8):
            g.mouse.move(*P[0]);g.mouse.down()
            for q in P[1:]:
                g.mouse.move(*q)
                if ms:g.wait_for_timeout(ms)
            g.mouse.up()
        touch=lambda t,P:cdp.send('Input.dispatchTouchEvent',dict(type=t,touchPoints=[dict(x=x,y=y,id=i) for i,x,y in P]))
        if 'menu' in GM:
            for how in('arrow','swipe'):
                ev("(()=>{PG2=0;return 0})()");start('park');g.wait_for_timeout(500);want=2
                for n in range(1,want+1):
                    if how=='arrow':x,y,r,d=J(f"arrXY({n-1},1)");g.mouse.click(x+random.uniform(-40,10),y+random.uniform(-40,40))
                    else:stroke([(w*.72-w*.5*i/8,h*.93) for i in range(9)])
                    until("D.px===D.pg",3)
                    ok(f'menu: the {how} turns to page {n+1}',ev("D.pg")==n,ev("D.pg"))
                x,y,r,d=J("arrXY(2,-1)");g.mouse.click(x+20,y);until("D.px===D.pg",3);ok('menu: and back',ev("D.pg")==1);x,y,r,d=J("arrXY(1,1)");g.mouse.click(x-20,y);until("D.px===D.pg",3)
            N=J("PARK3");Q=J("park3Spots()");ok('menu: every stand is wide enough',all(q[2]*2>=128 for q in Q),[round(q[2]*2) for q in Q])
            for i,n in enumerate(N):
                ev("(()=>{PG2=2;return 0})()");start('park');until("D.pg===2&&D.px===2",4);x,y,r,_=J(f"park3Spots()[{i}]");g.mouse.click(x+r*.3,y+r*.4);r_=until(f"scene==='{n}'",8);ok(f'menu: the stand opens {n}',r_,ev("scene"))
                g.wait_for_timeout(300)
            ev("(()=>{tr=null;enter('park');return 0})()");ready('park');ok('menu: the park remembers the page',until("D.pg===2",4))
        if 'paint' in GM:
            ST=lambda k,q='undefined':(start('paint',f"'{k}'"),until("D&&D.st==='draw'",8))
            box=lambda:J("[...SCN.paint.box(),...ptSz(D.k)]")
            def at(u,v):X,Y,z,a,b_,_=box();return X+a*z*u,Y+b_*z*v
            SP=dict(dress=[(.5,.7),(.4,.8),(.6,.8),(.5,.55),(.45,.65)],fly=[(.25,.35),(.75,.35),(.3,.75),(.2,.3),(.7,.7)],car=[(.4,.6),(.55,.65),(.7,.6),(.3,.5),(.6,.45)],paper=[(.3,.3),(.7,.3),(.5,.6),(.4,.7),(.6,.5)])
            ST('dress');G=J("(()=>{const G=SCN.paint.geo();return{th:G.th,pt:G.pt,w:SCN.paint.wand(),x0:G.x0,x1:G.x1,y0:G.y0,y1:G.y1}})()")
            ok('paint: pictures, jars and wand are big enough for a small finger',min(q[2]*1.45*2 for q in G['th'])>=128 and min(q[2]*1.9*2 for q in G['pt'])>=128 and G['w'][2]*2.24>=128,[round(q*2) for q in(G['th'][0][2],G['pt'][0][2],G['w'][2])])
            hb=J("btns()");ok('paint: nothing lies under the home button',all(math.hypot(q[0]-hb[0][1],q[1]-hb[0][2])>q[2]+hb[0][3]-2 for q in G['th']+G['pt']) and (G['x0']>hb[0][1]+hb[0][3] or G['y0']>hb[0][2]+hb[0][3]));ok('paint: everything is on the screen',all(q[0]+q[2]<=w+2 and q[1]+q[2]<=h+2 and q[0]-q[2]>=-2 and q[1]-q[2]>=-2 for q in G['th']+G['pt']+[G['w']]))
            hx=hint();ok('paint: the finger shows how to draw, on the picture',hx and hx[2] and all(ev(f"(()=>{{const[X,Y,z]=SCN.paint.box();return SCN.paint.onPic(({x}-X)/z,({y}-Y)/z)}})()") for x,y in hx[2]))
            for k in('dress','fly','car','paper'):
                # taps only, along what the finger shows
                ST(k);[(g.mouse.click(*at(*q)),g.wait_for_timeout(90)) for q in SP[k]];r1=until("!!D.rdy",3);g.wait_for_timeout(400);hx=hint();g.mouse.click(hx[0],hx[1]);r2=until("D.st==='live'",6);ok(f'paint {k}: a few taps are enough, the wand wakes it up',r1 and r2,f"stamps {ev('D.sn')}")
                g.wait_for_timeout(900);n0=ev("D.dn");[(g.mouse.click(random.uniform(.3,.7)*w,random.uniform(.35,.85)*h),g.wait_for_timeout(70)) for _ in range(6)];ok(f'paint {k}: tapping it does something',ev("D.dn")-n0>=5 and ev("scene==='paint'"))
                ev("(()=>{SPD=4;return 0})()");r3=until("D.st==='draw'",30);ok(f'paint {k}: the next picture comes by itself, blank',r3 and ev("D.n[D.k]")==0,ev("D.k"))
            # strokes: only on the picture, both wings
            ST('fly');stroke([at(.20+.25*i/12,.30+.05*math.sin(i)) for i in range(13)]);g.wait_for_timeout(200)
            q=json.loads(ev("(()=>{const c=PTW.C,x=c.getContext('2d'),f=(u,v)=>[...x.getImageData(Math.floor(c.width*u),Math.floor(c.height*v),1,1).data];return JSON.stringify([f(.30,.31),f(.70,.31),f(.02,.02),f(.5,.98)])})()"));ok('paint: both wings get the same colour',q[0][3]>200 and max(abs(a-b_) for a,b_ in zip(q[0],q[1]))<14 and max(q[0][:3])-min(q[0][:3])>60,q[:2]);ok('paint: nothing outside the picture',q[2][3]==0 and q[3][3]==0)
            ST('dress');stroke([at(.02+.96*i/20,.72) for i in range(21)],4);g.wait_for_timeout(200);q=json.loads(ev("(()=>{const c=PTW.C,x=c.getContext('2d'),B=PTW.B.getContext('2d'),f=(c,u,v)=>[...c.getImageData(Math.floor(PTW.C.width*u),Math.floor(PTW.C.height*v),1,1).data];return JSON.stringify([f(x,.02,.72),f(x,.5,.72),f(B,.5,.72),f(x,.5,.95),f(B,.5,.95)])})()"));ok('paint: the paint stays on the dress, the stand stays clean',q[0][3]==0 and max(q[1][:3])-min(q[1][:3])>60 and q[3]==q[4],q[1])
            # long, wobbly presses leave a stamp
            ST('paper');n0=ev("D.sn")
            for u,v in SP['paper'][:3]:
                x,y=at(u,v);g.mouse.move(x,y);g.mouse.down()
                for i in range(12):g.mouse.move(x+math.sin(i*1.7)*5,y+math.cos(i*1.3)*5);g.wait_for_timeout(60)
                g.mouse.up();g.wait_for_timeout(80)
            ok('paint: a long wobbly press leaves a stamp',ev("D.sn")-n0==3,ev("D.sn")-n0)
            # two fingers, two colours
            ST('paper');a,b1=at(.25,.3),at(.75,.3);touch('touchStart',[(0,*a)]);touch('touchStart',[(0,*a),(1,*b1)])
            for i in range(1,14):touch('touchMove',[(0,a[0]+i*3,a[1]+i*9),(1,b1[0]-i*3,b1[1]+i*9)]);g.wait_for_timeout(16)
            c2=J("[...D.fg.values()].filter(f=>f.k==='ink').map(f=>[f.c,Math.round(f.L)])");touch('touchEnd',[(0,a[0]+39,a[1]+117)]);touch('touchEnd',[(1,b1[0]-39,b1[1]+117)]);g.wait_for_timeout(120);ok('paint: two fingers draw at once, in two colours',len(c2)==2 and c2[0][0]!=c2[1][0] and min(q[1] for q in c2)>90,c2)
            # a palm rests on the paper while the other hand draws, chooses a colour and wakes it up
            ST('paper');pm=at(.93,.90);touch('touchStart',[(9,*pm)])
            def ft(P):
                touch('touchStart',[(9,*pm),(1,*P[0])])
                for q in P[1:]:touch('touchMove',[(9,*pm),(1,*q)]);g.wait_for_timeout(14)
                touch('touchEnd',[(1,*P[-1])]);g.wait_for_timeout(60)
            ft([at(.2+.04*i,.4+.08*math.sin(i)) for i in range(12)]);x,y,_=G['pt'][5] if o=='L' else J("SCN.paint.geo().pt[5]");ft([(x,y)]);c=ev("D.ci");ft([at(.2+.04*i,.6) for i in range(10)]);x,y,_=J("SCN.paint.wand()");ft([(x,y)]);r=until("D.st!=='draw'",4);touch('touchEnd',[(9,*pm)]);ok('paint: a resting palm does not get in the way',c==5 and r,(c,ev("D.st")))
            # colours are chosen, and said
            ST('car');W_=[]
            for i in range(8):x,y,_=J(f"SCN.paint.geo().pt[{i}]");g.mouse.click(x+random.uniform(-26,26),y+random.uniform(-26,26));g.wait_for_timeout(60);W_.append(ev("D.ci"))
            ok('paint: every jar can be chosen and says its colour',W_==list(range(8)) and J("PTC.every(c=>window.SAID.includes(c[0])&&!!VOICE[c[0]])"),W_)
            # changing the picture and coming back keeps what was painted
            ST('dress');stroke([at(.35+.3*i/10,.7) for i in range(11)]);g.wait_for_timeout(120);t3=J("SCN.paint.geo().th[2]");t0=J("SCN.paint.geo().th[0]");g.mouse.click(t3[0],t3[1]);g.wait_for_timeout(500);k1=ev("D.k");g.mouse.click(t0[0],t0[1]);g.wait_for_timeout(500);q=json.loads(ev("(()=>{const c=PTW.C;return JSON.stringify([...c.getContext('2d').getImageData(Math.floor(c.width*.5),Math.floor(c.height*.7),1,1).data])})()"));ok('paint: half a dress is still there after a look at the car',k1=='car' and ev("D.k")=='dress' and max(q[:3])-min(q[:3])>50,q)
            # turning the tablet in the middle
            g.set_viewport_size(dict(width=h,height=w));g.wait_for_timeout(700);n0=ev("D.ln.dress");stroke([at(.4+.2*i/8,.8) for i in range(9)]);g.wait_for_timeout(150);q=json.loads(ev("(()=>{const c=PTW.C,f=(u,v)=>[...c.getContext('2d').getImageData(Math.floor(c.width*u),Math.floor(c.height*v),1,1).data];return JSON.stringify([f(.5,.7),f(.5,.8)])})()"));ok('paint: turned round, the paint stays and goes on under the finger',ev("D.ln.dress")>n0+60 and all(max(c[:3])-min(c[:3])>50 for c in q),q);g.set_viewport_size(dict(width=w,height=h));g.wait_for_timeout(500)
            # nobody touches it any more
            ev("(()=>{SPD=5;return 0})()");r1=until("D.st==='live'",20);r2=until("D.st==='draw'&&D.k==='fly'",20);ok('paint: left alone, it wakes up by itself and goes on',r1 and r2,ev("D.k"))
            # random taps all over
            ST('paper');ev("(()=>{SPD=3;return 0})()");[(g.mouse.move(random.uniform(120,w),random.uniform(100,h)),g.mouse.down(),g.mouse.move(random.uniform(120,w),random.uniform(100,h),steps=3),g.mouse.up(),g.wait_for_timeout(25)) for _ in range(140)];ok('paint: wild fingers',ev("scene==='paint'"),ev("JSON.stringify(D.n)"))
            # kept after a reload: the dress is worn, hangs in the wardrobe, the butterfly lives on the home page
            ev("(()=>{localStorage.removeItem('zoeyq.art');for(const k in ART)ART[k].length=0;return 0})()")
            for k in('dress','fly','car','paper'):
                ST(k);[(stroke([at(u-.1+.2*i/8,v) for i in range(9)],3)) for u,v in SP[k]];g.wait_for_timeout(100);x,y,_=J("SCN.paint.wand()");g.mouse.click(x,y);until("D.st==='live'",6)
            kb=ev("localStorage.getItem('zoeyq.art').length")/1024;ok('paint: four paintings take little room',kb<400,f"{kb:.0f} KB");load();until("ART.dress.length&&artInk(ART.dress[0])",6);g.wait_for_timeout(300)
            q=json.loads(ev("(()=>{const c=gowned('gf','mine'),x=c.getContext('2d');let n=0;const d=x.getImageData(0,0,c.width,c.height).data;for(let i=0;i<d.length;i+=40)if(d[i+3]>200&&Math.max(d[i],d[i+1],d[i+2])-Math.min(d[i],d[i+1],d[i+2])>70)n++;return JSON.stringify([PX.o,n])})()"));ok('paint: after a reload she still wears the painted dress',q[0] and q[0]['d']=='mine' and q[1]>150,q)
            start('home');g.wait_for_timeout(500);until("ART.fly[0]&&ART.fly[0].c",5);g.wait_for_timeout(200);x,y,z,_=J("artFly()");g.mouse.click(x,y);g.wait_for_timeout(300);ok('home: the painted butterfly flies there and says its name',ev("window.SAID.includes('butter')") and ev("scene==='home'&&D.sel===undefined"))
            start('closet');until("!!GI",3);g.wait_for_timeout(300);q=J("SCN.closet.geo().A.filter(a=>a[0]==='d')");m=[a for a in q if a[1]=='mine'];g.mouse.click(m[0][2],m[0][3]);g.wait_for_timeout(200);a=ev("PX.o&&PX.o.d");oth=[z for z in q if z[1] not in('mine','day') and z[6]];
            if oth:g.mouse.click(oth[0][2],oth[0][3]);g.wait_for_timeout(200)
            ok('wardrobe: the painted dress hangs there, and the others still work',len(m)==1 and a=='mine' and (not oth or ev("PX.o.d")==oth[0][1]),(len(q),a,ev("PX.o.d")))
            # storage that is full, or holds rubbish
            ev("(()=>{const f=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k==='zoeyq.art')throw new Error('full');return f.call(this,k,v)};return 0})()");ST('car');[(g.mouse.click(*at(*q)),g.wait_for_timeout(60)) for q in SP['car']];x,y,_=J("SCN.paint.wand()");g.mouse.click(x,y);ok('paint: a full storage does no harm',until("D.st==='live'",6))
            load()
            for r in('"{oops"','"[1,2]"','JSON.stringify({v:9,later:5,dress:[{i:"data:image/png;base64,AAAA"},3],fly:"x"})'):
                g.evaluate("localStorage.setItem('zoeyq.art',%s)"%r);load();start('home');g.wait_for_timeout(500);ST('dress');[(g.mouse.click(*at(*q)),g.wait_for_timeout(60)) for q in SP['dress']];x,y,_=J("SCN.paint.wand()");g.mouse.click(x,y);v=until("D.st==='live'",6);kept=g.evaluate("localStorage.getItem('zoeyq.art')");ok('paint: broken paintings are skipped',v and '"dress":[{' in kept and ('later' not in r or '"later":5' in kept),r[:30])
            g.evaluate("localStorage.removeItem('zoeyq.art')")
        if 'race' in GM:
            def pick(i,dn=100):
                start('race',dn=dn);until("D.t>.8",4);x,y,z=J(f"SCN.race.park()[{i}]");g.mouse.click(x+random.uniform(-60,60),y-60+random.uniform(-50,50));return until("D.st!=='pick'",9)
            def go_(i=0,dn=100,spd=1):r=pick(i,dn);ready('race');ev("(()=>{SPD=6;return 0})()");until("D.st==='go'",9);ev("(()=>{SPD=%d;return 0})()"%spd);return r
            nxt=lambda:json.loads(ev("(()=>{const o=D.it.find(o=>o.k==='f'&&!o.g&&o.x>D.d+.03);return JSON.stringify(o?[o.l,SCN.race.Y(o.l)-60*wS(),o.x-D.d]:null)})()"))
            # every car
            K=J("RCK");got=[]
            for i,k in enumerate(K):
                start('race');until("D.t>.8",4);hx=hint();P=J("SCN.race.park()");x,y,z=P[i];ev("(()=>{window.SAID=[];return 0})()");g.mouse.click(x+random.uniform(-90,90),y-60+random.uniform(-60,60));g.wait_for_timeout(150);w0=J("window.SAID");until("D.st==='lite'",9);got.append((ev("D.car")==k,ev(f"RCS['{k}'].e") in w0))
            ok('race: every car can be chosen, says its name and starts',all(a and b_ for a,b_ in got),got);ok('race: the finger points at a car',hx and min(math.hypot(hx[0]-q[0],hx[1]-q[1]) for q in P)<90*max(q[2] for q in P))
            ok('race: the cars are on the screen and far enough apart',all(q[0]-160*q[2]>=-4 and q[0]+160*q[2]<=w+4 and q[1]<=h for q in P) and all(math.hypot(a[0]-c[0],a[1]-c[1])>=128 for a in P for c in P if a!=c))
            # taps only: each tap sends the car to that lane
            go_(1);ev("(()=>{SPD=2;return 0})()");t0=time.time()
            while time.time()-t0<70 and ev("D.st")=='go':
                q=nxt()
                if q and q[2]<.9:g.mouse.click(w*random.uniform(.45,.8),q[1])
                g.wait_for_timeout(170)
            n1,N_=ev("D.n"),ev("D.it.filter(o=>o.k==='f').length");ok('race: taps only, she eats most of the fruit and arrives',ev("D.st")=='fin' and n1>=N_*.7,(n1,N_));ok('race: she is the first to arrive',J("D.rv.map(c=>c.d<D.d)")==[True,True])
            ok('race: three islands were on the way',len(set(q for q in J("window.SAID") if str(q).startswith('下一站')))==2,[q for q in J("window.SAID") if str(q).startswith('下一站')]);r=until("D.md.every(t=>t>0)",12);ok('race: everybody gets a medal',r)
            g.wait_for_timeout(300);n0=ev("D.hk");x,y,z,hh,_=J("SCN.race.at(D)");g.mouse.click(x,y-60*z);g.wait_for_timeout(200);ok('race: at the finish the cars still honk',ev("D.hk")>n0);ev("(()=>{SPD=4;return 0})()");ok('race: the next race follows by itself',until("D.st==='pick'&&D.rd===1",25),ev("D.rd"))
            # a finger that stays down and follows the fruit
            go_(0);ev("(()=>{SPD=2;return 0})()");g.mouse.move(w*.6,h*.7);g.mouse.down();t0=time.time()
            while time.time()-t0<70 and ev("D.st")=='go':
                q=nxt()
                if q and q[2]<.75:g.mouse.move(w*.6+random.uniform(-8,8),q[1]+random.uniform(-14,14))
                g.wait_for_timeout(60)
            g.mouse.up();n2=ev("D.n");ok('race: dragging works as well',ev("D.st")=='fin' and n2>=N_*.8,(n2,N_))
            # the car goes where the finger is, also with a long wobbly press, and also with a palm on the glass
            go_(2);G=J("SCN.race.geo()");L=[]
            for u in(.95,.05,.6):
                y=ev(f"SCN.race.Y({u})")-70*G['s'];g.mouse.move(w*.7,y);g.mouse.down()
                for i in range(10):g.mouse.move(w*.7+math.sin(i*1.7)*6,y+math.cos(i*1.3)*6);g.wait_for_timeout(90)
                L.append(round(ev("D.l")-u,2));g.mouse.up();g.wait_for_timeout(60)
            ok('race: the car follows the finger',max(abs(q) for q in L)<.12,L)
            pm=(w*.93,h*.93);touch('touchStart',[(9,*pm)]);g.wait_for_timeout(300);y1,y2=ev("SCN.race.Y(.9)")-70*G['s'],ev("SCN.race.Y(.1)")-70*G['s'];touch('touchStart',[(9,*pm),(1,w*.6,y1)])
            for i in range(1,16):touch('touchMove',[(9,*pm),(1,w*.6,y1+(y2-y1)*i/15)]);g.wait_for_timeout(16)
            g.wait_for_timeout(900);l1=ev("D.l");touch('touchEnd',[(1,w*.6,y2)]);g.wait_for_timeout(700);l2=ev("D.l");touch('touchEnd',[(9,*pm)]);ok('race: a resting palm does not take the wheel',abs(l1-.1)<.12 and abs(l2-.1)<.12,(round(l1,2),round(l2,2)))
            # tapping the others
            q=J("D.rv.map(c=>[...SCN.race.at(c).slice(0,4),c.a])");q=[c for c in q if 60<c[0]<w-60]
            if q:ev("(()=>{window.SAID=[];return 0})()");g.mouse.click(q[0][0],q[0][1]-120*q[0][2]-q[0][3]);g.wait_for_timeout(150);ok('race: the other drivers say who they are',q[0][4] in J("window.SAID"),(q[0][4],J("window.SAID")))
            # turning the tablet in the middle
            d0=ev("D.d");g.set_viewport_size(dict(width=h,height=w));g.wait_for_timeout(900);d1=ev("D.d");y=ev("SCN.race.Y(.9)")-70*ev("wS()");g.mouse.click(h*.7,y);g.wait_for_timeout(900);l=ev("D.l");ok('race: turned round, it goes on',d1>d0 and abs(l-.9)<.12 and ev("D.st")=='go',(round(l,2)));g.set_viewport_size(dict(width=w,height=h));g.wait_for_timeout(400)
            # nobody steers: the car finds the fruit by itself
            go_(3);ev("(()=>{SPD=5;return 0})()");r=until("D.st==='fin'",40);n3=ev("D.n");ok('race: left alone, the car finds the fruit and arrives',r and n3>=N_*.45,(n3,N_))
            # random taps and swipes
            go_(0);ev("(()=>{SPD=3;return 0})()");[(g.mouse.move(random.uniform(120,w),random.uniform(100,h)),g.mouse.down(),g.mouse.move(random.uniform(120,w),random.uniform(100,h),steps=3),g.mouse.up(),g.wait_for_timeout(25)) for _ in range(120)];ok('race: wild fingers',ev("scene==='race'"),(ev("D.st"),ev("D.n")))
            # a new player: one island, no friends yet, nothing painted
            r=go_(0,dn=0);g.wait_for_timeout(600);ok('race: a new player can race too',r and ev("D.st==='go'&&D.rv.length===2&&D.is.join()==='0,1,2'"),J("[D.is,D.an]"))
            miss=J("(()=>{const M=[...Object.values(RCS).map(q=>q.e),'racew','gow','n1','n2','n3','beepw','winw','wheew','splashw','fasterw',...RCF.map(k=>k==='orangef'?'orange':k)].filter(k=>!VOICE[k]);return M})()");ok('race: every word is recorded',not miss,miss)
        if 'tune' in GM:
            KEY=lambda n:J("(()=>{const w=D,G=SCN.tune.geo(),n=%d;if(w.i===0)return[G.xy.x0+n*G.xy.dx,G.xy.y-G.xy.k];if(w.i===1){const d=G.dr[n];return[d[0],d[1]-[.95,.8,1.55][n]*d[2]]}if(w.i===2){const q=SCN.tune.str(n,G);return[q[0],(q[1]+q[2])/2]}const d=G.mr[n];return[d[0],d[1]-d[2]*.9]})()"%n)
            def ins(i,spd=1):
                start('tune');until("D.t>.9&&allPic(SCN.tune.pics())",9)
                if i:x,y,r=J(f"SCN.tune.icon({i})");g.mouse.click(x+random.uniform(-30,30),y+random.uniform(-30,30));g.wait_for_timeout(500)
                ev("(()=>{D.rec=[];SPD=%d;return 0})()"%spd)
            NB=8 if o=='L' else 5
            ins(0);q=J("[0,1,2,3].map(i=>SCN.tune.icon(i))");ok('tune: the four buttons are far enough apart and on the screen',all(q[i+1][0]-q[i][0]>=128*ev("wS()")*.98 for i in range(3)) and all(a[0]-a[2]>0 and a[0]+a[2]<w for a in q));hb=J("btns()");ok('tune: no button lies under the home button',all(math.hypot(a[0]-hb[0][1],a[1]-hb[0][2])>a[2]+hb[0][3]-2 for a in q))
            a,b1=KEY(0),KEY(1);ok('tune: a bar is wide enough for a small finger',b1[0]-a[0]>=128,round(b1[0]-a[0]));r=[]
            for i,k in enumerate(('xylow','drumw','harpw','shakw')):
                ins(i);r.append(ev("D.i")==i and (i==0 or k in J("window.SAID")))
            ok('tune: every instrument can be chosen and says its name',all(r),r)
            # tap every key
            for i,n in enumerate((NB,3,8,2)):
                ins(i);[(g.mouse.click(*[c+random.uniform(-22,22) for c in KEY(j)] if i!=2 else KEY(j)),g.wait_for_timeout(120)) for j in range(n)];R=J("D.rec.map(q=>q.n)");ok(f'tune {TN_[i]}: every key answers',(R==list(range(n))) if i<3 else (len(R)==2 and R[0]<2<=R[1]),R)
            # slide over all of them, slowly and very fast
            for i,n,st_ in((0,NB,30),(2,8,30),(2,8,3)):
                ins(i);a,b1=KEY(0),KEY(n-1);stroke([(a[0]+(b1[0]-a[0])*j/st_,a[1]+(b1[1]-a[1])*j/st_) for j in range(st_+1)],16);g.wait_for_timeout(100);R=J("D.rec.map(q=>q.n)");ok(f'tune {TN_[i]}: sliding across rings all of them',R==list(range(n)),R)
            # ten fingers
            ins(0);P_=[(j,*KEY(j%NB)) for j in range(NB)];touch('touchStart',P_);g.wait_for_timeout(120);R=sorted(J("D.rec.map(q=>q.n)"));touch('touchEnd',[P_[0]]);
            for q_ in P_[1:]:touch('touchEnd',[q_])
            ok('tune: all fingers count at the same time',R==list(range(NB)),R)
            # one long wobbly press is one note
            ins(0);x,y=KEY(2);g.mouse.move(x,y);g.mouse.down();[(g.mouse.move(x+math.sin(j*1.7)*9,y+math.cos(j*1.3)*9),g.wait_for_timeout(60)) for j in range(14)];g.mouse.up();ok('tune: a long wobbly press is one note',J("D.rec.map(q=>q.n)")==[2],J("D.rec.map(q=>q.n)"))
            # shake the maracas
            ins(3);x,y=KEY(0);g.mouse.move(x,y);g.mouse.down();[(g.mouse.move(x+math.sin(j*.8)*55,y),g.wait_for_timeout(25)) for j in range(40)];g.mouse.up();ok('tune shak: shaking rattles',ev("D.rec.length")>=8,ev("D.rec.length"))
            # she stops: the band plays the same notes in the same order, then the next instrument comes
            ins(0,2);S_=[0,2,4,2,1,3];[(g.mouse.click(*KEY(j)),g.wait_for_timeout(190)) for j in S_];t0=time.time();r1=until("D.st==='band'",9);D_=J("(D.dots||[]).map(q=>q.n)");ok('tune: the band plays her notes in her order',r1 and D_==S_,D_);r2=until("D.st==='bow'",30);r3=until("D.st==='play'&&D.i===1",12);ok('tune: then everybody claps, and the next instrument comes',r2 and r3,ev("D.i"))
            ok('tune: every part of the band has a sound',J("TNX.filter(k=>!mLoad('x:'+k))")==[],J("TNX.filter(k=>!mLoad('x:'+k))"));ok('tune: no other music here',ev("bandOf()")=='' and ev("bandUpd()")==True)
            # tapping while the band plays
            ins(1,2);[(g.mouse.click(*KEY(j%3)),g.wait_for_timeout(190)) for j in range(6)];until("D.st==='band'&&D.t>D.s0",9);ev("(()=>{window.SAID=[];return 0})()");q=J("SCN.tune.band()");a=J("D.an");g.mouse.click(q[0][1],q[0][2]-90*q[0][3]);g.wait_for_timeout(150);ok('tune: a tapped musician says its name',a[q[0][0]] in J("window.SAID"),J("window.SAID"))
            # a palm that never leaves the glass must not stop the band from coming
            ins(0,3);touch('touchStart',[(9,w*.96,h*.30)]);g.wait_for_timeout(60)
            for j in(0,1,2,3,4,2):
                x,y=KEY(j);touch('touchStart',[(9,w*.96,h*.30),(1,x,y)]);g.wait_for_timeout(50);touch('touchEnd',[(1,x,y)]);g.wait_for_timeout(80)
            r=until("D.st==='band'",12);touch('touchEnd',[(9,w*.96,h*.30)]);ok('tune: a resting palm does not keep the band away',r)
            # nobody there: it shows how, and forgets that
            ins(0,4);g.wait_for_timeout(4200);ok('tune: left alone it plays a little by itself, without the band',ev("D.st")=='play' and ev("D.rec.length")==0 and ev("D.hc")>0,ev("D.hc"))
            ins(2,3);[(g.mouse.move(random.uniform(120,w),random.uniform(100,h)),g.mouse.down(),g.mouse.move(random.uniform(120,w),random.uniform(100,h),steps=3),g.mouse.up(),g.wait_for_timeout(25)) for _ in range(140)];ok('tune: wild fingers',ev("scene==='tune'"),(ev("D.st"),ev("D.all")))
            start('tune',dn=0);until("D.t>1&&allPic(SCN.tune.pics())",9);ok('tune: a new player has a whole band',ev("D.an.length")==4 and ev("new Set(D.an).size")==4,J("D.an"))
            miss=J("[...TNE,'tunew','bandw','bravow'].filter(k=>!VOICE[k])");ok('tune: every word is recorded',not miss,miss)
        if 'block' in GM:
            SL=lambda i:J(f"SCN.block.slot({i})");SP_=lambda c,h_=0:J(f"[SCN.block.X({c}),SCN.block.Y({h_})]")
            # every block stands on the ground or on another one, and no two are in the same place
            INV="(()=>{const B=D.b.filter(b=>!b.up),K=BKD,ov=(a,b)=>a.x<b.x+K[b.k].w-.01&&b.x<a.x+K[a.k].w-.01,bad=[];for(const b of B){if(b.x<0||b.x+K[b.k].w>BKN+.01)bad.push(['out',b.k,b.x]);if(b.y>0&&!B.some(o=>o!==b&&ov(b,o)&&o.y+K[o.k].h===b.y))bad.push(['floats',b.k,b.x,b.y]);for(const o of B)if(o.id<b.id&&ov(b,o)&&b.y<o.y+K[o.k].h&&o.y<b.y+K[b.k].h)bad.push(['overlaps',b.k,o.k,b.x,b.y]);for(const o of B)if(o!==b&&K[o.k].r>K[b.k].r&&b.on===o)bad.push(['on a roof',b.k,o.k])}return bad.slice(0,3)})()"
            def blk(clean=True,spd=1,dn=100):
                if clean:g.evaluate("localStorage.removeItem('zoeyq.blk')")
                start('block',dn=dn);until("D.t>.8&&allPic(SCN.block.pics())",9);until("D.b.every(b=>b.cy===b.y)",6);ev("(()=>{SPD=%d;window.SAID=[];return 0})()"%spd)
            still=lambda:until("D.st==='go'&&D.b.every(b=>b.up||b.cy===b.y)",6)
            def drag(a,b1,ms=9,n=12):stroke([(a[0]+(b1[0]-a[0])*i/n,a[1]+(b1[1]-a[1])*i/n) for i in range(n+1)],ms)
            blk();q=[SL(i) for i in range(8)];ok('block: every place on the tray is big enough',all(a[2]>=128 for a in q),[round(q[0][2]),round(q[0][3])]);x,y,z=J("SCN.block.kid(1)");ok('block: the elephant is big enough and on the screen',max(80*ev("wS()"),105*z)*2>=128 and x+60*z<w and y<=ev("SCN.block.geo().ty")+40)
            hx=hint();ok('block: the finger shows a block going up',hx and hx[2] and hx[2][0][1]>ev("SCN.block.geo().ty") and hx[2][-1][1]<ev("SCN.block.geo().gy"),hx and hx[2][-1])
            # a tap on each kind
            r=[]
            for i in range(8):
                n0=ev("D.b.length");k=ev(f"BKT[{i}][D.v[{i}]%BKT[{i}].length]");a=SL(i);g.mouse.click(a[0]+random.uniform(-30,30),a[1]+random.uniform(-22,22));g.wait_for_timeout(120);still();r.append(ev("D.b.length")==n0+1 and ev("D.b[D.b.length-1].k")==k and ev(f"BKD['{k}'].e") in J("window.SAID"))
            ok('block: a tap on each kind puts it somewhere good and says what it is',all(r),r);ok('block: everything stands',J(INV)==[],J(INV));ok('block: somebody lives in the room',until("D.b.some(b=>/b[wx]/.test(b.k)&&b.a)",4));ok('block: roof on the room: the house is finished',ev("!!D.hs"))
            # dragging: it lands in the column under the finger
            blk();r=[]
            for i,c in((0,0),(1,4),(2,2),(3,1),(4,3)):
                wd=ev(f"BKD[BKT[{i}][0]].w");X_,Y_=SP_(c+wd/2,7);drag(SL(i),(X_+random.uniform(-20,20),Y_));still();r.append(ev("D.b[D.b.length-1].x")==c)
            ok('block: a dragged block lands under the finger',all(r) and J(INV)==[],(r,J(INV)))
            # long wobbly press on the tray
            blk();a=SL(1);n0=ev("D.b.length");g.mouse.move(a[0],a[1]);g.mouse.down();[(g.mouse.move(a[0]+math.sin(j*1.7)*8,a[1]+math.cos(j*1.3)*8),g.wait_for_timeout(60)) for j in range(14)];g.mouse.up();still();ok('block: a long wobbly press puts it up as well',ev("D.b.length")==n0+1 and J(INV)==[])
            # a tap on a block changes nothing; pulling one out lets the others come down
            blk();[(g.mouse.click(*SL(i)[:2]),g.wait_for_timeout(100),still()) for i in(4,5,1)];g.wait_for_timeout(900);P0=J("D.b.map(b=>[b.k,b.x,b.y])");b0=J("(()=>{const b=D.b.find(b=>/b[wx]/.test(b.k)),G=SCN.block.geo();return[SCN.block.X(b.cx+1,G),SCN.block.Y(b.cy+2,G),b.id,b.a]})()");ev("(()=>{window.SAID=[];return 0})()");g.mouse.click(b0[0],b0[1]);g.wait_for_timeout(300);ok('block: a tap on a room: it stays, and the animal says its name',J("D.b.map(b=>[b.k,b.x,b.y])")==P0 and b0[3] in J("window.SAID"),J("window.SAID"))
            drag(b0[:2],SP_(1,9));still();g.wait_for_timeout(200);still();ok('block: a room can move, with everything above coming down',J(INV)==[] and ev(f"D.b.find(b=>b.id==={b0[2]}).x")==0 and ev(f"D.b.find(b=>b.id==={b0[2]}).a")==b0[3],(J(INV),J("D.b.map(b=>[b.k,b.x,b.y])")))
            # two fingers, two blocks; and a palm that rests
            blk();a,b1=SL(0),SL(7 if o=='L' else 3);n0=ev("D.b.length");A_,B_=SP_(.5,8),SP_(4.5,8);touch('touchStart',[(1,a[0],a[1])]);touch('touchStart',[(1,a[0],a[1]),(2,b1[0],b1[1])])
            for i in range(1,13):touch('touchMove',[(1,a[0]+(A_[0]-a[0])*i/12,a[1]+(A_[1]-a[1])*i/12),(2,b1[0]+(B_[0]-b1[0])*i/12,b1[1]+(B_[1]-b1[1])*i/12)]);g.wait_for_timeout(14)
            touch('touchEnd',[(1,*A_)]);touch('touchEnd',[(2,*B_)]);g.wait_for_timeout(100);still();ok('block: two hands, two blocks',ev("D.b.length")==n0+2 and J(INV)==[],ev("D.b.length")-n0)
            pm=(w*.5,h*.30);touch('touchStart',[(9,*pm)]);n0=ev("D.b.length");a=SL(2);touch('touchStart',[(9,*pm),(1,a[0],a[1])]);X_,Y_=SP_(1,8)
            for i in range(1,13):touch('touchMove',[(9,*pm),(1,a[0]+(X_-a[0])*i/12,a[1]+(Y_-a[1])*i/12)]);g.wait_for_timeout(14)
            touch('touchEnd',[(1,X_,Y_)]);g.wait_for_timeout(100);still();touch('touchEnd',[(9,*pm)]);ok('block: a resting palm does no harm',ev("D.b.length")==n0+1 and J(INV)==[])
            # kept for the next time, also after a reload; rubbish in the storage does no harm
            blk();[(g.mouse.click(*SL(i)[:2]),g.wait_for_timeout(100),still()) for i in(4,3,5,7)];g.wait_for_timeout(1200);P0=J("D.b.map(b=>[b.k,b.x,b.y,b.a||0]).sort()");load();blk(False);ok('block: what she built is still there after a reload',J("D.b.map(b=>[b.k,b.x,b.y,b.a||0]).sort()")==P0 and J(INV)==[],len(P0))
            for r_ in('"{oops"','"[1,2]"','JSON.stringify({v:9,later:5,b:[["bw",1,0,"cat"],["zz",0,0,0],["ba",77,0,0],3,["bt",1,4,0]]})'):
                g.evaluate("localStorage.setItem('zoeyq.blk',%s)"%r_);load();blk(False);n0=ev("D.b.length");g.mouse.click(*SL(0)[:2]);g.wait_for_timeout(100);still();kept=g.evaluate("localStorage.getItem('zoeyq.blk')");ok('block: rubbish in the storage does no harm',ev("D.b.length")==n0+1 and J(INV)==[] and ('later' not in r_ or '"later":5' in kept and n0==2),(n0,r_[:24]))
            # the elephant sneezes: everything falls, and a new start is there
            blk();[(g.mouse.click(*SL(i)[:2]),g.wait_for_timeout(60),still()) for i in(4,5,0,1,3)];x,y,z=J("SCN.block.kid(1)");g.mouse.click(x+random.uniform(-20,20),y-90*z);r1=until("D.st==='fall'",6);g.mouse.click(*SL(2)[:2]);r2=until("D.st==='go'",8);still();ok('block: the elephant sneezes, all fall down, and it starts again',r1 and r2 and 2<=ev("D.b.length")<=4 and J(INV)==[] and 'achoo' in J("window.SAID"),ev("D.b.length"))
            # as many as she likes, up to the sky
            blk(True,3)
            for j in range(70):g.mouse.click(*SL(j*3%8)[:2]);g.wait_for_timeout(45)
            still();n1=ev("D.b.length");ok('block: a very high castle still stands and fits on the screen',J(INV)==[] and n1<=ev("BKMAX") and ev("SCN.block.Y(D.top)")>-30,(n1,ev("D.top"),round(ev("SCN.block.Y(D.top)"))));g.mouse.click(*SL(0)[:2]);g.wait_for_timeout(200);ok('block: when it is full she is told about the elephant',ev("D.b.length")<=ev("BKMAX") and any('點大象' in str(q) for q in J("window.SAID")))
            blk(True,2);[(g.mouse.move(random.uniform(20,w-20),random.uniform(100,h-10)),g.mouse.down(),g.mouse.move(random.uniform(20,w-20),random.uniform(100,h-10),steps=4),g.mouse.up(),g.wait_for_timeout(30)) for _ in range(170)];g.wait_for_timeout(300);until("D.st==='go'",9);still();ok('block: wild fingers, and all of it still stands',ev("scene==='block'") and J(INV)==[],(ev("D.b.length"),J(INV)))
            blk(True,1,0);g.mouse.click(*SL(4)[:2]);ok('block: a new player gets neighbours too',until("D.b.some(b=>b.a)",5));miss=J("[...new Set(Object.values(BKD).map(q=>q.e)),'blockw','achoo'].filter(k=>!VOICE[k])");ok('block: every word is recorded',not miss,miss);g.evaluate("localStorage.removeItem('zoeyq.blk')")
        cx.close()
    b.close()
os.remove('game/'+fn);print('PASS' if not bad else 'FAIL '+'; '.join(bad));sys.exit(1 if bad else 0)
