# base.html + scenes.js + isl/*.js -> game/index.html ; also checks syntax
import re,glob,subprocess,sys,json,os
s=open('base.html').read();L=sorted(glob.glob('isl/*.js'));nx,art="'日本'",'japan'
packs='\n'.join(open(f).read() for f in L);m=re.findall(r"//@next (\S+) (\S+)",packs)
if m:nx,art="'"+m[-1][0]+"'",m[-1][1]
s=s.replace('/*@ISLANDS@*/',packs+open('princess.js').read()+open('wear.js').read()).replace('/*@SCENES@*/',open('scenes.js').read()+open('map.js').read()+open('clinic.js').read()+open('clinic2.js').read()+open('castle.js').read()+open('code.js').read()+open('rounds.js').read()+open('road.js').read()+open('gather.js').read()+open('puppet.js').read()+open('band.js').read()+open('amb.js').read()+open('taiwan.js').read()+open('puff.js').read()+open('toy.js').read().replace('/*@LITS@*/{a:{},m:{}}',open('pics/lits.json').read() if os.path.exists('pics/lits.json') else '{a:{},m:{}}')+open('relief.js').read()+open('world.js').read().replace('/*@PICS@*/{p:{},s:{}}',open('pics/pics.json').read())+open('rooms.js').read()+open('land.js').read()+open('gather3.js').read()+open('gather2.js').read()+open('play.js').read()+open('travel.js').read()+open('sleep.js').read()+open('play2.js').read()+open('toss.js').read()+open('juice.js').read()+open('paint.js').read()+open('race.js').read()+open('tune.js').read()+open('block.js').read()+open('road3.js').read()+open('clinic3.js').read()+open('kitchen3.js').read()+open('open.js').read()).replace('/*@NEXT@*/',f"const NEXT={nx},NEXTART={art};")
k='function at(x,y,s,fn,r=0,sy)';assert s.count(k)==1;s=s.replace(k,open('soft.js').read()+k)
s=s.replace('<script src="art.js"></script>','<script src="zoey.js"></script>')
assert s.count('104*L.zs')==2;s=s.replace('104*L.zs','80*L.zs')      # the counter reaches her hands
# soft edges where the old drawing set its own dark line: teaching finger, ornaments
for a,b in(("f();st('#74503f',7);f();g.fillStyle='#ffd9b8';g.fill();rr(-6,-1,12,14,6,'#ffc0a6');for(const X of[12,26])ln([[X,42],[X,56]],'#c98d6c',2.6);rr(-12,78,56,30,8,'#fbe4c2');st('#74503f',3.4);ln([[-8,88],[40,88]],'#dcb68a',3)}","f();g.strokeStyle='rgba(205,128,96,.55)';g.lineWidth=3;g.stroke();f();{const q=g.createRadialGradient(-6,8,4,6,46,64);q.addColorStop(0,'#fff0e2');q.addColorStop(.5,'#ffdcc2');q.addColorStop(1,'#f3b594');g.fillStyle=q}g.fill();el(0,6,6.4,7.4,'rgba(255,170,150,.55)');for(const X of[12,26])ln([[X,42],[X,57]],'rgba(214,138,104,.6)',3);rr(-13,77,58,30,12,'#fff3ea');st()}"),
 ("y.fillStyle=INK;y.fillRect(0,0,168,168)","y.fillStyle='#fffaf2';y.fillRect(0,0,168,168)")):assert s.count(a)==1,a[:60];s=s.replace(a,b)
