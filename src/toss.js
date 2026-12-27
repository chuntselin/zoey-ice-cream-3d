/* ========== 丟球攤位（toss）：按住冰淇淋球往上一滑，球就飛出去 ==========
 三輪：氣球（破掉的時候說顏色）→ 疊疊罐（一丟就倒，後面躲著動物）→ 大嘴巴（丟進嘴裡餵牠）。圖在 art3d/sets/dio_d1toss.py，用 tbooth.py LP toss 測
 往上滑、拖到目標上再放、直接點目標、只點球，四種都會飛。沒有失敗：球會偏向方向最接近的目標，沒中就彈下來再給一顆，下一次一定中
 球放在檯子上，離螢幕底邊大約三公分：從最底邊往上滑，iPad 會跳回桌面，不要把檯子往下移
 過關後也會路過：第 5、10、15、20 座島（princess.js 的 WAY） */
/* （用變數選的句子寫在這裡：say('罐子疊好高喔！把它丟倒！') say('大家嘴巴張開開！把冰淇淋丟進去！') say('你丟得好準喔！') say('再來丟球球！')） */
const TOSSF=['berry','mango','matcha','grape','milk','choco','lemon','blue','peach','kiwi'],
 /* 嘴巴張得大的先出來 */BIGM=new Set('hip croc frog whale orca gecko dolph lion cham ele turtle sloth zeb gir bear wolf monkey seal otter tiger lemur squid bee koala rhino cow jaguar polar capy llama fossa beaver'.split(' ')),
 /* 罐子怎麼疊：[左右, 第幾層]，下層先放 */PILES=[[[-1,0],[0,0],[1,0],[-.5,1],[.5,1],[0,2]],[[-1,0],[0,0],[1,0],[-1,1],[1,1],[0,1]],[[-.5,0],[.5,0],[0,1],[0,2]],[[-1,0],[0,0],[1,0],[-1,1],[1,1]]];
