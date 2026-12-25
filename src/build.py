# base.html + scenes.js + isl/*.js -> game/index.html ; also checks syntax
import re,glob,subprocess,sys,json
s=open('base.html').read();L=sorted(glob.glob('isl/*.js'));nx,art="'日本'",'japan'
packs='\n'.join(open(f).read() for f in L);m=re.findall(r"//@next (\S+) (\S+)",packs)
if m:nx,art="'"+m[-1][0]+"'",m[-1][1]
s=s.replace('/*@ISLANDS@*/',packs+open('princess.js').read()+open('wear.js').read()).replace('/*@SCENES@*/',open('scenes.js').read()+open('map.js').read()+open('clinic.js').read()+open('clinic2.js').read()+open('castle.js').read()+open('code.js').read()+open('rounds.js').read()+open('road.js').read()+open('gather.js').read()+open('puppet.js').read()+open('band.js').read()+open('taiwan.js').read()).replace('/*@NEXT@*/',f"const NEXT={nx},NEXTART={art};")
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
 ("S.bell();S.yay();party(W/2,H*.5,40);if(w.set)","jing('island',.55)||(S.bell(),S.yay());party(W/2,H*.5,40);if(w.set)")):assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
import shutil;[shutil.copy(f,'game') for f in glob.glob('sound/*.mp3')]
# round clouds
a="el(0,0,52,17,'rgba(255,255,255,.75)');el(-14,-13,24,20,'rgba(255,255,255,.75)');el(16,-9,20,16,'rgba(255,255,255,.75)')";assert s.count(a)==1;s=s.replace(a,"cloudP()")
s=s.replace("g.strokeStyle=INK","g.strokeStyle='rgba(110,62,46,.34)'")      # outlines stroked straight from a stored path
for a,b in(("function frame(ms){","function frame(ms){sfPace(ms);"),("const d=min(devicePixelRatio||1,2);","const d=min(devicePixelRatio||1,window.sfLow?1.5:2);")):assert s.count(a)==1,a;s=s.replace(a,b)
# a small child presses long: a sauce or a shaker that was picked up and did nothing yet goes to work by itself when the finger lifts
for a,b in(("best.auto=0;best.hold=1.25;","best.auto=best.did=0;best.hold=1.25;"),
 ("else if(T-t.tap<.35&&ptr.mv<30&&t.k!=='jug')t.auto=.001}","else if((t.k==='sauce'||t.k==='shake')&&!t.auto&&(ptr.mv<30||!t.did))t.auto=.001}"),
 ("if(on){if(t.lx)dab(","if(on){if(!t.auto)t.did=1;if(t.lx)dab("),
 # sprinkles settle on the dish instead of falling through a flat one (eclair, carpet roll, pavlova)
 ("ty:max(q[1]+10,-110+rnd()*(DISH[p.type]&&DISH[p.type].ty?DISH[p.type].ty:['cake','bri'].includes(p.type)?70:p.type==='aff'?90:205))","ty:landY(p,q[0],q[1]+10,DISH[p.type]&&DISH[p.type].ty?DISH[p.type].ty:['cake','bri'].includes(p.type)?70:p.type==='aff'?90:205)"),
 ("const inside=(p,x,y)=>","const landY=(p,x,a,R)=>{const X=x*1.04;let t=a;while(t<130&&!inside(p,X,t))t+=6;if(t>=130)return max(a,-110+rnd()*R);const b=max(R-110,t+34);for(let j=0;j<6;j++){const y=t+rnd()*(b-t);if(inside(p,X,y))return y}return t+2};\nconst inside=(p,x,y)=>"),
 ("grain(p,q.k,q.x,q.ty,q.i);m.need+=1/28;","grain(p,q.k,q.x,q.ty,q.i);m.need+=1/28;if(m.held&&!m.held.auto)m.held.did=1;")):assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
s=s.replace('/*@VER@*/0',open('VERSION').read().strip())
s=re.sub(r"共[一二三四五六七八九十]+種動物",f"共{len(re.findall(r"\{a:'\w+',\s*name:",s))}種動物",s)
open('game/index.html','w').write(s);open('chk.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[0])
r=subprocess.run(['node','--check','chk.js'],capture_output=True,text=True);print('syntax','ok' if r.returncode==0 else r.stderr[:900]);r.returncode==0 and subprocess.run(['python3','split.py']);sys.exit(r.returncode)
