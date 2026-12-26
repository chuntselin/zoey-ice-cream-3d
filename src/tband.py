# the band: right tune in the right place, it loops without a hole, nursery songs elsewhere, short tunes start, nothing plays twice
import json
from th import *
bad=[]
def ok(n,v,x=''):
    print(' ','ok ' if v else 'NO ',n,x)
    if not v:bad.append(n)
with sync_playwright() as p:
    t=T(p,1133,744);ev=t.ev;t.g.mouse.click(4,740);t.g.wait_for_timeout(2500)
    ev("(()=>{window.anz=ac.createAnalyser();anz.fftSize=2048;mg.connect(anz);window.lev=()=>{const a=new Float32Array(2048);anz.getFloatTimeDomainData(a);return Math.sqrt(a.reduce((s,v)=>s+v*v,0)/2048)};window.ton=0;const o=tone;tone=(...a)=>{if(a[6]===mus)ton++;return o(...a)};return 0})()")
    for sc,want in(("enter('home')",'theme'),("enter('castle')",'home'),("enter('clinic',{plan:[planOf(1,'runny')],nurse:-1})",'clinic'),("enter('gala',0)",'ball'),("enter('party',99)",'night'),("enter('walk',1)",'song'),("enter('make',6)",'song'),("enter('map')",'song'),("enter('home')",'theme')):
        ev("(()=>{SV.cur=null;tr=null;done=100;%s;return 0})()"%sc);t.g.wait_for_timeout(3200);n0=ev("ton");t.g.wait_for_timeout(1500);n1=ev("ton");q=ev("JSON.stringify([bandN,!!bandS,bandS&&bandS.s.loop,bandS&&+(bandS.s.loopEnd-bandS.s.loopStart).toFixed(3),bandS&&+bandS.s.buffer.duration.toFixed(3),+lev().toFixed(4)])");ok(sc[:28].ljust(28)+' '+(want or 'nursery song'),(json.loads(q)[0]==want or want=='song' and json.loads(q)[0]=='s:'+ev('songOf()')) and json.loads(q)[1]==bool(want) and (n1>n0)==(not want),q+' synth notes %d'%(n1-n0))
    ev("(()=>{tr=null;enter('clear',{lv:1,f:'berry'});return 0})()");t.g.wait_for_timeout(300);ok('clear: short tune first',ev("D.jg")==2.9,ev("D.jg"))
    for k in('bell','pop','note','glug'):ev("(()=>{XLT.%s=-9;return 0})()"%k);n=ev("(()=>{let n=0;const o=ac.createBufferSource.bind(ac);ac.createBufferSource=()=>{n++;return o()};S.%s(1);ac.createBufferSource=o;return n})()"%k);ok('touch sound '+k+' is a recording',n==1,n)
    ok('no page error',not t.e,t.e[:2]);t.b.close()
import sys;print('PASS' if not bad else 'FAIL '+str(bad));sys.exit(bool(bad))