SCN.toss={song:'old',lim:()=>D&&D.hits>2?5:1.2,pics:()=>['awng','cntr','stge','bpol','tub0','tub1','tub2','tub3','scp1'],
 /* cy 檯面、sy 後面小舞台的檯面、ay 布棚的下緣、by 球心、z 動物大小、kt 罐子一公尺幾點、bz 氣球大小；L 是柱子裡面的左邊，直拿的時候照裡面的寬度縮小 */
 geo(){const s=wS(),k=max(100*s,W/11.3),cy=H*.80,sy=H*(port?.565:.605),ay=min(1.44*k,H*.205)+SAT*.5,L=.5*k,iw=W-2*L;return{s,k,cy,sy,ay,L,iw,by:cy-45*min(s*1.12,W*(port?.162:.130)/96),z:min(s*1.28,iw/456),kt:min(s*104,iw/6.3),bz:min(s*1.46,port?(sy-ay)/290:9),bs:min(s*1.12,W*(port?.162:.130)/96)}},
 /* 第幾個站在哪裡 */
 tx(t){const G=this.geo();return t.k==='mo'?G.L+G.iw*(t.i+.5)/3:t.i?W-max(W*.30,G.L+1.5*G.kt):max(W*.30,G.L+1.5*G.kt)},
 bx:i=>W*(.5+(i-2)*(port?.170:.135)),
 who(){return D.an[D.aq++%D.an.length]},
 guest(i,u=0){D.sp++;return{k:'mo',i,a:this.who(),u,st:'up',live:1,lock:0,gone:0,dn:0,t:0}},
 init(next,rd=0){const c=pals(14).slice(1);D={next,rd,t:0,hits:0,ht:-9,mi:0,r:-1,set:0,got:0,need:9,f0:Math.floor(rnd()*10),sq:0,q:[],tg:[],ol:[],fl:[],db:[],fx:[],h:null,an:[...c.filter(k=>BIGM.has(k)),...c.filter(k=>!BIGM.has(k))],aq:0,sp:0,au:0};
  for(let i=0;i<5;i++)D.q.push({f:TOSSF[(D.f0+D.sq++)%10],a:-.2-i*.25});if(!rd){const w=D;later(.6,()=>say('丟球球囉！按住球，往上一滑！'));later(4,()=>{if(D===w&&!w.hits)nen('throww')})}this.start(0)},
 /* 換下一輪：還站在後面的動物先躲下去 */
 start(r){const w=D,B=w.next===undefined;for(const t of w.tg)if(t.k==='pile'&&t.up>0||t.k==='mo'&&!t.gone)w.ol.push({a:t.a,k:t.k,i:t.i,u:1});w.r=r;w.got=0;w.dn=0;w.tg=[];
  if(r===0){const c=[0,1,2,3,4,5,6];for(let i=6;i;i--){const j=Math.floor(rnd()*(i+1));[c[i],c[j]]=[c[j],c[i]]}const n=w.need=B?6:3;for(let i=0;i<n;i++)w.tg.push({k:'bal',n:i,i:c[i],p:rnd()*7,u:-.2-i*.22,live:1,lock:0,t:0})}
  if(r===1){w.need=2;const o=(w.rd+w.set)*2;for(const i of[0,1])w.tg.push({k:'pile',i,p:PILES[(o+i)%4],c:(o+i*3)%4,a:this.who(),u:-.1-i*.4,up:0,live:1,lock:0,t:0})}
  if(r===2){w.need=B?6:3;w.sp=0;for(const i of[0,1,2])w.tg.push(this.guest(i,-i*.35))}},
 next(){const w=D;w.dn=0;if(w.r===1&&w.next===undefined&&!w.set){w.set=1;this.start(1);return say('又疊好囉！再丟一次！')}
  if(w.r<2){this.start(w.r+1);return say(['','罐子疊好高喔！把它丟倒！','大家嘴巴張開開！把冰淇淋丟進去！'][w.r])}
  w.fin=w.t;w.tg.forEach((t,i)=>{if(t.gone||t.dn)Object.assign(t,this.guest(i));t.live=0;t.st='fed';t.t=2;t.dn=0});later(.9,()=>{if(D===w)boothEnd(w,'toss','你丟得好準喔！','再來丟球球！',4.4)})},
 /* 目標現在在哪裡、多大：[x, y, 半徑] */
 tp(t){const G=this.geo(),s=G.s;if(t.k==='bal'){const p=(D.next!==undefined?(port?[[.215,.34],[.5,.16],[.785,.36]]:[[.2,.28],[.5,.12],[.8,.28]]):port?[[.215,.16],[.5,.06],[.785,.16],[.235,.56],[.515,.47],[.78,.56]]:[[.12,.29],[.275,.08],[.425,.31],[.575,.09],[.725,.31],[.875,.08]])[t.n];return[W*p[0]+sin(T*.8+t.p)*9*s,mix(G.ay,G.sy,p[1])+46*G.bz+sin(T*1.25+t.p)*8*s,48*G.bz]}
  if(t.k==='pile')return[this.tx(t),G.sy-.95*G.kt,1.35*G.kt];return[this.tx(t),G.sy-46*G.z,96*G.z]},
 live(){return D.tg.filter(t=>t.live&&!t.lock&&t.u>.55)},
 near(x,y){let b=null,bd=1e9;for(const t of this.live()){const p=this.tp(t),d=Math.hypot(p[0]-x,p[1]-y)/p[2];if(d<bd){bd=d;b=t}}return[b,bd]},
 /* 差多少角度以內算丟得中：很寬，剛剛沒中的話下一次一定中 */
 tol:()=>D.mi?9:.88,
 /* 往 dx,dy 這個方向丟，會丟到誰 */
 aim(x,y,dx,dy,tol){let b=null,bd=tol;const a=Math.atan2(dy,dx);for(const t of this.live()){const p=this.tp(t),q=Math.atan2(p[1]-y,p[0]-x)-a,e=abs(Math.atan2(sin(q),cos(q)));if(e<bd){bd=e;b=t}}return b},
 slot(x){let b=-1,bd=1e9;D.q.forEach((q,i)=>{if(q.a<.5||D.h&&D.h.i===i)return;const d=abs(this.bx(i)-x);if(d<bd){bd=d;b=i}});return b},
 refill(i){const q=D.q[i];q.f=TOSSF[(D.f0+D.sq++)%10];q.a=-.8},
 fling(i,x,y,t,fast){const w=D,s=wS(),p=this.tp(t),d=Math.hypot(p[0]-x,p[1]-y);t.lock=1;w.fl.push({f:w.q[i].f,x,y,t,u:0,T:cl(d/(s*(fast?1250:900)),.30,.62),h:34*s+d*.15,d:p[0]<x?-1:1,r:0,fast});this.refill(i);hiss(.24,fast?1100:700,.20);tone(380,.22,.09,'sine',fast?1000:760)},
 miss(i,x,y,dx,dy){const w=D,G=this.geo(),n=Math.hypot(dx,dy)||1,L=(y-G.ay-70*G.s)/max(.35,-dy/n);w.mi++;w.fl.push({f:w.q[i].f,x,y,x1:cl(x+dx/n*L,W*.05,W*.95),y1:G.ay+70*G.s,u:0,T:.5,h:20*G.s,d:dx<0?-1:1,r:0,miss:1});this.refill(i);hiss(.24,900,.18);tone(380,.22,.08,'sine',800)},
 fp(f){const p=f.miss?[f.x1,f.y1]:this.tp(f.t),u=cl(f.u);return[mix(f.x,p[0],u),mix(f.y,p[1],u)-sin(u*PI)*f.h]},
 hit(f){const w=D,G=this.geo(),s=G.s,t=f.t,p=this.tp(t);t.lock=0;if(!t.live||!w.tg.includes(t))return;w.hits++;w.got++;w.ht=w.t;w.mi=0;t.live=0;t.t=0;S.note(w.hits-1);
  if(t.k==='bal'){const b=BC[t.i];S.pop();hiss(.10,2600,.32);tone(760,.08,.12,'triangle',240);puff(p[0],p[1],15,[b[1],b[2],b[1]],{v:340,s:9*s,l:.7,g:640});party(p[0],p[1],6);w.fx.push({x:p[0],y:p[1],t:0,r:74*s});en(b[0])}
  else if(t.k==='pile'){const k=G.kt,hx=p[0]-f.d*.3*k,hy=G.sy-.8*k;t.p.forEach(([a,b],i)=>{const x=p[0]+a*.98*k,y=G.sy-b*.745*k,dx=x-hx,dy=y-.4*k-hy,n=Math.hypot(dx,dy)||1,v=(300+rnd()*240)*s;w.db.push({c:(t.c+i)%4,x,y,vx:dx/n*v+f.d*90*s,vy:-(330+rnd()*260+b*90)*s,r:0,vr:(rnd()-.5)*11,s:1})});
   for(let i=0;i<9;i++)tone(150+rnd()*330,.10,.16,'triangle',90+rnd()*50,ac&&ac.currentTime+i*.045+rnd()*.03);hiss(.28,700,.34);party(p[0],p[1],16);w.fx.push({x:p[0],y:p[1],t:0,r:128*s});en('crashw');
   const n=w.cr=(w.cr||0)+1;later(1,()=>{if(D!==w||w.r!==1)return;n===1?say('哇！全部倒下來囉！'):n===2?say('躲在後面，被你找到囉！'):palEn(t.a)})}
  else{t.st='fed';S.bite();cluck(t.a,.3);heartUp(p[0],p[1]-112*G.z,s);puff(p[0],p[1],9,[FL[f.f].c,'#fff'],{v:170,s:6*s,l:.6});later(.2,()=>{if(D===w)palEn(t.a)})}
  if(f.fast&&w.hits%5===3&&t.k!=='pile')later(1.1,()=>{if(D===w&&w.t-w.ht>1)nen('nicet')})},
 upd(dt){const w=D;w.t+=dt;if(boothWait(w,'toss'))return;const G=this.geo(),s=G.s,h=w.h;for(const q of w.q)if(q.a<1)q.a=min(1,q.a+dt*3.6);
  if(h){const m=Math.hypot(ptr.x-h.sx,ptr.y-h.sy)>14*s,e=1-Math.exp(-24*dt);h.x=mix(h.x,m?ptr.x:this.bx(h.i),e);h.y=mix(h.y,m?ptr.y-40*s:G.by-16*s,e);h.m=h.m||m}
  for(const t of w.tg){t.t+=dt;if(t.u<1){const o=t.u;t.u=min(1,t.u+dt*(t.k==='pile'?1.25:2.4));if(t.k==='pile'&&t.u>0&&Math.floor(o*t.p.length*1.3)!==Math.floor(t.u*t.p.length*1.3))tone(210+rnd()*160,.07,.12,'triangle',120)}
   if(t.k==='pile'&&!t.live&&t.t>.5)t.up=min(1,t.up+dt*2.8);
   if(t.k==='mo'&&t.st==='fed'&&t.t>1.7&&!w.fin&&!t.gone){t.dn+=dt*2.8;if(t.dn>=1)w.sp<w.need?Object.assign(t,this.guest(t.i)):t.gone=1}}
  for(const o of w.ol)o.u-=dt*3;w.ol=w.ol.filter(o=>o.u>0);
  for(const f of w.fl){f.u+=dt/f.T;f.r+=dt*9*f.d;if(f.fast&&rnd()<.7){const p=this.fp(f);puff(p[0],p[1],1,['#fff','#ffe9a0','#ffd0dc'],{v:26,s:7*s,l:.45,g:0})}
   if(f.u>=1){if(!f.miss)this.hit(f);else{/* 沒中：彈一下，掉到後面 */tone(230,.22,.16,'sine',430);puff(f.x1,f.y1,5,['#fff'],{v:120,s:5*s,l:.4});w.db.push({f:f.f,x:f.x1,y:f.y1,vx:f.d*-60*s,vy:-120*s,r:f.r,vr:-5*f.d,s:.7});if(w.t-(w.ml||-9)>8){w.ml=w.t;say('差一點點！再丟一次！')}}}}
  w.fl=w.fl.filter(f=>f.u<1);for(const b of w.db){b.vy+=1900*s*dt;b.x+=b.vx*dt;b.y+=b.vy*dt;b.r+=b.vr*dt;if(!b.f)b.s=min(1.3,b.s+dt*.4)}w.db=w.db.filter(b=>b.y<G.cy+160*s);for(const f of w.fx)f.t+=dt;w.fx=w.fx.filter(f=>f.t<.3);
  if(!w.fin&&w.got>=w.need&&!w.fl.length){if(!w.dn){w.dn=w.t;if(w.r!==1||w.set||w.next!==undefined)later(w.r===1?1.6:.5,()=>{if(D===w){S.yay();party(W/2,H*.35,18)}})}if(w.t-w.dn>(w.r===1?3:1.3))this.next()}
  /* 沒有人丟：球自己飛過去，示範給小孩看 */if(idle>7&&!h&&!w.fin&&w.t>w.au){const t=this.live()[0];if(t){const i=this.slot(this.tp(t)[0]);if(i>=0){w.au=w.t+2.4;this.fling(i,this.bx(i),G.by,t,1)}}}},
 down(){const w=D,G=this.geo();if(w.fin||w.out)return party(ptr.x,ptr.y,8);const i=this.slot(ptr.x);
  if(ptr.y<G.sy+34*G.s){/* 直接點目標：最近的球飛過去 */const t=this.near(ptr.x,ptr.y)[0];if(t&&i>=0)return this.fling(i,this.bx(i),G.by,t,0);S.wob();return puff(ptr.x,ptr.y,5,['#fff','#ffd0dc'],{v:120,s:6,l:.5})}
  if(i<0)return S.wob();w.h={i,sx:ptr.x,sy:ptr.y,x:this.bx(i),y:G.by,m:0,p:[[w.t,ptr.x,ptr.y]]};S.wob()},
 move(){const h=D.h;if(h){h.p.push([D.t,ptr.x,ptr.y]);if(h.p.length>14)h.p.shift()}},
 up(){const w=D,h=w.h;if(!h)return;w.h=null;const s=wS(),dx=ptr.x-h.sx,dy=ptr.y-h.sy,d=Math.hypot(dx,dy),[n,nd]=this.near(h.x,h.y),m=d>20*s;
  if(!n){w.q[h.i].a=.3;return}/* 現在沒有目標：球跳回檯子上 */
  if(m&&nd<1.1)return this.fling(h.i,h.x,h.y,n,0);/* 拖到目標上 */
  let vx=dx,vy=dy;const P=h.p.filter(p=>w.t-p[0]<.15);if(P.length>1){const a=P[0],b=P[P.length-1];if(Math.hypot(b[1]-a[1],b[2]-a[2])>18*s){vx=b[1]-a[1];vy=b[2]-a[2]}}
  if(m&&vy<-abs(vx)*.25){const t=this.aim(h.x,h.y,vx,vy,this.tol());return t?this.fling(h.i,h.x,h.y,t,1):this.miss(h.i,h.x,h.y,vx,vy)}
  this.fling(h.i,h.x,h.y,n,0)},/* 只點了一下球，或往旁邊、往下拖：球自己飛去最近的 */
 hint(P){const w=D;if(w.fin||w.out||w.h||w.fl.length)return null;const t=this.live()[0];if(!t)return null;const G=this.geo(),s=G.s,p=this.tp(t),i=this.slot(p[0]);if(i<0)return null;const x=this.bx(i)+6*s,y=G.by+8*s,dx=p[0]-x,dy=p[1]-y,n=Math.hypot(dx,dy)||1,L=min(n*.7,230*s);
  return P(x,y,q=>{const e=q<.36?0:((q-.36)/.64)**1.8;return[x+dx/n*L*e,y+dy/n*L*e]})},
 draw(){const w=D,G=this.geo(),{s,k,cy,sy,ay,z,kt}=G;scenery('garden',300,H*(port?.50:.60),s);const e=g.createLinearGradient(0,ay,0,sy);e.addColorStop(0,'rgba(255,248,240,.50)');e.addColorStop(1,'rgba(255,248,240,.24)');g.fillStyle=e;g.fillRect(0,0,W,sy+20*s);if(!allPic(this.pics()))return;
  /* 小舞台後面：動物和氣球從下面冒出來 */const who=(t,u,o)=>{if(u>0)pal(t.a,this.tx(t),sy+mix(262,44,back(cl(u)))*z,z,o)};
  for(const o of w.ol)who(o,o.u,{happy:1});
  for(const t of w.tg){if(t.k==='pile')who(t,t.up,{happy:1,hop:.7,cheer:1});
   if(t.k==='mo'&&!t.gone){const c=w.fl.some(f=>f.t===t);who(t,t.dn?1-t.dn:t.u,t.st==='fed'?t.t<1?{chew:1,happy:1}:{happy:1,hop:w.fin?.9:.5}:{ask:1,mouth:c?1:.74+.2*sin(T*3.4+t.i*2),look:[0,.3]})}
   if(t.k==='bal'&&t.live&&t.u>0){const p=this.tp(t),on=w.h&&w.h.t===t?1.10:1;balloon(p[0],mix(sy+110*s,p[1],back(cl(t.u))),G.bz*on,t.i)}}
  pic3('stge',W/2,sy,k);
  for(const t of w.tg)if(t.k==='pile'&&t.live&&t.u>0){const n=t.p.length,on=w.h&&w.h.t===t,x0=this.tx(t);t.p.forEach(([a,b],i)=>{const u=cl((t.u*(n+3)-i)/3);if(u>0)pic3('tub'+(t.c+i)%4,x0+a*.98*kt+(on?sin(T*30+i)*1.5*s:0),sy-b*.745*kt-(1-u*u)*230*s,kt)})}
  for(const b of w.db)if(b.f)at(b.x,b.y,s*b.s,()=>ball(b.f),b.r);else at(b.x,b.y-.4*kt,b.s,()=>pic3('tub'+b.c,0,.4*kt,kt),b.r);
  for(const f of w.fx){const u=f.t/.3;g.lineCap='round';for(let i=0;i<10;i++){const a=i/10*PI*2+.2;g.strokeStyle=i%2?'#fff':'#ffd34d';g.lineWidth=9*s*(1-u);g.beginPath();g.moveTo(f.x+cos(a)*f.r*(.5+u*.5),f.y+sin(a)*f.r*(.5+u*.5));g.lineTo(f.x+cos(a)*f.r*(.75+u*.65),f.y+sin(a)*f.r*(.75+u*.65));g.stroke()}}
  /* 按著的時候：點點指到會丟中的那一個 */const h=w.h;if(h){h.t=null;const dx=ptr.x-h.sx,dy=ptr.y-h.sy;if(h.m){const[n,nd]=this.near(h.x,h.y);h.t=nd<1.1?n:dy<-abs(dx)*.25?this.aim(h.x,h.y,dx,dy,this.tol()):null;if(h.t&&nd>1.1){const p=this.tp(h.t),L=Math.hypot(p[0]-h.x,p[1]-h.y)||1,q=30*s;for(let l=58*s+T*3%1*q;l<L-p[2]*.72;l+=q){const u=l/L,X=mix(h.x,p[0],u),Y=mix(h.y,p[1],u)-sin(u*PI)*(30*s+L*.12);el(X,Y+2*s,9*s,9*s,'rgba(120,80,90,.20)');el(X,Y,7.5*s,7.5*s,'rgba(255,255,255,.96)')}}}}
  for(const x of[.30*k,W-.30*k])pic3('bpol',x,cy+10*s,k);
  const hp=w.t-w.ht<1.3||w.fin;const zo=()=>zoey(W*(port?.87:.935),port?H*.985:cy+34*s,port?(H*.985-cy-30*s)/214:s*.80,{cheer:hp||T%6<2,happy:hp||T%5<3});if(!port)zo();
  pic3('cntr',W/2,cy,k);if(port)zo();/* 直拿：小羽站在檯子前面 */
  w.q.forEach((q,i)=>{if(q.a<=0||h&&h.i===i)return;const x=this.bx(i),b=back(q.a);g.fillStyle='rgba(120,70,40,.20)';el(x,G.by+40*G.bs,41*G.bs*b,9*G.bs*b);g.fill();at(x,G.by-(1-b)*24*s-abs(sin(T*2.2+i*1.3))*3*s,G.bs*b,()=>ball(q.f))});
  for(const f of w.fl){const p=this.fp(f),q=mix(G.bs/s,f.miss?.72:f.t.k==='mo'?.58:.74,cl(f.u))*s*(f.t&&f.t.k==='mo'&&f.u>.86?1-(f.u-.86)*3.4:1);at(p[0],p[1],max(.05*s,q),()=>ball(f.f),f.r)}
  if(h)at(h.x,h.y,G.bs*1.12,()=>ball(w.q[h.i].f),cl((h.x-this.bx(h.i))/(400*s),-.3,.3));
  pic3('awng',W/2,ay-1.44*k,k)}};
for(const f of['init','draw','upd','down','move','up','hint'])SCN.toss[f]=SCN.toss[f].bind(SCN.toss);
