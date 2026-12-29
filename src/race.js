/* ========== 遊樂園第三頁：賽車 ==========
 選一台車 → 三、二、一、出發 → 手指上下拖，車子跟著手指走。吃水果、衝加速、壓水坑、跳坡道，開過三座島到終點，大家都有獎牌
 有局限：車自己往前跑，不會撞壞、不會輸，終點一定是她先到。別的車會讓路、會等她；沒有人碰的時候，車自己去吃水果
 第一台是她在「畫畫」裡畫的車（還沒畫過就先給一台蓋好印章的）
 距離都記成「幾個螢幕寬」，玩到一半平板轉方向也接得下去。圖在 art3d/sets/dio_g2race.py，用 tfree.py LP race 測
 （用變數選的句子寫在這裡，lines2.py 才找得到：say('選車車囉！我們去比賽！') say('再比一次吧！這次要開哪一台呢？')） */
const RCK=['mine','cone','berry','bana'],
 /* n 圖、e 英文、x y 坐的位置、z 動物坐進去要多大、f 車頭的位置 */
 RCS={mine:{n:'pt_car',e:'mycarw',x:-22,y:58,z:1},cone:{n:'rc_cone',e:'conecarw',x:10,y:92,z:.94},berry:{n:'rc_berry',e:'berrycarw',x:-10,y:104,z:.92},bana:{n:'rc_bana',e:'banacarw',x:-12,y:66,z:1}},
 RCM={mine:['#ffb3cd','#ff8fb4'],cone:['#ffe1b0','#f7b968'],berry:['#ffc4c9','#f58b97'],bana:['#fff0a8','#f5cf4e']},
 RCF=['apple','berry','orangef','grape','blue','cherry','peach','mango','kiwi','lemon'],
 /* 每座島挑一個旁邊可以開車的風景 */RCBG=['tea','tuscany','savanna','sakura','carnival','cabin','pyramid','balloons','uluru','dunes','paris','temple','city','bluecity','meadow','london','taj','machu','baobab','icep'],
 /* 一座島多長（幾個螢幕寬） */RCSEG=6.1;
let rcLast=-1;
/* 她畫的車；還沒畫過，就用一台蓋好印章的 */
let rcD=null;
const rcMine=()=>{const c=ART.car.length?artPic('car'):null;if(c)return c;if(rcD)return rcD;const B=picOn('pt_car'),M=picOn('pt_carm');if(!B||!M)return null;const[w,h]=ptSz('car'),m=mkc(w,h),x=m.getContext('2d');[[0,34,104,17,'#ff7db2'],[1,92,86,19,'#ffd02e'],[2,150,112,18,'#4faaf2'],[0,206,92,17,'#8fd15a'],[1,262,110,18,'#ff9c38'],[3,58,140,11,'#7cc7f7'],[3,122,142,10,'#ff9fc4'],[3,188,146,10,'#b48bf0'],[3,236,140,11,'#ffd02e'],[3,290,86,9,'#ff7db2']].forEach(([n,X,Y,r,c])=>ptStamp(x,n,X,Y,r,c));rcD=artMix('car',m);cFree(m);return rcD};

/* 路上的東西：f 水果、b 加速、p 水坑、r 坡道、g 到下一座島、e 終點。l 是在路的哪裡（0 遠、1 近） */
function rcTrack(rd,F){const A=[],L=rd%2?[5/6,.5,1/6]:[1/6,.5,5/6],f=i=>F[i%F.length],row=(x,n,k,l,d=.115)=>{for(let i=0;i<n;i++)A.push({k:'f',n:k,h0:i===0,x:x+i*d,l:typeof l==='function'?l(n>1?i/(n-1):0):L[l]})},P=(k,x,l)=>A.push({k,x,l:L[l]}),
 /* 坡道：上面有三顆，飛過去剛好吃到 */ramp=(x,l,k)=>{P('r',x,l);for(let i=0;i<3;i++)A.push({k:'f',n:k,h0:i===0,x:x+.13+i*.10,l:L[l],h:[.62,.95,.72][i]})},
 wave=(a,b)=>q=>.5+(rd%2?-1:1)*.34*cos(q*PI*a+b);
 let o=0;row(o+.95,3,f(0),1);row(o+1.75,3,f(1),0);row(o+2.55,3,f(2),2);P('p',o+3.35,1);P('b',o+3.95,0);row(o+4.25,5,f(3),0,.14);ramp(o+5.25,1,f(0));
 o=RCSEG;A.push({k:'g',x:o,i:1});row(o+.55,7,f(4),wave(2,PI),.15);P('p',o+1.85,2);ramp(o+2.45,1,f(1));P('b',o+3.25,2);row(o+3.55,5,f(2),2,.14);P('p',o+4.45,0);row(o+4.75,6,f(3),wave(1,0),.15);
 o=RCSEG*2;A.push({k:'g',x:o,i:2});ramp(o+.6,0,f(4));row(o+1.35,3,f(0),2);P('b',o+1.95,1);row(o+2.25,5,f(1),1,.14);P('p',o+3.15,0);P('p',o+3.45,1);P('p',o+3.75,2);ramp(o+4.25,1,f(2));row(o+4.95,7,f(3),wave(2,0),.13);
 A.push({k:'e',x:RCSEG*3});return A.sort((a,b)=>a.x-b.x)}

