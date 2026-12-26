# three rounds, eight road events, ingredient gathering: played like a child would, following the finger only.
# usage: tplay2.py [L|P|LP] [rules|time|tap|drag|events|idle|palm|all]     pictures: tplay2.py LP sheet -> shots/play_L.png, shots/play_P.png (one per event and round);  LP states -> shots/states_*.png (every state)
# another port: PORT=8132 tplay2.py ...   fails on any page error or if a scene does not finish; prints game seconds per level for each round
import io,json,os,random,socket,subprocess,sys,time
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get('PORT','8123'));which=sys.argv[1] if len(sys.argv)>1 else 'LP';mode=sys.argv[2] if len(sys.argv)>2 else 'all'
LV=[int(x) for x in os.environ.get('LEVELS','1,7,13,17').split(',')]      # Taiwan, Italy, Kenya, Japan; any others with LEVELS=22,36
GL=[int(x) for x in os.environ.get('GL','0,5,15,10,20,50').split(',')];      # levels with gathering; all twenty are played by tgath.py
EV=['rain','ducks','bridge','peek','cloud','pick3','balloon','stone'];bad=[];random.seed(int(os.environ.get('SEED','5')))
s=open('game/index.html').read();k="const hot=window.claude";assert k in s;open('game/_t2.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
def ok(n,v,x=''):
    print(' ','ok ' if v else 'NO ',n,x,flush=True)
    if not v:bad.append(n)
class G:
    def __init__(s,p,w,h,touch=False,spd=5):
        s.b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);s.c=s.b.new_context(viewport=dict(width=w,height=h),has_touch=touch);s.g=s.c.new_page();s.w,s.h=w,h;s.e=[];s.g.on('pageerror',lambda x:s.e.append(str(x)+' '+str(x.stack)[:300]))
        s.g.goto(f'http://localhost:{PORT}/_t2.html');s.g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000)
        if not touch:s.g.mouse.click(3,h-3)
        # every step of a recipe and every picture-card question is written down inside the page; looking from outside now and then would miss the quick ones
        s.ev("(()=>{SPD=%d;window.STEPS=[];const n0=nextStep;nextStep=(...a)=>{n0(...a);window.STEPS.push(D.i)};window.CARDS=0;const p0=pickNew;pickNew=m=>{const r=p0(m);if(r)window.CARDS++;return r};return 0})()"%spd)
    def ev(s,q):return s.g.evaluate("q=>window.__ev(q)",q)
    def wait(s,dt):s.g.wait_for_function("t=>window.__ev('T')>t",arg=s.ev("T")+dt,timeout=60000)
    def shot(s):
        from PIL import Image
        return Image.open(io.BytesIO(s.g.screenshot())).convert('RGB')
    # a run in round r (1..3) on the island of level lv, the levels before it already fed
    def run(s,lv,r,scene='walk',ev=None):
        s.ev("(()=>{localStorage.removeItem('zoeyq.save');window.STEPS=[];window.CARDS=0;const lv=%d,b=isl(lv);done=max(lv+1,%d);SV.cur=null;tr=null;speakQ=[];PX=okPx({v:2,t:2,own:{},rd:{[b]:%d},run:{[b]:{w:%d,f:[0,1,2,3,4].map(i=>i<lv%%5?1:0),c:[0,0,0,0,0]}},lr:b,h:[]});for(const k in taught)delete taught[k];enter('%s',lv);%s;return 0})()"%(lv,lv//5*5+(5 if r>1 else lv%5+1),r-1,(r-1)%3,scene,f"roadSet(D,'{ev}')" if ev else ''))
    def hint(s,path=False):return s.ev("(()=>{const h=hint();if(!h)return null;const q=[h.x,h.y];if(%s&&h.path)for(let i=0;i<=10;i++)q.push(h.path(i/10));return q})()"%('true' if path else 'false'))
    def tap(s,x,y,j=10):
        x=min(s.w-3,max(3,x+random.uniform(-j,j)));y=min(s.h-3,max(3,y+random.uniform(-j,j)));s.g.mouse.move(x,y);s.g.mouse.down();s.g.mouse.up()
    def drag(s,P):
        m=s.g.mouse;m.move(*P[0]);m.down()
        for q in P[1:]:m.move(min(s.w-3,max(3,q[0])),min(s.h-3,max(3,q[1])))
        m.up()
    # a player inside the page: taps where the finger points, every 0.6 s of game time. exact seconds, however busy the machine is
    def bot(s):s.ev('''(()=>{const t0=tick;let nx=0,dn=0;window.BOT={on:0};tick=dt=>{t0(dt);const B=window.BOT;if(!B.on)return;if(scene==='clear'&&!tr){B.on=0;B.t=T-B.t0;return}
  if(dn&&T>=dn){dn=0;up();nx=T+.52;return}if(dn||T<nx)return;if(tr){nx=T+.1;return}const h=hint()||(scene==='make'&&D.i>=0?{x:W/2,y:H/2}:null);if(h){down(h.x,h.y,-1);dn=T+.08}else nx=T+.1}})();0''')
    def timed(s,lv,r):
        s.run(lv,r);s.ev("(()=>{Object.assign(window.BOT,{t0:T,t:0,on:1});return 0})()")
        try:s.g.wait_for_function("!window.BOT.on",timeout=60000)
        except Exception:return None
        return s.ev("window.BOT.t")
    KEY="(()=>{const m=scene==='make';return [scene,D&&D.st||'',m?D.i:0,m&&D.pk?D.pk.st+D.pk.n:'',m&&D.sv?D.sv.st+D.sv.cnt:'',D&&D.ev?D.ev.k+(D.ev.fin?1:0):'',D&&D.n||0,!!tr,D&&D.win>0,m&&D.pop?[D.cnt,D.jn,D.prog*30|0,D.need*30|0,D.frz*20|0,D.pull*20|0,D.bat*20|0,D.pop.hot*30|0,fillOf(D.pop)*30|0].join():D.ev?[D.ev.to*20|0,D.ev.q*20|0,D.ev.n,D.ev.got,D.x|0].join():D.q*4|0]})()"
    # follow the finger until the scene is `until`; returns game seconds, or None if nothing at all has changed for 32 s
    def play(s,until,how='tap',lim=150,every=.5,wrong=False,log=None):
        t0=s.ev("T");last=None;tl=t0
        while not s.e:
            k=s.ev(s.KEY);t=s.ev("T")
            if k!=last:
                last=k;tl=t
                if log is not None and (not log or log[-1]!=k[:9]):log.append(k[:9])
            if k[0] in until and not k[7]:return t-t0
            if t-t0>lim or t-tl>32:print('      stuck at',k,round(t-t0),flush=True);return None
            if k[7]:s.wait(.2);continue
            if k[0]=='make' and s.ev("D.tools.some(t=>!isFinite(t.x+t.y)||t!==D.held&&D.t>1.2&&(t.x<0||t.x>W||t.y>H+9))"):ok('every tool on the counter can be seen',False,(k,s.ev("JSON.stringify(D.tools)")));return None
            if wrong and k[3]=='ask0':       # the first time another one is chosen on purpose
                s.wait(.6);x,y=s.ev("(()=>{const G=pickGeo(),k=D.pk;return[G.X[(k.r+1)%3],G.y]})()")
                if how=='drag':s.drag([(x,y),(x,y-s.h*.12),(s.w*.5,s.h*.35)])
                else:s.tap(x,y)
                s.wait(.8);k=s.ev("D.pk?D.pk.st:''");ok('another choice is no mistake',k=='no',k) if k!='no' else None;s.wait(1.4);continue
            h=s.hint(how=='drag')
            if how=='drag' and h and len(h)>4:s.drag([h[2]]+h[3:])
            elif h:s.tap(h[0],h[1])
            elif k[0]=='make':s.tap(s.w/2,s.h/2)
            s.wait(every)
        return None
def levels(p,o,how):
    # drags are played at twice the real speed: the browser sends one movement per picture, any faster and a drag lasts longer than a child's
    w,h=(760,500) if o=='L' else (500,760);g=G(p,w,h,spd=2 if how=='drag' else 5);T={}
    for lv in LV+GL:
        for r in(1,2,3) if how=='tap' or lv in LV else(1,):
            g.run(lv,r);log=[];t=g.play(('clear',),how,wrong=r==2 and lv in LV,log=log);n=g.ev("LEVELS[%d].steps.length"%lv);seen=g.ev('window.STEPS');T[lv,r]=t
            ev=next((k[5].rstrip('01') for k in log if k[5]),'-' if lv not in GL else 'gather '+g.ev(f"GATH[{lv}]"))
            good=t is not None and set(range(n))<=set(seen) and (r!=2 or g.ev('window.CARDS')>0) and (r!=3 or any(k[4].startswith('eat') for k in log)) and g.ev("SV.cur===null&&PX.run[%d].f[%d]===1&&PX.rd[%d]===%d"%(lv//5,lv%5,lv//5,r-1) if r>1 else "PX.run[%d].f[%d]===1"%(lv//5,lv%5))
            if not good:print('      steps seen',seen,'of',n,'cards',g.ev('window.CARDS'),'eaten',[k[4] for k in log if k[4]][-1:],g.ev("JSON.stringify([SV.cur,PX.run[%d],PX.rd])"%(lv//5)),flush=True)
            ok(f'{o} {how} level {lv} round {r}',good,f'{t:.0f} s, on the road: {ev}' if t else str(log[-3:]))
            if g.e:ok('no page error',False,g.e[0]);g.b.close();return T
    miss=g.ev("(window.__miss||[]).length");ok('no missing recordings asked for by old code',not miss,g.ev("JSON.stringify(window.__miss||[])"));g.b.close();return T
def times(p,o):
    # measured in v113 with the same player: 36 30 33 33 s for levels 1 7 13 17, 33 31 37 s for 0 5 15
    g=G(p,*((500,330) if o=='L' else (330,500)),spd=30);g.bot();L=LV+GL if not os.environ.get('ALL') else list(range(100));T={(l,r):g.timed(l,r) for l in L for r in(1,2,3)}
    for l in L:print(f'  {o} level {l:2}  round 1 2 3:',' '.join('stuck' if T[l,r] is None else f'{T[l,r]:4.0f} s' for r in(1,2,3)),'' if l not in GL else 'with gathering')
    ok(f'{o} every level finishes in every round',all(T.values()),[k for k,v in T.items() if not v]);m=[sum(T[l,r] or 0 for l in L)/len(L) for r in(1,2,3)];ok('average game seconds, rounds 1 2 3:',max(m[1:])-m[0]<=15,' / '.join(f'{x:.1f}' for x in m));ok('no round is more than 15 s longer than the first',all((T[l,r] or 0)-(T[l,1] or 0)<=15 for l in L for r in(2,3)));ok('no page error',not g.e,g.e[:1]);g.b.close()
def events(p,o):
    w,h=(760,500) if o=='L' else (500,760);g=G(p,w,h)
    for how in 'tap','drag':
        R=[];g.ev(f"SPD={2 if how=='drag' else 5}")
        for i,k in enumerate(EV):
            lv=[2,8,11,16,23,33,57,71][i];g.run(lv,1,ev=k);log=[];t=g.play(('make','gather'),how,log=log);a=[q for q in log if q[5].startswith(k)];R.append(f'{k} {t or 0:.0f}');ok(f'{o} {how} event {k}',t is not None and any(q[5]==k+'1' for q in a),'' if t else str(log[-2:]))
        print('   walk incl. event, game s:',', '.join(R))
        if g.e:break
    ok(f'{o} no page error in events',not g.e,g.e[:1]);g.b.close()
def rotation(p):
    g=G(p,760,500);R=json.loads(g.ev("JSON.stringify([0,1,2,3,4,5].map(r=>LEVELS.map((l,i)=>roadOf(i,r))))"));ok('no event on the very first level',R[0][0] is None);ok('neighbouring levels differ',all(a is None or a!=b for q in R for a,b in zip(q,q[1:])));ok('the same level has another event next round',all(a is None or a!=b for q,z in zip(R,R[1:]) for a,b in zip(q,z)));ok('every island sees all eight in three rounds',all(len({R[r][b*5+i] for r in range(3) for i in range(5)}-{None})>=7 for b in range(20)),[len({R[r][b*5+i] for r in range(3) for i in range(5)}-{None}) for b in range(20)])
    C=json.loads(g.ev("JSON.stringify(LEVELS.map((l,i)=>{const o=orderOf(i);return[i,o.F,o.f,o.G,o.t]}))"));none=[c[0] for c in C if c[1]<0 and c[3]<0];ok('every level has something to choose in round 2',not none,none);ok('flavour and topping differ',all(c[2]!=c[4] for c in C),[c for c in C if c[2]==c[4]])
    e=g.ev("(()=>{const E=[];LEVELS.forEach((l,i)=>{try{ordGoal(i,orderOf(i))}catch(e){E.push(i+' '+e.message)}});return E})()");ok('all 100 picture cards can be drawn',not e,e[:3]);ok('no page error',not g.e,g.e[:1]);g.b.close()
def idle(p,o):
    # nobody touches the screen: the finger comes, events finish by themselves, nothing is stuck
    w,h=(760,500) if o=='L' else (500,760);g=G(p,w,h)
    for k in EV:
        g.run(12,1,ev=k);t0=g.ev("T");fin=None
        while g.ev("T")-t0<110 and not g.e:
            g.wait(1)
            if g.ev("scene==='make'"):fin=g.ev("T")-t0;break
        ok(f'{o} nobody touches: {k} goes on by itself',fin is not None,f'{fin or 0:.0f} s to the kitchen')
    g.run(5,2);g.play(('gather',));t0=g.ev("T")
    while g.ev("T")-t0<110 and g.ev("scene==='gather'") and not g.e:g.wait(1)
    ok(f'{o} nobody touches: gathering goes on',g.ev("scene!=='gather'"))
    for r,q in(2,'pk'),(3,'sv'):
        g.run(1,r,'make');g.wait(1);t0=g.ev("T")
        while not g.ev(f"!!D.{q}&&(D.{q}.st==='ask'||D.{q}.st==='go')") and g.ev("T")-t0<90:
            v=g.hint();g.tap(*(v or [w/2,h/2])[:2]);g.wait(.4)
        g.wait(7);ok(f'{o} the finger comes back when waiting ({"choosing" if r==2 else "sharing"})',g.ev(f"!!D.{q}&&hq>0"),g.ev("hq"))
    ok('no page error',not g.e,g.e[:1]);g.b.close()
def palm(p,o):
    # a palm rests in a corner: dragging and tapping still work, and the palm itself chooses nothing
    w,h=(1133,744) if o=='L' else (744,1133);g=G(p,w,h,touch=True,spd=1);cd=g.c.new_cdp_session(g.g);P={}
    def send(k):cd.send('Input.dispatchTouchEvent',dict(type=k,touchPoints=[dict(x=x,y=y,id=i) for i,(x,y) in P.items()]))
    def dn(i,x,y):P[i]=(x,y);send('touchStart')
    def mv(i,x,y,n=8):
        a,b=P[i]
        for k in range(1,n+1):P[i]=(a+(x-a)*k/n,b+(y-b)*k/n);send('touchMove');time.sleep(.02)
    def up(i):x,y=P.pop(i);cd.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[dict(x=x,y=y,id=i)]))
    g.run(1,2,'make');g.ev("(()=>{D.i=1;D.pop.fz=D.pop.grow=1;nextStep();return 0})()");time.sleep(1);X,y,r=g.ev("(()=>{const G=pickGeo();return[G.X,G.y,D.pk.r]})()")
    dn(9,X[(r+1)%3],h-6);time.sleep(.2);dn(1,X[r],y);time.sleep(.06);st=g.ev("[D.pk.st,D.pk.sel,D.pk.r]");mv(1,w*.5,h*.4);ok(f'{o} palm on the tray, the finger still drags',st[0]=='ask' and st[1]==st[2] and g.ev("ptr.down"),st);up(1);time.sleep(.15);ok(f'{o} and chooses',g.ev("D.pk&&D.pk.st")=='ok',g.ev("D.pk&&D.pk.st"));up(9)
    g.run(6,1,ev='rain');g.ev("(()=>{D.x=D.ev.x-60;return 0})()");time.sleep(1);dn(9,w-10,h-10);time.sleep(.1);x,y=g.ev("[D.ev.x1,D.ev.y1]");dn(1,x,y);time.sleep(.4);t=g.ev("ROAD.rain.to(roadG(D))");mv(1,t[0],t[1]+60*g.ev("wS()"),14);time.sleep(.5);ok(f'{o} umbrella dragged beside a resting palm',g.ev("D.ev.q")==2,g.ev("D.ev.q"));up(1);up(9)
    g.run(2,3,'make');g.ev("(()=>{D.i=D.L.steps.length-2;D.pop.fz=D.pop.grow=1;nextStep();return 0})()");time.sleep(.6);g.g.wait_for_function("window.__ev(\"D.sv&&D.sv.st==='go'\")",timeout=20000);time.sleep(.3);dn(9,w-10,h-10);q=g.ev("(()=>{const v=D.sv,G=shareGeo(D,lay()),c=lay().crew;return[G.home(0),[c[1].x,c[1].y-90*c[1].s]]})()");dn(1,*q[0]);mv(1,*q[1]);up(1);time.sleep(.6);ok(f'{o} sharing beside a resting palm',g.ev("D.sv.cnt")==1,g.ev("D.sv.cnt"));up(9);time.sleep(.1);ok(f'{o} nothing stays pressed',not g.ev("ptr.down") and g.ev("PT.size")==0)
    ok('no page error',not g.e,g.e[:1]);g.b.close()
def resume(p):
    # an old save in the middle of a run and of a dessert: goes on in the round it is in, nothing is lost
    for rd in 0,1,2:
        cur=dict(lv=1,i=2,p=dict(type='ice',layers=[dict(f='water',h=1)],balls=[],tops=[],sf=None,grow=1,lid=0,amp=0,fz=1));sv=dict(done=7,look=dict(bear='berry'),cur=cur,last=0,t=1,ver=113,px=dict(o=None,g=[0],s={},t=2,own={'0':[0,1][:rd]},rd={'0':rd} if rd else {},run={'0':dict(w=2,f=[1,0,0,0,0],c=[0,0,0,0,0])},h=[0,1],fav={},nx=-1,lr=0,v=2))
        g=G(p,760,500);g.c.add_init_script("try{if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('zoeyq.save',"+json.dumps(json.dumps(sv))+")}}catch(e){}");g.g.reload();g.g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);g.g.mouse.click(3,497);g.ev("SPD=5");a=g.ev("JSON.stringify([PX.run[0],PX.rd[0]||0,nextLv(),roundOf(1)])");g.ev("(()=>{goNext();return 0})()");g.wait(3);i=g.ev("scene==='make'&&D.lv===1?(D.i<0?D.res+1:D.i):-1");t=g.play(('clear',));ok(f'old save, {rd} rounds done: goes on at the same step',json.loads(a)==[sv['px']['run']['0'],rd,1,rd+1] and i==2 and t is not None and not g.e and g.ev("PX.run[0].f.join('')+(PX.rd[0]||0)")=='11000'+str(rd),(a,i,t,g.e[:1]));g.b.close()
def states(p,o):
    # one labelled picture of every new state, to check each of them
    from PIL import Image,ImageDraw,ImageFont
    w,h=(1133,744) if o=='L' else (744,1133);g=G(p,w,h,spd=1);I=[]
    def add(n):I.append((n,g.shot()))
    def until(q,lim=25):
        t0=time.time()
        while not g.ev(q) and time.time()-t0<lim:time.sleep(.05)
    for i,k in enumerate(EV):
        lv=[1,2,3,9,7,4,6,8][i];g.run(lv,1,ev=k);g.ev("(()=>{D.x=D.ev.x-140;D.v=150;delete TAU[D.ev.k];return 0})()");until("D.st==='ev'");time.sleep(1.9);add(f'road: {k}, the finger shows it');n=0
        while g.ev("scene==='walk'&&D.st==='ev'&&!D.ev.fin") and n<40:
            q=g.hint();n+=1
            if q:g.tap(q[0],q[1],3)
            time.sleep(.55)
            if n==(7 if k=='bridge' else 2) and g.ev("D.st==='ev'&&!D.ev.fin"):add(f'road: {k}, playing')
        until("D.st!=='ev'||D.ev.fin>.4");add(f'road: {k}, done')
    g.run(1,2,'make');time.sleep(1.5);add('round 2: the animal holds up its card');g.ev("(()=>{delete TAU.pick;D.t=9;D.i=1;D.pop.fz=D.pop.grow=1;nextStep();return 0})()");time.sleep(1.9);add('round 2: three to choose from');x,y=g.ev("(()=>{const G=pickGeo();return[G.X[(D.pk.r+1)%3],G.y]})()");g.tap(x,y,2);time.sleep(.35);add('round 2: another one flies to Zoey');time.sleep(.45);add('round 2: she tries it and giggles');time.sleep(1.35);add('round 2: the card again, the right one wiggles');x,y=g.hint()[:2] if g.hint() else (0,0);x,y=g.ev("(()=>{const G=pickGeo();return[G.X[D.pk.r],G.y]})()");g.tap(x,y,2);time.sleep(.4);add('round 2: that is the one');time.sleep(1.3);add('round 2: and on with the recipe')
    g.ev("(()=>{D.i=2;D.pop.sf='milk';nextStep();return 0})()");time.sleep(1);add('round 2: choosing the topping')
    g.run(1,3);g.ev("(()=>{D.ev=null;D.x=1130;return 0})()");until("D.st==='meet'");time.sleep(.5);add('round 3: guests are waiting')
    for lv,n in(0,'one each'),(1,'into cups'):
        g.run(lv,3,'make');time.sleep(1.4);add(f'round 3: customers ask ({n})')
        g.ev("(()=>{D.t=9;D.pop1=%s;D.pop.layers=%s;D.pop.fz=D.pop.grow=1;D.pop.sf='milk';D.pop.tops=%s;D.i=D.L.steps.length-2;if(D.pop.type==='pop'){D.pop1=1;D.ang=0;zig(D.pop,'choco')}else zig(D.pop,'milk');delete TAU.share;nextStep();return 0})()"%(('1',"[{f:'honey',h:1}]",'[]') if lv==0 else ('undefined',"[{f:'water',h:1}]","['berry','mango','blue']")));time.sleep(1.9);add(f'round 3: share, {n}')
        k=0
        while g.ev("D.sv&&(D.sv.st==='go'||D.sv.st==='in')") and k<9:
            q=g.hint();k+=1
            if q:g.tap(q[0],q[1],2)
            time.sleep(.45)
            if k==2:add(f'round 3: share, {n}, counting')
            time.sleep(.5)
        until("D.sv&&D.sv.e>=2");add(f'round 3: everyone eats together ({n})');until("D.win>.6");add(f'round 3: everyone is happy ({n})')
    until("scene==='clear'&&D.t>2");add('round 3: finished')
    for lv in GL:
        g.run(lv,2,'gather');g.ev("(()=>{delete TAU['g_'+D.k];wearRun(D.lv);return 0})()");time.sleep(1.9);k=g.ev("D.k");add(f'gather: {k}, the finger shows it')
        for i in range(60):
            if g.ev("scene!=='gather'||D.st!=='go'"):break
            q=g.hint()
            if q:g.tap(q[0],q[1],3)
            time.sleep(.5)
            if i==3:add(f'gather: {k}, playing')
        time.sleep(.5);add(f'gather: {k}, done')
    n=5 if o=='L' else 9;W=420 if o=='L' else 250;H=int(h*W/w);f=ImageFont.load_default(15 if o=='L' else 12);S=Image.new('RGB',((W+6)*n,(H+24)*((len(I)+n-1)//n)),'white');d=ImageDraw.Draw(S)
    for i,(t,im) in enumerate(I):x,y=(i%n)*(W+6),(i//n)*(H+24);d.text((x+3,y+3),t,fill='black',font=f);S.paste(im.resize((W,H),Image.LANCZOS),(x,y+22))
    S.save(f'shots/states_{o}.png');print('  ',len(I),'pictures',S.size);ok('no page error',not g.e,g.e[:1]);g.b.close()
def sheet(p,o):
    # one picture for each event and each round, caption under it, for people to look at
    from PIL import Image,ImageDraw,ImageFont
    w,h=(1133,744) if o=='L' else (744,1133);g=G(p,w,h,spd=1);I=[]
    def until(q,lim=25):
        t0=time.time()
        while not g.ev(q) and time.time()-t0<lim:time.sleep(.03)
    def tap(n=1,gap=.5):
        for i in range(n):
            q=g.hint()
            if q:g.tap(q[0],q[1],2)
            time.sleep(gap)
    def add(c):I.append((c,g.shot()))
    CAP=dict(rain='下雨撐傘',ducks='帶小鴨過馬路',bridge='推車過小橋',peek='躲貓貓',cloud='吹走烏雲',pick3='撿貝殼、撿星星，數一二三',balloon='追氣球，抓住線線',stone='搬開大石頭')
    for k,lv in zip(EV,(1,2,7,6,12,3,13,8)):
        g.run(lv,1,ev=k);g.ev("(()=>{D.x=D.ev.x-140;D.v=150;TAU[D.ev.k]=1;return 0})()");until("D.st==='ev'");time.sleep(1.3)
        if k=='rain':tap(2,.6);until("D.ev.q>1&&D.ev.h>.5")
        elif k=='bridge':
            for i in range(30):
                tap(1,.3)
                if g.ev("(D.x-D.ev.x-150)/600>.5"):break
        elif k=='peek':tap(1,.75)
        elif k=='ducks':tap(2,.75)
        elif k=='cloud':tap(1,.35)
        elif k=='pick3':tap(1,.9)
        elif k=='balloon':tap(1,.5)
        else:tap(2,.3)
        add('路上：'+CAP[k])
    def make(lv,r,pre):g.run(lv,r,'make');time.sleep(.3);g.ev("(()=>{D.t=9;%s;nextStep();return 0})()"%pre)
    make(2,1,"D.i=-1");time.sleep(1.5);add('第一輪 跟著做：手指示範，跟以前一樣')
    make(1,2,"D.i=2;D.pop.fz=D.pop.grow=1;D.pop.sf='milk';zig(D.pop,'milk')");time.sleep(1.2);add('第二輪 自己選：看動物的圖卡，三個裡面挑一樣的')
    make(1,3,"D.i=3;D.pop.fz=D.pop.grow=1;D.pop.sf='milk';zig(D.pop,'milk');D.pop.tops=['berry','mango','blue'];TAU.share=1");time.sleep(1.4);tap(2,.75);add('第三輪 招待大家：做好一份，分給每一隻，數一二三')
    for lv,c in(0,'採食材：挖蜂蜜'),(5,'採食材：擠牛奶'),(15,'採食材：採草莓'):
        g.run(lv,2,'gather');g.ev("(()=>{wearRun(D.lv);TAU['g_'+D.k]=1;return 0})()");time.sleep(1)
        if lv==0:tap(3,1.25);until("D.act==='pour'&&D.pt>.1",3)
        else:tap(3,.6)
        add(c)
    fn=subprocess.run(['fc-match','-f','%{file}|%{index}','Noto Sans CJK TC:medium'],capture_output=True,text=True).stdout.split('|');F=lambda z:ImageFont.truetype(fn[0],z,index=int(fn[1])%65536);n=4 if o=='L' else 7;W=520 if o=='L' else 330;H=int(h*W/w);cap=40;f=F(21 if o=='L' else 17);S=Image.new('RGB',((W+14)*n+14,(H+cap+14)*((len(I)+n-1)//n)+14),'#fffaf2');d=ImageDraw.Draw(S)
    for i,(t,im) in enumerate(I):
        x,y=14+(i%n)*(W+14),14+(i//n)*(H+cap+14);S.paste(im.resize((W,H),Image.LANCZOS),(x,y));b=f
        while d.textlength(t,font=b)>W-6:b=F(b.size-1)
        d.text((x+(W-d.textlength(t,font=b))/2,y+H+6),t,fill='#5a3825',font=b)
    S.save(f'shots/play_{o}.png');print('  ',len(I),'pictures',S.size);ok('no page error',not g.e,g.e[:1]);g.b.close()
with sync_playwright() as p:
    if mode in('all','rules'):rotation(p);resume(p)
    for o in which:
        if mode in('all','time'):times(p,o)
        if mode in('all','tap'):levels(p,o,'tap')
        if mode in('all','drag'):levels(p,o,'drag')
        if mode in('all','events'):events(p,o)
        if mode in('all','idle'):idle(p,o)
        if mode in('all','palm'):palm(p,o)
        if mode=='sheet':sheet(p,o)
        if mode=='states':states(p,o)
print('PASS' if not bad else ('FAIL',bad));sys.exit(bool(bad))
