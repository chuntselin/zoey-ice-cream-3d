/* ========== 採食材：其他十七座島 ==========
 七種玩法，換不同的東西：採（仙人掌果、玫瑰、奇異果）、搖樹、敲開、挖和撈、動物給的（母雞、狐猴）、踩葡萄、拔起來。
 每一種點一下就會做，用拖的也可以。圖全部是算好的；萬一圖載不到，等幾秒就直接去做冰。
 要多一種：下面加一行 GA.名字=…，GATH 填關卡。say、end、en 三句和 w 裡的英文會自己跟著那座島的錄音檔走（split.py） */
Object.assign(GATH,{10:'mango',20:'cacao',25:'snow',30:'cactus',35:'rose',40:'egg',45:'dates',50:'stomp',55:'coconut',60:'cranb',65:'orange',70:'kiwi',75:'apple',80:'peanut',85:'potato',90:'lychee',95:'iceblk'});
/* 籃子：五個位置，先放的在後面 */
const BKX=[-34,2,38,-16,22],bkAt=(b,k)=>[b[0]+BKX[k%5]*b[2],b[1]-(k<3?66:92)*b[2]];
function bask3(w,b,fr){pic3('baskh',b[0],b[1],100*b[2]);w.it.filter(a=>a.st===2).sort((a,c)=>c.k-a.k).forEach(a=>{const p=bkAt(b,a.k);fr(p[0],p[1],b[2],(a.k-2)*.2)});pic3('bask',b[0],b[1],100*b[2])}
/* 飛進籃子：從 a.x,a.y 畫一條弧線 */
const flyTo=(a,b,z0,fr,hi=.13,sp=6)=>{const p=bkAt(b,a.k),u=ez(a.u);fr(mix(a.x,p[0],u),mix(a.y,p[1],u)-sin(a.u*PI)*H*hi,mix(z0,b[2],u),a.u*sp)};
const glowAt=(x,y,R)=>{const e=g.createRadialGradient(x,y,R*.3,x,y,R);e.addColorStop(0,'rgba(255,246,190,.9)');e.addColorStop(1,'rgba(255,246,190,0)');g.fillStyle=e;g.fillRect(x-R,y-R,R*2,R*2)};
const its=n=>Array.from({length:n},()=>({st:0,u:0,h:0}));
const inPail=(x,y,k,q,n,z=1)=>{if(q<.02)return;g.save();g.beginPath();g.ellipse(x,y-34*k,57*k,20*k,0,0,PI);g.lineTo(x-57*k,y-140*k);g.lineTo(x+57*k,y-140*k);g.closePath();g.clip();pic3(n,x,y-mix(8,34,q)*k,100*k*z);g.restore()};

/* ---------- 採：點一顆、數一顆，也可以拖到籃子裡 ---------- */
const pickG=o=>({N:5,say:o.say,end:o.end,en:o.en,pics:[...o.p,o.f,'bask','baskh'],geo:o.geo,zoey:o.zoey||(G=>port?[W*.17,G.y+20*G.s,1.02]:[W*.15,G.y+14*G.s,1.12]),
 init(w){w.it=its(5);w.sel=-1},busy:w=>w.it.some(q=>q.st===1),
 down(w,G,self){const q=o.geo(G);let b=-1,bd=1e9;q.P.forEach((p,i)=>{if(w.it[i].st)return;const d=Math.hypot(ptr.x-p[0],ptr.y-p[1]);if(d<bd){bd=d;b=i}});if(b<0||bd>max(W*.2,170)&&!self)return;w.sel=b;S.plop();if(self)this.up(w,G,1)},
 up(w,G,self){if(w.sel<0)return;const i=w.sel,q=o.geo(G);w.sel=-1;if(!self&&palmOn()||w.it[i].st||w.st!=='go')return;const m=ptr.mv>20&&!self,p=m?[ptr.x,ptr.y]:q.P[i],c=w.it.filter(a=>a.st).length;Object.assign(w.it[i],{st:1,u:0,x:p[0],y:p[1],k:c});en('n'+(c+1),0);S.pop();w.pr=1;if(!self)idle=0;puff(q.P[i][0],q.P[i][1],8,o.pc||['#8cc97a','#fff'],{v:200,k:'leaf',s:8})},
 upd(dt,w,G){if(w.sel>=0&&!ptr.down)this.up(w,G);for(const a of w.it)if(a.st===1){a.u=min(1,a.u+dt*1.8);if(a.u>=1){a.st=2;w.n++;S.note(w.n)}}},
 hint(P,w,G){const q=o.geo(G),p=q.P[max(0,w.it.findIndex(a=>!a.st))];return P(p[0]+6*G.s,p[1]+10*G.s)},
 fr(x,y,k,r=0){at(x,y,k,()=>pic3(o.f,0,0,o.k||100),r)},frb(x,y,k,r=0,u=1){at(x,y,k,()=>{if(!o.cut)return pic3(o.f,0,0,o.k||100);const c=cos(cl(u*1.6)*PI);g.scale(max(.12,abs(c)),1);c>0?pic3(o.f,0,0,o.k||100):pic3(o.cut,0,0,112)},r)},
 draw(w,G){const q=o.geo(G),nx=w.it.findIndex(a=>!a.st);o.back(w,G,q);q.P.forEach((p,i)=>{if(w.it[i].st)return;const h=w.sel===i&&ptr.mv>14&&ptr.down,x=h?ptr.x:p[0],y=h?ptr.y:p[1];if(i===nx&&w.sel<0)glowAt(x,y,(74+sin(T*5)*5)*G.s*(q.g||1));this.fr(x,y+(i===nx?-abs(sin(T*3.4))*7*G.s:0),q.z,(o.r?o.r[i]:0)+sin(T*2+i)*(o.sw||.09))});if(o.over)o.over(w,G,q)},
 front(w,G){const q=o.geo(G),f=this.frb;bask3(w,q.b,f);for(const a of w.it)if(a.st===1)flyTo(a,q.b,q.z,(x,y,k,r)=>f(x,y,k,o.cut?r*.5:r,a.u))}});