/* 小車的馬達：噗噗噗。一格一格說「馬上停」，離開畫面自己就停 */
let RCN=null;
const rcMotor=(v,up)=>{if(!ac||mute)return;const t=ac.currentTime;if(!RCN){if(v<.03)return;const o=ac.createOscillator(),o2=ac.createOscillator(),l=ac.createOscillator(),a=ac.createGain(),m=ac.createGain(),f=ac.createBiquadFilter(),q=ac.createGain();o.type='triangle';o2.type='sawtooth';l.type='square';f.type='lowpass';f.frequency.value=720;a.gain.value=.5;m.gain.value=.5;q.gain.value=0;const u=ac.createGain();u.gain.value=.22;o.connect(m);o2.connect(u).connect(m);l.connect(a).connect(m.gain);m.connect(f).connect(q).connect(mg);for(const x of[o,o2,l])x.start();const me=RCN={o,o2,l,q};o.onended=()=>{if(RCN===me)RCN=null}}
  RCN.q.gain.cancelScheduledValues(t);RCN.q.gain.setTargetAtTime(v*.055,t,.05);RCN.q.gain.setTargetAtTime(0,t+.16,.05);const F=148+58*v+90*up;RCN.o.frequency.setTargetAtTime(F,t,.08);RCN.o2.frequency.setTargetAtTime(F*1.006,t,.08);RCN.l.frequency.setTargetAtTime(11+9*v+9*up,t,.08);for(const x of[RCN.o,RCN.o2,RCN.l])x.stop(t+.6)},
 rcHorn=(p=1)=>{if(!ac||mute)return;const n=ac.currentTime;for(const d of[0,.17])for(const f of[523,659])tone(f*p,.11,.045,'square',0,n+d)};

const RCQ=[];for(const[n,c]of[['pointerdown','d'],['pointermove','m'],['pointerup','u'],['pointercancel','u']])cv.addEventListener(n,e=>{if(scene==='race'&&!tr&&D&&D.fg)RCQ.push([c,e.pointerId,e.clientX,evY(e)])});

