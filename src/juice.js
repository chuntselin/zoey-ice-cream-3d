/* ========== 切水果、打果汁（juice）：劃過去切開 → 按住打成果汁 → 大家用吸管喝光 ==========
 水果、果汁機的底座和蓋子在 art3d/sets/dio_f1juice.py，玻璃杯、果汁和吸管是這裡畫的。用 tbooth.py LP juice 測
 切：手指劃過去就裂開，點一下也會；每一根手指都算。沒切到的沉下去，再從別的地方飄上來。最後一顆大西瓜要三下。沒有刀，只有一道光
 打：按住就轉（按哪裡都算），放開會停，再按接著打；連點也會前進
 喝：點誰誰就喝，點旁邊算最近的，喝飽了打嗝
 每一輪只出兩種顏色的水果，所以混出來的顏色一定乾淨：紅黃變橘、藍紅變紫、紅白變粉紅。加新水果時不要混進第三種顏色
 過關後也會路過：第 5、10、15、20 座島（princess.js 的 WAY），只切兩顆和大西瓜 */
/* （用變數選的句子寫在這裡：say('變成橘色的果汁囉！') say('變成紫色的果汁囉！') say('變成粉紅色的果汁囉！') say('咕嚕咕嚕，全部喝光光囉！') say('再來打一杯果汁！')） */
const /* 水果：[英文, 半徑（公尺）, 果汁的顏色] */JF={berry:['berry',.60,['#ff5a6e','#ff9aa2','#ffd9d6']],pine:['pinew',.78,['#ffd23c','#ffe98f','#fff6d0']],bana:['banaw',.84,['#ffe27a','#fff3c4','#ffd94a']],lemon:['lemon',.68,['#ffe33f','#fff6b0','#ffffff']],mango:['mango',.70,['#ffae3a','#ffd07a','#ff9a3a']],blue:['blue',.62,['#7f86e6','#b9b3f5','#e2e0ff']],coco:['coco',.66,['#ffffff','#f3f8fb','#dcebf4']],drag:['dragw',.72,['#ff7ab6','#ffffff','#ffd0e4']],melon:['melonw',.88,['#ff5566','#ff98a0','#ffd3cf']]},
 /* 三種果汁：英文、句子、[果汁, 暗, 亮]、混在一起的兩種顏色、除了草莓以外出哪些 */
 JMIX=[{en:'mixor',zh:'變成橘色的果汁囉！',c:['#ffa63e','#f28a1c','#ffd09a'],a:'#ff5a6e',b:'#ffd23c',o:['pine','bana','mango','lemon']},{en:'mixpu',zh:'變成紫色的果汁囉！',c:['#a97fe6','#8658cc','#d3bcf7'],a:'#5b74d4',b:'#ff5a6e',o:['blue']},{en:'mixpi',zh:'變成粉紅色的果汁囉！',c:['#ff9fc0','#f2789f','#ffd3e2'],a:'#ff5a6e',b:'#ffffff',o:['coco','drag','coco']}],
 /* 切好的水果疊在杯子裡的位置 [左右, 離杯底多高]（公尺） */JSL=[[-.36,.30],[.34,.28],[-.02,.42],[.42,.66],[-.40,.68],[.02,.80],[-.30,1.04],[.38,1.02],[.04,1.18],[.48,1.36],[-.44,1.38],[.02,1.54],[-.24,1.76],[.32,1.74],[-.54,1.74],[.58,1.70]],
 jOf=(next,rd)=>next===undefined?rd%3:Math.floor(next/25)%3,
 jList=(next,rd)=>{const o=JMIX[jOf(next,rd)].o,n=Math.floor(rd/3)*3,q=j=>o[(j+n)%o.length];return next===undefined?[q(0),'berry',q(1),'berry',q(2)]:[q(0),'berry']},
 jHex=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(mix(parseInt(a.slice(i,i+2),16),parseInt(b.slice(i,i+2),16),t)).toString(16).padStart(2,'0')).join('');