GA.kiwi=pickG({say:'奇異果長大了，採下來！',end:'哇！好多奇異果喔！',en:'kiwi',f:'kiwh',cut:'fr_kiwi',k:112,p:['leafc','fr_kiwi'],
 geo(G){const s=G.s,X=port?[.40,.63,.87,.52,.76]:[.46,.585,.71,.835,.95],Y=port?[.37,.41,.36,.55,.57]:[.42,.55,.40,.56,.43];return{z:s*1.75,y0:H*(port?.2:.17),P:X.map((x,i)=>[W*x,H*Y[i]]),b:port?[W*.54,H*.92,s*1.25]:[W*.33,H*.94,s*1.2]}},
 back(w,G,q){const s=G.s,y=q.y0,x0=W*(port?.27:.37),bar=(x,a,b,h)=>{g.beginPath();g.roundRect(x,a,b,h,9*s);g.fillStyle=lg(a,a+h,'#d9a873','#c48d5a','#a97343');g.fill()},post=x=>{const e=g.createLinearGradient(x-11*s,0,x+11*s,0);e.addColorStop(0,'#d9a873');e.addColorStop(.5,'#c48d5a');e.addColorStop(1,'#a06b3e');g.beginPath();g.roundRect(x-11*s,y,22*s,G.y+24*s-y,8*s);g.fillStyle=e;g.fill()};post(x0+34*s);post(W*.985);bar(x0,y-26*s,W,20*s);bar(x0-16*s,y-4*s,W,24*s);
  q.P.forEach((p,i)=>{if(w.it[i].st)return;pa(0,()=>{g.moveTo(p[0]+(i%2?12:-12)*s,y+14*s);g.quadraticCurveTo(p[0]+(i%2?-9:9)*s,(y+p[1])/2,p[0]+1*s,p[1]-52*s)});st('#6aa257',5.5*s)});const n=port?5:7;for(let i=0;i<n;i++)pic3('leafc',mix(x0+30*s,W+6*s,i/(n-1)),y+(i%2?26:8)*s,(port?96:92)*s*(i%2?.9:1.05))}});
GA.rose=pickG({say:'玫瑰花開了，摘花花！',end:'玫瑰花好香喔！',en:'rosew',f:'rosf',k:104,p:['rosb'],pc:['#ff9db6','#ffd3de','#fff'],sw:.05,
 geo(G){const s=G.s,k=s*(port?106:140),x=W*(port?.68:.70),y=G.y+12*s,q=port?[[-1.42,.80],[-.72,1.44],[-.02,.78],[.68,1.46],[1.34,.82]]:[[-1.95,.86],[-.98,1.42],[-.02,.84],[.96,1.46],[1.92,.88]];return{x,y,k,z:k/100*(port?1.12:.98),P:q.map(a=>[x+a[0]*k,y-a[1]*k]),b:port?[W*.55,H*.93,s*1.25]:[W*.33,H*.95,s*1.2]}},back(w,G,q){pic3('rosb',q.x,q.y,q.k)}});
GA.cactus=pickG({say:'仙人掌果紅了，採下來！',end:'哇！好多仙人掌果喔！',en:'cactusw',f:'prik',k:118,p:['cactb'],pc:['#ff9dc0','#fff'],sw:.04,r:[0,-.12,.12,-.9,.9],
 geo(G){const s=G.s,k=s*(port?128:121),x=W*(port?.62:.66),y=G.y+8*s,q=[[0,3.66],[-1.16,3.0],[1.16,3.26],[-.62,2.2],[.62,1.2]];return{x,y,k,z:k/100*1.02,P:q.map(a=>[x+a[0]*k,y-a[1]*k]),b:port?[W*.55,H*.93,s*1.25]:[W*.35,H*.95,s*1.2]}},back(w,G,q){pic3('cactb',q.x,q.y,q.k)}});

