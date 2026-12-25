# whole clinic visits: ambulance, reception, all sixteen ailments, all five new check-ups, one medal. every step must finish by the chosen kind of touch alone, and nothing may throw.
# usage: tclin2.py [L|P|S|T] [tap|drag|hold|slow] [visits, e.g. 0123]      tap = a tap every .45 s near the target, slow = a tap every 1.3 s anywhere, drag = swipes only, hold = long presses only
from th import *
import random,json
which=sys.argv[1] if len(sys.argv)>1 else 'L';mode=sys.argv[2] if len(sys.argv)>2 else 'tap';only=sys.argv[3] if len(sys.argv)>3 else '01234';random.seed(5)
sizes=dict(L=(1133,744),P=(744,1133),S=(844,390),T=(390,844));w,h=sizes[which];SP=4;bad=[]
# animals with arms, wings, no arms, beaks, trunks, no ears
V=[[(0,'bump'),(1,'runny'),(2,'leg'),(3,'spots'),(4,'eye')],[(13,'cough'),(34,'thorn'),(17,'tooth'),(24,'bone'),(45,'cough')],[(47,'mud'),(86,'tummy'),(14,'fur'),(54,'cold'),(89,'ear')],[(33,'hic'),(30,'hot'),(95,'cold'),(83,'tooth'),(94,'thorn')]]
CK=[(0,['hw','bp','bell']),(3,['chart','echo']),(97,['hw','echo']),(1,['temp','doll','plush','shot'])]
with sync_playwright() as p:
    t=T(p,w,h,wait=False);t.g.on('console',lambda m:t.e.append(m.text[:300]) if m.type=='error' and 'net::' not in m.text and 'Failed to load' not in m.text else None);m=t.g.mouse;m.click(4,h-3);t.ev(f"SPD={SP}");done=set();tot=[]
    # every step reports itself when it ends: its name, how far it counted aloud, how many targets were touched
    t.ev("(()=>{window.__fin=[];const f=SCN.clinic.finish;SCN.clinic.finish=()=>{const k=SCN.clinic.key();f();__fin.push([k,D.cnt,D.hit.length])};return 0})()")
    def touch(q):
        # q: [hint x, hint y]; no hint -> somewhere in the middle
        x,y=q or (random.uniform(w*.3,w*.8),random.uniform(h*.3,h*.8));j=min(w,h)*.05
        if mode=='slow':x,y=random.uniform(w*.2,w*.95),random.uniform(h*.25,h*.95)
        x=min(w-3,max(3,x+random.uniform(-j,j)));y=min(h-3,max(h*.16,y+random.uniform(-j,j)))
        if mode in('tap','slow'):m.move(x,y);m.down();time.sleep(.02);m.up();time.sleep((.45 if mode=='tap' else 1.3)/SP-.02)
        elif mode=='hold':m.move(x,y);m.down();time.sleep(1.6/SP);m.up();time.sleep(.3/SP)
        else:
            x1=min(w-5,x+w*.3) if x<w*.6 else x-w*.3;m.move(x,y);m.down();m.move(x1,y-h*.04,steps=5);m.move(x,y+h*.02,steps=5);m.up();time.sleep(.25/SP)
    for v,P in enumerate(V+[None]):
        if str(v) not in only:continue
        plan='['+','.join(f"planOf({lv},'{o}')" for lv,o in P)+']' if P else '['+','.join("{lv:%d,k:LEVELS[%d].a,z:%s}"%(lv,lv,json.dumps(z+['hug'])) for lv,z in CK)+']'
        t.ev("(()=>{done=100;PX=okPx({v:2,t:2,own:{0:[0,1]},o:{...setsOf(0)[1]},md:[],h:LEVELS.map((l,i)=>i).filter(i=>i>2&&i%9)});enter('clinic',{plan:"+plan+",nurse:"+('43' if v%2 else '-1')+"});return 0})()");T0=t.ev("T");last=None;t1=T0;log=[];tp=T0;pt=[]
        while not t.e:
            s=t.ev("(()=>{const h=hint();return [scene,D.pl||'',D.st||'',D.i,D.p,D.q?D.q[D.i].z[D.p]:'',!!D.ct,T,h&&h.x?[h.x,h.y]:null,D.a?D.a.st||(D.a.pk>=0?'got':'cards'):'']})()")
            if s[0]!='clinic':break
            k=(s[1],s[2],s[3],s[4],s[9])
            if k!=last:
                if last and last[2]!=s[3] and not s[1]:pt.append(round(s[7]-tp));tp=s[7]
                if last and last[0] and not s[1]:tp=s[7];log.append('to the clinic %d s'%(s[7]-T0))
                last=k;t1=s[7]
            if s[7]-t1>30:bad.append((v,k));print('  STUCK',k,s[5]);t.shot(f'stuck{which}{mode}{v}');break
            if s[2]=='do' or s[1]:touch(s[8])
            else:time.sleep(.03)
        if t.e:bad.append((v,t.e[:2]));print('  ERROR',t.e[:3]);t.shot(f'err{which}{mode}{v}');break
        for k,n,z in t.ev("__fin.splice(0)"):
            done.add(k);want_n={'shot':3,'drip':3,'hw':5}.get(k);want_z={'count':3,'dab':3,'chart':3}.get(k)
            if want_n and n!=want_n or want_z and z!=want_z:bad.append((k,'counted',n,'touched',z))
        T1=t.ev("T")-T0;pt.append(round(T1+T0-tp));tot.append(round(T1));print(which,mode,'visit',v,[o for _,o in P] if P else [z for _,z in CK],'|',*log,'| patients',pt,'s | visit',round(T1),'s',flush=True)
    want=set(t.ev("JSON.stringify(Object.values(PLAN).flat())")and json.loads(t.ev("JSON.stringify(Object.values(PLAN).flat())")))|set(json.loads(t.ev("JSON.stringify(CHK5)")))|{'hug'}
    if set('01234')<=set(only):
        if want-done:bad.append(('never finished',sorted(want-done)))
        # the medal: five friends of one island, the fifth one healed in this visit
        t.ev("(()=>{localStorage.clear();PX=okPx({v:2,t:2,o2:{0:1},h:[0,1,2,3,40,41,42,43,44],run:{0:{w:0,f:[1,1,1,1,1],c:[1,1,1,1,0]}}});enter('clinic',{pl:'exam'});return 0})()");T0=t.ev("T")
        while t.ev("scene")=='clinic' and t.ev("T")-T0<90 and not t.e:
            s=t.ev("(()=>{const h=hint();return [D.st,h&&h.x?[h.x,h.y]:null]})()");touch(s[1]) if s[0]=='do' else time.sleep(.03)
        r=json.loads(t.ev("JSON.stringify([PX.md,JSON.parse(localStorage.getItem('zoeyq.save')).px.md,scene])"));print('  medals',r);ok=sorted(r[0])==[0,8]==sorted(r[1]);ok or bad.append(('medal',r))
    print('PASS' if not bad and not t.e else 'FAIL',which,mode,'visits',tot,'s',bad,t.e[:2]);t.b.close();sys.exit(bool(bad or t.e))
