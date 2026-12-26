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
    # the home page: sung once from the beginning, then the tune alone takes over at the very sample where the song ends
    ev("(()=>{SV.cur=null;tr=null;done=100;enter('home');return 0})()");t.g.wait_for_timeout(3000);q=ev("JSON.stringify([bandN,songW,+songT().toFixed(1),bandS&&bandS.s.loop,bandS&&+bandS.L.toFixed(3)])");v=json.loads(q);ok('home sings first',v[0]=='song' and v[2]>.5 and v[3] is False and abs(v[4]-2217600/44100)<.002,q)
    ev("(()=>{enter('castle');return 0})()");t.g.wait_for_timeout(700);ev("(()=>{enter('home');return 0})()");t.g.wait_for_timeout(2600);ok('left early: from the start again',ev("bandN")=='song' and .3<ev("songT()")<2.7,ev("songT()"))
    ev("(()=>{enter('map');return 0})()");t.g.wait_for_timeout(900);ok('it goes on while the map is open',ev("bandN")=='song' and ev("songT()")>3,ev("songT()"));ev("(()=>{enter('home');return 0})()");t.g.wait_for_timeout(300)
    ev("(()=>{MUS.song=7*44100;bandStop();bandN='';return 0})()");t.g.wait_for_timeout(700);e=ev("bandS.t0+bandS.L");t.g.wait_for_timeout(7600);q=ev("JSON.stringify([bandN,songW,bandS&&bandS.t0,bandS&&bandS.s.loop])");v=json.loads(q);ok('then the tune alone, without a hole',v[0]=='theme' and v[1]==0 and abs(v[2]-e)<1e-6 and v[3] is True,q);ev("(()=>{MUS.song=2217600;return 0})()")
    t.g.mouse.click(566,66);t.g.wait_for_timeout(1500);ok('a touch on the title: sung again',ev("bandN")=='song' and ev("D.tl.i")==3,ev("JSON.stringify([bandN,D.tl])"))
    ev("(()=>{songW=0;return 0})()")
    ev("(()=>{PX.run={0:{w:-1,f:[1,1,1,1,1],c:[0,0,0,0,0]}};enter('bridge',{isl:0,home:1});return 0})()");t.g.wait_for_timeout(2300);ok('an island is finished: the end of the song',ev("bandN")=='songend' and ev("songT()")>.4 and ev("D.sg")==1,ev("JSON.stringify([bandN,songT(),D.sg])"));t0=ev('T');t.g.wait_for_function("window.__ev('scene')==='home'",timeout=40000);ok('  once, then home',12<ev('T')-t0<22,round(ev('T')-t0,1))
    ev("(()=>{PX.run={};songW=0;return 0})()")
    for sc,want in(("enter('home')",'theme'),("enter('castle')",'home'),("enter('clinic',{plan:[planOf(1,'runny')],nurse:-1})",'clinic'),("enter('gala',0)",'ball'),("enter('party',99)",'night'),("enter('walk',1)",'i:00'),("enter('make',6)",'song'),("enter('map')",'song'),("enter('home')",'theme')):
        ev("(()=>{SV.cur=null;tr=null;done=100;%s;return 0})()"%sc);t.g.wait_for_timeout(3200);n0=ev("ton");t.g.wait_for_timeout(1500);n1=ev("ton");q=ev("JSON.stringify([bandN,!!bandS,bandS&&bandS.s.loop,bandS&&+(bandS.s.loopEnd-bandS.s.loopStart).toFixed(3),bandS&&+bandS.s.buffer.duration.toFixed(3),+lev().toFixed(4)])");ok(sc[:28].ljust(28)+' '+(want or 'nursery song'),(json.loads(q)[0]==want or want=='song' and json.loads(q)[0]=='s:'+ev('songOf()')) and json.loads(q)[1]==bool(want) and (n1>n0)==(not want),q+' synth notes %d'%(n1-n0))
    ev("(()=>{tr=null;enter('clear',{lv:1,f:'berry'});return 0})()");t.g.wait_for_timeout(300);ok('clear: short tune first',ev("D.jg")==2.9,ev("D.jg"))
    for k in('bell','pop','note','glug'):ev("(()=>{XLT.%s=-9;return 0})()"%k);n=ev("(()=>{let n=0;const o=ac.createBufferSource.bind(ac);ac.createBufferSource=()=>{n++;return o()};S.%s(1);ac.createBufferSource=o;return n})()"%k);ok('touch sound '+k+' is a recording',n==1,n)
    ok('no page error',not t.e,t.e[:2]);t.b.close()
import sys;print('PASS' if not bad else 'FAIL '+str(bad));sys.exit(bool(bad))