/* ---------- 搖樹：點樹或左右晃，掉一顆、滾進籃子 ---------- */
const treeG=o=>({N:5,say:o.say,end:o.end,en:o.en,pics:[o.t,o.f,'bask','baskh'],zoey:G=>port?[W*.15,G.y+30*G.s,1.02]:[W*.14,G.y+14*G.s,1.12],
 geo(G){const s=G.s;return port?{x:W*.62,y:G.y+4*s,k:s*(o.kp||125),b:[W*.52,H*.93,s*1.25]}:{x:W*.67,y:G.y+4*s,k:s*(o.kl||113),b:[W*.35,H*.95,s*1.2]}},
 init(w){w.it=its(5);w.sh=0;w.dx=0},busy:w=>w.it.some(q=>q.st===1),
 shake(w,G){const i=w.it.findIndex(a=>!a.st),q=this.geo(G);w.sh=1;hiss(.32,2600,.16);hiss(.2,1500,.1);tone(150,.12,.12,'triangle',95);puff(q.x+(rnd()-.5)*2*q.k,q.y-2.9*q.k,9,o.lc||['#8dd47e','#66b45e'],{v:170,k:'leaf',s:9,g:210,l:1.4});if(i<0)return;const p=o.P[i],c=w.it.filter(a=>a.st).length;Object.assign(w.it[i],{st:1,u:0,x:q.x+p[0]*q.k,y:q.y-p[1]*q.k,k:c});w.pr=1;w.ls=w.t;en('n'+(c+1),0)},
 down(w,G){if(w.t-(w.ls||-9)>.28)this.shake(w,G)},move(w,G,dx){w.dx+=abs(dx);if(w.dx>150*G.s&&w.t-(w.ls||-9)>.5){w.dx=0;this.shake(w,G)}},
 upd(dt,w,G){w.sh*=Math.exp(-2.6*dt);for(const a of w.it)if(a.st===1){const b=a.u;a.u=min(1,a.u+dt*.78);if(b<.36&&a.u>=.36){tone(190,.1,.16,'sine',85);puff(a.x,G.y+30*G.s,5,['#e9d9b8','#fff'],{v:90,s:5})}if(a.u>=1){a.st=2;w.n++;S.note(w.n)}}},
 hint(P,w,G){const q=this.geo(G),x=q.x+.1*q.k,y=q.y-1.15*q.k;return P(x,y,k=>[x+sin(k*PI*4)*.55*q.k,y])},
 fr(x,y,k,r=0){at(x,y,k,()=>pic3(o.f,0,0,o.fk||112),r)},
 draw(w,G){const q=this.geo(G),k=q.k,sw=sin(T*27)*.035*w.sh+sin(T*1.2)*.006;at(q.x,q.y,1,()=>{pic3(o.t,0,0,k);if(o.over)o.over(k);o.P.forEach((p,i)=>{if(!w.it[i].st)this.fr(p[0]*k,-p[1]*k,k/100*(o.z||.95),sin(T*2+i*1.7)*.07+sin(T*24+i)*.22*w.sh)})},sw)},
 front(w,G){const q=this.geo(G),f=this.fr;bask3(w,q.b,f);const gy=G.y+22*G.s,z=q.k/100*(o.z||.95);for(const a of w.it)if(a.st===1){const u=a.u;if(u<.36){const v=u/.36;f(a.x,mix(a.y,gy-26*G.s,v*v),z,v*.6)}else if(u<.56){const v=(u-.36)/.2;f(mix(a.x,a.x-34*G.s,v),gy-26*G.s-sin(v*PI)*44*G.s,z,.6-v*1.6)}else{const v=(u-.56)/.44,p=bkAt(q.b,a.k),e=ez(v);f(mix(a.x-34*G.s,p[0],e),mix(gy-26*G.s,p[1],e)-sin(v*PI)*H*.16,mix(z,q.b[2],e),-1-v*5)}}}});
const TCRN=[[-1.18,2.42],[-.42,3.12],[.52,2.36],[1.22,2.86],[.36,3.42]];
GA.mango=treeG({say:'搖一搖，芒果掉下來囉！',end:'哇！好多芒果喔！',en:'mango',t:'gtree',f:'fr_mango',P:TCRN});
GA.orange=treeG({say:'搖一搖，橘子掉下來囉！',end:'哇！好多橘子喔！',en:'orange',t:'gtree',f:'fr_orangef',P:TCRN});
GA.apple=treeG({say:'搖一搖，蘋果掉下來囉！',end:'哇！好多蘋果喔！',en:'apple',t:'gtree',f:'fr_apple',P:TCRN});
GA.dates=treeG({say:'搖一搖，椰棗掉下來囉！',end:'哇！好多椰棗喔！',en:'datesw',t:'gpalm',f:'datb',fk:104,z:.92,P:[[-.98,2.82],[-.46,2.52],[.06,2.36],[.58,2.54],[1.06,2.84]]});

