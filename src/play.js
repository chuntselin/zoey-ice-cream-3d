/* ========== 遊樂園：溜滑梯、旋轉木馬 ==========
 圖在 art3d/sets/dio_b1play.py。溜滑梯的線 SLP 跟那裡的一樣，改一邊要兩邊一起改。過關後也會路過：單數的島，第 2 關後是溜滑梯、第 4 關後是旋轉木馬 */
const SLP=[[-1.30,2.50],[-.95,2.46],[-.45,2.05],[.15,1.42],[.70,.98],[1.20,.76],[1.70,.70],[2.12,.72]];
const catP=(P,u)=>{const n=P.length-1,f=cl(u)*n,i=min(n-1,Math.floor(f)),t=f-i,q=k=>P[cl(k,0,n)],a=q(i-1),b=q(i),c=q(i+1),d=q(i+2);return[0,1].map(k=>.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t*t*t))};
/* 一起玩的朋友：餵過的動物裡隨便挑幾隻，加上小羽。剛開始玩還沒餵過幾隻，就先用前面幾關的 */
const pals=n=>{const c=[...new Set(LEVELS.slice(0,max(n,done)).map(l=>l.a))],a=[];while(a.length<n&&c.length)a.push(c.splice(Math.floor(rnd()*c.length),1)[0]);return['zoey',...a]};
const pal=(k,x,y,s,o={})=>k==='zoey'?zoey(x,y,s*.88,{cheer:o.cheer,happy:o.happy}):animal(k,x,y,s,o);
const palEn=k=>k==='zoey'?giggle():en(k);
const parkEnd=(w,msg)=>{w.out=1;S.yay();party(W/2,H*.4,30);say(msg);later(2.4,()=>go('map',{auto:w.next}))};