assert s.count('L.zs=L.as*1.02')==2;s=s.replace('L.zs=L.as*1.02','L.zs=L.as*.90')      # a big head: a little smaller, so that it stays clear of the buttons
# music: where the band plays, the nursery synth is silent; the short tunes come first, the praise after them
for a,b in(("document.hidden)return;const n=songOf();","document.hidden)return;if(bandUpd())return;const n=songOf();"),
 ("D={...o,t:0,s:0};S.yay();en('c'+(1+o.lv%5))}","D={...o,t:0,s:0};const z=D.jg=jing('clear_a'),c=()=>en('c'+(1+o.lv%5));if(z)later(2.2,c);else{S.yay();c()}}"),
 ("w.s++;tone([784,988,1319][i],.5,.2,'triangle');tone([784,988,1319][i]*2,.4,.08);","w.s++;if(!w.jg){tone([784,988,1319][i],.5,.2,'triangle');tone([784,988,1319][i]*2,.4,.08)}"),
 ("if(w.t>1.9&&!w.z){w.z=1;","if(w.t>(w.jg?3.2:1.9)&&!w.z){w.z=1;"),("if(w.t>4.6&&!w.out){w.out=1;afterClear(w.lv)}","if(w.t>(w.jg?5.8:4.6)&&!w.out){w.out=1;afterClear(w.lv)}"),
 ("save();S.yay();en('sopretty');later(1.7,","save();jing('dress')?later(1.6,()=>en('sopretty')):(S.yay(),en('sopretty'));later(2.8,"),("if(w.tt>4.4&&!w.out){w.out=1;go('walk',w.lv)}","if(w.tt>5.2&&!w.out){w.out=1;go('walk',w.lv)}"),
 ("if(Q.mk)Q.mk(w.m,1);S.yay();","if(Q.mk)Q.mk(w.m,1);SCN.clinic.key()==='hug'&&jing('healed')||S.yay();"),
 ("if(o.home){later(.8,()=>say('大家都吃飽了！回家看醫生！'));return}","if(o.home)return;"),("if(D.home){if(D.t>8)go('home');return}","if(D.home)return bridgeHome(dt);"),("u=cl(.02+w.t*(port?.085:.065)","u=cl(.02+(w.wt||w.t)*(port?.085:.065)"),
 ("S.bell();S.yay();party(W/2,H*.5,40);if(w.set)","jing('island',.55)||(S.bell(),S.yay());party(W/2,H*.5,40);if(w.set)")):assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
# the animal calls first, then says its name (amb.js has the new enNow)
i=s.index('function enNow(k){');j=s.index('\n',i);s=s[:i]+s[j+1:]
for a,b in(("(k===enL&&T-enT<gap)","(k===enL&&T-enT<(gap&&VOICE['c_'+k]?gap+.9:gap))"),("function animal(k,x,y,s,o={}){","function animal(k,x,y,s,o={}){if(k===cryK&&T-cryT<cryD)o=cryO(o);"),
 ("if(!s||m.win||m.eat||m.fin)return;if(m.pk)return pickDown();","if(!s||m.win||m.eat||m.fin)return;if(m.pk)return pickDown();if(guestTap(m,L))return;")):assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
import shutil,os;[shutil.copy(f,'game') for f in glob.glob('sound/*.mp3')];[os.remove(f) for f in glob.glob('game/*.webp') if not os.path.exists('pics/'+os.path.basename(f))];[shutil.copy(f,'game') for f in glob.glob('pics/*.webp')]
# the curtain waits for the pictures of the next scene, three seconds at most
a="if(tr.t>=.56&&!tr.m){";assert s.count(a)==1;s=s.replace(a,"if(tr.t>=.56&&!tr.m&&(tr.h=(tr.h||0)+dt)<3&&!worldReady(tr.s,tr.a))tr.t=.56;else if(tr.t>=.56&&!tr.m){")
# round clouds
a="el(0,0,52,17,'rgba(255,255,255,.75)');el(-14,-13,24,20,'rgba(255,255,255,.75)');el(16,-9,20,16,'rgba(255,255,255,.75)')";assert s.count(a)==1;s=s.replace(a,"cloudP()")
s=s.replace("g.strokeStyle=INK","g.strokeStyle='rgba(110,62,46,.34)'")      # outlines stroked straight from a stored path
for a,b in(("function frame(ms){","function frame(ms){sfPace(ms);"),("const d=min(devicePixelRatio||1,2);","const d=min(devicePixelRatio||1,window.sfLow&&scene!=='card'?1.5:2);")):assert s.count(a)==1,a;s=s.replace(a,b)
# a small child presses long: a sauce or a shaker that was picked up and did nothing yet goes to work by itself when the finger lifts
for a,b in(("best.auto=0;best.hold=1.25;","best.auto=best.did=0;best.hold=1.25;"),
 ("else if(T-t.tap<.35&&ptr.mv<30&&t.k!=='jug')t.auto=.001}","else if((t.k==='sauce'||t.k==='shake')&&!t.auto&&(ptr.mv<30||!t.did))t.auto=.001}"),
 ("if(on){if(t.lx)dab(","if(on){if(!t.auto)t.did=1;if(t.lx)dab("),
 # sprinkles settle on the dish instead of falling through a flat one (eclair, carpet roll, pavlova)
 ("ty:max(q[1]+10,-110+rnd()*(DISH[p.type]&&DISH[p.type].ty?DISH[p.type].ty:['cake','bri'].includes(p.type)?70:p.type==='aff'?90:205))","ty:landY(p,q[0],q[1]+10,DISH[p.type]&&DISH[p.type].ty?DISH[p.type].ty:['cake','bri'].includes(p.type)?70:p.type==='aff'?90:205)"),
 ("const inside=(p,x,y)=>","const landY=(p,x,a,R)=>{const X=x*1.04;let t=a;while(t<130&&!inside(p,X,t))t+=6;if(t>=130)return max(a,-110+rnd()*R);const b=max(R-110,t+34);for(let j=0;j<6;j++){const y=t+rnd()*(b-t);if(inside(p,X,y))return y}return t+2};\nconst inside=(p,x,y)=>"),
 ("grain(p,q.k,q.x,q.ty,q.i);m.need+=1/28;","grain(p,q.k,q.x,q.ty,q.i);m.need+=1/28;if(m.held&&!m.held.auto)m.held.did=1;")):assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