/* ---------- 敲開：木槌敲幾下就打開，裡面的東西跳進罐子或水桶 ---------- */
const crackG=o=>(o.N=o.N||3,{N:o.N,say:o.say,end:o.end,en:o.en,pics:['stmp','malt',...o.p],zoey:G=>port?[W*.16,G.y+24*G.s,1.02]:[W*.14,G.y+14*G.s,1.12],
 geo(G){const s=G.s;return port?{x:W*.62,y:G.y+44*s,k:s*165,b:[W*.52,H*.94,s*1.3]}:{x:W*.67,y:G.y+34*s,k:s*150,b:[W*.38,G.y+52*s,s*1.18]}},
 init(w){Object.assign(w,{hit:0,sw:0,op:0,dr:0})},busy:w=>w.op>0,
 down(w){if(w.op>0||w.dr<.5)return;if(w.sw>0){w.more=1;return}w.sw=.001},
 upd(dt,w,G){const q=this.geo(G),y=q.y-(.54+o.h)*q.k;if(w.op>0){if(w.sw>0&&(w.sw+=dt)>.36)w.sw=0;w.op+=dt;if(w.op>1.05){w.op=0;w.hit=0;w.n++;w.dr=0;S.note(w.n);w.more=0}return}w.dr=min(1,w.dr+dt*2.6);
  if(w.sw>0){const b=w.sw;w.sw+=dt;if(b<.15&&w.sw>=.15){w.hit++;w.pr=1;w.hk=w.t;tone(230,.1,.26,'triangle',110);hiss(.07,o.hz||900,.34);puff(q.x,y,9,o.pc,{v:260,s:7});if(w.hit>=o.H){w.op=.001;hiss(.16,o.hz||900,.4);S.pop();en('n'+(w.n+1),0);puff(q.x,y,18,o.pc,{v:340,s:9})}else nen('crackw',null,2.4)}if(w.sw>.36){w.sw=0;if(w.more){w.more=0;w.sw=.001}}}},
 hint(P,w,G){const q=this.geo(G);return P(q.x+10*G.s,q.y-(.54+o.h)*q.k)},
 draw(w,G){const q=this.geo(G),k=q.k,top=q.y-.52*k;pic3('stmp',q.x,q.y,k);const left=o.N-w.n-1;for(let i=0;i<left;i++)pic3(o.p[0],q.x+(port?.98:1.42)*k+i*.34*k,q.y+(.02+i*.10)*k-o.h*k*.6,k*.62);
  if(w.n<o.N&&!w.op){const v=w.dr,hk=w.t-(w.hk||-9),sq=hk<.2?1-.14*sin(hk/.2*PI):1;at(q.x+(hk<.3?sin(hk*60)*3*(1-hk/.3)*G.s:0),top-(1-v*v)*90*G.s,1,()=>{g.scale(2-sq,sq);pic3(o.p[w.hit?o.p2||0:0],0,-o.h*k*.94,k)})}
  if(w.op>0){const u=min(1,w.op/.5);g.save();g.globalAlpha=1-ez((w.op-.75)/.3);if(o.heap){const f=w.op/1.05;o.heap.forEach((c,i)=>{if(f<.12+i*.09)at(q.x+c[0]*k*(1+.12*sin(u*PI)),top-c[1]*k-sin(u*PI)*(10+c[1]*40)*G.s,1,()=>pic3(o.p[1],0,0,k*.86),c[2])})}else pic3(o.p[1],q.x,top-o.h*k*.7-sin(u*PI)*14*G.s,k*(1+.06*sin(u*PI)));g.restore()}},
 front(w,G){const q=this.geo(G),k=q.k,b=q.b,top=q.y-(.54+o.h*2)*k,j=w.n+(w.op>.55?ez((w.op-.55)/.4):0);o.pot(b,j/o.N);
  if(w.op>0)for(let i=0;i<o.bn;i++){const v=cl((w.op-.12-i*.045)/.6);if(v<=0||v>=1)continue;const x0=q.x+(sr(i+3)-.5)*.8*k,y0=top+.3*k,x1=b[0]+(sr(i+9)-.5)*50*b[2],y1=b[1]-(o.py||70)*b[2];o.bit(mix(x0,x1,v),mix(y0,y1,v)-sin(v*PI)*H*(.2+sr(i)*.08),G.s*mix(1.25,1,v),i,v)}
  /* 木槌：轉軸在握把的尾端；平常舉著，敲的時候放平 */const a=w.sw>0?(w.sw<.15?mix(.72,-.02,(w.sw/.15)**2):mix(-.02,.72,ez((w.sw-.15)/.21))):.72+sin(T*2.2)*.03,L=1.72*k;at(q.x+L,top-.30*k+4*G.s,1,()=>pic3('malt',0,-.98*k,k),-PI/2+a)}});
GA.cacao=crackG({say:'敲一敲，打開可可果！',end:'可可豆裝滿了，好香喔！',en:'cocoaw',p:['caca0','caca1'],h:.41,H:2,bn:9,hz:700,pc:['#e8873f','#ffb56b','#fff'],pot:(b,q)=>jar3S(b[0],b[1],b[2],q,'#7a4526','#4d2914','choco'),bit:(x,y,k,i,v)=>at(x,y,k,()=>{el(0,0,17,12,'#5a3019');el(-1,-1.5,15,10,'#8a5230');el(-5,-5,5,2.6,'rgba(255,255,255,.45)')},v*9+i)});
GA.coconut=crackG({say:'敲一敲，打開椰子！',end:'椰子水裝滿了，好香喔！',en:'coco',p:['cocn0','cocn1'],h:.46,H:2,bn:10,hz:600,pc:['#9a6a42','#fffdf6','#fff'],pot:(b,q)=>jar3S(b[0],b[1],b[2],q,'#eef9fd','#bfe3ef','coco'),bit:(x,y,k,i)=>at(x,y,k,()=>{el(0,0,12,14,'#d3eef8');el(-1,-1,10,12,'#f6fdff');el(-4,-5,3,4,'#fff')})});
GA.iceblk=crackG({N:2,heap:[[-.46,.16,.3],[.48,.16,-.4],[0,.18,.9],[-.24,.50,-.5],[.27,.50,.6],[.02,.80,.2]],say:'敲一敲，把冰塊敲開！',end:'冰塊裝滿了，好冰喔！',en:'ice',p:['iceb0','icep','iceb1','pail'],p2:2,h:.48,H:3,bn:8,py:46,hz:3200,pc:['#dff4ff','#fff','#bfe8fa'],pot(b,q){const k=b[2]*1.5;pic3('pail',b[0],b[1],100*k);g.save();g.beginPath();g.ellipse(b[0],b[1]-34*k,57*k,20*k,0,0,PI);g.lineTo(b[0]-60*k,b[1]-160*k);g.lineTo(b[0]+60*k,b[1]-160*k);g.closePath();g.clip();const n=Math.round(q*14);for(let i=0;i<n;i++){const r=i<6?0:i<11?1:2,m=[6,5,3][r],c=i-[0,6,11][r];at(b[0]+(c-(m-1)/2)*18*k,b[1]-(24+r*15)*k,k*.86,()=>pic3('icep',0,0,58),sr(i)*3)}g.restore()},bit:(x,y,k,i,v)=>at(x,y,k,()=>pic3('icep',0,0,76),v*7+i)});