/* 每一根手指的動作都排隊，一格一起處理：劃得很快也不會漏掉 */
const JQ=[];for(const[n,c]of[['pointerdown','d'],['pointermove','m'],['pointerup','u'],['pointercancel','u']])cv.addEventListener(n,e=>{if(scene==='juice'&&!tr&&D&&D.fg)JQ.push([c,e.pointerId,e.clientX,evY(e)])});
/* 果汁機的馬達：每一格都說「半秒後停」，離開這個畫面自己就會停 */
let JN=null;
const jMotor=(v,p)=>{if(!ac||mute)return;const t=ac.currentTime;if(!JN){if(v<.03)return;const q=ac.createGain(),f=ac.createBiquadFilter(),n=ac.createBufferSource(),b=ac.createBiquadFilter(),u=ac.createGain();f.type='lowpass';f.frequency.value=1500;q.gain.value=0;f.connect(q);q.connect(mg);
  const o=[[1,'sawtooth',.34],[1.012,'sawtooth',.26],[2.02,'triangle',.70]].map(([m,ty,a])=>{const o=ac.createOscillator(),u=ac.createGain();o.type=ty;o.frequency.value=80*m;u.gain.value=a;o.connect(u).connect(f);o.start();return{o,m}});n.buffer=noiseBuf;n.loop=true;b.type='bandpass';b.frequency.value=1500;b.Q.value=.6;u.gain.value=1.1;n.connect(b).connect(u).connect(q);n.start();const me=JN={q,o,n};n.onended=()=>{if(JN===me)JN=null}}
  JN.q.gain.cancelScheduledValues(t);JN.q.gain.setTargetAtTime(v*.095,t,.05);JN.q.gain.setTargetAtTime(0,t+.25,.06);for(const{o,m}of JN.o){o.frequency.setTargetAtTime((118+62*v+46*p+sin(T*31)*5)*m,t,.06);o.stop(t+.6)}JN.n.stop(t+.6)},
 /* 吸管的聲音；e：喝到底的那一下 */
 jSlurp=(d,e)=>{if(!ac||mute)return;const t=ac.currentTime,o=ac.createBufferSource(),b=ac.createBiquadFilter(),q=ac.createGain();o.buffer=noiseBuf;o.loop=true;b.type='bandpass';b.Q.value=3.2;b.frequency.setValueAtTime(e?700:430,t);b.frequency.exponentialRampToValueAtTime(e?2300:1150,t+d);q.gain.setValueAtTime(.0001,t);for(let i=1;i<d*17;i++)q.gain.linearRampToValueAtTime(i%2?1.05:.18,t+i/17);q.gain.linearRampToValueAtTime(.0001,t+d);o.connect(b).connect(q).connect(mg);o.start(t,rnd()*.5);o.stop(t+d+.02)},
 /* 打嗝：像「呃～」，兩個共鳴的位置決定像不像嘴巴發出來的；p 越大聲音越小隻 */
 jBurp=p=>{if(!ac||mute)return;const t=ac.currentTime,d=.44,o=ac.createOscillator(),l=ac.createOscillator(),a=ac.createGain(),v=ac.createGain(),q=ac.createGain();o.type='sawtooth';o.frequency.setValueAtTime(118*p,t);o.frequency.linearRampToValueAtTime(158*p,t+.12);o.frequency.exponentialRampToValueAtTime(82*p,t+d);l.type='sawtooth';l.frequency.setValueAtTime(31,t);l.frequency.linearRampToValueAtTime(19,t+d);a.gain.value=.42;v.gain.value=.58;l.connect(a).connect(v.gain);
  for(const[f,f1,Q,G]of[[430,640,5,1.5],[980,860,7,.9],[2300,2100,8,.25]]){const b=ac.createBiquadFilter(),u=ac.createGain();b.type='bandpass';b.Q.value=Q;b.frequency.setValueAtTime(f*(.8+.2*p),t);b.frequency.linearRampToValueAtTime(f1*(.8+.2*p),t+.14);b.frequency.linearRampToValueAtTime(f*.9,t+d);u.gain.value=G;o.connect(b).connect(u).connect(v)}
  q.gain.setValueAtTime(.0001,t);q.gain.linearRampToValueAtTime(.75,t+.035);q.gain.setValueAtTime(.75,t+d*.62);q.gain.linearRampToValueAtTime(.0001,t+d);v.connect(q).connect(mg);o.start(t);l.start(t);o.stop(t+d+.02);l.stop(t+d+.02)};
