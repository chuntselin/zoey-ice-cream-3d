# animal calls, the sounds of the places, the music of the islands: everything is there, in the right place and in the right order
import json
from th import *
bad=[]
def ok(n,v,x=''):
    print(' ','ok ' if v else 'NO ',n,x)
    if not v:bad.append(n)
with sync_playwright() as p:
    t=T(p,1133,744);ev=t.ev;w=t.g.wait_for_timeout;t.g.mouse.click(4,740);w(1500)
    ev("(()=>{songW=0;window.LG=[];const o=ac.createBufferSource.bind(ac);ac.createBufferSource=()=>{const s=o(),f=s.start.bind(s);s.start=(t=0,...a)=>{LG.push([+(s.buffer?s.buffer.duration:0).toFixed(3),+Math.max(t,ac.currentTime).toFixed(3),s.loop?1:0]);return f(t,...a)};return s};return 0})()")
    # all hundred: the call lies with the name, and it can be decoded
    for b in range(20):ev("(()=>{vFor(%d);return 0})()"%(b*5));t.g.wait_for_function("b=>window.__ev('VS['+(b+1)+']')===2",arg=b,timeout=30000)
    q=json.loads(t.g.evaluate("async()=>JSON.stringify(await window.__ev(`(async()=>{const r=[];for(const l of LEVELS){const k='c_'+l.a;if(!VOICE[k]){r.push([l.a,0]);continue}if(!VB[k])await decE(k);r.push([l.a,VB[k].duration])}return r})()`))"))
    ok('100 calls',len(q)==100 and all(.3<x[1]<3 for x in q),[x for x in q if not .3<x[1]<3]+['%.2f-%.2f s'%(min(x[1] for x in q),max(x[1] for x in q))])
    # one tap: the call, then the word
    ev("(()=>{SV.cur=null;tr=null;done=100;PX.h=[...Array(100).keys()];enter('home');return 0})()");w(1500);f=ev("JSON.stringify(homeFr().filter(f=>!f[4])[0])");f=json.loads(f);a=ev("LEVELS[%d].a"%f[0]);ev("(()=>{SQ.zh=null;SQ.end=0;LG.length=0;cryK='';return 0})()")
    t.g.mouse.click(f[1],f[2]-70*f[3]);w(2600);L=json.loads(ev("JSON.stringify(LG.filter(x=>!x[2]))"));c,n=ev("+VB['c_%s'].duration.toFixed(3)"%a),ev("+VB['%s'].duration.toFixed(3)"%a);i=[x for x in L if abs(x[0]-c)<.002];j=[x for x in L if abs(x[0]-n)<.002]
    ok('home: a tap on '+a,ev("cryK")==a and i and j and .3<j[0][1]-i[0][1]<1.75,[a,i[:1],j[:1]])
    # the road of every island has its own music; the loop is as long as written down
    for b in range(20):
        ev("(()=>{SV.cur=null;tr=null;done=100;enter('walk',%d);return 0})()"%(b*5+1));k='i:%02d'%b
        try:t.g.wait_for_function("k=>window.__ev(`bandN==='${k}'&&!!bandS`)",arg=k,timeout=9000)
        except Exception:pass
        q=json.loads(ev("JSON.stringify([bandN,!!bandS,bandS&&+(bandS.s.loopEnd-bandS.s.loopStart||bandS.s.buffer.duration).toFixed(4),MUS['%s']/44100,ambOf()[0],ambN])"%k));good=q[0]==k and q[1] and abs(q[2]-q[3])<.004 and q[4]==q[5]
        if not good or b in(0,8):ok('road of island %d'%(b+1),good,q)
    for lv,sc,want in((3,'walk','sea'),(44,'walk','under'),(49,'walk','night'),(20,'make','jungle'),(1,'castle','')):
        ev("(()=>{SV.cur=null;tr=null;done=100;enter('%s'%s);return 0})()"%(sc,'' if sc=='castle' else ','+str(lv)));w(1700);q=json.loads(ev("JSON.stringify([ambN,!!ambS,ambS?+ambS.q.gain.value.toFixed(3):0,ambS?+(ambS.s.loopEnd-ambS.s.loopStart).toFixed(3):0,ambN?+(AML[ambN]/44100).toFixed(3):0])"));ok(f'sound of the place: {sc} {lv}',q[0]==want and q[1]==bool(want) and abs(q[3]-q[4])<.002 and q[2]<.21,q)
    ev("(()=>{SV.cur=null;tr=null;done=100;enter('make',6);return 0})()");w(1500);ok('kitchen: nursery song',ev("bandN").startswith('s:'),ev("bandN"))
    # the kitchen: a touch on the guest makes it call and leaves the ice alone
    def heard():      # a busy machine needs longer than the iPad to get the call ready
        try:t.g.wait_for_function("window.__ev('cryK')",timeout=6000)
        except Exception:pass
    for v in((1133,744),(744,1133)):
        t.g.set_viewport_size(dict(width=v[0],height=v[1]));w(300);ev("(()=>{SV.cur=null;tr=null;done=100;enter('make',11);return 0})()");w(1200);ev("(()=>{if(D.i<0)nextStep();return 0})()");w(1500);q=json.loads(ev("JSON.stringify((L=>[L.ax,L.ay-128*L.as,D.i,D.prog])(lay()))"));ev("(()=>{cryK='';zhStop();SQ.zh=null;SQ.end=0;return 0})()");t.g.mouse.click(q[0],q[1]);heard();r=json.loads(ev("JSON.stringify([cryK,D.i,D.prog])"));ok('kitchen: a touch on the zebra %dx%d'%v,r[0]=='zeb' and r[1:]==q[2:],[q,r])
    t.g.set_viewport_size(dict(width=1133,height=744));w(300)
    # the bell: the guest answers
    ev("(()=>{SV.cur=null;tr=null;enter('walk',12);D.ev=null;D.x=1130;return 0})()");t.g.wait_for_function("window.__ev(\"D.st==='meet'\")",timeout=20000);w(300);ev("(()=>{cryK='';zhStop();SQ.zh=null;SQ.end=0;ring();return 0})()")
    try:t.g.wait_for_function("window.__ev('cryK')",timeout=7000)
    except Exception:pass
    ok('the bell: the lion answers',ev("cryK")=='lion',ev("cryK"))
    ok('no page error',not t.e,t.e[:2]);t.b.close()
import sys;print('PASS' if not bad else 'FAIL '+str(bad));sys.exit(bool(bad))