/* ---------- 挖雪、撈蔓越莓：裝一杓、倒一杓 ---------- */
const scoopG=o=>({N:4,say:o.say,end:o.end,en:o.en,pics:o.p,zoey:G=>port?[W*.17,G.y+24*G.s,1.02]:[W*.14,G.y+14*G.s,1.12],
 geo(G){const s=G.s;return port?{hx:W*o.gp[0],hy:G.y+o.gp[1]*s,hk:s*o.gp[2],jx:W*.52,jy:H*.94,js:s*1.75,rx:W*.42,ry:H*.52}:{hx:W*o.gl[0],hy:G.y+o.gl[1]*s,hk:s*o.gl[2],jx:W*.40,jy:G.y+58*s,js:s*1.6,rx:W*.53,ry:H*.46}},
 init(w,G){const q=this.geo(G);Object.assign(w,{x:q.rx,y:q.ry,ld:0,act:null,pt:0,fol:0})},busy:w=>w.act==='pour',
 src(q){return[q.hx+o.at[0]*q.hk,q.hy-o.at[1]*q.hk]},pourY:q=>q.jy-128*q.js,
 down(w){if(!w.act)w.act='load';else w.more=1;S.wob();nen(o.w||o.en,o.en)},
 take(w,q){const a=this.src(q);w.ld=1;o.snd();puff(a[0],a[1],8,o.pc,{v:190,s:7})},
 move(w,G){if(ptr.mv<18)return;const q=this.geo(G),a=this.src(q);w.fol=1;if(!w.ld&&Math.hypot(ptr.x-a[0],ptr.y-a[1])<1.35*q.hk)this.take(w,q);if(w.ld&&abs(ptr.x-q.jx)<130*q.js&&ptr.y>q.jy-290*q.js&&w.act!=='pour'){w.act='pour';w.pt=0}},
 up(w){if(w.fol){w.fol=0;if(w.act!=='pour')w.act=w.ld?'pour':'load'}},
 upd(dt,w,G){const q=this.geo(G),a=this.src(q),s=G.s;let x,y;if(w.fol&&ptr.down&&w.act!=='pour'){x=ptr.x;y=ptr.y}else if(w.act==='load'){x=a[0];y=a[1];if(Math.hypot(w.x-x,w.y-y)<16*s){this.take(w,q);w.act='pour';w.pt=0}}
  else if(w.act==='pour'){x=q.jx;y=this.pourY(q);if(Math.hypot(w.x-x,w.y-y)<20*s){const b=w.pt;w.pt+=dt;if(b<.18&&w.pt>=.18){o.snd();S.plop()}if(w.pt>.55){w.act=w.more&&w.n<w.N-1?'load':null;w.more=0;w.ld=0;w.n=min(w.N,w.n+1);w.pr=1;S.note(w.n);en('n'+w.n,0);puff(q.jx,q.jy-70*q.js,9,o.pc,{v:190,s:7})}}}else{x=q.rx;y=q.ry+sin(T*2.4)*8*s}
  const f=1-Math.exp(-(w.fol?16:8.5)*dt);w.x=mix(w.x,x,f);w.y=mix(w.y,y,f)},
 hint(P,w,G){const q=this.geo(G),a=this.src(q),y=this.pourY(q);return P(a[0],a[1],k=>[mix(a[0],q.jx,ez(k)),mix(a[1],y,ez(k))])},
 draw(w,G){const q=this.geo(G);o.back(w,G,q)},
 front(w,G){const q=this.geo(G),p=w.act==='pour'&&w.pt>0?ez(w.pt/.25):0;pic3('pail',q.jx,q.jy,100*q.js);inPail(q.jx,q.jy,q.js,w.lvl,o.fill);
  if(p>.4&&w.pt<.5)for(let i=0;i<7;i++){const v=(w.pt*2.2+i*.14)%1;o.bit(q.jx+(sr(i)-.5)*60*q.js,mix(w.y+20*G.s,q.jy-40*q.js,v*v),G.s,i)}
  at(w.x,w.y,1,()=>pic3(w.ld&&p<.6?o.t[1]:o.t[0],0,0,o.tk*G.s),-p*.85+(w.act==='load'?-.1:0))}});
GA.snow=scoopG({say:'挖一挖，把雪裝起來！',end:'雪裝滿了，好冰喔！',en:'snow',w:'digw',p:['snwh','shv0','shv1','pail','snwt'],t:['shv0','shv1'],tk:135,fill:'snwt',gl:[.76,26,150],gp:[.66,20,135],at:[-.5,.62],pc:['#fff','#e6f3fc'],snd(){hiss(.22,1700,.3);hiss(.12,3600,.16)},
 back(w,G,q){const k=1-.10*w.lvl;at(q.hx,q.hy,1,()=>{g.scale(1-.05*w.lvl,k);pic3('snwh',0,0,q.hk)})},bit:(x,y,k,i)=>{el(x,y,(9+i%3*3)*k,(8+i%3*3)*k,'#e3eff8');el(x-1.5*k,y-2*k,(7+i%3*3)*k,(6+i%3*3)*k,'#fff')}});