/* ---------- 溜滑梯：點一個朋友，他就爬上去、溜下來、跳進球池 ---------- */
SCN.slide={song:'bun',
 geo(){const s=wS();return port?{s,k:W/7.5,x:W*.445,y:H*.60,gy:H*.60,q:i=>[W*(.11+.195*i),H*(.90+(i%2)*.035)],qs:s*.66}:{s,k:s*126,x:W*.445,y:H*.80,gy:H*.80,q:i=>[W*(.065+.098*i),H*(.955+(i%2)*.022)],qs:s*.60}},
 init(next){D={next,n:0,t:0,q:pals(4).map((k,i)=>({k,i,st:'wait',u:0})),fl:0};later(.6,()=>say('溜滑梯囉！一個一個來！'))},
 busy:()=>D.q.some(a=>['walk','climb','top'].includes(a.st)),
 start(a){a.st='walk';a.u=0;palEn(a.k);if(a.k==='zoey'&&D.n>0&&!D.zy){D.zy=1;say('換小羽溜囉！')}S.pop();party(...SCN.slide.pos(a).slice(0,2),6)},
 /* 每個人現在在哪裡：x、y、大小、角度 */
 pos(a){const G=this.geo(),k=G.k,rs=k/100*.50,q=G.q(a.i),P=(x,z)=>[G.x+x*k,G.y-z*k],u=a.u,L=[-2.92,.0];
  if(a.st==='walk'){const p=P(...L),e=ez(u);return[mix(q[0],p[0],e),mix(q[1],p[1],e)-abs(sin(u*PI*3))*20*G.s,mix(G.qs,rs,e),0]}
  if(a.st==='climb'){const f=u*5,i=Math.floor(f),t=ez(f-i),v=(i+t)/5,p=P(mix(-2.86,-2.02,v),mix(.04,2.50,v)+sin((f-i)*PI)*.12);return[p[0],p[1],rs,-.10]}
  if(a.st==='top'){const p=P(mix(-2.02,-1.42,ez(u*1.6)),2.51);return[p[0],p[1]-abs(sin(cl(u*1.6)*PI*2))*8*G.s,rs,0]}
  if(a.st==='slide'){const p=catP(SLP,u),b=catP(SLP,min(1,u+.03)),c=catP(SLP,max(0,u-.03)),r=-Math.atan2(b[1]-c[1],b[0]-c[0]);return[...P(p[0],p[1]+.03),rs,r*.75]}
  if(a.st==='fly'){const e=u;return[...P(mix(2.12,2.86,e),mix(.72,.36,e)+sin(e*PI)*.62),rs,e*.35]}
  if(a.st==='pool'){return[...P(2.86+sin(a.u*5)*.10,.22+abs(sin(min(a.u,1.2)/1.2*PI*3))*.34*(1-cl(a.u/1.3))),rs,sin(a.u*9)*.10*(1-cl(a.u/1.4))]}
  if(a.st==='back'){const p=P(2.86,.3),e=ez(u);return[mix(p[0],q[0],e),mix(p[1],q[1],e)-sin(u*PI)*H*.16-abs(sin(u*PI*5))*12*G.s,mix(rs,G.qs,e),0]}
  return[q[0],q[1],G.qs,0]},
 upd(dt){const w=D;w.t+=dt;for(const a of w.q){const o=a.u;
   if(a.st==='walk'){a.u+=dt*1.7;if(a.u>=1){a.st='climb';a.u=0;if(!w.s1){w.s1=1;say('爬上去囉！')}else nen('upw',null,2.5)}}
   else if(a.st==='climb'){a.u+=dt*.72;if(Math.floor(o*5)!==Math.floor(a.u*5))S.note(Math.floor(a.u*5)-1);if(a.u>=1){a.st='top';a.u=0}}
   else if(a.st==='top'){a.u+=dt;if(a.u>.95||a.go&&a.u>.45){a.st='slide';a.u=0;a.v=.18;a.go=0;tone(980,1.0,.13,'sine',330);hiss(.9,1400,.10);if(!w.s2){w.s2=1;say('溜下來囉！')}else nen('wheew',null,1)}}
   else if(a.st==='slide'){a.v+=dt*1.55;a.u=min(1,a.u+a.v*dt);if(a.u>=1){a.st='fly';a.u=0}}
   else if(a.st==='fly'){a.u+=dt*2.5;if(a.u>=1){a.st='pool';a.u=0;w.n++;w.sp=w.t;S.plop();hiss(.2,700,.3);[523,659,784].forEach((f,i)=>tone(f,.2,.12,'triangle',0,ac&&ac.currentTime+i*.07));const p=this.pos(a);puff(p[0],p[1]-20,24,['#ff8fab','#ffd34d','#8fd0f2','#8fd6a8','#c4a5f7','#ffb067'],{v:470,a:-PI/2,sp:2.1,g:900,s:13,l:1.2});if(w.n===1)nen('ballsw');if(w.n<=10&&w.n>1)en('n'+w.n);if(w.n===5&&w.next===undefined)say('好好玩喔！再一次！')}}
   else if(a.st==='pool'){a.u+=dt;if(a.u>1.5){a.st='back';a.u=0;S.pop()}}
   else if(a.st==='back'){a.u+=dt*.85;if(a.u>=1){a.st='wait';a.u=0}}}
  if(w.next!==undefined&&(w.n>=5&&w.t>12||w.t>45)){w.end=1;w.nx=undefined}
  if(w.nx!==undefined&&!this.busy()){const a=w.q[w.nx];w.nx=undefined;if(a.st==='wait')this.start(a)}
  if(idle>8&&!w.end&&!this.busy()&&w.nx===undefined){const a=w.q.filter(a=>a.st==='wait').sort((a,b)=>(a.c||0)-(b.c||0))[0];if(a){a.c=w.t;this.start(a)}idle=4}
  if(w.end&&!w.out&&!w.q.some(a=>['walk','climb','top','slide','fly'].includes(a.st)))parkEnd(w,'好好玩喔！再一次！')},
 down(){const w=D;if(w.out||w.end)return party(ptr.x,ptr.y,8);const top=w.q.find(a=>a.st==='top');let b=null,bd=1e9;for(const a of w.q)if(a.st==='wait'){const p=this.pos(a),d=Math.hypot(ptr.x-p[0],ptr.y-p[1]+90*p[2]);if(d<bd){bd=d;b=a}}
  const near=b&&bd<110*wS();if(top&&!near){top.go=1;return}if(!b)return S.wob();if(!near)b=w.q.filter(a=>a.st==='wait').sort((a,c)=>(a.c||0)-(c.c||0))[0];if(this.busy()){if(w.nx===undefined||near){w.nx=w.q.indexOf(b);palEn(b.k)}return}b.c=w.t;this.start(b)},
 hint(P){if(D.end)return null;const a=D.q.filter(a=>a.st==='wait').sort((a,b)=>(a.c||0)-(b.c||0))[0];if(!a||this.busy())return null;const p=this.pos(a);return P(p[0]+14*wS(),p[1]-70*p[2])},
 draw(){const w=D,G=this.geo(),k=G.k;scenery('garden',700,G.gy,G.s);const dr=a=>{const p=this.pos(a),up=['top','slide','fly','pool'].includes(a.st);at(p[0],p[1],1,()=>pal(a.k,0,0,p[2],{happy:up,cheer:up,mouth:a.st==='slide'?.9:0,hop:0}),p[3])},is=(...s)=>w.q.filter(a=>s.includes(a.st));
  const pop=w.t-(w.sp||-9)<.5?sin((w.t-w.sp)/.5*PI)*.05:0;pic3('sldb',G.x,G.y,k);is('climb','top','slide').forEach(dr);pic3('sldf',G.x,G.y,k);const X=G.x+2.86*k,Y=G.y+.06*k;at(X,Y,1,()=>{g.scale(1+pop,1-pop);pic3('poolb',0,0,k)});is('fly','pool').forEach(dr);at(X,Y,1,()=>{g.scale(1+pop,1-pop);pic3('poolf',0,0,k)});is('wait','walk','back').sort((a,b)=>this.pos(a)[1]-this.pos(b)[1]).forEach(dr)}};