SCN.race={get song(){return'farm'},lim:()=>!D||D.st==='pick'?1.4:D.n>4?8:1.1,
 pics:()=>['pt_car','pt_carm','pt_whl','rc_cone','rc_berry','rc_bana','rc_ramp','rc_pole','rc_med',...RCF.map(f=>'fr_'+f)],
 /* 三座島：從她去過的島裡面挑連著的三座；去過的還不夠，就先看看後面的 */
 isles(){const n=min(ISLE.length,max(3,Math.ceil((nextLv()+1)/5)))-2;let a=Math.floor(rnd()*n);if(n>1&&a===rcLast)a=(a+1)%n;rcLast=a;return[a,a+1,a+2]},
 init(o,r0=0){const a=o&&typeof o==='object'?o:{},rd=a.rd||r0||0,go1=!!a.car,an=pals(5).slice(1);while(an.length<2)an.push(['bear','cat'][an.length]);
  D={rd,t:0,s0:0,st:go1?'lite':'pick',car:a.car||null,is:a.is||this.isles(),fg:new Map(),fi:null,an,n:0,d:0,sx:0,v:0,l:.5,tl:.5,vl:0,bo:0,hp:-9,wt:-9,bm:-9,hk:-9,cx:0,pk:-1,sm:[],dr:[],eat:[],md:[-9,-9,-9]};const w=D;RCQ.length=0;
  if(!go1){later(.5,()=>{if(D===w&&w.st==='pick')say(rd?'再比一次吧！這次要開哪一台呢？':'選車車囉！我們去比賽！')});later(rd?3.4:3,()=>{if(D===w&&w.st==='pick')nen('racew')});return}
  const F=RCF.slice();for(let i=F.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[F[i],F[j]]=[F[j],F[i]]}w.it=rcTrack(rd,F.slice(0,5));w.ci=0;
  const K=RCK.filter(k=>k!==w.car);w.rv=[0,1].map(i=>({k:K[(i+rd)%3],a:an[i],d:[.30,.60][i],l:[.10,.62][i],tl:[.10,.62][i],vl:0,hp:-9,wt:-9,bm:-9,hk:-9,v:0,B:[.30,.20][i],A:[.32,.44][i],q:[.21,.27][i],ph:[-.1,1.1][i],nt:4+i*2,sx:0}));w.l=w.tl=.66;
  w.s0=rd?1.0:3.9;if(!rd)later(.5,()=>say('手指上下滑，車車就會跟著走喔！'))},
 geo(){const s=wS();return{s,y0:H*(port?.435:.465),y1:H*.965,z:s*(port?.92:1.04),X:W*(port?.27:.265)}},
 Y(l,G=this.geo()){return mix(G.y0+66*G.s,G.y1-20*G.s,l)},
 zz:l=>mix(.90,1.05,l),
 lOf(y,G){return cl((y-(G.y0+66*G.s-70*G.s))/(G.y1-20*G.s-(G.y0+66*G.s)))},
 /* 車子在螢幕的哪裡：[x, 輪子, 大小, 跳多高] */
 at(c){const w=D,G=this.geo(),me=c===w,x=me?this.cx(G):this.cx(G)+(c.d-w.d)*W,j=w.t-c.hp,y=this.Y(c.l,G),z=G.z*this.zz(c.l),/* 在遠的那一道跳低一點，頭才不會跳出螢幕 */hm=cl(y-318*z,46*G.s,150*G.s),h=j<.95?sin(j/.95*PI)*hm:0,k=w.t-c.hk,h2=k<.42?sin(k/.42*PI)*30*G.s:0;return[x,y,z,h+h2,G]},
 cx(G){const w=D;return mix(G.X,W*.5,w.cx)},
 /* 選車的位置 */
 park(){const s=wS();return port?[[.255,.40,.96],[.745,.40,.96],[.255,.655,1],[.745,.655,1]].map(([x,y,z])=>[W*x,H*y,min(s*1.1,W*.232/160)*z]):[[.225,.545,1.10],[.775,.545,1.10],[.225,.915,1.16],[.775,.915,1.16]].map(([x,y,z])=>[W*x,H*y,s*z])},
 pick(i){const w=D;if(w.pk>=0)return;w.pk=i;w.s0=w.t;const k=RCK[i],[x,y,z]=this.park()[i];rcHorn();nen(RCS[k].e);party(x,y-120*z,16);S.pop();later(1.55,()=>{if(D===w)go('race',{car:k,rd:w.rd,is:w.is})})},
 tap(x,y){const w=D,G=this.geo();
  if(w.st==='pick'){let b=0,bd=1e9;this.park().forEach(([X,Y,z],i)=>{const d=Math.hypot(x-X,(y-Y+70*z)*1.2);if(d<bd){bd=d;b=i}});this.pick(b);return true}
  /* 點到車：叭叭。點到動物：牠會叫、說英文 */const C=[w,...w.rv].map(c=>[c,...this.at(c)]);let b=null,bd=1e9;for(const[c,X,Y,z,h]of C){const d=Math.hypot((x-X)*.8,y-(Y-105*z-h));if(d<bd){bd=d;b=c}}
  if(b&&bd<120*G.s*(b===w?.8:1)){if(w.t-b.hk>.5){b.hk=w.t;rcHorn(b===w?1:1.19);b===w?nen('beepw',null,3):palEn(b.a)}return b!==w&&w.st!=='go'}
  for(const q of w.sp||[])if(Math.hypot(x-q.x,y-q.y)<70*G.s){q.o.t=w.t;palEn(q.a);return true}return false},
 fingers(){const w=D,G=this.geo();for(const[c,id,x,y]of RCQ.splice(0)){if(c==='d'){if(btnDraw.on&&id===ptr.id)continue;idle=0;const f={x,y,x0:x,y0:y,m:0};w.fg.set(id,f);if(this.tap(x,y))continue;f.dr=1;w.fi=id;w.tl=this.lOf(y,G);continue}
   const f=w.fg.get(id);if(!f)continue;if(c==='u'){w.fg.delete(id);if(w.fi===id)w.fi=null;continue}f.m=max(f.m,Math.hypot(x-f.x0,y-f.y0));if(Math.hypot(x-f.x,y-f.y)>1.5)idle=0;f.x=x;f.y=y;/* 手掌壓著不算；真的有在滑的那根手指才算 */if(f.m>16*G.s&&w.fi!==id){const o=w.fg.get(w.fi);if(!o||o.m<16*G.s||!w.fi)w.fi=id}if(w.fi===id)w.tl=this.lOf(y,G)}
  if(w.fg.size&&w.fi!==null)idle=0},
 /* 車子碰到路上的東西。me：是不是小羽 */
 road(c,me,x0,x1){const w=D,G=this.geo(),air=w.t-c.hp<.95,z=G.z;for(let i=0;i<w.it.length;i++){const o=w.it[i];if(o.k==='f'||o.k==='g'||o.k==='e')continue;const u=(o.k==='r'?-.62:0)*z*100/W;if(o.x+u<=x0||o.x+u>x1||abs(o.l-c.l)>(o.k==='b'?.25:.22)||air)continue;const[X,Y]=this.at(c);
   if(o.k==='r'){c.hp=w.t;if(me){tone(300,.5,.10,'sine',760);nen('wheew',null,3);if(!w.r1){w.r1=1;later(.5,()=>{if(D===w)say('飛起來囉！')})}}}
   else if(o.k==='p'){c.wt=w.t;o.t=w.t;const P=(d,n)=>puff(X+d*60*z,Y-6*z,n,['#a9e2fb','#6fc3ee','#ffffff'],{v:330*z,a:-PI/2+d*.55,sp:.9,g:760,s:9*z,l:.9});P(-1,me?14:7);P(1,me?14:7);hiss(.42,1100,me?.34:.12);if(me){S.plop();nen('splashw',null,3);if(!w.p1){w.p1=1;later(.5,()=>{if(D===w)say('哇！水花好大喔！')})}}}
   else if(me){c.bo=1.7;o.t=w.t;S.spark();tone(420,.55,.10,'triangle',1240);party(X,Y-60*z,10);nen('fasterw',null,3);if(!w.b1){w.b1=1;later(.5,()=>{if(D===w)say('衝啊！跑得好快喔！')})}}}},
 upd(dt){const w=D;w.t+=dt;if(boothWait(w,'race'))return;this.fingers();const G=this.geo(),s=G.s;
  if(w.st==='pick'){if(w.pk>=0&&w.t-w.s0>.75&&rnd()<dt*22){const[x,y,z]=this.park()[w.pk];puff(x-150*z,y-20*z,1,['#fff','#ffe3ee'],{v:60,a:PI,sp:.6,g:-60,s:9*z,l:.7})}return}
  const v0=port?.42:.345;
  /* 三、二、一、出發：燈一個一個亮 */if(w.st==='lite'){const u=w.t-w.s0;for(let i=0;i<3;i++)if(u>RCT[i]&&!(w.ln>i)){w.ln=i+1;S.note(i);en('n'+(3-i),0)}if(u>RCT[3]){w.st='go';nen('gow');w.g0=w.t;idle=w.fg.size?0:1.2;S.bell();party(W/2,H*.22,20);rcHorn()}rcMotor(.5,0);return}
  const u=w.t-w.s0,fin=w.st==='fin',E=RCSEG*3;
  /* 快慢：壓到加速會衝一下 */w.bo=max(0,w.bo-dt);w.bv=mix(w.bv||0,w.bo>0?1:0,1-Math.exp(-(w.bo>0?7:2.2)*dt));const go1=ez(cl((w.t-w.g0)/1.1)),V=fin?w.v*Math.exp(-2.3*dt):v0*(go1+.95*w.bv);w.v=fin?V:mix(w.v,V,1-Math.exp(-6*dt));if(fin&&u>2)w.v=0;
  const d0=w.d;w.d+=w.v*dt;w.sx+=w.v*W*dt;
  /* 沒有人碰：自己去吃下一排水果 */if(!fin&&idle>4.5){const f=w.it.find(o=>o.k==='f'&&!o.g&&o.x>w.d+.06&&o.x<w.d+.80);if(f)w.tl=f.l}
  if(fin)w.tl=.74;const l0=w.l;w.l+=cl((w.tl-w.l)*(1-Math.exp(-9*dt)),-1.7*dt,1.7*dt);w.vl=mix(w.vl,(w.l-l0)/max(dt,.004),.2);
  if(!fin)this.road(w,1,d0,w.d);
  /* 水果：經過就吃到；靠近一點會自己飄過來 */if(!fin){const[X,Y,z,h]=this.at(w);for(const o of w.it){if(o.k!=='f'||o.g)continue;const dx=(o.x-w.d)*W;if(dx>420*z)break;if(dx<-150*z)continue;const dl=w.l-o.l,near=abs(dl)<.36;if(near&&dx<300*z)o.l+=dl*(1-Math.exp(-3.2*dt));if(dx<118*z&&dx>-110*z&&abs(dl)<.235&&(!o.h||h>30*s||dx<20*z)){o.g=w.t;w.n++;const y=this.Y(o.l,G)-(46+(o.h||0)*165)*s;w.eat.push({n:o.n,x:X+dx,y,t:0});S.note((w.n-1)%9);puff(X+dx,y,6,[FL[o.n]?FL[o.n].c:'#ffd24a','#fff'],{v:150,s:7*s,l:.55});if(o.h0||w.fn!==o.n){w.fn=o.n;en(o.n==='orangef'?'orange':o.n)}}}}
  for(const q of w.eat){q.t+=dt/.30;if(q.t>=1&&!q.b){q.b=1;w.bt=w.t;S.bite()}}w.eat=w.eat.filter(q=>q.t<1);
  /* 別的車：在她前後跑來跑去，會讓路，快到終點就讓她先過 */
  w.rv.forEach((c,i)=>{const e0=c.d,T1=w.t-w.g0,late=ez(cl((w.d-(E-3.2))/2.2)),gap=G.z*350/W;let to=w.d+mix(c.B+c.A*sin(T1*c.q*2+c.ph),[-.34,-.62][i],late),sp;/* 她在遠的那一道：不要開到她旁邊（會整個擋住），等她讓開 */if(!fin&&w.tl<=.40&&abs(to-w.d)<gap)to=w.d+(c.d>=w.d?gap:-gap);
   if(fin){to=w.d+[-1,1][i]*(port?.285:.292);c.tl=[.10,.10][i];sp=cl((to-c.d)*2.6,-.4,1.15);if(u<.35)sp=min(sp,.45)}else sp=max(.10,v0*go1+cl((to-c.d)*1.5,-.24,.26));c.v=mix(c.v,sp,1-Math.exp(-4*dt));c.d+=c.v*dt;c.sx+=c.v*W*dt;
   if(!fin){/* 讓路：開在她旁邊的時候走遠的那一道，才不會擋住小羽 */const dx=abs(w.d-c.d)*W/(G.z*318),o=w.rv[1-i];if(dx<1.2)c.tl=w.tl>.40?max(0,w.tl-.52):min(1,w.tl+.60);else if(T1>c.nt){c.nt=T1+3+rnd()*4;c.tl=[.05,.5,.95][Math.floor(rnd()*3)]}if(i&&abs(o.d-c.d)*W/(G.z*318)<1.1&&abs(o.tl-c.tl)<.4&&dx>=1.2)c.tl=o.tl>.5?o.tl-.5:o.tl+.5;
    if(dx<.80&&abs(c.l-w.l)<.17&&w.t-c.bm>1.6){c.bm=w.bm=w.t;S.wob();tone(230,.18,.16,'sine',420);c.hk=w.t-.05;later(.12,()=>cluck(c.a,.4))}}
   const q=c.l;c.l+=cl((c.tl-c.l)*(1-Math.exp(-5*dt)),-.95*dt,.95*dt);c.vl=mix(c.vl,(c.l-q)/max(dt,.004),.2);if(!fin&&abs(c.d-w.d)<.9)this.road(c,0,e0,c.d)});
  /* 到了下一座島 */const S0=Math.floor(min(w.d,E-.01)/RCSEG);if(S0>w.ci){w.ci=S0;const I=ISLE[w.is[S0]];S.yay();party(this.cx(G),H*.36,22);say('下一站，'+I.next+'！')}
  /* 下一座島的風景和音樂先載 */if(!fin&&w.ci<2&&w.d>w.ci*RCSEG+2.6){stageOn(RCBG[w.is[w.ci+1]]);if(w.d>(w.ci+1)*RCSEG-1.6)mLoad(rcSong(w.is[w.ci+1]))}
  if(!fin&&!w.e1&&w.d>E-2.4){w.e1=1;say('快到終點囉！加油加油！')}
  if(!fin&&w.d>=E){w.st='fin';w.s0=w.t;w.bo=0;S.yay();rcHorn();for(let i=0;i<4;i++)later(i*.45,()=>{if(D===w)party(W*(.2+.6*rnd()),H*(.12+.2*rnd()),26)});later(.7,()=>say('到終點囉！大家都好棒喔！'))}
  if(fin){w.cx=ez(cl(u/1.7));/* 獎牌一個一個掛上去 */[1,0,2].forEach((o,i)=>{if(u>3.1+i*.62&&w.md[o]<0){w.md[o]=w.t;later(.34,()=>{if(D!==w)return;S.note(i*2);S.bell();const c=o?w.rv[o-1]:w,[X,Y,z]=this.at(c);c.hk=w.t;puff(X,Y-150*z,10,['#ffe27a','#fff6c8','#ffb7d6'],{v:190,k:'star',s:9*s,l:.8,g:160});if(i===0)say('每個人都有獎牌耶！')})}});
   if(u>6.3&&!w.wn){w.wn=1;nen('winw');party(W/2,H*.3,40);S.yay()}if(u>5&&rnd()<dt*7)puff(rnd()*W,-10,1,['#ff8fb4','#ffd24a','#8fd6e8','#a7e08a','#c9a6f5'],{v:20,g:120,s:9*s,l:3.2});
   if(u>9.5&&idle>3.2&&!w.out||u>40&&!w.out){w.out=1;go('race',{rd:w.rd+1})}}
  else{rcMotor(.35+.45*cl(w.v/v0)+.2*w.bv,w.bv);if(w.bv>.3&&rnd()<dt*26){const[X,Y,z]=this.at(w);puff(X-150*z,Y-34*z-rnd()*60*z,1,['#ffe27a','#fff','#ffb7d6'],{v:120,a:PI,sp:.5,g:-20,k:rnd()<.5?'star':'dot',s:10*z,l:.7})}}
  /* 剛壓過水坑：車子一路滴水 */for(const c of[w,...w.rv])if(w.t-c.wt<1.6&&rnd()<dt*16){const[X,Y,z,h]=this.at(c);puff(X+(rnd()-.5)*230*z,Y-30*z-h,1,['#8fd3f2','#bfe8fa'],{v:30,g:520,s:6*z,l:.5})}},
 down(){},up(){},
 hint(P){const w=D,G=this.geo();if(w.fg&&w.fg.size)return null;if(w.st==='pick'){if(w.pk>=0)return null;const[x,y,z]=this.park()[Math.floor(w.t/4)%4];return P(x+16*z,y-52*z)}if(w.st!=='go'&&w.st!=='lite'||w.t<1)return null;const[x]=this.at(w),a=this.Y(.12,G)-40*G.s,b=this.Y(.92,G)-40*G.s,m=(a+b)/2;return P(x+(port?150:215)*G.s,m,q=>[x+(port?150:215)*G.s,m-sin(q*PI*2)*(b-a)*.5])},
 /* ---- 畫 ---- */
 car(k,x,y,z,o={}){const c=RCS[k],p=k==='mine'?rcMine():null,j=o.j||0,ry=o.ry||0;if(k==='mine'&&!p)return;g.fillStyle='rgba(60,40,50,'+((o.sa||.26)-.12*cl(j/(170*z)))+')';el(x,y+4*z,(160-30*cl(j/(170*z)))*z,15*z);g.fill();at(x,y-j,1,()=>{if(o.who)o.who(c.x*z,-c.y*z+ry);p?g.drawImage(p,-155*z,-162*z+ry,310*z,164*z):pic3(c.n,0,ry,100*z);for(const d of[-86,86])pic3w('pt_whl',d*z,-39*z,96*z,o.rot||0)},o.r||0)},
 /* 一台車加坐在裡面的人 */
 one(c,o={}){const w=D,me=c===w,[x,y,z,j]=this.at(c);if(x<-260*z||x>W+260*z)return;const k=me?w.car:c.k,q=RCS[k],e=w.t-c.hp,sx=me?w.sx:c.sx,b=sin(sx*.043+(me?0:2))*2.6*z*(w.st==='fin'&&w.t-w.s0>2?0:1),wob=w.t-c.bm<.5?sin((w.t-c.bm)*26)*.07*(1-(w.t-c.bm)*2):0,fin=w.st==='fin',r=cl(c.vl*.055,-.10,.10)+(e<.95?mix(-.24,.20,e/.95):0)+wob-(me?w.bv||0:0)*.045,up=fin&&w.t-w.s0>.6||e<.95||me&&(w.bv||0)>.4,ea=w.t-(w.bt||-9);
  this.car(k,x,y,z,{j,r,ry:b,rot:sx/(39*z*1.0),who:(X,Y)=>{const h=z*q.z;
   if(me)zoey(X,Y,h*1.02,{cheer:up,happy:up||w.t-c.wt<1.3||sin(w.t*.7)>.35,look:[.5,cl(c.vl*.5,-.6,.6)],say:ea<.26?'open':undefined});else animal(c.a,X,Y,h*1.02,{happy:up||w.t-c.hk<1.3||w.t-c.wt<1.3,mouth:w.t-c.hk<.4?.7:0,hop:0,look:[cl((w.d-c.d)*3,-.8,.8),0]});}});
  /* 掛在脖子上的獎牌：從上面掉下來，彈一下 */const m=w.md[me?0:1+w.rv.indexOf(c)];if(m>0){const h=z*q.z*1.02,u=(w.t-m)/.36,d=u<1?-(1-u*u)*260*z:-abs(sin(min(PI*2,(u-1)*4)))*10*z*Math.exp(-(u-1)*1.4),nk=me?102:min(96,-(geo(c.a).m||[0,-96])[1]-13);this.med(x+q.x*z,y-j-q.y*z-nk*h+44*z+d,z*.48,sin(w.t*2.4+(me?0:c.d*9))*.07)}},
 med(x,y,z,r){at(x,y,1,()=>pic3('rc_med',0,0,100*z),r)},
 /* 路 */
 lane(G){const w=D,{s,y0,y1}=G,o=w.sx;g.fillStyle=lg(y0,H,'#bcb0c4','#aca0b4','#a094aa');g.fillRect(0,y0,W,H-y0);
  g.fillStyle='rgba(255,255,255,.07)';for(let i=0;i<9;i++){const L=W+260*s,x=((sr(i+3)*L-o)%L+L)%L-130*s;el(x,mix(y0+50*s,y1-20*s,sr(i+40)),(60+50*sr(i))*s,(9+6*sr(i+7))*s);g.fill()}
  for(const q of[1/3,2/3]){const L=190*s,y=mix(y0+24*s,y1-4*s,q),h=(8+4*q)*s;g.fillStyle='rgba(90,70,100,.18)';for(let x=-(o%L)-20*s;x<W;x+=L){g.beginPath();g.roundRect(x,y+2.5*s,104*s,h,h/2);g.fill()}g.fillStyle='#f3edf6';for(let x=-(o%L)-20*s;x<W;x+=L){g.beginPath();g.roundRect(x,y,104*s,h,h/2);g.fill()}}
  this.kerb(y0-15*s,17*s,11*s,70*s,o);g.fillStyle=lg(y0+13*s,y0+34*s,'rgba(70,50,80,.26)','rgba(70,50,80,0)');g.fillRect(0,y0+13*s,W,21*s)},
 kerb(y,a,b,L,o){const C=['#ff9db3','#fffaf4'],E=['#e8768f','#e6dcd6'];let n=Math.floor(o/L);for(let x=n*L-o;x<W;x+=L,n++){const i=((n%2)+2)%2;g.fillStyle=E[i];g.beginPath();g.roundRect(x+.5,y+a*.4,L-1,b+a*.6,5);g.fill();g.fillStyle=C[i];g.beginPath();g.roundRect(x+.5,y,L-1,a,6);g.fill();g.fillStyle='rgba(255,255,255,.45)';g.beginPath();g.roundRect(x+7,y+a*.16,L-14,a*.22,3);g.fill()}},
 /* 到下一座島的線：橫過馬路的粉紅白格子；終點是黑白格子 */
 line(x,G,end){const{s,y0,y1}=G,n=end?3:2,m=10,a=(end?26:24)*s,h=(y1-y0-12*s)/m;for(let i=0;i<n;i++)for(let j=0;j<m;j++){g.fillStyle=(i+j)%2?'#fffaf4':end?'#5d5068':'#ff9db3';g.fillRect(x+(i-n/2)*a,y0+12*s+j*h,a+.5,h+.5)}},
 pole(x,G,I){const w=D,{s,y0}=G,k=(y0+70*s)/3.55;pic3('rc_pole',x,y0-2*s,k);
  if(I===undefined){/* 終點：黑白格子旗 */const cw=30*s,X=x+k*.10,Y=y0-k*3.02;for(let i=0;i<7;i++)for(let j=0;j<5;j++){const d=q=>sin(w.t*4-q*.75)*(2+q*1.5)*s;g.beginPath();g.moveTo(X+i*cw,Y+j*cw+d(i));g.lineTo(X+(i+1)*cw+.6,Y+j*cw+d(i+1));g.lineTo(X+(i+1)*cw+.6,Y+(j+1)*cw+.6+d(i+1));g.lineTo(X+i*cw,Y+(j+1)*cw+.6+d(i));g.closePath();g.fillStyle=(i+j)%2?'#fffdf8':'#5d5068';g.fill()}return}
  /* 島的牌子 */const X=x+96*s,Y=y0-k*1.95;at(X,Y,1,()=>{el(3*s,7*s,84*s,84*s,'rgba(80,40,50,.22)');el(0,0,84*s,84*s,'#ffd45e');el(0,0,74*s,74*s,'#fffdf6');g.save();g.beginPath();g.arc(0,0,72*s,0,PI*2);g.clip();g.fillStyle=lg(-72*s,72*s,'#cdeefb','#e6f8ff','#a8ddf2');g.fillRect(-74*s,-74*s,148*s,148*s);at(0,34*s,s*.42,()=>ISLE[I].art());g.restore()},sin(w.t*2)*.03)},
 draw(dt){const w=D,G=this.geo(),{s,y0,y1}=G;
  if(w.st==='pick')return this.pickDraw(s);
  const px=x=>this.cx(G)+(x-w.d)*W,SX=o=>w.sx*.72/s+o*640,i=w.ci,gx=i<2?px((i+1)*RCSEG):1e9,g0=i>0?px(i*RCSEG):-1e9;
  /* 風景：島跟島的交界在柱子後面 */const bg=(n,a,b)=>{if(b<=0||a>=W)return;g.save();g.beginPath();g.rect(max(0,a),0,min(W,b)-max(0,a),y0+4);g.clip();scenery(RCBG[w.is[n]],SX(n),y0-4*s,s);g.restore()};
  if(gx>=W&&g0<=0)scenery(RCBG[w.is[i]],SX(i),y0-4*s,s);else{if(g0>0)bg(i-1,0,g0);bg(i,g0,gx);if(gx<W)bg(i+1,gx,W)}
  /* 路邊的觀眾 */w.sp=[];if(w.an.length>2)for(let n=0;n<w.an.length-2;n++){const L=W*2.3,x=((W*(.9+n*.78)-w.sx*.86)%L+L)%L-90*s;if(x>W+90*s)continue;const a=w.an[2+n],o=(w.so=w.so||{})[n]=w.so[n]||{t:-9};w.sp.push({a,o,x,y:y0-70*s});animal(a,x,y0-16*s,s*.62,{happy:1,hop:w.t-o.t<1?1.3:.8,look:[cl((this.cx(G)-x)/W*2,-.8,.8),.3]})}
  this.lane(G);for(const o of w.it){const x=px(o.x);if(x<-240*s||x>W+240*s)continue;if(o.k==='g'||o.k==='e')this.line(x,G,o.k==='e');else if(o.k==='p')this.pud(x,this.Y(o.l,G)+2*s,G.z*this.zz(o.l),o);else if(o.k==='b')this.pad(x,this.Y(o.l,G)-6*s,G.z*this.zz(o.l),o)}
  for(const o of w.it)if(o.k==='g'||o.k==='e'){const x=px(o.x);if(x>-330*s&&x<W+60*s)this.pole(x,G,o.k==='g'?w.is[o.i]:undefined)}
  /* 站著的東西照遠近畫 */const U=[];for(const o of w.it){if(o.k!=='f'&&o.k!=='r'||o.g)continue;const x=px(o.x);if(x<-160*s||x>W+160*s)continue;U.push([o.k==='r'?o.l-.05:o.l,()=>{const z=G.z*this.zz(o.l),y=this.Y(o.l,G);if(o.k==='r')return pic3('rc_ramp',x,y+2*z,100*z);const h=(o.h||0)*165*s,b=sin(w.t*3.2+o.x*9)*5*z;g.fillStyle='rgba(60,40,60,.20)';el(x,y+2*z,30*z,8*z);g.fill();pic3('fr_'+o.n,x,y-(18*z+h)+b,104*z)}])}
  for(const c of w.rv)U.push([c.l,()=>this.one(c)]);U.push([w.l+.001,()=>this.one(w)]);U.sort((a,b)=>a[0]-b[0]);for(const q of U)q[1]();
  /* 正要吃進去的水果 */{const[X,Y,z,h]=this.at(w),q=RCS[w.car];for(const e of w.eat){const u=ez(cl(e.t)),tx=X+(q.x+4)*z,ty=Y-h-(q.y+128)*z;pic3('fr_'+e.n,mix(e.x,tx,u),mix(e.y,ty,u)-sin(u*PI)*46*z+24*z*(1-u),(104-56*u)*z)}}
  /* 衝的時候的風 */if(w.bv>.05)for(let n=0;n<9;n++){const L=W*1.5,x=L-((w.sx*(1.5+sr(n)*.5)+sr(n+5)*L)%L)-W*.25,y=mix(y0+20*s,y1-30*s,sr(n+11)),l=(130+150*sr(n+2))*s;g.fillStyle='rgba(255,255,255,'+.55*w.bv+')';g.beginPath();g.roundRect(x,y,l,6*s,3*s);g.fill()}
  this.kerb(y1-2*s,18*s,H-y1,92*s,w.sx*1.08);
  if(w.st==='lite'||w.st==='go'&&w.t-w.g0<1.2)this.lite(G)},
 pud(x,y,z,o){const e=w0(o.t),k=1+(e<.5?sin(e/.5*PI)*.14:0);at(x,y,k*z,()=>{for(const[dx,dy,a,b,c]of[[0,3,122,27,'#8b7f9b'],[-52,6,60,17,'#8b7f9b'],[58,-3,56,15,'#8b7f9b'],[0,0,116,24,'#7ecbf0'],[-52,3,55,14,'#7ecbf0'],[58,-5,51,12,'#7ecbf0'],[4,-3,96,16,'#a6e0f8']])el(dx,dy,a,b,c);el(-34,-8,32,4.6,'rgba(255,255,255,.85)');el(20,-10,12,3,'rgba(255,255,255,.7)');const u=(T*.8)%1;g.beginPath();g.ellipse(46,2,10+26*u,(10+26*u)*.26,0,0,7);g.strokeStyle='rgba(255,255,255,'+.55*(1-u)+')';g.lineWidth=2.4;g.stroke()})},
 pad(x,y,z,o){const e=w0(o.t);at(x,y,z*(1+(e<.4?sin(e/.4*PI)*.12:0)),()=>{g.fillStyle='rgba(70,45,80,.24)';g.beginPath();g.roundRect(-112,-26,224,62,28);g.fill();g.fillStyle='#ff86ad';g.beginPath();g.roundRect(-112,-32,224,62,28);g.fill();g.fillStyle='#ffa6c3';g.beginPath();g.roundRect(-105,-29,210,50,24);g.fill();for(let i=0;i<3;i++){const X=-66+i*58,on=.55+.45*max(0,sin(T*9-i*1.3));g.beginPath();g.moveTo(X-14,-21);g.lineTo(X+12,-21);g.lineTo(X+36,-4);g.lineTo(X+12,13);g.lineTo(X-14,13);g.lineTo(X+10,-4);g.closePath();g.lineJoin='round';g.strokeStyle=g.fillStyle=`rgba(255,${Math.round(214+34*on)},${Math.round(90+80*on)},1)`;g.lineWidth=7;g.stroke();g.fill()}})},
 /* 起跑的燈 */
 lite(G){const w=D,s=G.s,q=w.st==='go'?ez(cl((w.t-w.g0-.5)/.6)):0,e=pop0((w.t-.2)*2.4)*(port?1:.80),x=W*(port?.5:.52),y=H*(port?.17:.118)-q*H*.4,r=56*s,n=w.st==='go'?3:w.ln||0;at(x,y,e,()=>{softFrame(-220*s,-80*s,440*s,160*s,78*s,12*s,'#6d5f7c','#ffd45e');for(let i=0;i<3;i++){const X=(i-1)*138*s,on=w.st==='go'?'#69d66b':i<n?['#ff7a86','#ffb347','#ffd94a'][i]:null;el(X,3*s,r*1.06,r*1.06,'#54475f');if(on){const h=g.createRadialGradient(X,0,r*.4,X,0,r*1.7);h.addColorStop(0,rgb0(on).replace(',0)',',.55)'));h.addColorStop(1,rgb0(on));g.fillStyle=h;g.fillRect(X-r*1.7,-r*1.7,r*3.4,r*3.4)}el(X,0,r,r,on||'#8d809b');el(X-r*.3,-r*.42,r*.34,r*.18,'rgba(255,255,255,'+(on?.6:.25)+')',-.5);if(on&&w.st!=='go'){hFont(76*s);g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.fillText(String(3-i),X,4*s);g.textBaseline='alphabetic'}else if(on){g.beginPath();g.moveTo(X-20*s,-24*s);g.lineTo(X+24*s,0);g.lineTo(X-20*s,24*s);g.closePath();g.lineJoin='round';g.lineWidth=10*s;g.strokeStyle=g.fillStyle='#fff';g.stroke();g.fill()}}},0)},
 pickDraw(s){const w=D;scenery('garden',430,H*(port?.30:.42),s);if(!allPic(this.pics()))return;const u=w.pk>=0?w.t-w.s0:-1,P=this.park(),zp=port?[W*.5,H*.945,s*1.06]:[W*.5,H*.80,s*1.06];
  P.forEach(([x,y,z],i)=>{const k=RCK[i],C=RCM[k];at(x,y,z*pop0(w.t*2.4-i*.18),()=>{el(0,14,182,38,'rgba(110,70,60,.18)');el(0,6,180,36,C[1]);el(0,1,176,33,C[0]);el(0,-2,150,25,'rgba(255,255,255,.40)')})});
  P.forEach(([x,y,z],i)=>{const k=RCK[i],on=w.pk===i,e=pop0(w.t*2.4-.15-i*.18),dv=on?max(0,u-.85):0,j=on&&u<.7?abs(sin(u/.7*PI*2))*34*z*(1-u):w.pk<0?abs(sin(w.t*2.2+i*1.7))*5*z:0;this.car(k,x+dv*dv*W*2.1,y-2*z,z*e*(w.pk>=0&&!on?mix(1,.86,cl(u*3)):1),{j,sa:.17,r:dv>0?-.05:0,rot:dv*dv*30,who:on&&u>.52?(X,Y)=>zoey(X,Y,z*RCS[k].z*1.02,{cheer:1,happy:1}):undefined})});
  if(!(u>.52)){let[x,y,z]=zp,r=0;if(u>0){const[X,Y,Z]=P[w.pk],q=cl(u/.52),c=RCS[RCK[w.pk]];x=mix(x,X+c.x*Z,q);y=mix(y,Y-c.y*Z,q)-sin(q*PI)*170*s;r=sin(q*PI)*.25*(X>W/2?1:-1)}at(0,0,1,()=>zoey(x,y,mix(z,s*1.1,cl(u*2)),{cheer:u>0,wave:u<0&&w.t%4<1.6,happy:u>0||sin(w.t*1.1)>0}))}}};
/* 三個燈和出發的時間：一個字一個燈 */
const RCT=[.10,1.0,1.9,2.8],w0=t=>D.t-(t===undefined?-9:t),rcSong=i=>'i:'+(i>9?i:'0'+i);
for(const f of Object.keys(SCN.race))if(typeof SCN.race[f]==='function')SCN.race[f]=SCN.race[f].bind(SCN.race);