GA.cranb=scoopG({say:'撈一撈，撈蔓越莓！',end:'蔓越莓裝滿囉！',en:'cranw',w:'scoopw',p:['pndb','net0','net1','pail','cranf','cran'],t:['net0','net1'],tk:150,fill:'cranf',gl:[.73,6,132],gp:[.62,-10,150],at:[-.35,.42],pc:['#8fd8f0','#fff','#f2526a'],snd(){S.glug();hiss(.2,900,.22)},
 back(w,G,q){pic3('pndb',q.hx,q.hy,q.hk);for(let i=0;i<3;i++){const u=(T*.3+i*.33)%1;g.beginPath();g.ellipse(q.hx+(i-1)*.7*q.hk,q.hy-(.34+(i%2)*.18)*q.hk,(.12+u*.34)*q.hk,(.05+u*.14)*q.hk,0,0,7);g.strokeStyle='rgba(255,255,255,'+(.6*(1-u))+')';g.lineWidth=3*G.s;g.stroke()}},bit:(x,y,k,i)=>at(x,y,k,()=>{el(0,0,13,13,'#d02742');el(-1,-1,11.5,11.5,'#f0485f');el(-4,-5,3.4,2.6,'rgba(255,255,255,.8)')})});

/* ---------- 動物給的：點母雞下蛋、點狐猴丟荔枝 ---------- */
let cluS=null;/* 只叫一聲，不說名字；連點就重頭叫 */
function cluck(k,v=.5){const q='c_'+k;if(!ac||mute||!VOICE[q])return;if(!VB[q]){decE(q).catch(()=>{});return}try{cluS&&cluS.stop()}catch(e){}const o=ac.createBufferSource(),n=ac.createGain();o.buffer=VB[q];o.playbackRate.value=.97+rnd()*.08;n.gain.value=v;o.connect(n).connect(mg);o.start();cluS=o}
const giveG=o=>({N:5,say:o.say,end:o.end,en:o.en,pics:[...o.p,o.f,'bask','baskh'],zoey:G=>port?[W*.16,G.y+24*G.s,1.02]:[W*.14,G.y+14*G.s,1.12],geo:o.geo,
 init(w){w.it=its(5);w.jp=[-9,-9];later(.9,()=>nen(o.who))},busy:w=>w.it.some(q=>q.st===1),
 down(w,G,self){const q=o.geo(G),i=w.it.findIndex(a=>!a.st);let j=0,bd=1e9;q.A.forEach((a,n)=>{const d=Math.hypot(ptr.x-a[0],ptr.y-a[1]);if(d<bd){bd=d;j=n}});if(w.t-w.jp[j]<.3)return;w.jp[j]=w.t;w.pr=1;o.snd(j,w);if(i<0)return;const p=q.O[j],c=w.it.filter(a=>a.st).length;Object.assign(w.it[i],{st:1,u:-.12,x:p[0],y:p[1],k:c});later(.4,()=>en('n'+(c+1),0))},
 upd(dt,w){for(const a of w.it)if(a.st===1){a.u=min(1,a.u+dt*(o.v||1.05));if(a.u>=1){a.st=2;w.n++;S.note(w.n);tone(260,.08,.1,'sine',150)}}},
 hint(P,w,G){const a=o.geo(G).A[w.n%o.geo(G).A.length];return P(a[0]+8*G.s,a[1]+10*G.s)},fr(x,y,k,r=0){at(x,y,k,()=>pic3(o.f,0,0,o.k||100),r)},
 draw(w,G){o.back(w,G,o.geo(G))},front(w,G){const q=o.geo(G),f=this.fr;bask3(w,q.b,f);for(const a of w.it)if(a.st===1&&a.u>0)flyTo(a,q.b,q.z,f,o.hi||.13,o.sp||6)}});
GA.egg=giveG({say:'摸摸母雞，要下蛋囉！',end:'好多蛋喔！謝謝母雞！',en:'eggw',who:'henw',p:['henn'],f:'eggw',k:128,hi:.2,
 geo(G){const s=G.s,k=s*(port?205:205),x=W*(port?.655:.70),y=G.y+22*s;return{x,y,k,z:s*1.3,A:[[x,y-.8*k]],O:[[x-.62*k,y-.42*k]],b:port?[W*.5,H*.93,s*1.3]:[W*.385,H*.95,s*1.2]}},
 snd(){cluck('henw');S.wob()},
 back(w,G,q){const t=w.t-w.jp[0],h=t<.55?abs(sin(t/.55*PI*2))*(1-t/.55):0,b=1+sin(T*2.3)*.012;at(q.x,q.y,1,()=>{g.scale(1/b+.05*h,b-.07*h);pic3('henn',0,-h*16*G.s,q.k)},t<.55?sin(t*26)*.045*(1-t/.55):0)}});
