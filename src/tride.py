# the ride to the clinic: everyone who is not well yet gets on, everyone gets a number, nobody is fetched twice. with real touches, and once without any
import json
from th import *
bad=[]
def ok(n,v,x=''):
    print(' ','ok ' if v else 'NO ',n,x,flush=True)
    if not v:bad.append(n)
RUN="(()=>{SV.cur=null;tr=null;speakQ=[];done=%d;PX=okPx({v:2,t:2,own:{0:[0]}});PX.run=%s;PX.o2={0:1,1:1};PX.h=%s;window.zh=[];window.en_=[];if(!window.sy0){window.sy0=say;say=x=>{zh.push(x);sy0(x)};window.en0=en;en=(k,...a)=>{en_.push(k);en0(k,...a)}};enter('clinic',{});return 0})()"
r=lambda f,c='0,0,0,0,0':'{w:-1,f:[%s],c:[%s]}'%(f,c)
def ride(t,touch,mx=70):
    """until the desk; returns the time and how many windows the car had"""
    ev,w,h=t.ev,t.w,t.h;n=0;t0=ev('T');W=set()
    while ev("D.pl")=='ambu' and ev('T')-t0<mx:
        W.add(ev("D.a?Math.ceil(D.a.n-1e-6):0"))
        if touch=='tap':t.g.mouse.click(w*.6,h*.7);t.g.wait_for_timeout(160)
        elif touch=='drag':t.g.mouse.move(w*.45,h*.8);t.g.mouse.down();t.g.mouse.move(w*.75,h*.8,steps=5);t.g.mouse.up()
        elif touch=='hold':t.g.mouse.move(w*.6,h*.7);t.g.mouse.down();t.g.wait_for_timeout(700);t.g.mouse.up()
        else:t.g.wait_for_timeout(400)
    return round(ev('T')-t0,1),max(W)
def desk(t,order):
    ev=t.ev;t.g.wait_for_function("window.__ev('!!(D.a&&D.a.t>.9&&!D.ct)')",timeout=20000)
    for i in order:x,y=ev("(()=>{const Q=STN.recep.G(D);return[Q.N>1?Q.mx(%d):Q.x,Q.N>1?Q.my:Q.y]})()"%i);t.g.mouse.click(x,y);t.g.wait_for_timeout(200)
    got=ev("JSON.stringify(D.a.g)");t.g.wait_for_function("window.__ev('!D.pl')",timeout=30000);return got
with sync_playwright() as p:
    for w,h,nm in((1133,744,'landscape'),(744,1133,'upright')):
        t=T(p,w,h);ev=t.ev;t.g.mouse.click(4,h-4);print(nm)
        for f,n,touch in(('1,0,0,0,0',1,'tap'),('1,1,0,0,0',2,'hold'),('1,1,1,1,1',5,'drag')):
            ev(RUN%(n,'{0:%s}'%r(f),'[]'));q=ev("D.q.map(c=>c.lv).join()");ok('%d wait: all are fetched'%n,q==','.join(map(str,range(n))),q)
            d,W=ride(t,touch);ok('  one window each, by '+touch,W==n and ev("D.pl")=='recep','%s windows, %s s'%(W,d));ks=ev("D.q.map(c=>c.k)");e=(lambda a:[k for i,k in enumerate(a) if i==0 or a[i-1]!=k])(ev("en_"));ok('  every name is said once',all(e.count(k)==1 for k in ks),[k for k in e if k in ks]);ok('  counted aloud',n==1 or [k for k in e if k[0]=='n' and k[1:].isdigit()]==['n%d'%(i+1) for i in range(n)],e[-6:])
            z=ev("zh");ok('  what hurts is told for each',len(z)>=n+2,len(z))
            order=[0] if n==1 else [1,0] if n==2 else [4,0,2,1,3];g=desk(t,order);ok('  a number for each',n==1 or all(x is not None for x in json.loads(g)) and len(json.loads(g))==n,g);ok('  number one goes first',ev("D.i")==0 and ev("D.q[0].lv")==0 and ev("!D.pl"))
            if n>1:dx=ev("STN.recep.G(D).mdx");ok('  room for a small finger',dx>=128,round(dx))
        # the bear is well: next time only the others
        ev(RUN%(2,'{0:%s}'%r('1,1,0,0,0','1,0,0,0,0'),'[0]'));ok('the one who is well stays home',ev("D.q.map(c=>c.lv).join()")=='1',ev("D.q.map(c=>c.lv).join()"))
        # two islands: five at most in one ride, the others next time
        ev(RUN%(7,'{0:%s,1:%s}'%(r('1,1,1,1,1'),r('1,1,0,0,0')),'[]'));q=ev("D.q.length");rest=ev("waitQ().length");ok('five at most in one ride',q==5 and rest==7,(q,rest))
        if nm=='landscape':
            # nobody touches anything: it still goes on
            ev(RUN%(2,'{0:%s}'%r('1,1,0,0,0'),'[]'));d,W=ride(t,'none',120);ok('goes on without a touch',ev("D.pl")=='recep' and W==2,'%s s'%d);t.g.wait_for_function("window.__ev('!D.pl')",timeout=90000);ok('the desk too',True)
            # three old friends come for a check-up
            ev(RUN%(9,'{}','[0,1,2,3]'));ok('check-up: three at the desk',ev("D.pl")=='recep' and ev("D.q.length")==3 and ev("D.chk"));desk(t,[2,1,0]);ok('  and in',ev("!D.pl"))
            # touched like mad
            import random;random.seed(4);ev(RUN%(5,'{0:%s}'%r('1,1,1,1,1'),'[]'));t0=ev('T')
            while ev("!!D.pl") and ev('T')-t0<90:t.g.mouse.click(random.random()*w*.94+w*.03,h*.2+random.random()*h*.76);t.g.wait_for_timeout(40)
            ok('wild taps',ev("!D.pl") and ev("scene")=='clinic',round(ev('T')-t0,1))
        ok('no page error',not t.e,t.e[:2]);t.b.close()
print('PASS' if not bad else 'FAIL '+str(bad));sys.exit(bool(bad))