# things the toy look swaps
for a,b in(("else if(o.happy){g.beginPath();g.arc(k*24,-143,11,PI*1.12,PI*1.88);st('#ffd34d',4)}",""),("{el(k*24,-148,15,16);st('#ffd34d',4)}","{}"),("const ball=f=>","let ball=f=>"),("const gemBig=(","let gemBig=("),("el(-24,-150,16,16,'#6d5a52');el(24,-150,16,16,'#6d5a52')","el(-24,-150,16,16,'#d9b48b');el(24,-150,16,16,'#d9b48b')"),("const btnR=()=>","let btnR=()=>"),
 ("g.fillStyle=lg(L.cy,H,'#ffe9c9','#f2c990');g.fillRect(0,L.cy,W,H);g.fillStyle='#c98d55';g.fillRect(0,L.cy-7,W,16);ln([[0,L.cy-7],[W,L.cy-7]],INK,3);ln([[0,L.cy+9],[W,L.cy+9]],INK,3);if(!m.win)","table(L.cy);if(!m.win)"),
 ("g.globalAlpha=.1;for(let i=1;i<5;i++)ln([[0,L.cy+(H-L.cy)*i/5],[W,L.cy+(H-L.cy)*i/5+sin(i)*8]],'#8a5530',3);g.globalAlpha=1;","")):assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