GA.lychee=giveG({say:'狐猴要丟荔枝囉，接好喔！',end:'好多荔枝喔！謝謝狐猴！',en:'lycheew',who:'lemur',p:['brch'],f:'lych',k:120,hi:.1,v:.95,sp:9,
 geo(G){const s=G.s,y=H*(port?.36:.42),x=W*(port?.64:.73),k=s*(port?92:112),d=W*(port?.19:.125);return{x,y,k,z:s*.7,A:[[x-d,y-70*s],[x+d,y-70*s]],O:[[x-d-46*s,y-56*s],[x+d-46*s,y-56*s]],b:port?[W*.52,H*.93,s*1.35]:[W*.42,H*.95,s*1.25]}},
 snd(){S.wob();hiss(.12,1800,.14);cluck('lemur',.4)},
 back(w,G,q){for(let j=0;j<2;j++){const t=w.t-w.jp[j],h=t<.5?sin(t/.5*PI):0;animal('lemur',q.A[j][0],q.y+12*G.s-h*30*G.s,G.s*(port?.74:.78),{happy:t<1.1||w.st==='fin',mouth:h,look:[-.4,.7]});if(t>.35||t<0)lychAt(q.A[j][0]-46*G.s,q.y-50*G.s,G.s*.62)}pic3('brch',q.x+W*.04,q.y+14*G.s,q.k)}});
const lychAt=(x,y,k)=>at(x,y,k,()=>pic3('lych',0,0,100));

/* ---------- 踩葡萄：小羽站在桶子裡，點一下跳一下 ---------- */
GA.stomp={N:6,say:'跳一跳，踩葡萄！',end:'葡萄汁做好囉！',en:'grape',pics:['tubb','tubf','grpl'],
 geo(G){const s=G.s;return port?{x:W*.63,y:G.y+34*s,k:s*122,jx:W*.63-2.02*s*122,jy:G.y+116*s,js:s*1.0}:{x:W*.62,y:G.y+30*s,k:s*156,jx:W*.62-2.02*s*156,jy:G.y+90*s,js:s*.98}},
 zoey(G,w){const q=this.geo(G),v=w.jp>0?w.jp/.46:0;return[q.x,q.y-(1.02-.16*w.lvl)*q.k+22*G.s-sin(min(1,v)*PI)*86*G.s,1.02]},
 pose:(w,fin)=>({cheer:fin||w.jp>0,happy:fin||w.jp>0||w.pr>.4}),
 init(w){w.jp=0;w.sq=-9},busy:w=>w.jp>0,
 down(w){if(w.jp>0){w.more=1;return}w.jp=.001;S.wob();if(w.n%2===0)nen('stompw','jumpw',1.6)},
 upd(dt,w,G){if(w.jp>0){w.jp+=dt;if(w.jp>=.46){const q=this.geo(G);w.jp=0;w.sq=w.t;w.pr=1;S.glug();hiss(.16,650,.34);tone(170,.14,.2,'sine',70);puff(q.x,q.y-1.05*q.k,20,['#8b5fd0','#b48ae8','#7547b8'],{v:330,a:-PI/2,sp:2.2,g:760,s:9});if(w.n<w.N){w.n++;S.note(w.n);if(w.n%2===0)en('n'+w.n,0)}if(w.more&&w.n<w.N){w.more=0;w.jp=.001}}}},
 hint(P,w,G){const q=this.geo(G);return P(q.x+14*G.s,q.y-1.2*q.k)},
 draw(w,G){const q=this.geo(G),k=q.k,sq=w.t-w.sq<.3?sin((w.t-w.sq)/.3*PI)*.10:0,y=q.y-(.98-.16*w.lvl)*k;pic3('tubb',q.x,q.y,k);el(q.x,y+4*G.s,1.36*k,.52*k,'#5d2f96');el(q.x,y,1.34*k,.50*k,'#8f5fd4');at(q.x,y,1,()=>{g.scale(1+sq*.3,1-.45*w.lvl-sq);pic3('grpl',0,0,k)})},
 front(w,G){const q=this.geo(G),k=q.k,s=G.s,y=q.y-(.98-.16*w.lvl)*k;/* 腳踩進葡萄裡 */g.save();g.beginPath();g.rect(q.x-1.4*k,y+10*s,2.8*k,.7*k);g.clip();g.globalAlpha=.96;at(q.x,y+6*s,1,()=>{g.scale(1,1-.45*w.lvl);pic3('grpl',0,0,k)});g.restore();pic3('tubf',q.x,q.y,k);
  const run=w.t-w.sq<.75&&w.n>0;if(run){const x=q.x-1.80*k,y0=q.y-.60*k,y1=q.jy-(10+w.lvl*104)*q.js;pa(0,()=>{g.moveTo(x,y0);g.quadraticCurveTo(x-.12*k,y0+4*s,x-.14*k,y0+30*s);g.lineTo(x-.14*k,y1)});st('#6f42b3',15*s);pa(0,()=>{g.moveTo(x,y0);g.quadraticCurveTo(x-.12*k,y0+4*s,x-.14*k,y0+30*s);g.lineTo(x-.14*k,y1)});st('#a47be0',7*s)}
  jar3S(q.jx,q.jy,q.js,w.lvl,'#8b5fd0','#5d2f96','grape')}};