SCN.juice={song:'bridge',lim:()=>!D||!D.fg?2:D.st==='cut'?(D.cuts>1?5:1.2):D.st==='mix'?(D.m>.35?3:.9):(D.sips>1?4.5:1.2),
 pics(a){return scene==='juice'&&D&&D.pn||this.need(typeof a==='number'?a:undefined,0)},
 need:(n,rd)=>['cntr','j_foot','j_butn','j_lid','j_melon','j_melonl','j_melonr','j_slice',...[...new Set(jList(n,rd))].flatMap(f=>['j_'+f,'j_'+f+'l','j_'+f+'r'])],
 /* cy 檯面、kb 果汁機一公尺幾點（打的時候靠近看，比較大）、rim 杯口、kf 水果、km 大西瓜 */
 geo(){const s=wS(),z=ez(D.z||0),kb=mix(min(H*.142,W*.165),min(H*(port?.197:.245),W*.30),z),cy=H*mix(port?.83:.875,port?.865:.925,z),Y=cy-2*s;return{s,cy,kb,X:W/2,Y,b:Y-1.015*kb,h:2.02*kb,rim:Y-3.035*kb,k:max(100*s,W/11.3)*mix(1,1.22,z),kf:min(H*.150,W*.150),km:min(H*.232,W*.215)}},
 LN:()=>port?[[.23,.41],[.77,.41],[.5,.27],[.25,.215],[.75,.215]]:[[.17,.42],[.83,.42],[.5,.21],[.335,.26],[.665,.26]],
 init(next,rd=0){JQ.length=0;const c=pals(9).slice(1);D={next,rd,t:0,st:'cut',q:jList(next,rd),J:JMIX[jOf(next,rd)],fr:[],pc:[],jar:[],fg:new Map(),gt:[],fx:[],sp:[],bb:[],dk:[],z:0,zt:0,m:0,v:0,lv:0,cuts:0,sips:0,got:0,ln:rd%2,sl:0,ht:-9,au:0,jy:0,zh:0,ph:0,lid:0,an:[...c.filter(k=>BIGM.has(k)),...c.filter(k=>!BIGM.has(k))]};
  const w=D;w.pn=this.need(next,rd);if(!rd){later(.6,()=>say('水果飄上來囉！手指滑過去，切開！'));later(4.4,()=>{if(D===w&&!w.cuts)nen('slicew','cutw')})}w.left=w.q.length},
 /* ---- 水果 ---- */
 fp(f){const G=this.geo(),s=G.s,up=back(cl(f.u/1.35)),dn=ez((f.u-9.5)/1.7);if(f.big){const x=W/2+(f.sg||0)*ez(f.t*2.6)*.92*G.km,y=H*(port?.29:.245);return[x+sin(T*.7)*8*s,mix(mix(H*1.3,y,up),H*1.3,0)+sin(T*1.1+(f.sg||0))*8*s,(f.sg||0)*-.10+sin(T*.8)*.05]}
  const[a,b]=this.LN()[f.l];return[W*a+sin(T*.9+f.p)*13*s,H*mix(mix(1.18,b,up),1.18,dn)+sin(T*1.3+f.p)*9*s,sin(T*.8+f.p)*.11]},
 fr:f=>{const G=SCN.juice.geo();return f.big?(f.big===2?.82:.90)*G.km:max(58,JF[f.k][1]*G.kf)},
 live:()=>D.fr.filter(f=>f.live&&f.u>.62&&f.u<10.3),
 near(x,y,m){let b=null,bd=m;for(const f of this.live()){const p=this.fp(f),d=Math.hypot(p[0]-x,p[1]-y)/this.fr(f);if(d<bd){bd=d;b=f}}return b},
 spawn(k,big){const w=D,n=this.LN().length;let l=w.ln++%n;for(let i=0;i<n&&w.fr.some(f=>f.l===l&&!f.big);i++)l=w.ln++%n;w.lt=w.t;w.fr.push({k,l,u:0,t:0,p:rnd()*7,live:1,big});hiss(.30,500,.05);tone(260,.34,.07,'sine',520)},
 /* 手指從 (x0,y0) 劃到 (x1,y1)：碰到的都切開 */
 slash(q,x0,y0,x1,y1){const s=wS();if(q.L<15*s)return;const P=q.p,w=D;let a=P[0];for(const p of P)if(w.t-p[0]<.09){a=p;break}const an=Math.atan2(y1-a[2],x1-a[1]);let n=0;for(const f of this.live()){const p=this.fp(f),dx=x1-x0,dy=y1-y0,u=cl(((p[0]-x0)*dx+(p[1]-y0)*dy)/(dx*dx+dy*dy||1)),d=Math.hypot(x0+dx*u-p[0],y0+dy*u-p[1]);if(d<this.fr(f)*.86&&!(f.no>w.t)&&f.by!==q){this.cut(f,an,q);n++}}/* 切開大西瓜的那一劃，不會連兩半一起切掉 */
  q.f=null;if(n){q.n=(q.n||0)+n;if(q.n>1&&!w.two&&!w.big){w.two=1;later(.9,()=>{if(D===w&&w.st==='cut')say('哇！一次切開兩個！')})}}},
 cut(f,an,by){const w=D,G=this.geo(),s=G.s,p=this.fp(f),r=this.fr(f),c=(JF[f.k]||JF.melon)[2];if(!f.live)return;an=an===null?-PI/2+(rnd()-.5)*.7:an;/* 光和裂開的方向跟著手指 */if(sin(an)>0)an-=PI;f.live=0;w.cuts++;w.ht=w.lt=w.t;const nx=-sin(an),ny=cos(an),X=p[0]/W,Y=p[1]/H;
  hiss(.10,4600,.20);hiss(.17,820,.40);tone(640,.11,.11,'triangle',170);S.note(w.cuts-1);
  puff(p[0],p[1],15,c,{v:330,s:8.5*s,l:.75,g:760});puff(p[0],p[1],5,['#fff','#ffe27a'],{v:240,s:8*s,l:.6,k:'star',g:120});w.fx.push({x:X,y:Y,a:an,r,t:0});
  for(let i=0;i<4;i++){const a=rnd()*7,d=r*(.7+rnd()*.9);w.sp.push({x:X+cos(a)*d/W,y:Y+sin(a)*d*.8/H,r:(9+rnd()*15)*s,c:c[i%2],t:-i*.02,q:rnd()*7})}if(w.sp.length>18)w.sp.splice(0,w.sp.length-18);
  const add=(o)=>w.pc.push({x:X,y:Y,t:0,sl:w.sl++%JSL.length,...o});
  if(f.k==='melon'){/* 大西瓜第一下：變成兩半，還飄在那裡 */en('melonw');for(const sg of[-1,1])w.fr.push({k:'melon'+(sg<0?'l':'r'),big:2,sg,l:-1,u:9,t:0,p:0,live:1,no:w.t+.22,by});w.left=2}
  else if(f.big===2){if(--w.left)nen('slicew','cutw');for(let i=0;i<3;i++)add({n:'j_slice',k0:G.km*.86,nx:(i-1)*.75+(f.sg||0)*.3,ny:-.5-.4*(i===1),r0:(i-1)*.5,vr:(i-1)*1.4,d:i*.07,q:.44})}
  else{en(JF[f.k][0]);w.left--;/* 左右兩半各往一邊飛 */const v=nx>=0?1:-1;for(const e of[-1,1])add({n:'j_'+f.k+(e<0?'l':'r'),wh:'j_'+f.k,k0:G.kf,nx:nx*e*v,ny:ny*e*v,an,e:e*v,r0:p[2]+cl(Math.atan2(ny*v,nx*v),-.9,.9),vr:e*(.7+rnd()*.5),d:0,q:.46,wr:p[2]})}},
 /* 切開的一塊現在在哪裡：先往兩邊飛開，再跳進杯子 */
 pp(o){const G=this.geo(),s=G.s,t=o.t-o.d,a=ez(cl(t/.34)),L=(o.wh?.62:.55)*G.kf,x1=o.x*W+o.nx*L*a,y1=o.y*H+o.ny*L*.8*a-24*s*sin(cl(t/.34)*PI/2),u=cl((t-.30)/.52),v=cl((t-.82)/.20),S1=JSL[o.sl],xr=G.X+S1[0]*.5*G.kb,yr=G.rim-6*s,x=mix(x1,xr,ez(u)),y=mix(y1,yr,u*u*(3-2*u))-sin(u*PI)*(46*s+abs(x1-xr)*.10);return[mix(x,G.X+S1[0]*G.kb,v),mix(y,G.b-S1[1]*G.kb,v*v),mix(o.k0,o.q*G.kb,ez(u)),o.r0+o.vr*(a+u*1.5)]},
 /* ---- 手指 ---- */
 fingers(){const w=D;for(const[c,id,x,y]of JQ.splice(0)){if(c==='d'){if(btnDraw.on&&id===ptr.id)continue;idle=0;w.auto=0;const q={p:[[w.t,x,y]],x,y,t:w.t,L:0};w.fg.set(id,q);if(w.st==='cut')q.f=this.near(x,y,1.8);if(w.st==='sip')this.tap(x,y);continue}
   const q=w.fg.get(id);if(!q)continue;if(c==='u'){if(q.f&&q.f.live&&w.st==='cut')this.cut(q.f,null);w.fg.delete(id);w.gt.push(q);continue}
   const d=Math.hypot(x-q.x,y-q.y);if(d<1.5)continue;idle=0;q.L+=d;q.p.push([w.t,x,y]);if(q.p.length>60)q.p.shift();if(w.st==='cut')this.slash(q,q.x,q.y,x,y);q.x=x;q.y=y;if(rnd()<.4)puff(x,y,1,['#fff','#ffe27a','#ffb7cf'],{v:50,s:6*wS(),l:.5,k:'star',g:60})}
  for(const q of w.fg.values())if(q.f&&w.t-q.t>.10&&q.L<15*wS()){if(q.f.live&&w.st==='cut')this.cut(q.f,null);q.f=null}/* 手指放著不動：也算點到 */},
 /* ---- 喝 ---- */
 seats(){const G=this.geo(),s=G.s,z=min(s*(port?.98:1.14),W/(port?590:830));return port?[[.135,46,z,0],[.222,-146,z*.88,1],[.778,-146,z*.88,1],[.865,46,z,0]]:[[.115,44,z,0],[.302,44,z*.94,0],[.698,44,z*.94,0],[.885,44,z,0]]},
 /* 第 i 位站在哪裡：[x, 腳, 大小, 嘴巴 x, 嘴巴 y] */
 seat(d){const G=this.geo(),[a,dy,z]=this.seats()[d.i],x=W*a,y=G.cy+dy*G.s,F=window.ZPOS&&ZPOS.face&&ZPOS.face.f,m=d.a==='zoey'?[(F?F.m[0]:0)*.285*.88,(286+(F?F.m[1]:95)-925)*.285*.88]:geo(d.a).m||[0,-96];return[x,y,z,x+m[0]*z,y+m[1]*z]},
 tap(x,y){const w=D;let b=null,bd=1e9;for(const d of w.dk){if(d.n+(d.t>=0?1:0)>=w.gl||d.u<.8)continue;const q=this.seat(d),e=Math.hypot(q[0]-x,q[4]-y);if(e<bd){bd=e;b=d}}if(b)this.drink(b);else S.wob()},
 drink(d){const w=D;if(d.t>=0){d.wt=1;return}d.t=0;w.sips++;jSlurp(.95);for(let i=0;i<4;i++)later(.18+i*.2,()=>S.glug());if(w.sips===1)nen('drinkw')},
 /* ---- 每一格 ---- */
 upd(dt){const w=D;w.t+=dt;if(boothWait(w,'juice'))return;const G=this.geo(),s=G.s;this.fingers();
  for(const f of w.fr){f.t+=dt;/* 還沒切過的第一顆會一直等 */if(f.live&&(w.cuts||f.u<9)&&!(f.big===1&&f.u>8.5)&&f.big!==2)f.u+=dt}
  for(const f of w.fr)if(f.live&&!f.big&&f.u>11.3){f.live=0;w.q.unshift(f.k);if(!w.bk){w.bk=1;later(.4,()=>{if(D===w&&w.st==='cut')say('沒關係，它又飄回來囉！')})}}
  w.fr=w.fr.filter(f=>f.live);for(const o of w.pc)o.t+=dt;
  for(const o of w.pc)if(o.t-o.d>=1.02){o.in=1;const q=JSL[o.sl];w.jar.push({n:o.n,x:q[0],z:q[1],r:o.r0+o.vr*2.5,q:o.q,p:w.jar.length*2.4,c:o.n});w.jy=1;S.plop();puff(G.X+q[0]*G.kb,G.b-q[1]*G.kb,3,['#fff'],{v:90,s:4*s,l:.35})}
  w.pc=w.pc.filter(o=>!o.in);w.jy=max(0,w.jy-dt*4);for(const f of w.fx)f.t+=dt;w.fx=w.fx.filter(f=>f.t<.24);for(const f of w.sp)f.t+=dt;w.sp=w.sp.filter(f=>f.t<1.5);w.gt=w.gt.filter(q=>w.t-q.p[q.p.length-1][0]<.34);
  w.z=w.z<w.zt?min(w.zt,w.z+dt*1.25):max(w.zt,w.z-dt*1.25);const z1=w.st==='sip'||w.st==='lift'?1:0;w.zh=mix(w.zh,z1,1-Math.exp(-5*dt));
  if(w.st==='cut'){const n=w.fr.length;w.nx=(w.nx||0)-dt;/* 先一顆，再兩顆，再三顆 */
   if(w.q.length&&w.nx<=0&&n<(w.cuts<1?1:w.cuts<3||w.next!==undefined?2:3)){this.spawn(w.q.shift());w.nx=w.cuts?.55:1.4}
   if(!w.q.length&&!n&&!w.big){if(!w.bt)w.bt=w.t;else if(w.t-w.bt>.9){w.big=1;this.spawn('melon',1);say('哇！好大的西瓜！多切幾下！')}}
   if(w.big&&!w.fr.length&&!w.pc.length){w.st='lid';w.s0=w.t;S.yay();party(W/2,H*.35,16)}
   /* 沒有人玩，或手掌一直壓著都沒切到：光自己劃過去，示範給小孩看 */if((idle>7.5||w.t-w.lt>14)&&w.t>w.au&&!w.gs){const f=this.live()[0];if(f){w.gs={f,t:0};w.au=w.t+2.4}}}
  if(w.gs){w.gs.t+=dt;const f=w.gs.f;if(w.gs.t>.26&&f.live&&w.st==='cut')this.cut(f,-.62);if(w.gs.t>.5)w.gs=null}
  if(w.st==='lid'){const t=w.t-w.s0;w.lid=cl((t-.5)/.5);if(w.lid>=1&&!w.lk){w.lk=1;w.jy=1;tone(210,.12,.24,'triangle',120);hiss(.07,1700,.24)}if(t>1.15&&!w.zt){w.zt=1;say('蓋子蓋好囉！按住它，打果汁！')}if(t>2){w.st='mix';w.s0=w.t;idle=0}}
  const on=w.st==='mix'&&(w.fg.size>0||ptr.down&&!btnDraw.on||w.auto||w.tl>0);if(w.st==='mix'){if(w.fg.size>0||ptr.down&&!btnDraw.on){w.tl=.42;w.pt=w.t;idle=0}else w.tl=(w.tl||0)-dt;if(idle>6.5)w.auto=1;
   if(on&&!w.hi){w.hi=1;later(.5,()=>nen('mixw'))}w.m=min(1,w.m+dt*w.v/(w.next!==undefined?2.7:3.9));if(on&&rnd()<dt*9)S.glug();/* 一開始果肉還很大塊，會喀喀響 */if(on&&w.v>.3&&rnd()<dt*13*(1-w.m*1.5))hiss(.05,600+rnd()*900,.30);
   if(!on&&w.m>.04&&w.m<.92&&w.t-w.pt>2.6&&!w.s2){w.s2=1;say('還沒打好喔！再按一下！')}
   if(w.m>=1){w.st='done';w.s0=w.t;w.auto=0;S.bell();party(W/2,G.b-G.h*.4,26);w.eq=w.t;const J=w.J;later(.3,()=>{say(J.zh);nen(J.en)})}}
  w.v=on?min(1,w.v+dt*4.5):max(0,w.v-dt*2.8);if(w.v>.01||JN)jMotor(w.v,w.m);w.ph+=dt*(1.2+15*w.v)*(w.v>.02?1:0);if(w.st!=='sip')w.lv=.66*ez(w.m*1.7);
  if(w.st==='done'&&w.t-w.s0>3.6){w.st='lift';w.s0=w.t;w.zt=.16;tone(500,.2,.2,'sine',1100);hiss(.2,1400,.18);w.gl=w.next!==undefined?1:2;w.dk=[w.an[0],'zoey',w.an[1],w.an[2]].map((a,i)=>({a:a||['bear','zoey','cat','hare'][i],i,u:-.25-i*.14,n:0,t:-1,b:-9,sq:0}))}
  if(w.st==='lift'&&w.t-w.s0>1){w.st='sip';w.s0=w.t;idle=0;say('大家都口渴囉！點一點，請他們喝！')}
  if(w.st==='lift'||w.st==='sip'){if(w.next===undefined)allPic(this.need(undefined,w.rd+1));/* 下一輪的圖先載 */
   for(const d of w.dk){const o=d.u;d.u=min(1,d.u+dt*2.2);if(o<0&&d.u>=0)S.pop();d.sq=max(0,d.sq-dt*3);
    if(d.t>=0){d.t+=dt;const N=w.dk.length*w.gl;w.lv=max(0,w.lv-.66/N*dt/1.15);if(d.t>=1.15){d.t=-1;d.n++;w.got++;d.sq=1;if(w.got>=N)w.lv=0;if(d.n>=w.gl){/* 喝飽了：打一個嗝 */d.b=w.t+.35;later(.35,()=>{if(D!==w)return;const q=this.seat(d);jBurp(d.a==='zoey'?1.5:.85+sr(d.i+w.rd)*.6);w.bb.push({x:q[3],y:q[4],t:0,i:d.i});heartUp(q[3],q[4]-60*q[2],s);if(!w.ex){w.ex=1;later(.5,()=>nen('excw'))}else palEn(d.a)})}else if(d.wt)this.drink(d);d.wt=0}}}}
  for(const b of w.bb)b.t+=dt;w.bb=w.bb.filter(b=>b.t<1.8);
  if(w.st==='sip'){if(idle>6.5&&w.t>w.au){const d=w.dk.find(d=>d.n<w.gl&&d.t<0);if(d){w.au=w.t+1.5;this.drink(d)}}
   if(w.got>=w.dk.length*w.gl&&!w.fin){w.fin=w.t;w.lv=0;jSlurp(.55,1);later(1.5,()=>{if(D===w)boothEnd(w,'juice','咕嚕咕嚕，全部喝光光囉！','再來打一杯果汁！',4.8)})}}},
 down(){},up(){},
 hint(P){const w=D;if(!w.fg||w.fin||w.out||w.gs)return null;const G=this.geo(),s=G.s;if(w.st==='cut'){const f=this.live()[0];if(!f)return null;const p=this.fp(f),r=this.fr(f)+34*s,x=p[0]-r*.92,y=p[1]+r*.62;return P(x,y,q=>{const e=ez(q);return[mix(x,p[0]+r*.92,e),mix(y,p[1]-r*.62,e)-sin(e*PI)*12*s]})}
  if(w.st==='mix'){if(w.v>.05)return null;const x=G.X+4*s,y=G.Y-.24*G.kb;/* 按下去、停住、放開 */return P(x,y,q=>[x,y-(q<.16?(1-q/.16)*34:q>.9?(q-.9)*340:0)*s])}
  if(w.st==='sip'){const d=w.dk.find(d=>d.n<w.gl&&d.t<0);if(!d)return null;const q=this.seat(d);return P(q[0]+8*s,q[4]-26*q[2])}return null},
 /* ---- 畫 ---- */
 /* 手指後面的光：越後面越細 */
 ribbon(P){const w=D,s=wS(),q=P.filter(p=>w.t-p[0]<.32);if(q.length<2)return;for(const[c,b]of[['rgba(255,150,185,.55)',30],['#ffffff',17]]){const A=[],B=[];q.forEach((p,i)=>{const a=q[max(0,i-1)],n=q[min(q.length-1,i+1)],dx=n[1]-a[1],dy=n[2]-a[2],L=Math.hypot(dx,dy)||1,h=b*s*cl(1-(w.t-p[0])/.32)*cl((i+.4)/3);A.push([p[1]-dy/L*h,p[2]+dx/L*h]);B.unshift([p[1]+dy/L*h,p[2]-dx/L*h])});const e=q[q.length-1],r=b*s*cl(1-(w.t-e[0])/.32);g.beginPath();[...A,...B].forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath();g.fillStyle=c;g.fill();el(e[1],e[2],r,r,c)}},
 /* 吸管：從杯口彎過去到嘴巴。q：果汁流到哪裡了 */
 straw(d,G){const s=G.s,k=G.kb,o=[-.42,-.16,.16,.42][d.i],q=this.seat(d),sg=o<0?-1:1,far=abs(this.seats()[d.i][0]-.5)>.3,x0=G.X+o*1.5*k,y0=G.rim+.03*k,x3=q[3]-sg*7*q[2],y3=q[4]+2*q[2],up=(far?port?190:165:80)*s,C=[[x0,y0],[x0+sg*(far?.12:.30)*k,y0-up],[x3-sg*(far?92:104)*q[2],y3-(far?92:58)*q[2]],[x3,y3]],pt=t=>{const u=1-t;return[0,1].map(i=>u*u*u*C[0][i]+3*u*u*t*C[1][i]+3*u*t*t*C[2][i]+t*t*t*C[3][i])},u0=ez(cl(d.u*1.6-.6));return{o,pt,u0,C}},
 tube(P,w,c,j){const pth=()=>{g.beginPath();P.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p))};g.lineJoin='round';g.lineCap='round';pth();g.strokeStyle='rgba(120,70,70,.20)';g.lineWidth=w+4;g.stroke();pth();g.strokeStyle='#fffdf8';g.lineWidth=w;g.stroke();g.save();g.setLineDash([w*.8,w*.95]);g.lineCap='butt';pth();g.strokeStyle=c;g.lineWidth=w;g.stroke();g.restore();if(j&&j.length>1){g.beginPath();j.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.strokeStyle=D.J.c[1];g.lineWidth=w*.62;g.stroke()}},
 /* 果汁機：底座、按鈕、杯子和裡面的東西、蓋子 */
 machine(G){const w=D,{s,kb:k,X:x0,Y,b:b0,h}=G,J=w.J,sh=w.v>.03?sin(T*71)*1.7*s*w.v:0,x=x0+sh,b=b0-w.jy*sin(w.jy*9)*3*s,r0=.655*k,r1=.915*k,down=w.st==='mix'&&w.v>.2?1:0;
  g.fillStyle='rgba(110,60,40,.22)';el(x0,Y+3*s,1.16*k,.13*k);g.fill();pic3('j_foot',x0+sh*.3,Y,k);pic3('j_butn',x0+sh*.3,Y-(.272-down*.018)*k,k*(1-down*.07));if(down){el(x0+sh*.3,Y-.262*k,.27*k,.26*k,'rgba(150,20,60,.16)')}
  if(w.st==='mix'&&w.v<.05){const a=.5+.5*sin(T*5);g.beginPath();g.ellipse(x0,Y-.272*k,(.40+.05*a)*k,(.385+.05*a)*k,0,0,7);g.strokeStyle='rgba(255,236,140,'+(.55+.4*a)+')';g.lineWidth=.05*k;g.stroke()}
  g.lineCap='round';const hd=()=>{g.beginPath();g.moveTo(x+r1*.95,b-h*.84);g.bezierCurveTo(x+r1*1.30,b-h*.86,x+r1*1.36,b-h*.80,x+r1*1.33,b-h*.56);g.bezierCurveTo(x+r1*1.30,b-h*.30,x+r1*1.16,b-h*.25,x+r0*1.14,b-h*.25)};hd();g.strokeStyle='rgba(150,190,205,.35)';g.lineWidth=.17*k;g.stroke();hd();g.strokeStyle='rgba(255,255,255,.93)';g.lineWidth=.13*k;g.stroke();
  const sp=e=>{g.beginPath();g.moveTo(x-r1+e,b-h);g.lineTo(x-r0+e,b-.10*k);g.quadraticCurveTo(x-r0+e+.02*k,b+.03*k-e*.3,x-r0+.20*k,b+.045*k-e*.3);g.lineTo(x+r0-.20*k,b+.045*k-e*.3);g.quadraticCurveTo(x+r0-e-.02*k,b+.03*k-e*.3,x+r0-e,b-.10*k);g.lineTo(x+r1-e,b-h);g.closePath()};
  sp(0);g.fillStyle='rgba(238,249,254,.50)';g.fill();el(x,b-h,r1,.055*h,'rgba(214,236,246,.55)');g.save();sp(.035*k);g.clip();
  const SC=['#ff8fa8','#ffc64a','#7bc9a4','#8fb8f5'];if(w.dk.length)for(const d of w.dk){const q=this.straw(d,G);if(q.u0>0&&d.b<0)this.tube([[x+q.o*k*.7,b-.06*k-(1-q.u0)*h],[x+q.o*k*1.5,b-h-(1-q.u0)*h]],.105*k,SC[d.i])}
  const lv=w.lv,t=b-h*lv+.03*k*(1-lv),rt=mix(r0,r1,lv),m=ez(w.m*1.05),ca=jHex(jHex(J.a,J.b,.5),J.c[0],m),cb=jHex(J.a,J.c[1],m),tw=w.v*.05*h;
  if(lv>.004){const q=g.createLinearGradient(x-rt,0,x+rt,0);q.addColorStop(0,cb);q.addColorStop(.26,ca);q.addColorStop(.72,ca);q.addColorStop(1,cb);g.fillStyle=q;g.beginPath();g.moveTo(x-rt-9,t);g.quadraticCurveTo(x-rt*.3,t+tw*(1+sin(w.ph*1.3)*.5),x,t+tw*1.5);g.quadraticCurveTo(x+rt*.3,t+tw*(1-sin(w.ph*1.3)*.5),x+rt+9,t);g.lineTo(x+rt+9,b+.2*k);g.lineTo(x-rt-9,b+.2*k);g.closePath();g.fill();
   /* 還沒混勻的兩種顏色，一圈一圈捲進去 */if(m<.99&&w.m>0)for(let i=0;i<7;i++){const u=(i+.5)/7,y=mix(t+.05*h,b-.03*h,u),R=mix(rt,r0,u)*.92,a=w.ph*.55+i*1.9;g.strokeStyle=i%2?J.a:J.b;g.globalAlpha=(1-m)*.80;g.lineWidth=h*lv/7*.72;g.beginPath();g.ellipse(x,y,R,h*.030,0,a,a+PI*1.05);g.stroke()}
   if(w.v>.03)for(let i=0;i<4;i++){const u=(i+.6)/4,y=mix(t+.06*h,b-.05*h,u),a=w.ph*.9+i*2.2;g.globalAlpha=.42*w.v;g.strokeStyle='#fff';g.lineWidth=.035*k;g.beginPath();g.ellipse(x,y,mix(rt,r0,u)*.80,h*.026,0,a,a+1.5);g.stroke()}g.globalAlpha=1}
  /* 水果塊：一邊轉一邊變小，最後化掉 */const sw=ez(w.m*7),sz=1-ez(cl((w.m-.06)/.86))*.96;if(sz>.05)for(const o of w.jar.map((o,i)=>({o,a:w.ph*.62+o.p,i})).sort((a,b)=>sw>.5?sin(a.a)-sin(b.a):0)){const p=o.o,R=mix(r0,r1,p.z*.5/1.1)*.62,z1=mix(p.z,.16+p.z*.62,sw),X1=mix(p.x*k,cos(o.a)*R,sw),Y1=z1*k+sw*sin(o.a)*.05*k+sw*sin(w.ph*.8+o.i)*.04*k,d=mix(1,.86+.14*sin(o.a),sw);if(lv>.1&&sin(o.a)<0&&sw>.5)g.globalAlpha=.62;pic3(p.n,x+X1,b-Y1,p.q*k*sz*d,p.r+w.ph*.35*(o.i%2?1:-1)*sw);g.globalAlpha=1}
  if(lv>.03){el(x,t+tw*.4,rt*.985,.045*h*(1-w.v*.5),jHex(ca,'#ffffff',.38));if(m>.9&&w.v<.4)for(let i=0;i<9;i++){const a=i*2.4+1,R=rt*(.25+.6*sr(i+4));el(x+cos(a)*R,t+sin(a)*.030*h,(.030+.035*sr(i))*k,(.018+.020*sr(i))*k,'rgba(255,255,255,.62)')}}
  g.restore();
  /* 玻璃的反光 */const e=g.createLinearGradient(x-r1,0,x+r1,0);for(const[q,a]of[[0,.72],[.08,.14],[.15,.10],[.19,.58],[.26,.50],[.30,.04],[.84,.02],[1,.55]])e.addColorStop(q,'rgba(255,255,255,'+a+')');g.globalAlpha=.8;sp(0);g.fillStyle=e;g.fill();g.globalAlpha=1;g.strokeStyle='rgba(255,255,255,.92)';g.lineWidth=.038*k;g.stroke();
  for(let i=0;i<3;i++){const y=b-h*(.30+i*.2),R=mix(r0,r1,.30+i*.2);g.beginPath();g.ellipse(x,y,R*.93,.03*h,0,.42,.80);g.strokeStyle='rgba(255,255,255,.85)';g.lineWidth=.03*k;g.stroke()}
  g.beginPath();g.ellipse(x,b-h,r1,.050*h,0,0,7);g.strokeStyle='rgba(255,255,255,.96)';g.lineWidth=.055*k;g.stroke();
  /* 蓋子：從上面掉下來；打好了飛走 */const lf=w.st==='lift'||w.st==='sip'?cl((w.t-w.s0+(w.st==='sip'?1:0))/.7):0;if(w.lid>0&&lf<1){const q=w.lid,y=mix(-160*s,b-h+.03*k,q<.7?(q/.7)**2:1-.05*sin((q-.7)/.3*PI))-(w.v>.03?abs(sin(T*37))*2.4*s*w.v:0);at(x+lf*W*.34,y-sin(lf*PI*.6)*H*.42,1,()=>pic3('j_lid',0,0,k),lf*2.4)}},
 /* 兩種顏色加起來變成什麼 */
 sums(G){const w=D,s=G.s,J=w.J;if(!['mix','done'].includes(w.st)&&!(w.st==='lift'&&w.t-w.s0<.4))return;const t=w.t-(w.st==='mix'?w.s0:-9),a=back(cl(t/.5))*(w.st==='lift'?1-cl((w.t-w.s0)/.35):1),u=w.eq?back(cl((w.t-w.eq)/.45)):0,r=min(36*s,W*(port?.052:.034)),wd=r*(u?mix(5.6,9.2,cl(u)):5.6),x=port?W/2:max(W*.030+wd/2,W*.175),y=port?H*.105+SAT*.6:H*.33;if(a<=0)return;
  at(x,y,a,()=>{g.fillStyle='rgba(110,60,50,.16)';g.beginPath();g.roundRect(-wd/2,-r*1.45+r*.16,wd,r*2.9,r*1.1);g.fill();rr(-wd/2,-r*1.45,wd,r*2.9,r*1.1,'rgba(255,253,248,.95)');const x0=-wd/2+r*1.5,B=(X,c,z=1)=>{el(X,r*.07,r*z,r*z,'rgba(120,70,60,.18)');el(X,0,r*z,r*z,c);if(c==='#ffffff'){st('#e8d9cc',r*.07)}el(X-r*.32*z,-r*.36*z,r*.30*z,r*.19*z,'rgba(255,255,255,.62)',-.5)},p=(X,q)=>{for(const l of q)ln(l.map(([a,b])=>[X+a*r,b*r]),'#b9826a',r*.17)};
   B(x0,J.a,1+.05*sin(T*4));p(x0+r*1.35,[[[-.24,0],[.24,0]],[[0,-.24],[0,.24]]]);B(x0+r*2.7,J.b,1+.05*sin(T*4+1));if(u>0){p(x0+r*4.1,[[[-.24,-.13],[.24,-.13]],[[-.24,.13],[.24,.13]]]);B(x0+r*5.75,J.c[0],max(.01,u*1.28))}})},
 draw(){const w=D,G=this.geo(),{s,k,cy,X}=G;scenery('garden',300,H*(port?.56:.62),s);if(!w.fg||!allPic(this.pics()))return;
  /* 噴到後面的果汁 */for(const f of w.sp)if(f.t>0){const a=cl((1.5-f.t)/.8)*.62,z=back(cl(f.t*8));g.globalAlpha=a;const x=f.x*W,y=f.y*H+f.t*10*s;el(x,y,f.r*z,f.r*z*.94,f.c);for(let i=0;i<3;i++){const q=f.q+i*2.1;el(x+cos(q)*f.r*1.5*z,y+sin(q)*f.r*1.3*z,f.r*.26,f.r*.26,f.c)}el(x,y+f.r*(.9+f.t*.5),f.r*.24,f.r*(.3+f.t*.5),f.c)}g.globalAlpha=1;
  /* 喝果汁的站在檯子後面 */const S4=w.dk.length?w.dk.map(d=>[d,this.seat(d)]).sort((a,b)=>a[1][1]-b[1][1]):[];for(const[d,q]of S4){if(d.u<=0)continue;const y=mix(G.cy+262*q[2],q[1],back(cl(d.u))),fu=d.n/w.gl,dr=d.t>=0,bu=w.t-d.b,B=d.b>0&&bu>0&&bu<.5,z=1+.035*fu*(d.b>0&&bu>.4?.3:1)+sin(cl(d.sq)*PI)*.05,fl=d.b>0&&bu>=.5;at(q[0],y,1,()=>{g.scale(z,1+(1-z)*.3);if(d.a==='zoey')zoey(0,0,q[2]*.88,{cheer:fl||w.fin,happy:fl||w.fin,say:dr?'oh':B?'open':undefined});else animal(d.a,0,0,q[2],B?{mouth:1}:dr?{mouth:.16+.10*sin(T*15),blink:1}:fl?{happy:1,hop:.7,cheer:1}:{ask:0,mouth:.12,look:[d.i<2?.6:-.6,-.2]})})}
  /* 水果從檯子後面飄上來 */for(const f of w.fr){const p=this.fp(f),y=p[1];if(y>H+200)continue;const c=f.no>w.t?1+.10*sin((f.no-w.t)*14):1;pic3('j_'+f.k,p[0],y,(f.big?G.km:G.kf)*c,p[2]);if(!f.big&&f.u<1.2){g.strokeStyle='rgba(255,255,255,'+.75*(1-f.u/1.2)+')';g.lineWidth=6*s;g.lineCap='round';const r=this.fr(f);for(const d of[-.34,0,.34]){g.beginPath();g.moveTo(p[0]+d*r,y+r*1.12);g.lineTo(p[0]+d*r,y+r*(1.5+.16*(d===0)));g.stroke()}}}
  const hp=w.t-w.ht<1.2||w.fin||w.st==='done',zs=s*.80;if(!port&&w.zh<.98)zoey(W*.925,cy+34*s+w.zh*230*s,zs,{cheer:hp||T%6<2,happy:hp||T%5<2.6});
  pic3('cntr',X,cy,k);if(port&&w.zh<.98)zoey(W*.87,H*.985+w.zh*H*.2,min(s*.95,(H*.985-cy-26*s)/214),{cheer:hp||T%6<2,happy:hp||T%5<2.6});
  this.machine(G);
  /* 剛切開：先照手指的方向裂成兩邊，再翻成切面 */for(const o of w.pc){const t=o.t-o.d;if(t<0)continue;if(o.wh&&t<.09){const x=o.x*W+o.nx*t*190*s,y=o.y*H+o.ny*t*190*s;g.save();g.translate(x,y);g.rotate(o.an);g.beginPath();g.rect(-400*s,o.e*(o.ny*cos(o.an)-o.nx*sin(o.an))*o.e>0?0:-400*s,800*s,400*s);g.clip();g.rotate(-o.an);pic3(o.wh,0,0,o.k0,o.wr);g.restore();continue}const p=this.pp(o);pic3(o.n,p[0],p[1],p[2],p[3])}
  if(w.dk.length)for(const d of w.dk){if(d.b>0&&w.t>d.b-.2)continue;const q=this.straw(d,G);if(q.u0<=0)continue;const P=[],J=[],f=d.t>=0?cl(d.t/.3)*cl((1.2-d.t)/.12):0,N=22;for(let i=0;i<=N;i++){const u=i/N;if(u<=q.u0)P.push(q.pt(u));if(f>0&&u<=f)J.push(q.pt(u))}if(P.length>1)this.tube(P,.105*G.kb,['#ff8fa8','#ffc64a','#7bc9a4','#8fb8f5'][d.i],J)}
  for(const b of w.bb)for(let i=0;i<5;i++){const u=cl(b.t*.66-i*.08);if(u<=0||u>=1)continue;const o=b.i<2?-1:1,x=b.x+o*(26+u*46+i%2*20)*s+sin(u*6+i*2)*10*s,y=b.y-(4+u*170)*s,r=(11+(i*2)%5*4)*s*(.45+u*.8);g.globalAlpha=1-u*u;el(x,y,r,r,jHex(w.J.c[0],'#ffffff',.45));st('rgba(255,255,255,.95)',2.6*s);el(x-r*.32,y-r*.36,r*.26,r*.17,'rgba(255,255,255,.9)',-.5);g.globalAlpha=1}
  for(const f of w.fx){const u=f.t/.24,L=f.r*(1.15+u*.5),h=13*s*(1-u);at(f.x*W,f.y*H,1,()=>{g.beginPath();g.moveTo(-L,0);g.quadraticCurveTo(0,-h,L,0);g.quadraticCurveTo(0,h,-L,0);g.fillStyle='rgba(255,255,255,'+(1-u*.4)+')';g.fill()},f.a)}
  for(const q of w.fg.values())if(w.st==='cut')this.ribbon(q.p);for(const q of w.gt)this.ribbon(q.p);
  if(w.gs){const f=w.gs.f,p=w.gs.p||(w.gs.p=this.fp(f)),r=this.fr(f)*1.5,P=[];for(let i=0;i<14;i++){const u=w.gs.t/.34-i*.05;if(u<0||u>1)continue;P.unshift([w.t-i*.022,p[0]+mix(-r,r,u)*cos(.62),p[1]+mix(r,-r,u)*sin(.62)])}this.ribbon(P)}
  this.sums(G)}};
for(const f of['init','draw','upd','down','up','hint','pics','geo','fp','live','near'])SCN.juice[f]=SCN.juice[f].bind(SCN.juice);