/* ---------- 旋轉木馬：手指撥一撥就轉得快，點到誰誰就回應 ---------- */
SCN.caro={song:'lav',
 geo(){const s=wS();return port?{s,k:min(W/6.0,H*.62/5.45),x:W*.5,y:H*.83,gy:H*.66}:{s,k:H*.86/5.45,x:W*.5,y:H*.925,gy:H*.80}},
 init(next){D={next,t:0,a:.4,v:.35,dir:1,f:1,lap:0,tot:0,hop:[-9,-9,-9,-9,-9,-9],r:pals(5)};later(.6,()=>say('旋轉木馬，轉圈圈囉！'));later(3.4,()=>nen('carouw'))},
 at(i){const G=this.geo(),w=D,a=w.a+i*PI/3,X=cos(a)*1.88,Y=-sin(a)*1.88,f=sin(a),q=1+f*.10,bob=sin(w.tot*1.35+i*PI)*.15,h=w.t-w.hop[i]<.6?sin((w.t-w.hop[i])/.6*PI)*.22:0;return{x:G.x+X*G.k,y:G.y-(.50*.970+Y*.242)*G.k,yr:G.y-(3.30*.970+Y*.242)*G.k,f,q,b:(bob+.17+h)*G.k,sx:(f*w.f<0?-1:1)*max(.42,min(1,abs(f)*1.35))*max(.18,abs(w.f)),i}},
 upd(dt){const w=D,o=w.tot;w.t+=dt;w.v=mix(w.v,.36*w.dir,1-Math.exp(-.42*dt));w.f=mix(w.f,w.v<0?-1:1,1-Math.exp(-6*dt));w.a-=w.v*dt;w.tot+=abs(w.v)*dt;
  const l=Math.floor(w.tot/(PI*2));if(l>w.lap){w.lap=l;S.note(l-1);const G=this.geo();party(G.x,G.y-5.1*G.k,14);if(l<=10)en('n'+l);if(l===2&&abs(w.v)<.7)say('撥一撥，轉快一點！');if(l===6&&w.next===undefined)say('轉了好多圈，好好玩喔！')}
  if(abs(w.v)>1.6&&w.t-(w.wh||-9)>3.5){w.wh=w.t;nen('wheew',null,1)}
  if(w.next!==undefined&&!w.out&&(w.lap>=5&&w.t>11||w.t>42))parkEnd(w,'轉了好多圈，好好玩喔！')},
 down(){const w=D,G=this.geo();let b=null,bd=1e9;for(let i=0;i<6;i++){const p=this.at(i);if(p.f<-.25)continue;const d=Math.hypot(ptr.x-p.x,ptr.y-(p.y-p.b-1.3*G.k));if(d<bd){bd=d;b=p}}if(b&&bd<1.0*G.k){w.hop[b.i]=w.t;palEn(w.r[b.i]);party(b.x,b.y-1.6*G.k,6)}else nen('roundw',null,3);w.v=cl(w.v+.75*w.dir,-3.4,3.4);S.wob()},
 move(dx){const w=D,k=this.geo().k;w.v=cl(w.v+dx/k*.62,-3.4,3.4);if(abs(w.v)>.5)w.dir=w.v<0?-1:1},
 hint(P){const G=this.geo(),y=G.y-1.0*G.k;return P(G.x-1.2*G.k,y,q=>[G.x+mix(-1.4,1.4,ez(q))*G.k,y+sin(q*PI)*.25*G.k])},
 draw(){const w=D,G=this.geo(),k=G.k;scenery('garden',1100,G.gy,G.s);pic3('crbb',G.x,G.y,k);const H6=[0,1,2,3,4,5].map(i=>this.at(i)).sort((a,b)=>a.f-b.f);let mid=0;
  const one=p=>{const e=g.createLinearGradient(p.x-.05*k,0,p.x+.05*k,0);e.addColorStop(0,'#ffe9a0');e.addColorStop(.5,'#e9b23a');e.addColorStop(1,'#b9801c');g.fillStyle='rgba(80,45,30,.16)';el(p.x,p.y+.02*k,.55*k*p.q,.12*k*p.q);g.fill();g.beginPath();g.roundRect(p.x-.045*k*p.q,p.yr,.09*k*p.q,p.y-p.yr,3);g.fillStyle=e;g.fill();
   const rs=k/100*.54*p.q;pal(w.r[p.i],p.x-(p.sx>0?.06:-.06)*k,p.y-p.b-(w.r[p.i]==='zoey'?.90:.86)*k*p.q,rs,{happy:abs(w.v)>.9||w.t-w.hop[p.i]<1,cheer:p.i===0&&abs(w.v)>.9});at(p.x,p.y-p.b,1,()=>{g.scale(p.sx,1);pic3('hrs'+p.i%3,0,0,k*p.q*1.1)},sin(w.tot*1.35+p.i*PI+1.2)*.05*(p.sx>0?1:-1))};
  for(const p of H6){if(!mid&&p.f>=0){mid=1;pic3('crbc',G.x,G.y,k)}one(p)}if(!mid)pic3('crbc',G.x,G.y,k);pic3('crbt',G.x,G.y,k);
  /* 屋簷的小燈一個一個亮 */for(let i=0;i<17;i++){const a=PI*(i+.5)/17,x=G.x-cos(a)*2.92*k,y=G.y-(3.42*.970-sin(a)*2.92*.242)*k,on=(Math.floor(T*(3+abs(w.v)*3))+i)%3===0;if(on){const e=g.createRadialGradient(x,y,0,x,y,.17*k);e.addColorStop(0,'rgba(255,250,215,1)');e.addColorStop(.35,'rgba(255,226,130,.75)');e.addColorStop(1,'rgba(255,214,110,0)');g.fillStyle=e;g.fillRect(x-.17*k,y-.17*k,.34*k,.34*k)}}}};