/* ---------- 拔花生、拔地瓜：點兩下，或往上拉 ---------- */
const pullG=o=>({N:4,say:o.say,end:o.end,en:o.en,pics:[o.f,'soil','bask','baskh'],zoey:G=>port?[W*.14,G.y+30*G.s,.98]:[W*.13,G.y+14*G.s,1.12],
 geo(G){const s=G.s,y=G.y+4*s;return port?{y,k:s*88,P:[.37,.555,.74,.92].map(x=>W*x),x0:W*.24,b:[W*.55,H*.93,s*1.35]}:{y,k:s*112,P:[.43,.585,.74,.895].map(x=>W*x),x0:W*.335,b:[W*.27,H*.965,s*1.2]}},
 init(w){w.it=its(4);w.sel=-1},busy:w=>w.it.some(q=>q.st===1),
 pick(w,G){const q=this.geo(G);let b=-1,bd=1e9;q.P.forEach((x,i)=>{if(w.it[i].st)return;const d=abs(ptr.x-x);if(d<bd){bd=d;b=i}});return b},
 add(w,G,i,v){const a=w.it[i],q=this.geo(G);if(!a||a.st)return;a.h=min(1,a.h+v);a.sh=w.t;w.pr=1;hiss(.1,520,.24);tone(120+a.h*90,.1,.14,'triangle',90+a.h*120);puff(q.P[i],q.y,5,['#a8754c','#c49268'],{v:150,a:-PI/2,sp:1.6,s:6});
  if(a.h>=1){const c=w.it.filter(e=>e.st).length;Object.assign(a,{st:1,u:0,x:q.P[i],y:q.y-.72*q.k,k:c});S.pop();en('n'+(c+1),0);puff(q.P[i],q.y,16,['#a8754c','#8a5c3a','#c49268'],{v:300,a:-PI/2,sp:2,s:8})}else nen('pull',null,2.2)},
 down(w,G,self){w.sel=this.pick(w,G);w.d=0;if(w.sel>=0)this.add(w,G,w.sel,self?1:.5)},move(w,G,dx,dy){if(w.sel<0||w.it[w.sel].st)return;w.d=(w.d||0)+max(0,-dy)+abs(dx)*.3;if(w.d>46*G.s){w.d=0;this.add(w,G,w.sel,.25)}},up(w){w.sel=-1},
 upd(dt,w){for(const a of w.it)if(a.st===1){a.u=min(1,a.u+dt*1.15);if(a.u>=1){a.st=2;w.n++;S.note(w.n)}}},
 hint(P,w,G){const q=this.geo(G),i=max(0,w.it.findIndex(a=>!a.st)),x=q.P[i],y=q.y-.45*q.k;return P(x,y,k=>[x,y-ez(k)*1.1*q.k])},
 fr(x,y,k,r=0){at(x,y,k,()=>pic3(o.f,0,0,62),r)},
 draw(w,G){const q=this.geo(G),s=G.s,k=q.k,by=q.y+(port?92:96)*s;/* 菜圃：一條泥土，植物從後面拔起來 */g.beginPath();g.roundRect(q.x0,q.y-10*s,W+60*s-q.x0,by-q.y,34*s);g.fillStyle=lg(q.y-10*s,by,'#8a5c3a','#a8754c','#94643f');g.fill();
  w.it.forEach((a,i)=>{if(a.st)return;const x=q.P[i],t=w.t-(a.sh||-9),j=t<.3?sin(t*50)*.05*(1-t/.3):0,nx=w.it.findIndex(e=>!e.st)===i&&!a.h;if(nx)glowAt(x,q.y-.42*k,(86+sin(T*5)*6)*s);g.save();g.beginPath();g.rect(x-1.1*k,q.y-2.4*k,2.2*k,2.4*k);g.clip();at(x,q.y-a.h*.52*k-(nx?abs(sin(T*3.4))*6*s:0),1,()=>pic3(o.f,0,0,k),j+sin(T*1.6+i*1.3)*.03);g.restore()});
  g.save();g.beginPath();g.roundRect(q.x0,q.y-60*s,W+60*s-q.x0,by-q.y+60*s,34*s);g.clip();const n=port?1:2,L=6.2*s*(port?88:80);for(let i=0;i<=n;i++)pic3('soil',q.x0+L*(i+.42),q.y+16*s,s*(port?88:80));g.restore()},
 front(w,G){const q=this.geo(G),f=this.fr,b=q.b;pic3('baskh',b[0],b[1],100*b[2]);const pos=k=>[b[0]+[-46,-15,17,48][k]*b[2],b[1]-(80+(k%2)*8)*b[2]];w.it.filter(a=>a.st===2).sort((a,c)=>a.k-c.k).forEach(a=>{const p=pos(a.k);f(p[0],p[1],b[2]*1.02,PI+(a.k-1.5)*.26)});pic3('bask',b[0],b[1],100*b[2]);
  for(const a of w.it)if(a.st===1){const p=pos(a.k),u=ez(a.u);f(mix(a.x,p[0],u),mix(a.y,p[1],u)-sin(a.u*PI)*H*.2,mix(q.k/62,b[2]*1.02,u),(PI+(a.k-1.5)*.26)*ez(a.u*1.15))}}});
GA.peanut=pullG({say:'拔一拔，拔花生！',end:'哇！好多花生喔！',en:'peanutw',f:'pnut'});
GA.potato=pullG({say:'拔一拔，拔地瓜！',end:'哇！好大的地瓜喔！',en:'sweetpw',f:'yamp'});
/* 圖載不到的時候（剛好沒有網路）：等一下就直接去廚房，不要讓小孩看著空空的畫面 */
for(const k of Object.values(GATH))if(!['honey','milk','berry'].includes(k)){const u0=GA[k].upd;GA[k].upd=function(dt,w,G){if(!w.ok){w.ok=allPic(GA[k].pics)?1:0;if(!w.ok){if(w.t>7&&w.st==='go'){w.st='fin';w.f=1.71}return}}u0.call(this,dt,w,G)}}