# machines get their light while they move
i=s.index('function makeDraw(');j=s.index('\nfunction ',i+20);t=s[i:j];n0=t.count('relief')
t=t.replace("u,()=>Q.draw(m,p))","u,()=>reliefM(k,()=>Q.draw(m,p)))")
for f in('shaver(m)','slicer(m)','softie(m)','lemonHalf(m)','rollC(m)','spreadM(m)','stampM(m)','peelM(m)','blendM(m)','crackM(m)','carveM(m)','pumpM(m)','churnM(m)','sliceM(m)','rollM(m,p)','bagM(m)','forkM({sx:m.sx,grow:p.grow})'):t=t.replace("u,()=>"+f+")","u,()=>reliefM('"+f.split('(')[0]+"',()=>"+f+"))")
assert t.count('reliefM')>=17,t.count('reliefM');s=s[:i]+t+s[j:]
# the map, the bridge and the pointing hand use the pictures
for a,b in(("land('rgba(40,110,140,.35)',16*u,1.05);","if(!landPic(b,mid,u)){land('rgba(40,110,140,.35)',16*u,1.05);"),("el(q[0],q[1],(10+sr(k)*9)*u,(8+sr(k)*6)*u,'rgba(80,140,70,.22)')}","el(q[0],q[1],(10+sr(k)*9)*u,(8+sr(k)*6)*u,'rgba(80,140,70,.22)')}}"),
 ("rr(-tw/2,-28,tw,56,26,done>=b*5?'#f2867c':'#b9b4ae');st(INK,3);g.fillStyle='#fffaf0';g.fillText(t,0,2);","sign3(t,0,0,34,done>=b*5?'#f2776e':'#b5aea6');"),
 ("el(0,6,56,54,'rgba(90,50,30,.3)');el(0,0,56,54,ok?'#fffaf0':'#d5d0ca');st(INK,3.4);el(0,0,48,46,0);st(i<done?'#ffc531':ok?'#f2867c':'#b9b4ae',5);","if(!nodeDisc(i,ok)){el(0,6,56,54,'rgba(90,50,30,.3)');el(0,0,56,54,ok?'#fffaf0':'#d5d0ca');st(INK,3.4);el(0,0,48,46,0);st(i<done?'#ffc531':ok?'#f2867c':'#b9b4ae',5)}"),
 ("rr(-230,-215,460,430,44,'#fffaf0');st(INK,5);rr(-214,-199,428,398,34);st('#f2c98a',4);","softFrame(-214,-199,428,398,34,15,'#fffaf2','#eebf8f');"),
 ("if(w.isl>0)return(ISLE[w.isl+1]","return(ISLE[w.isl+1]"),
 ("g.strokeStyle=k;g.lineWidth=bw+1;g.stroke()});","g.strokeStyle=blend(k,'#7a3a5a',.16);g.lineWidth=bw+1.4;g.stroke();g.strokeStyle=k;g.lineWidth=bw*.70;g.stroke();g.strokeStyle=blend(k,'#ffffff',.45);g.lineWidth=bw*.24;g.stroke()});"),
 ("s*(1+sr(i)),()=>{el(0,0,80,26,'#fff');el(-24,-20,36,28,'#fff');el(26,-14,32,24,'#fff')});","s*(1+sr(i)),()=>{if(!pic3('cloud'+i%2,0,30,100)){el(0,0,80,26,'#fff');el(-24,-20,36,28,'#fff');el(26,-14,32,24,'#fff')}});"),
 ("g.globalAlpha=a;at(x,y,k,()=>{const f=()=>{g.beginPath();g.roundRect(-11,-5,22,62,11);","g.globalAlpha=a;if(!fingPic(x,y,k))at(x,y,k,()=>{const f=()=>{g.beginPath();g.roundRect(-11,-5,22,62,11);")):
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
for n in('ladyb','toothB','bunny','pinwh','coolP','nlamp','capN'):a='const '+n+'=';assert s.count(a)==1,(s.count(a),a);s=s.replace(a,'let '+n+'=')      # drawn again as 3D pictures in clinic3.js
for a,b in((",()=>{if(!port){rr(-9,60,18,72,4,'#dfe9ee');st(INK,3);rr(-50,126,100,14,7,'#c3d2da');st(INK,3)}rr(-90,-70,180,140,20,'#fffaf4');st(INK,3.6);g.save();",",()=>{if(!has('tech')){if(!port){rr(-9,60,18,72,4,'#dfe9ee');st(INK,3);rr(-50,126,100,14,7,'#c3d2da');st(INK,3)}rr(-90,-70,180,140,20,'#fffaf4');st(INK,3.6)}g.save();"),
 ("g.fillRect(-78,yy,156,5);g.restore();rr(-78,-58,156,104,12);st(INK,3);for(const[a,q]of","g.fillRect(-78,yy,156,5);g.restore();if(echoF())return;rr(-78,-58,156,104,12);st(INK,3);for(const[a,q]of"),
 ("cb();st(INK,8*G.as);cb();st('#8fa3b0',4.4*G.as);","tubeS(cb,5*G.as,'#93a3b3');"),
 ("at(mx,my,as,()=>{rr(-32,-50,64,50,17,'#dff4fb')","at(mx,my,as,()=>{if(nebP())return;rr(-32,-50,64,50,17,'#dff4fb')"),
 ("tb();st(INK,10*as);tb();st('#c6eaf2',6*as);","tubeS(tb,6.4*as,'#c6eaf2');"),
 ("tb();st(INK,7*as);tb();st('#d9f1fb',4*as);","tubeS(tb,4.4*as,'#d3edf8');"),
 ("ln([[X,Y-44*as],[X,fy]],INK,11*as);ln([[X,Y-44*as],[X,fy]],'#dfe9ee',6.4*as);ln([[X-28*as,fy],[X+28*as,fy]],INK,10*as);ln([[X-28*as,fy],[X+28*as,fy]],'#c3d2da',5.6*as);","if(has('tpol')){pic3('tpol',X,fy+4*as,100*as);barS(X-4*as,Y-48*as,8*as,fy-Y+44*as,4*as,'#dbe4ea',1)}else{ln([[X,Y-44*as],[X,fy]],INK,11*as);ln([[X,Y-44*as],[X,fy]],'#dfe9ee',6.4*as);ln([[X-28*as,fy],[X+28*as,fy]],INK,10*as);ln([[X-28*as,fy],[X+28*as,fy]],'#c3d2da',5.6*as)}"),
 ("at(X,Y,as*e*(1+.05*sin(T*4)),()=>{star(44,'#fff6cf')","at(X,Y,as*e*(1+.05*sin(T*4)),()=>{if(dripStar(w.pg*.86+.05))return;star(44,'#fff6cf')"),
 ("at(ax,ay,as*1.02,()=>{star(17,'#ffd34d')","at(ax,ay,as*1.02,()=>{if(has('str0'))return void pic3('str0',0,0,44);star(17,'#ffd34d')"),
 ("G.as,()=>{star(17,'#ffd34d');st(INK,2.8);for(const k of[-1,1])el(k*4,-1,1.7,2.3,INK)","G.as,()=>{if(has('str0'))return void pic3('str0',0,0,44);star(17,'#ffd34d');st(INK,2.8);for(const k of[-1,1])el(k*4,-1,1.7,2.3,INK)"),
 ("at(w.bx,Y-20*as,as*1.3,()=>{ln([[0,-26],[0,-6]],INK,13)","at(w.bx,Y-20*as,as*1.3,()=>{if(bellP())return;ln([[0,-26],[0,-6]],INK,13)"),
 ("g.fillRect(x-w,yy,w*2,5*as);g.restore();rr(x-w,y-q,w*2,q*2,20*as);st(INK,11*as)","g.fillRect(x-w,yy,w*2,5*as);g.restore();if(xrF(x,y,as))return;rr(x-w,y-q,w*2,q*2,20*as);st(INK,11*as)")):
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
for a,b in(("g.fillStyle='rgba(233,247,250,.78)';g.fill();st()});","if(moldBack())return;g.fillStyle='rgba(233,247,250,.78)';g.fill();st()});"),
 ("   g.beginPath();g.roundRect(-97,-138,194,276,[22,22,96,96]);st(p.fz>.3?'#a6d9ee':'#7fa9b8',5+p.fz*3);","   if(moldGlass(p))return;g.beginPath();g.roundRect(-97,-138,194,276,[22,22,96,96]);st(p.fz>.3?'#a6d9ee':'#7fa9b8',5+p.fz*3);"),
 ("()=>{el(56,66,9,8,'#fff');st(INK,2);el(40,48,14,12,'#fff');st(INK,2);el(0,0,70,60,p.type==='ice'?'#cfe6f5':'#fff');st();drawPop","()=>{bubS(p.type==='ice');drawPop")):
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
for n in('plateB','bowlF','stick'):a='const '+n+'=';assert s.count(a)==1,(s.count(a),a);s=s.replace(a,'let '+n+'=')      # drawn again as pictures in kitchen3.js
a="if(X&&X.back)X.back(p);if(p.type==='pop')stick();";assert s.count(a)==2,s.count(a);s=s.replace(a,"if(X&&X.back)X.back(p);dishBack(p);if(p.type==='pop')stick();")
a="el(W*.5,H*.16,60*s,60*s,'#fff3c4');";assert s.count(a)==1;s=s.replace(a,"if(!sunBig(W*.5,H*.17,s))el(W*.5,H*.16,60*s,60*s,'#fff3c4');")
for a,b in(("const glassP=(a,b,t,h)=>()=>{g.beginPath();g.moveTo(-a,t);g.lineTo(a,t);g.lineTo(b,h);g.quadraticCurveTo(0,h+16,-b,h);g.closePath()};","const glassP=(a,b,t,h)=>Object.assign(()=>{g.beginPath();g.moveTo(-a,t);g.lineTo(a,t);g.lineTo(b,h);g.quadraticCurveTo(0,h+16,-b,h);g.closePath()},{q:[a,b,t,h]});"),
 ("const glassD=(P,body)=>{P();","const glassD=(P,body)=>{if(glassN(P,body))return;P();"),
 ("gl();g.fillStyle='rgba(222,240,243,.75)';g.fill();rr(-9,112,18,30,4,'#cfe3e8')","if(RCO){gl();g.fillStyle='rgba(222,240,243,.75)';g.fill()}else glassBk(gl,80,-66);rr(-9,112,18,30,4,'#cfe3e8')"),
 ("g.restore();gl();st('#86aab6',5);ln([[-62,-46],[-50,70]],'rgba(255,255,255,.85)',8);","g.restore();if(RCO){gl();st('#86aab6',5);ln([[-62,-46],[-50,70]],'rgba(255,255,255,.85)',8)}else glassFr(gl,80,62,-66,104);")):
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
a="star(54,'#ffc531');st(INK,3.4);star(30,'#ffe487')";assert s.count(a)==1,s.count(a);s=s.replace(a,"star(54,'#ffc531');if(!has('stargold')){st(INK,3.4);star(30,'#ffe487')}")
# the dress-up room: alcoves, cells and name plates
for a,b,n in(("card(x,y,a,b,on,z,0,()=>{el(0,b*.04,a*.4,min(a*.4,b*.4),['#ffe0ea','#e0f0ff','#fff0cc'][i]);setIcon(setsOf(w.isl)[w.S[i]],0,b*.02,min(b*.86,a*1.24))})","at(x,y,z,()=>{niche(a,b,on,i);const z2=min(b*.90,a*1.30);setIcon(setsOf(w.isl)[w.S[i]],0,b*.5-a*.16-z2*.37,z2)})",1),
 ("rr(-a*.47,-b*.5+6,a*.94,b,30*s,'rgba(140,60,90,.25)');rr(-a*.47,-b*.5,a*.94,b,30*s,on?'#fff3c4':'#fffaf4');st(on?'#f0a030':INK,on?7:3.5);f(a,b,bg)","softFrame(-a*.42,-b*.45,a*.84,b*.9,24*s,6*s,on?'#fff3c4':'#fffaf4',on?'#f5b445':'#f0c9b4');f(a,b,bg)",1),
 ("rr(G.x0-14*s,G.y0-16*s,G.x1-G.x0+28*s,G.y1-G.y0+26*s,24*s,'#d99a6e');st(INK,4);rr(G.x0-4*s,G.y0-6*s,G.x1-G.x0+8*s,G.y1-G.y0+6*s,16*s,'#fbe3cc');st(INK,2.5);","softFrame(G.x0-4*s,G.y0-6*s,G.x1-G.x0+8*s,G.y1-G.y0+8*s,18*s,12*s,'#ffecd8','#dba066');",1),
 ("rr(x-a/2,y-b/2,a,b,18*s,!own?'#f1dfd2':on?'#fff0b8':'#fffaf4');st(!own?'rgba(110,60,40,.25)':on?'#f0a030':'rgba(110,60,40,.55)',on?6:2.5);","cellS(x-a/2,y-b/2,a,b,18*s,own,on);",1),
 ("rr(-tw/2,-31,tw,62,28,'#fffaf0');st(INK,3.4);","plateS(-tw/2,-31,tw,62,28);",2),
 ("g.fillStyle='rgba(255,250,240,.9)';g.fillRect(0,H-h,W,h);ln([[0,H-h],[W,H-h]],INK,2.5);","g.fillStyle=lg(H-h-10,H-h,'rgba(120,70,60,0)','rgba(120,70,60,.20)');g.fillRect(0,H-h-10,W,10);g.fillStyle=lg(H-h,H,'rgba(255,253,247,.97)','rgba(255,240,222,.97)');g.fillRect(0,H-h,W,h);g.fillStyle='#fff';g.fillRect(0,H-h,W,2);",1)):assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
# the round font comes with the game (font/mkfont.py), so the signs look the same without a network
import shutil as _sh;_sh.copy('font/huninn.woff2','game/huninn.woff2')
for a,b in(('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Huninn&display=swap">\n',''),("try{document.fonts.load('40px Huninn','小羽的冰淇淋車Zoey')}catch(e){}","try{new FontFace('Huninn','url('+U('huninn.woff2')+')').load().then(f=>document.fonts.add(f),()=>{})}catch(e){}")):assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
s=s.replace('/*@VER@*/0',open('VERSION').read().strip())
s=re.sub(r"共[一二三四五六七八九十]+種動物",f"共{len(re.findall(r"\{a:'\w+',\s*name:",s))}種動物",s)
open('game/index.html','w').write(s);open('chk.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[0])
r=subprocess.run(['node','--check','chk.js'],capture_output=True,text=True);print('syntax','ok' if r.returncode==0 else r.stderr[:900]);r.returncode==0 and subprocess.run(['python3','split.py']);sys.exit(r.returncode)