/* ---------- 遊樂園的選單：六個 ---------- */
const PARK6=['free','corn','bub','ball','slide','caro'],PARKN=['做冰淇淋','爆米花','吹泡泡','放氣球','溜滑梯','旋轉木馬'],PARKC=['#f28a5f','#ee6a66','#4f9fe0','#9a74e0','#f0a63a','#3fae90'];
const parkSpots=()=>port?PARKN.map((n,i)=>[W*(i%2?.735:.265),H*[.215,.525,.835][i>>1],min(W*.18,H*.117),n]):PARKN.map((n,i)=>[W*[.185,.5,.815][i%3],H*(i<3?.315:.775),min(W*.125,H*.172),n]);
{const P=SCN.park,d0=P.draw,PP=()=>[...PARKP(),'st_slide','st_caro'];
 P.draw=function(dt){if(!allPic(PP()))return d0.call(this,dt);const s=wS(),y=port?H*.40:H*.52;scenery('garden',60,y,s);
  stands(parkSpots(),D.sel,dt,PP(),PARKC,(i,R,u,fy)=>{
   if(i===0){const n=Math.floor(T/2.4)%LEVELS.length;zoey(-R*.30,fy+R*.12,u*.50,{cheer:true,happy:true});drawPop(goal(n),R*.02,fy-R*.42+sin(T*2.4)*R*.03,u*.30,.12)}
   if(i===1)animal(LEVELS[0].a,R*.0,fy+R*.20,u*.40,{happy:1,hop:.7});
   if(i===2){animal(LEVELS[min(3,LEVELS.length-1)].a,-R*.10,fy+R*.12,u*.44,{happy:1,hop:.6});for(let k=0;k<8;k++)bubble(-R*.8+sr(k)*R*1.6,fy-((T*.10+sr(k+5))%1)*R*1.45,R*(.07+sr(k+2)*.10),k)}
   if(i===3){for(let k=0;k<4;k++)balloon((k-1.5)*R*.36,fy-R*(k%2?.86:1.05)+sin(T*1.5+k)*R*.05,u*.50,k+2);animal(LEVELS[2].a,0,fy+R*.12,u*.44,{happy:1,hop:.8})}
   if(i===4)animal(LEVELS[1].a,-R*.44,fy+R*.24,u*.36,{happy:1,hop:.8})},[0,1,2,3,4,5])};
 P.up=function(){if(D.sel!==undefined)return;const q=allPic(PP())?parkSpots():homeSpots();let b=0,bd=1e9;q.forEach((c,i)=>{const d=Math.hypot(ptr.x-c[0],ptr.y-c[1])/c[2];if(d<bd){bd=d;b=i}});if(bd>1.5)return;D.sel=b;D.st=0;S.pop();party(q[b][0],q[b][1],16);nen(['make','popcorn','bubble','balloonw','slidew','carouw'][b],'park');later(.8,()=>go(PARK6[b]))};
 P.hint=function(p){if(D.sel!==undefined)return null;const q=allPic(PP())?parkSpots():homeSpots(),c=q[Math.floor(T/1.7)%q.length];return p(c[0]+c[2]*.62,c[1]+c[2]*.1)}}
