/* ========== 遊樂園第二頁：遊戲攤位 ==========
 冰淇淋雨（rain）、地鼠躲貓貓（mole）、小火車鋪鐵軌（track）、毛毛蟲捏捏走（worm）。圖在 art3d/sets/dio_c1booth.py，用 tbooth.py 測
 都沒有失敗：漏接的球滾去給動物吃；沒點到的等一下再冒出來；線畫歪了，火車在原地等手指回來；毛毛蟲用兩指捏、一指拖、連點都會走
 快慢跟著小孩走：接得到就快一點，漏接就慢下來。位置都記成比例，玩到一半平板轉方向也接得下去
 過關後也會路過，五座島輪一次（princess.js 的 WAY）：第 3、8、13、18 座島是冰淇淋雨和躲貓貓，第 4、9、14、19 座島是鐵軌和毛毛蟲，第 5、10、15、20 座島是丟球（toss.js）和打果汁（juice.js） */
/* （用變數選的句子寫在這裡，lines2.py 才找得到：say('再接一桶吧！') say('大家都吃到冰淇淋囉！') say('再玩一次躲貓貓！') say('鐵軌鋪好囉！出發！') say('好棒喔！出發！')
 say('火車開得好快喔！好厲害！') say('再鋪一條新的鐵軌！') say('變成蝴蝶囉！好漂亮喔！') say('又有一隻毛毛蟲肚子餓囉！') say('這裡有新的遊戲喔！') say('這裡有好多好玩的喔！')） */
const boothEnd=(w,sc,msg,msg2,t=4.6)=>{if(w.out)return;w.out=1;w.oa=w.t;S.yay();party(W/2,H*.4,34);say(msg);later(w.next!==undefined?3.4:t,()=>{if(D!==w||scene!==sc)return;if(w.next!==undefined)return go('map',{auto:w.next});SCN[sc].init(undefined,(w.rd||0)+1);later(.3,()=>say(msg2))})};
/* 圖還沒來就先等；一直不來就離開，不要卡在空的地方 */
const boothWait=(w,sc)=>{if(allPic(SCN[sc].pics()))return false;if(w.t>9&&!w.gone){w.gone=1;w.next!==undefined?go('map',{auto:w.next}):go('park')}return true};
/* 現在放在螢幕上的每一根手指（引擎一次只看一根，捏的時候要看兩根） */
const FGT=new Map();cv.addEventListener('pointerdown',e=>FGT.set(e.pointerId,{x:e.clientX,y:evY(e),x0:e.clientX,y0:evY(e)}));cv.addEventListener('pointermove',e=>{const p=FGT.get(e.pointerId);if(p){p.x=e.clientX;p.y=evY(e)}});for(const n of['pointerup','pointercancel','lostpointercapture'])cv.addEventListener(n,e=>FGT.delete(e.pointerId));
const heartUp=(x,y,s)=>{for(let i=0;i<3;i++)puff(x+(i-1)*22*s,y-i*8*s,1,['#ff7d95','#ff9fb5'],{v:70,a:-PI/2,sp:.7,g:-40,k:'heart',s:11,l:1})};

/* ---------- 冰淇淋雨：手指左右拖，小羽頂著桶子去接 ---------- */
const RAINF=['berry','mango','matcha','grape','milk','choco','lemon','blue','peach','kiwi'],
 /* 桶子裡第幾球放哪裡（桶寬的比例） */RSL=[[-.36,.02],[.36,.02],[0,.05],[-.18,-.25],[.18,-.25],[-.47,-.22],[.47,-.22],[0,-.50],[-.29,-.49],[.29,-.49]];
SCN.rain={song:'john',lim:()=>D&&D.n>1?5:1.5,pics:()=>['bktb','bktf','gcld','wcld','scp1'],
 geo(){const s=wS(),z=s*(port?.98:.80),gy=H*(port?.885:.945);return{s,z,gy,k:140*z,hz:H*(port?.72:.80),top:H*(port?.150:.145)+SAT*.6,rim:gy-(214+115)*z,x0:port?.20:.255}},
 init(next,rd=0){D={next,rd,t:0,n:0,ms:0,x:.5,tx:.5,vx:0,c:{x:.5,tx:.5,a:0,go:0},b:[],got:[],nt:1.2,ft:3.3,iv:1.9,f0:Math.floor(rnd()*10),sq:0,e:[-9,-9],an:pals(2).slice(1),q:0};if(!rd)later(.6,()=>say('冰淇淋下雨囉！用桶子接起來！'));later(rd?.2:3.6,()=>nen('rainw'))},
 max:()=>D.next!==undefined?7:10,
 anX:i=>i?.905:.095,
 upd(dt){const w=D,G=this.geo();w.t+=dt;if(boothWait(w,'rain'))return;const x0=w.x,W1=W/G.s;
  /* 沒有人玩的時候，小羽自己去接，示範給小孩看 */if(idle>8&&!w.fin){const b=w.b.filter(b=>b.st==='fall').sort((a,b)=>b.u-a.u)[0];if(b)w.tx=b.x}
  if(ptr.down&&!w.fin)w.tx=cl(ptr.x/W,.15,.85);const d=w.tx-w.x,mv=900/W1*dt;w.x+=cl(d*(1-Math.exp(-11*dt)),-mv,mv);w.vx=mix(w.vx,(w.x-x0)*W1/max(dt,.001),.25);
  /* 雲先走到要下的地方，再噗一聲掉一球：看得出來等一下會掉在哪裡 */const c=w.c;c.x+=cl(c.tx-c.x,-dt*.55,dt*.55);c.a=max(0,c.a-dt*2.2);
  const fall=w.b.filter(b=>b.st==='fall').length;if(!w.fin&&!c.go&&w.t>w.nt&&fall<(w.n<3?1:w.n<6?2:3)){const r=min(.40,.05+.055*w.n);c.tx=cl(w.n+w.ms<2?w.x+(rnd()-.5)*.06:w.x+(rnd()<.5?-1:1)*(r*.35+rnd()*r*.65),G.x0,.84);c.go=1}
  if(c.go&&abs(c.x-c.tx)<.004){c.go=0;c.a=1;w.nt=w.t+w.iv;w.b.push({f:RAINF[(w.f0+w.sq++)%RAINF.length],x:c.x,u:0,st:'fall',t:0,r:0});S.pop()}
  const bx=w.x*W;for(const b of w.b){b.t+=dt;if(b.st==='fall'){b.u+=dt/w.ft;b.r=sin(b.t*3)*.12;/* 快到了會往桶子靠一點點 */const dx=bx-b.x*W;if(b.u>.4&&abs(dx)<240*G.s)b.x+=cl(dx,-1,1)*min(abs(dx),dt*(190-9*w.n)*G.s)/W;
    if(b.u>=1){if(abs(b.x*W-bx)<.64*G.k+58*G.s){b.st='in';this.catch1(b)}else{b.st='miss'}}}
   else if(b.st==='miss'){b.u+=dt/w.ft*1.15;if(this.yOf(b,G)>=G.gy-34*G.s){b.st='roll';b.t=0;b.d=b.x>.5?1:0;S.plop();w.ms++;w.ft=min(4.6,w.ft+.35);w.iv=min(2.6,w.iv+.2);if(!w.m1){w.m1=1;say('掉下去的，動物會吃掉喔！')}}}
   else if(b.st==='roll'){const X=this.anX(b.d),v=dt*.42;b.x+=cl(X-b.x,-v,v);b.r+=(b.d?1:-1)*dt*7;if(abs(X-b.x)<.03)this.eat(b,b.d)}
   else if(b.st==='fly'){b.u+=dt*2.1;if(b.u>=1)this.eat(b,b.d)}}
  w.b=w.b.filter(b=>!['in','gone'].includes(b.st));
  if(!w.fin&&w.n>=this.max()){w.fin=w.t;S.yay();party(bx,G.rim-40*G.s,26);say('哇，滿滿一桶冰淇淋！大家一起吃！')}
  /* 接滿了：一球一球飛去給大家 */if(w.fin&&w.t-w.fin>2.0&&w.got.length&&w.t>w.q){w.q=w.t+.30;const g=w.got.pop(),i=w.got.length,p=RSL[i%10];w.b.push({f:g.f,st:'fly',u:0,t:0,r:0,d:i%2,x:w.x,sx:bx+p[0]*.98*G.k,sy:G.rim+p[1]*G.k});S.note(i)}
  if(w.fin&&!w.got.length&&!w.b.length&&w.t-w.fin>3){giggle();boothEnd(w,'rain','好好玩喔！再一次！','再接一桶吧！',2.6)}},
 yOf(b,G){const u=b.u;return u<=1?mix(G.top+40*G.s,G.rim,u*.5+u*u*.5):G.rim+(u-1)*1.5*(G.rim-G.top)},
 catch1(b){const w=D,G=this.geo();w.n++;w.got.push({f:b.f,t:w.t});w.hit=w.t;S.note(w.n-1);S.plop();en(b.f);party(b.x*W,G.rim,8);w.ft=max(2.3,w.ft-.10);w.iv=max(1.2,w.iv-.08);if(w.n===5&&this.max()>7)later(1,()=>{if(D===w&&!w.fin)say('接到好多喔！再接再接！')})},
 eat(b,i){const w=D,G=this.geo();b.st='gone';w.e[i]=w.t;S.bite();cluck(w.an[i],.35);puff(this.anX(i)*W,G.gy-90*G.s,7,[FL[b.f].c,'#fff'],{v:150,s:6,l:.6})},
 down(){const w=D,G=this.geo();if(w.out)return;let i=-1;for(const j of[0,1])if(Math.hypot(ptr.x-this.anX(j)*W,ptr.y-(G.gy-80*G.s))<74*G.s&&abs(w.x-this.anX(j))>.12)i=j;if(i>=0){w.e[i]=w.t-.4;palEn(w.an[i])}},
 hint(P){const w=D,G=this.geo();if(w.fin||ptr.down)return null;const x=w.x*W,y=G.gy-86*G.z,r=min(150*G.s,W*.2);return P(x,y,q=>[x+sin(q*PI*2)*r,y])},
 draw(){const w=D,G=this.geo(),s=G.s;scenery('garden',420,G.hz,s);if(!allPic(this.pics()))return;const bx=w.x*W,mvg=min(1,abs(w.vx)/260);
  w.an.forEach((k,i)=>{const a=w.t-w.e[i],o=w.fin&&w.t-w.fin<9||w.out;animal(k,this.anX(i)*W,G.gy+(i?4:0)*s,s*(port?.78:.92),{happy:a>.3&&a<1.8||o,mouth:a<.3?.9:w.b.some(b=>b.d===i&&(b.st==='roll'||b.st==='fly'))?.7:0,hop:o?.8:a<1.4?.5:0,look:[cl(w.x*2-1-(i?1:-1))*.4,-.2]})});
  for(const b of w.b)if(b.st==='roll')at(b.x*W,G.gy-34*s-abs(sin(b.t*8))*16*s*max(0,1-b.t),s*.78,()=>ball(b.f),b.r);
  const drop=b=>{const x=b.x*W,y=this.yOf(b,G);g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=6*s;g.lineCap='round';if(b.u>.12)for(const q of[-18,0,18]){g.beginPath();g.moveTo(x+q*s,y-(q?50:57)*s);g.lineTo(x+q*s,y-(q?70:86)*s);g.stroke()}at(x,y,s*.86*min(1,.4+b.t*3),()=>ball(b.f),b.r)};/* 沒接到的從小羽後面掉下去 */for(const b of w.b)if(b.st==='miss')drop(b);
  const c=w.c;cloudS(c.x*W,G.top+sin(w.t*1.6)*5*s,s*(.92+c.a*.10),1,{pf:0});
  const J=w.fin&&w.t-w.fin<2?abs(sin((w.t-w.fin)*7))*22*s:w.out?abs(sin(w.t*7))*18*s:0,bob=abs(sin(w.t*13))*7*s*mvg,sq=w.t-(w.hit||-9)<.3?sin((w.t-w.hit)/.3*PI)*.07:0;
  at(bx,G.gy-J-bob,1,()=>{zoey(0,0,G.z,{cheer:true,happy:true});const y=-(214-sq*60)*G.z,k=G.k;at(0,y,1,()=>{g.scale(1+sq,1-sq);pic3('bktb',0,0,k);const L=w.got.map((q,i)=>[q,RSL[i%10],i]).sort((a,b)=>a[1][1]-b[1][1]);for(const[q,p]of L){const a=min(1,(w.t-q.t)*5);at(p[0]*k*.98,(-.80+p[1])*k-(1-a)*30*s,k/140*.80*(.6+.4*back(a)),()=>ball(q.f))}pic3('bktf',0,0,k)})},cl(w.vx/2600,-.10,.10));
  for(const b of w.b){if(b.st==='fall')drop(b);
   else if(b.st==='fly'){const e=b.u,X=this.anX(b.d)*W;at(mix(b.sx,X,e),mix(b.sy,G.gy-118*s,e)-sin(e*PI)*110*s,s*mix(.95,.6,e),()=>ball(b.f),e*4*(b.d?1:-1))}}}};

/* ---------- 地鼠躲貓貓：冒出來就點，點到請牠吃冰淇淋 ---------- */
SCN.mole={song:'weasel',lim:()=>D&&D.n>2?6:1.3,pics:()=>['molb','molf'],
 /* 洞的位置（比例）和大小 */holes:()=>port?[[.28,.375,.93],[.75,.415,.95],[.50,.570,1.05],[.255,.745,1.13],[.755,.800,1.17]]:[[.195,.520,1],[.50,.475,.96],[.805,.520,1],[.340,.850,1.22],[.665,.850,1.22]],
 geo(i){const s=wS(),h=this.holes()[i],r=h[2]*s*(port?.98:1);return{s,x:W*h[0],y:H*h[1],k:100*r,z:r*1.12}},
 max:()=>D.next!==undefined?9:16,
 who(){const w=D,u=w.h.map(h=>h.k);let k=w.sq%3===0?'mole':w.c[w.sq%w.c.length];if(u.includes(k))k=w.c.find(q=>!u.includes(q))||k;w.sq++;return k},
 init(next,rd=0){const c=pals(7);D={next,rd,t:0,n:0,ms:0,sq:0,rt:2.3,nt:1.3,last:-1,h:[0,1,2,3,4].map(()=>({k:null,u:0,st:'',t:0})),c:[...c.slice(1),'zoey'],dg:[]};if(!rd)later(.6,()=>say('地鼠躲貓貓！冒出來，就請牠吃冰淇淋！'))},
 pos(i){const G=this.geo(i),h=D.h[i];return[G.x,G.y+mix(236,34,back(cl(h.u)))*G.z,G]},
 pop(i,k,hold){const w=D,h=w.h[i];Object.assign(h,{k,u:0,st:'up',t:0,hold,ic:0});w.last=i;S.pop();if(w.t-(w.pk||-9)>5&&!w.fin){w.pk=w.t;nen('peekw',null,3)}},
 upd(dt){const w=D;w.t+=dt;if(boothWait(w,'mole'))return;const A=w.h.filter(h=>h.st==='up'||h.st==='stay').length,m=w.fin?0:max(1,(w.n<3?1:w.n<8?2:3)-(w.ms>1?1:0));
  if(!w.fin&&w.n<this.max()&&A<m&&w.t>w.nt){let i;if(w.ag&&!w.h[w.ag.i].k){i=w.ag.i;this.pop(i,w.ag.k,w.ag.hold);w.ag=null}else{const E=w.h.map((h,i)=>i).filter(i=>!w.h[i].k&&i!==w.last);if(E.length){i=E[Math.floor(rnd()*E.length)];this.pop(i,this.who(),cl(w.rt*2.4,2.6,7))}}w.nt=w.t+.7+rnd()*.7}
  for(const[i,h]of w.h.entries()){h.t+=dt;if(h.st==='up'){h.u=min(1,h.u+dt*3.4);if(h.u>=1){h.st='stay';h.t=0}}
   else if(h.st==='stay'){if(!w.fin&&h.t>h.hold){h.st='down';w.ms++;if(!w.ag)w.ag={i,k:h.k,hold:min(9,h.hold*1.5)}}}
   else if(h.st==='fed'){h.u=min(1,h.u+dt*3.4);h.ic=min(1,h.ic+dt*4);if(!w.fin&&h.t>2.1)h.st='down'}
   else if(h.st==='down'){h.u-=dt*3;if(h.u<=0){h.k=null;h.u=0;h.st='';h.t=0;w.nt=max(w.nt,w.t+.25)}}}
  /* 沒有人點：自己拿到冰，讓小孩看懂 */if(idle>10&&!w.fin){const i=w.h.findIndex(h=>h.st==='stay'&&h.t>1);if(i>=0){this.feed(i);idle=6}}
  if(!w.fin&&w.n>=this.max()&&!w.h.some(h=>h.st==='fed'&&h.t<1.5)){w.fin=w.t;w.h.forEach((h,i)=>{if(h.k&&h.st!=='down')return;h.k=null;h.u=0;h.st=''});const all=['mole',...w.c].filter(k=>!w.h.some(h=>h.k===k));w.h.forEach((h,i)=>{if(!h.k)later(.15*i,()=>{if(D===w){this.pop(i,all[i%all.length],99);w.h[i].st='fed'}});else{h.st='fed';h.ic=max(h.ic,.01)}});later(1.2,()=>{if(D===w)boothEnd(w,'mole','大家都吃到冰淇淋囉！','再玩一次躲貓貓！',4.4)})}
  for(const d of w.dg)d.t+=dt;w.dg=w.dg.filter(d=>d.t<.5)},
 feed(i){const w=D,h=w.h[i],G=this.geo(i);w.rt=mix(w.rt,h.st==='up'?.4:.3+h.t,.3);w.ms=max(0,w.ms-1);h.st='fed';h.t=0;w.n++;S.pop();S.note(w.n-1);heartUp(G.x,G.y-215*G.z,G.z);party(G.x+60*G.z,G.y-110*G.z,8);palEn(h.k);if(w.n===7&&this.max()>9)later(1.3,()=>{if(D===w&&!w.fin)say('好快喔！再來再來！')})},
 down(){const w=D;if(w.fin)return party(ptr.x,ptr.y,8);let b=-1,bd=1e9;for(const[i,h]of w.h.entries()){if(!h.k||!['up','stay'].includes(h.st)||h.u<.15)continue;const p=this.pos(i),d=Math.hypot(ptr.x-p[0],(ptr.y-(p[1]-120*p[2].z))*.85)/p[2].z;if(d<bd){bd=d;b=i}}
  if(b>=0&&bd<(w.h.filter(h=>h.k).length>1?170:230))return this.feed(b);
  /* 已經吃到的再點：再打一次招呼 */for(const[i,h]of w.h.entries())if(h.k&&h.st==='fed'){const p=this.pos(i);if(Math.hypot(ptr.x-p[0],ptr.y-(p[1]-120*p[2].z))<110*p[2].z)return heartUp(p[0],p[1]-240*p[2].z,p[2].z),S.wob()}
  let q=-1;w.h.forEach((h,i)=>{const G=this.geo(i);if(!h.k&&Math.hypot(ptr.x-G.x,(ptr.y-G.y)*1.6)<120*G.z)q=i});S.wob();if(q>=0){const G=this.geo(q);puff(G.x,G.y,8,['#b98559','#9a6840','#c6936a'],{v:190,a:-PI/2,sp:1.6,g:520,s:7,l:.6})}},
 hint(P){const w=D;if(w.fin)return null;const i=w.h.findIndex(h=>h.st==='stay');if(i<0)return null;const p=this.pos(i),z=p[2].z;return P(p[0]+34*z,p[1]-96*z)},
 draw(){const w=D,s=wS();scenery('garden',60,H*(port?.30:.42),s);if(!allPic(this.pics()))return;[0,1,2,3,4].sort((a,b)=>this.holes()[a][1]-this.holes()[b][1]).forEach(i=>{const G=this.geo(i),h=w.h[i],k=G.k,y=G.y;pic3('molb',G.x,y,k);
   if(h.k&&h.u>.01){const p=this.pos(i),z=G.z,f=h.st==='fed',i0=LEVELS.findIndex(l=>l.a===h.k);g.save();g.beginPath();g.rect(G.x-3*k,y-6*k,6*k,6*k+.02*k);g.ellipse(G.x,y,.80*k,.40*k,0,0,PI);g.clip();
     const wig=f?0:sin(h.t*5)*4*z;pal(h.k,G.x+wig,p[1],z,{happy:f,cheer:f,ask:h.k==='zoey'?0:!f,hop:f?(w.fin?.8:.5):0,mouth:f&&h.t<.5?.6:0,look:[0,.1]});
     if(f&&h.ic>0){const c=goalIcon(max(0,i0)),q=back(h.ic)*z*.50,hy=f?abs(sin(T*7+max(0,i0)))*18*(w.fin?.8:.5)*z:0;g.save();g.translate(G.x+(h.k==='zoey'?70:74)*z,p[1]-hy-(h.k==='zoey'?150:122)*z);g.rotate(.26);g.drawImage(c,-100*q,-138*q-46*z,200*q,290*q);g.restore()}g.restore()}
   pic3('molf',G.x,y,k)})}};

/* ---------- 小火車鋪鐵軌：拉著火車沿著點點走，後面就長出鐵軌 ---------- */
/* 形狀：x、y 都是 0–1（左到右、上到下）。圈圈和愛心另外算 */
const TRS={hill:[[0,.86],[.20,.86],[.5,.10],[.80,.86],[1,.86]],wave:[[0,.66],[.07,.60],[.24,.14],[.50,.86],[.76,.14],[.93,.60],[1,.66]],stair:[[0,.92],[.16,.92],[.28,.52],[.44,.52],[.56,.12],[.72,.12],[.86,.52],[1,.52]],dip:[[0,.12],[.18,.12],[.40,.80],[.60,.80],[.82,.12],[1,.12]]},
 TRSAY={hill:0,wave:'上上下下，像波浪一樣！',stair:'爬樓梯，一階一階！',dip:'往下溜，再爬上來！',loop:'繞一個大圈圈！',love:'畫一個大愛心！'},
 TRD=[['hill','wave','loop'],['stair','wave','love'],['dip','loop','love']];
/* （用變數選的句子寫在這裡，lines2.py 才找得到：say('上上下下，像波浪一樣！') say('爬樓梯，一階一階！') say('往下溜，再爬上來！') say('繞一個大圈圈！') say('畫一個大愛心！')） */
let TRP=null;
SCN.track={song:'farm',lim:()=>D&&D.stg?5:1.4,pics:()=>['loco','wag0','wag1','wag2','twhl','stargold'],
 geo(){const s=wS();return{s,k:s*(port?52:55),y0:H*(port?.27:.22),y1:H*(port?.70:.79),gd:H*(port?.84:.95),hz:H*(port?.60:.60)}},
 shape(){return TRD[D.rd%3][D.next!==undefined?D.stg+1:D.stg]},
 /* 把線切成一段一段一樣長的點；畫面大小或形狀變了才重算 */
 path(){const G=this.geo(),sh=this.shape(),key=W+'x'+H+sh;if(TRP&&TRP.key===key)return TRP;const X=x=>W*(.05+.90*x),/* 直拿時畫面窄，坡不要太陡 */Y=y=>mix(G.y0,G.y1,port&&TRS[sh]?.52+(y-.5)*.56:y),Q=[],add=(x,y)=>Q.push([x,y]);
  if(TRS[sh]){const P=TRS[sh].map(p=>[X(p[0]),Y(p[1])]);for(let i=0;i<=160;i++){const p=catP(P,i/160);add(p[0],p[1])}}
  else{const by=Y(.97),cx=W*.5,R=min(W*(port?.285:.17),(G.y1-G.y0)*(port?.45:.47)),e=26*G.s;for(let i=0;i<=30;i++)add(mix(X(0),cx-e,i/30),by);
   if(sh==='loop')for(let i=1;i<80;i++){const a=i/80*PI*2;add(cx+sin(a)*R+mix(-e,e,i/80),by-R+cos(a)*R)}
   else for(let i=1;i<100;i++){const t=PI-i/100*PI*2,q=sin(t),u=R/14.6;add(cx+16*q*q*q*u+mix(-e,e,i/100),by-17*u-(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t))*u)}
   for(let i=0;i<=30;i++)add(mix(cx+e,X(1),i/30),by)}
  /* 兩頭一直伸到畫面外面 */Q.unshift([-W*.42,Q[0][1]]);Q.push([W*1.5,Q[Q.length-1][1]]);
  const P=[],ds=5*G.s;let c=0,a=Q[0];P.push(a);for(let i=1;i<Q.length;i++){const b=Q[i];let d=Math.hypot(b[0]-a[0],b[1]-a[1]);while(c+d>=ds){const t=(ds-c)/d;a=[mix(a[0],b[0],t),mix(a[1],b[1],t)];P.push(a);d=Math.hypot(b[0]-a[0],b[1]-a[1]);c=0}c+=d;a=b}
  const n=P.length;let i0=P.findIndex(p=>p[0]>W*(port?.17:.13)),i1=n-1;while(i1>0&&P[i1][0]>W*(port?.86:.90))i1--;
  /* 柱子：下面沒有別的鐵軌擋著的地方才立 */const T0=[];for(let i=Math.floor(90/5);i<n;i+=Math.round(205/5)){const p=P[i];if(p[0]>-40&&p[0]<W+40&&!P.some((q,j)=>abs(j-i)>14&&abs(q[0]-p[0])<16*G.s&&q[1]>p[1]+24*G.s))T0.push(i)}
  return TRP={key,P,ds,n,i0,i1,T:T0}},
 pt(R,i){const j=cl(i,0,R.n-1.001),a=Math.floor(j),f=j-a,p=R.P[a],q=R.P[a+1];return[mix(p[0],q[0],f),mix(p[1],q[1],f)]},
 ang(R,i,h){const a=this.pt(R,i-h),b=this.pt(R,i+h);return Math.atan2(b[1]-a[1],b[0]-a[0])},
 init(next,rd=0){D={next,rd,t:0,stg:0,st:'draw',u:0,tu:0,au:0,a:0,run:0,k:pals(3),sm:[],nt:-1};TRP=null;if(!rd)later(.6,()=>say('拉著小火車，沿著點點走！'));else this.tell();later(rd?.2:3.4,()=>nen('trainw'))},
 tell(){const q=TRSAY[this.shape()];if(q)later(.5,()=>say(q))},
 stages:()=>D.next!==undefined?2:3,
 /* 手指附近、火車前面一小段裡，離手指最近的那一點 */
 grab(){const w=D,R=this.path(),s=wS(),i=mix(R.i0,R.i1,w.u),A=Math.round(175/5);let b=-1,bd=1e9;for(let j=max(0,Math.floor(i)-8);j<=min(R.i1,i+A);j++){const p=R.P[j],d=Math.hypot(p[0]-ptr.x,p[1]-ptr.y)+max(0,j-i)*.35*s;if(d<bd){bd=d;b=j}}return bd<150*s?(b-R.i0)/(R.i1-R.i0):-1},
 down(){const w=D;w.g0=w.u;if(w.st==='run'){choo2();return}if(w.st!=='draw')return;const q=this.grab();if(q>=0)w.tu=max(w.tu,q)},
 move(){const w=D;if(w.st!=='draw')return;const q=this.grab();if(q>=0)w.tu=max(w.tu,q)},
 up(){const w=D;if(w.st!=='draw')return;/* 只是點一下，或拉不動：火車自己往前走一段 */if(max(w.u,w.tu)-(w.g0||0)<.05)w.au=min(1,max(w.u,w.tu)+.17)},
 upd(dt){const w=D;w.t+=dt;w.a+=dt;if(boothWait(w,'track'))return;const G=this.geo(),R=this.path(),L=(R.i1-R.i0)*R.ds/G.s;
  if(w.st==='draw'){if(idle>7.5&&w.a>2){w.au=min(1,w.u+.14);idle=5.6}/* 快到星星了：最後一小段自己開過去 */if(w.u>.90)w.au=1;if(w.au>w.tu)w.tu=min(w.au,w.tu+dt*430/L);const o=w.u,v=(w.tu-w.u)*(1-Math.exp(-14*dt)),m=dt*1150/L;w.u+=cl(v,0,m);w.sp=mix(w.sp||0,(w.u-o)*L/max(dt,.001),.2);
   /* 每走一小段，一個音 */const q=Math.floor(w.u*8);if(q>w.nt){if(w.nt>=0)S.note(q-1);w.nt=q}if(w.u-o>0&&w.t-(w.ck||0)>.16){w.ck=w.t;hiss(.05,900+rnd()*200,.10)}
   if(w.u>.996){w.st='done';w.a=0;w.u=1;const p=this.pt(R,R.i1);S.yay();party(p[0],p[1]-60*G.s,26);say(w.stg===0?'鐵軌鋪好囉！出發！':'好棒喔！出發！')}}
  else if(w.st==='done'){if(w.a>1.5){w.st='run';w.a=0;w.run=-1;w.sp=500;choo2()}}
  else if(w.st==='run'){/* 先開出去，再從左邊衝進來，繞完整條 */w.sp=min(1250,w.sp+dt*900);if(w.run<0){w.ex=(w.ex||0)+dt*w.sp;if(w.ex>W/G.s*.5+300){w.run=0;w.ex=0;nen('wheew',null,1)}}else{w.run+=dt*w.sp;if(w.run*G.s>R.n*R.ds+150*G.s){w.stg++;w.run=0;if(w.stg>=this.stages()){w.st='end';w.a=0;w.stg--;w.sp=900;boothEnd(w,'track','火車開得好快喔！好厲害！','再鋪一條新的鐵軌！',3.6)}else{Object.assign(w,{st:'draw',u:0,tu:0,au:0,nt:-1,a:0});TRP=null;this.tell()}}}}
  else if(w.st==='end'){w.run+=dt*w.sp;if(w.run*G.s>R.n*R.ds+150*G.s)w.run=0}
  for(const q of w.sm)q.a+=dt;w.sm=w.sm.filter(q=>q.a<1.5);if(w.sp>60&&w.t-(w.st2||0)>.16&&w.lx!==undefined){w.st2=w.t;w.sm.push({x:w.lx,y:w.ly,a:0})}if(w.st==='draw')w.sp*=Math.exp(-3*dt)},
 hint(P){const w=D;if(w.st!=='draw'||ptr.down)return null;const R=this.path(),i=mix(R.i0,R.i1,w.u),n=min(R.i1-i,Math.round(330/5));if(n<8)return null;const a=this.pt(R,i);return P(a[0],a[1]-20*wS(),q=>{const p=this.pt(R,i+n*q);return[p[0],p[1]-20*wS()*(1-q)]})},
 /* 一節車：輪子壓在線上，跟著線轉 */
 car(R,i,n,k,who,o){const s=wS();if(i<2||i>R.n-3)return;const p=this.pt(R,i),a=this.ang(R,i,(n==='loco'?70:48)/5);at(p[0],p[1],1,()=>{g.translate(0,-12*s);const wh=(x,r)=>at(x,-r*.36*k*1.0,1,()=>pic3('twhl',0,0,k*r),i*R.ds/(.36*r*k));
   if(n==='loco'){zoey(-.72*k,-.66*k,k/100*.56,{cheer:o.fast,happy:1});pic3('loco',0,0,k);for(const u of[-.80,-.02,.76])wh(u*k,1)}
   else{pal(who,0,-.86*k,k/100*.66,{happy:o.fast||o.happy,hop:0,mouth:o.fast?.7:0});pic3(n,0,0,k);for(const u of[-.48,.48])wh(u*k,.72)}},a);if(n==='loco'){const c=cos(a),q=sin(a),X=.86*k,Y=-2.12*k-12*s;D.lx=p[0]+X*c-Y*q;D.ly=p[1]+X*q+Y*c}},
 draw(){const w=D,G=this.geo(),s=G.s,k=G.k;scenery('garden',760,G.hz,s);if(!allPic(this.pics()))return;const R=this.path(),P=R.P,full=w.st!=='draw',fr=1.35*k/R.ds,iu=mix(R.i0,R.i1,w.u),L=full?R.n-1:min(R.n-1,Math.floor(iu+fr)),ln2=(o,c,z,a=0,b=L)=>{g.beginPath();for(let i=a;i<=b;i+=2){const p=P[i];let x=p[0],y=p[1];if(o){const q=P[min(R.n-1,i+2)],r=P[max(0,i-2)],d=Math.hypot(q[0]-r[0],q[1]-r[1])||1;x+=-(q[1]-r[1])/d*o;y+=(q[0]-r[0])/d*o}i===a?g.moveTo(x,y):g.lineTo(x,y)}g.strokeStyle=c;g.lineWidth=z*s;g.stroke()};
  const X0=P.findIndex(p=>p[0]>-60);
  /* 柱子 */for(const i of R.T){if(i>L)continue;const p=P[i],e=full?1:back(cl((L-i)*R.ds/(90*s))),y1=G.gd-(i%3)*6*s,y0=p[1]+8*s,h=(y1-y0)*e;if(h<6)continue;g.fillStyle='rgba(80,60,50,.14)';el(p[0]+8*s,y1,20*s,6*s);g.fill();const q=g.createLinearGradient(p[0]-8*s,0,p[0]+8*s,0);q.addColorStop(0,'#fffaf0');q.addColorStop(.55,'#ffeedb');q.addColorStop(1,'#e2bfa2');g.fillStyle=q;g.beginPath();g.roundRect(p[0]-7*s,y1-h,14*s,h,6*s);g.fill()}
  /* 還沒走的：一顆一顆的點點，光往前跑 */if(!full){g.lineCap='round';g.lineJoin='round';ln2(0,'rgba(255,255,255,.34)',40,L,min(R.n-1,R.i1+4));const st=Math.round(38*s/R.ds);for(let j=0,i=L+st;i<=R.i1+4;i+=st,j++){const p=P[i],f=max(0,sin(T*5.2-j*.55)),r=(9.6+f*4)*s;g.fillStyle='rgba(70,90,60,.20)';el(p[0]+1.5*s,p[1]+3*s,r*1.1,r*1.1);g.fill();g.fillStyle=f>.6?'#fff3b8':'#ffffff';el(p[0],p[1],r,r);g.fill()}
   const p=P[R.i1];at(p[0],p[1]-34*s-abs(sin(T*3))*10*s,1,()=>pic3('stargold',0,0,72*s),sin(T*2)*.12)}
  /* 木頭鐵軌 */g.lineCap='butt';g.lineJoin='round';g.save();g.translate(0,7*s);ln2(0,'rgba(90,50,30,.20)',42,X0);g.restore();ln2(0,'#b67a48',38,X0);ln2(0,'#e9c08c',32,X0);g.save();g.translate(0,-2*s);ln2(0,'#f7dcb0',25,X0);g.restore();ln2(-8*s,'#c1905c',4.2,X0);ln2(8*s,'#c1905c',4.2,X0);if(!full){const p=P[L];g.fillStyle='#e9c08c';el(p[0],p[1],16*s,16*s);g.fill()}
  /* 煙 */for(const q of w.sm){const u=q.a/1.5,r=(9+u*20)*s;g.globalAlpha=(1-u)*.75;g.fillStyle='#ffffff';el(q.x-q.a*30*s,q.y-q.a*52*s,r,r);g.fill();g.globalAlpha=1}
  const fast=w.st==='run'&&w.run>=0||w.st==='end',i=w.st==='run'||w.st==='end'?w.run<0?iu+(w.ex||0)*s/R.ds:w.run*s/R.ds-60:iu,o={fast,happy:full};/* 圓圈裡擠不下那麼多節，少拉一節 */for(const[n,d,q]of[['wag'+(w.stg+1)%3,(2.42+1.98)*k,w.k[2]],['wag'+w.stg%3,2.42*k,w.k[1]]].slice(['loop','love'].includes(this.shape())?1:0))this.car(R,i-d/R.ds,n,k,q,o);this.car(R,i,'loco',k,'zoey',o)}};
/* 嘟嘟（跟去下一座島的火車同一種聲音） */
function choo2(){const w=D;if(w.t-(w.ch||-9)<.8)return;w.ch=w.t;const n=ac?ac.currentTime:0;for(const[t,d]of[[0,.20],[.28,.48]])for(const f of[466,587,740])tone(f,d,.08,'triangle',f*.985,n+t);nen('choow',null,2)}

/* ---------- 毛毛蟲捏捏走：兩指一捏身體拱起來，一放就往前 ---------- */
/* 身體用「公尺」算，一公尺 k 點。c：0 伸直、1 縮起來。縮的時候頭不動、尾巴跟上；伸的時候尾巴不動、頭往前 */
const WMX=3.0,WMN=1.25,WF=['berry','mango','grape','milk','matcha','blue'];
SCN.worm={song:'mary',lim:()=>D&&D.ate?5:1.4,pics:()=>['cat0','cat1','cath','twig','cocn','scp1'],
 geo(){const s=wS(),k=s*(port?82:98);return{s,k,by:H*(port?.60:.70),hz:H*(port?.80:.93),v:W/k}},
 gap:()=>port?2.9:4.6,
 init(next,rd=0){const n=next!==undefined?2:4;D={next,rd,t:0,c:0,tc:0,dir:1,xh:3.2,xt:.2,cam:0,ate:0,st:'go',au:0,ph:0,f:Array(n).fill(0).map((_,i)=>WF[(i+rd*n)%6]),fx:[],mo:0,fl:0,k:0,tp:0,wt:0,a:0};D.fx=D.f.map((_,i)=>3.2+(i+1)*this.gap()+.62);D.cam=this.cam();if(!rd)later(.6,()=>say('毛毛蟲想吃冰淇淋！兩根手指頭，捏一捏！'));later(rd?.2:4.4,()=>nen('caterw'))},
 cam(){const v=this.geo().v;return D.xh-v*(port?.47:.40)},
 /* 縮放一點點：dc>0 縮、dc<0 伸 */
 pump(dc){const w=D,c0=w.c;w.c=cl(w.c+dc);const d=mix(WMX,WMN,w.c);if(w.c>c0)w.xt=w.xh-d;else if(w.c<c0){w.xh=w.xt+d;const q=Math.floor(w.c*4);if(q!==w.lq){w.lq=q;hiss(.05,700+q*120,.07)}}if(w.c>=.98&&c0<.98){S.wob();w.pn=(w.pn||0)+1;if(w.pn===1)nen('pinchw',null,1)}if(w.c<=.02&&c0>.02)S.note(w.k++)},
 two(){return FGT.size>=2?[...FGT.values()].slice(0,2):null},
 upd(dt){const w=D,G=this.geo();w.t+=dt;w.a+=dt;if(boothWait(w,'worm'))return;if(w.ch!==undefined)w.ch+=dt;
  if(w.st==='go'){const q=this.two(),R=112*G.s;
   if(q){const d=Math.hypot(q[0].x-q[1].x,q[0].y-q[1].y);if(w.pd!==undefined){const e=w.pd-d;if(abs(e)<160*G.s&&abs(e)>.2){this.pump(e/R);w.gn=(w.gn||0)+abs(e)/R;idle=0;w.rl=0;w.dir=e>0?1:-1;if(abs(e)>1)w.au=0}}w.pd=d}else w.pd=undefined;
   /* 點一下：自己縮一次再伸一次 */if(w.au>0&&!q){if(w.ad===undefined)w.ad=w.c<.9?1:-1;const v=dt*(w.ad>0?2.9:2.5);if(w.ad>0){this.pump(v);if(w.c>=1)w.ad=-1}else{this.pump(-v);if(w.c<=0){w.au--;w.ad=undefined}}}
   else{w.ad=undefined;/* 手放開還縮著：慢慢伸直，往前一步 */if(!ptr.down&&!q&&w.c>0){w.rl=(w.rl||0)+dt;if(w.rl>.35)this.pump(-dt*2.2)}else w.rl=0}
   if(idle>7&&!w.au&&w.c<=0){w.au=1;idle=4.6}
   /* 看到冰淇淋嘴巴張開，碰到就吃掉 */const i=w.ate,fx=w.fx[i];w.mo=mix(w.mo,fx-w.xh<1.7?.75:0,1-Math.exp(-8*dt));if(w.xh>=fx-.86){w.ate++;w.ch=0;w.eat=w.f[i];S.bite();later(.3,()=>S.bite());en(w.f[i]);const p=this.sp(fx,.35);party(p[0],p[1],14);puff(p[0],p[1],10,[FL[w.f[i]].c,'#fff'],{v:190,s:8,l:.7});if(w.ate===1&&w.f.length>2)later(1.4,()=>{if(D===w)nen('munchw')});if(w.ate>=w.f.length){w.st='full';w.a=0;w.au=0;say('吃飽飽，蓋被被睡覺囉。')}}
   if(w.t>16&&!w.pn&&!w.h2){w.h2=1;say('捏起來，再放開，往前爬！')}}
  else if(w.st==='full'){if(w.c>0)this.pump(-dt*2);if(w.a>2.2){w.st='bag';w.a=0;w.bx=w.xh-1.0;S.pop();hiss(.4,800,.12);const p=this.sp(w.bx,.7);puff(p[0],p[1],26,['#bfeedd','#fff8ea','#ffffff','#d6f2a8'],{v:330,g:120,s:11,l:.9});nen('sleepyw')}}
  else if(w.st==='bag'){if(w.a>2.6&&!w.ask){w.ask=1;say('點一點，叫毛毛蟲起床！')}if(w.a>11&&w.t-(w.wt||0)>1.4)this.wake();if(w.wk>=3&&w.t-w.wt>.45){w.st='fly';w.a=0;S.yay();const p=this.sp(w.bx,.8);party(p[0],p[1],40);puff(p[0],p[1],26,['#bfeedd','#fff8ea','#c4a5f7','#8fd0f2'],{v:420,g:160,s:11,l:1});en('butter');later(1.2,()=>{if(D===w)boothEnd(w,'worm','變成蝴蝶囉！好漂亮喔！','又有一隻毛毛蟲肚子餓囉！',5.4)})}}
  const cx=w.st==='go'||w.st==='full'?this.cam():w.bx-G.v*.5;w.cam=mix(w.cam,cx,1-Math.exp(-2.6*dt))},
 wake(){const w=D;w.wk=(w.wk||0)+1;w.wt=w.t;S.wob();tone([523,659,784][min(2,w.wk-1)],.25,.14,'triangle');const p=this.sp(w.bx,1.3);heartUp(p[0],p[1],this.geo().s)},
 /* 樹枝上的位置（公尺）→ 畫面 */sp(x,y){const G=this.geo();return[(x-D.cam)*G.k,G.by-y*G.k]},
 down(){const w=D;w.gn=0;if(w.st==='bag'&&w.a>.5&&!(w.wk>=3)){this.wake();return}if(w.st==='fly')return party(ptr.x,ptr.y,8)},
 /* 一根手指：往哪邊拖都會一縮一放 */
 move(dx,dy){const w=D;if(w.st!=='go'||FGT.size>=2||w.au>0)return;const d=Math.hypot(dx,dy)/(125*this.geo().s);if(d>.6||ptr.mv<14)return;w.gn=(w.gn||0)+d;this.pump(d*w.dir);if(w.c>=1)w.dir=-1;if(w.c<=0)w.dir=1},
 up(){const w=D;if(w.st!=='go')return;/* 只是點一下，或捏得太小：幫牠走完一步 */if((w.gn||0)<.32&&w.au<2)w.au++;w.gn=9},
 hint(P){const w=D,G=this.geo();if(w.st==='bag'&&w.a>2&&!(w.wk>=3)){const p=this.sp(w.bx,.75);return P(p[0]+20*G.s,p[1])}if(w.st!=='go'||w.au||ptr.down)return null;const a=this.sp(w.xh+.1,.45),b=this.sp(w.xt,.40),m=[(a[0]+b[0])/2,(a[1]+b[1])/2],r=(a[0]-b[0])/2+26*G.s,f=q=>mix(1,.42,sin(cl(q)*PI)**.8),h=P(m[0]+r,m[1],q=>[m[0]+r*f(q),m[1]]);h.two=q=>[m[0]-r*f(q),m[1]];return h},
 draw(){const w=D,G=this.geo(),s=G.s,k=G.k;scenery('garden',1100+w.cam*k*.55,G.hz,s);if(!allPic(this.pics()))return;
  /* 樹枝：同一張一直接下去 */{const L=10.4*k,x0=-(((w.cam*k)%L)+L)%L;for(let x=x0-L*.0;x<W+L*.5;x+=L)pic3('twig',x+L/2,G.by+.01*k,k)}
  w.f.forEach((f,i)=>{if(i<w.ate)return;const p=this.sp(w.fx[i],0);g.fillStyle='rgba(60,40,30,.20)';el(p[0],p[1]-2*s,44*s,9*s);g.fill();at(p[0],p[1]-38*s-(i===w.ate?abs(sin(T*3))*8*s:0),s*1.12,()=>ball(f))});
  if(w.st==='go'||w.st==='full')this.body(w,G);
  if(w.st==='bag'){const p=this.sp(w.bx,0),a=back(cl(w.a*3)),q=w.t-(w.wt||-9),j=q<.5?sin(q*40)*.09*(1-q*2):sin(w.t*1.6)*.02;at(p[0],p[1]+4*s,1,()=>{const b=sin(w.t*1.7)*.018;g.scale(a*(1-b),a*(1+b));pic3('cocn',0,0,k*1.12);const y=-.965*k*1.12;for(const e of[-1,1]){if(w.wk>=2)eyeT(e*13*s,y-4*s,8*s,false);else{g.beginPath();g.arc(e*13*s,y-5*s,7.5*s,.15*PI,.85*PI);g.lineCap='round';st('#4a3634',3.4*s)}cheekT(e*23*s,y+7*s,9*s)}g.beginPath();g.ellipse(0,y+10*s,3.6*s,(w.wk>=2?4.6:2.8)*s,0,0,7);g.fillStyle='#6b3a3a';g.fill()},j);
   if(!(w.wk>=1))for(let i=0;i<3;i++){const u=(w.t*.42+i/3)%1;g.save();g.globalAlpha=sin(u*PI)*.95;g.translate(p[0]+(58+u*46+sin(u*7)*8)*s,p[1]-(1.35*k+u*92*s));g.font='700 '+(22+u*22)*s+'px Huninn,sans-serif';g.fillStyle='#ffffff';g.strokeStyle='rgba(90,110,150,.55)';g.lineWidth=5*s;g.lineJoin='round';g.textAlign='center';g.strokeText('z',0,0);g.fillText('z',0,0);g.restore()}}
  if(w.st==='fly'){const p=this.sp(w.bx,.6),u=w.a,e=ez(min(1,u/1.4)),x=mix(p[0],W*.5,e)+sin(u*1.25)*W*.24*e,y=mix(p[1],H*.42,e)+cos(u*2.1)*H*.09*e,b=animal;at(x,y,1,()=>{const f=1+sin(u*13)*.10;g.scale(f,1);animal('butter',0,95*s,s*1.12,{happy:1,hop:0,air:1})},sin(u*1.25+.6)*.12);if(rnd()<.35)puff(x+(rnd()-.5)*70*s,y+20*s,1,['#fff6c8','#ffd8ec','#d8f0ff'],{v:40,g:60,k:'star',s:6,l:1})}},
 body(w,G){const s=G.s,k=G.k,n=9,d=w.xh-w.xt,h=1.62*sin(w.c*PI/2),fat=1+.055*w.ate,gp=w.ch<.9?1+sin(w.ch/.9*PI)*.10:1,pos=q=>[w.xt+d*q-.17*w.c*sin(q*PI*2),.395*fat+h*Math.pow(sin(q*PI),.82)];
  g.fillStyle='rgba(60,40,30,.16)';{const a=this.sp(w.xt,0),b=this.sp(w.xh,0);el((a[0]+b[0])/2,a[1]-1*s,(b[0]-a[0])/2+46*s,9*s);g.fill()}
  for(let i=0;i<n;i++){const q=i/(n-1),p=pos(q),a=pos(max(0,q-.04)),b=pos(min(1,q+.04)),t=-Math.atan2(b[1]-a[1],b[0]-a[0]),X=this.sp(p[0],p[1]),m=1-.16*(1-q)*(1-q)+(w.ch<1.2?max(0,1-abs(w.ch*9-(n-1-i)))*.16:0);at(X[0],X[1],1,()=>{g.scale(fat*m,fat*m*(1+sin(T*3+i*.7)*.012));pic3(i%2?'cat1':'cat0',0,0,k)},t)}
  const H1=this.sp(w.xh+.34,.64*fat+.06*sin(T*2.2)+w.c*.05),lk=w.mo>.3?.06:0;at(H1[0],H1[1],1,()=>{pic3('cath',0,0,k*fat*gp);const r=k*fat*gp,hp=w.ch<1.3||w.st==='full';for(const e of[-1,1]){eyeT((e*.215+.09)*r,-.045*r,.088*r,hp);cheekT((e*.36+.09)*r,.125*r,.135*r)}const mx=.09*r,my=.155*r;
    if(w.mo>.12&&!hp){g.beginPath();g.ellipse(mx,my+.05*r*w.mo,.10*r,.135*r*w.mo+.01*r,0,0,7);g.fillStyle='#a8453f';g.fill();g.beginPath();g.ellipse(mx,my+.05*r*w.mo+.07*r*w.mo,.062*r,.05*r*w.mo,0,0,7);g.fillStyle='#ff9a94';g.fill()}
    else if(w.ch<1.3){g.beginPath();g.ellipse(mx,my,(.055+.03*abs(sin(w.ch*14)))*r,(.03+.03*abs(sin(w.ch*14)))*r,0,0,7);g.fillStyle='#a8453f';g.fill()}
    else{g.beginPath();g.arc(mx,my-.045*r,.085*r,.18*PI,.82*PI);g.lineCap='round';st('#4a3634',.032*r)}},sin(T*1.8)*.03-lk)}};
/* 兩指的示範：第二隻手指鏡射過來，跟第一隻一起動 */
{const h0=hand;hand=function(dt){h0(dt);if(scene!=='worm'||hq<=0)return;const h=hint();if(!h||!h.two)return;const q=cl(hq),a=cl(hq*9)*cl((1.18-hq)*7),[x,y]=h.two(q),k=min(W,H)/560+.42;g.globalAlpha=a;for(let i=14;i>0;i--){const b=q-i*.02;if(b<0)continue;const p=h.two(b);el(p[0],p[1],(15-i*.75)*k*.8,(15-i*.75)*k*.8,'rgba(255,255,255,'+(.62-i*.036)+')')}g.save();g.translate(x,y);g.scale(-1,1);fingPic(0,0,k);g.restore();g.globalAlpha=1}}
for(const k of['rain','mole','track','worm'])for(const f of['init','draw','upd','down','move','up','hint'])if(SCN[k][f])SCN[k][f]=SCN[k][f].bind(SCN[k]);

/* ---------- 遊樂園的選單：第二頁、第三頁 ---------- */
const PARK2=['rain','mole','toss','track','worm','juice'],PARK2N=['冰淇淋雨','躲貓貓','丟球球','鋪鐵軌','毛毛蟲','打果汁'],PARK2C=['#f0698c','#8f6fd8','#f0a03c','#4a9fe0','#69b04a','#f2765e'],PARK2P=['st_rain','st_mole','st_toss','st_train','st_worm','st_juice'];
const park2Spots=()=>PARK2N.map((n,i)=>port?[W*(i%2?.735:.265),H*[.215,.525,.835][i>>1],min(W*.18,H*.117),n]:[W*[.235,.51,.785][i%3],H*(i<3?.315:.775),min(W*.125,H*.172),n]);
/* 第三頁：想做什麼就做什麼的遊戲。一個一個加上去，位置和大小跟著數量排 */
const PARK3=['paint','race','tune','block'],PARK3N=['畫畫','賽車','樂器','積木'],PARK3C=['#9a7fe0','#4f9fe6','#e8925a','#4fb487'],PARK3P=['st_paint','st_race','st_tune','st_block'],PARK3E=['paintw','racew','tunew','blockw'],
 P3AT={L:[[[.5,.53,1.62]],[[.31,.54,1.36],[.70,.54,1.36]],[[.245,.54,1.10],[.515,.54,1.10],[.785,.54,1.10]],[[.32,.315,1.06],[.69,.315,1.06],[.32,.775,1.06],[.69,.775,1.06]]],P:[[[.5,.50,1.62]],[[.5,.29,1.32],[.5,.72,1.32]],[[.55,.215,1.08],[.5,.515,1.08],[.5,.815,1.08]],[[.265,.225,1.06],[.735,.225,1.06],[.265,.60,1.06],[.735,.60,1.06]]]};
const park3Spots=()=>P3AT[port?'P':'L'][PARK3.length-1].map(([x,y,z],i)=>[W*x,H*y,(port?min(W*.18,H*.117):min(W*.125,H*.172))*z,PARK3N[i]]);
let PG2=0;
/* 翻頁的箭頭：左邊回上一頁，右邊去下一頁 */
const arrXY=(p,d=p?-1:1)=>{const r=max(50,min(W,H)*.074);return[d<0?r*1.18:W-r*1.18,H*(port?.370:.545),r,d]};
{const P=SCN.park,i0=P.init,d0=P.draw,u0=P.up,h0=P.hint,ok1=()=>allPic(needOf('park').p.filter(n=>!PARK2P.includes(n)&&!PARK3P.includes(n)&&n!=='arrw')),ok2=()=>allPic([...PARK2P,...PARK3P,'arrw']),LAST=2,arrs=p=>[...(p>0?[arrXY(p,-1)]:[]),...(p<LAST?[arrXY(p,1)]:[])];
 P.init=function(a){i0.call(this,a);D.pg=0;D.px=0;D.sw=0;D.wp=PG2};/* 回來的時候停在上次玩的那一頁（圖都到齊才翻） */
 const flip=p=>{const w=D;if(p<0||p>LAST||w.pg===p||w.sel!==undefined)return;w.pg=PG2=p;w.sw=0;S.pop();hiss(.3,900,.12);if(p&&!(w.tl||{})[p]){w.tl={...w.tl,[p]:1};say(p===2?'這裡有好多好玩的喔！':'這裡有新的遊戲喔！')}};
 P.upd=function(dt){const w=D;w.px=mix(w.px,w.pg,1-Math.exp(-7*dt));if(abs(w.px-w.pg)<.002)w.px=w.pg};
 const page2=function(dt){const w=D,s=wS();stands(park2Spots(),w.pg===1?w.sel:undefined,dt,PARK2P,PARK2C,(i,R,u,fy)=>{
   if(i===0){animal('cat',-R*.52,fy+R*.20,u*.32,{happy:1,hop:.8});zoey(R*.54,fy+R*.20,u*.36,{cheer:true,happy:true})}
   if(i===1){const y=abs(sin(T*1.6))*R*.12;g.save();g.beginPath();g.rect(-R*2,-R*3,R*4,R*3+fy+R*.06);g.clip();animal('mole',-R*.40,fy+R*.30-y,u*.36,{happy:sin(T*1.6)>.3,ask:1});animal('hare',R*.44,fy+R*.30-abs(cos(T*1.3))*R*.12,u*.32,{happy:1});g.restore()}
   if(i===2){zoey(-R*.62,fy+R*.26,u*.32,{cheer:true,happy:true});at(R*.10,fy-R*(.95+.35*abs(sin(T*2.2))),u*.26,()=>ball('berry'))}
   if(i===3)animal(LEVELS[1].a,R*.52,fy+R*.24,u*.32,{happy:1,hop:.8});
   if(i===4)animal('butter',-R*.10+sin(T*.9)*R*.42,fy-R*.86+sin(T*2.1)*R*.09,u*.26,{happy:1,air:1});
   if(i===5)animal('bear',-R*.66,fy+R*.27,u*.30,{happy:1,hop:.8})},[0,1,2,3,4,5])};
 const page3=function(dt){const w=D;stands(park3Spots(),w.pg===2?w.sel:undefined,dt,PARK3P,PARK3C,(i,R,u,fy)=>{
   if(PARK3[i]==='paint'){animal('cat',-R*.70,fy+R*.10,u*.28,{happy:1,hop:.7});zoey(R*.72,fy+R*.12,u*.32,{cheer:true,happy:true,...(ART.dress.length?{wear:{d:'mine',c:PX.o?PX.o.c:'flo',w:PX.o?PX.o.w:'star'}}:{})})}
   else if(PARK3[i]==='race'){animal('bear',-R*.72,fy+R*.10,u*.28,{happy:1,hop:.7});animal('hare',R*.74,fy+R*.12,u*.27,{happy:1,hop:.8})}
   else if(PARK3[i]==='tune'){animal('ele',-R*.76,fy+R*.10,u*.27,{happy:1,hop:.5});animal('cat',R*.76,fy+R*.12,u*.28,{happy:1,hop:.8,mouth:.6})}
   else if(PARK3[i]==='block'){animal('ele',-R*.78,fy+R*.10,u*.28,{happy:1,hop:.4});animal('sheep',R*.76,fy+R*.12,u*.27,{happy:1,hop:.7})}},PARK3.map((_,i)=>i))};
 const PGS=[null,{G:PARK2,E:['rainw','peekw','throww','trainw','caterw','juicew'],S:park2Spots,f:page2},{G:PARK3,E:PARK3E,S:park3Spots,f:page3}];
 P.draw=function(dt){const w=D;if(!ok1()||!ok2())return d0.call(this,dt);if(w.wp){w.pg=w.px=w.wp;w.wp=0}const s=wS(),a=Math.floor(w.px),q=w.px-a;if(w.px>.0005){/* 翻頁：風景慢慢跟著走，兩頁一起滑 */const y=port?H*.40:H*.52,s1=scenery;scenery('garden',60+w.px*420,y,s);scenery=()=>{};try{for(const i of[a,a+1]){const x=(i-w.px)*W;if(i>LAST||x>W-.5||x<.5-W)continue;at(x,0,1,()=>i?PGS[i].f.call(this,dt):d0.call(this,dt))}}finally{scenery=s1}}else d0.call(this,dt);
  if(w.sel===undefined)for(const[ax,ay,r,d]of arrs(w.pg)){const b=1+abs(sin(T*2.6))*.07,e=1-abs(w.px-w.pg);if(e>.4)at(ax+d*(sin(T*5.2)*.5+.5)*r*.10,ay,b*e,()=>{g.scale(d,1);pic3('arrw',0,0,r*1.72)})}};
 P.move=function(dx,dy){if(D.sel===undefined)D.sw=(D.sw||0)+dx};
 P.up=function(){const w=D;if(w.sel!==undefined)return;if(!ok1()||!ok2())return u0.call(this);const sw=w.sw||0,to=w.pg+(sw<0?1:-1);w.sw=0;
  if(abs(sw)>max(90,W*.12)&&Math.hypot(ptr.x-ptr.sx,ptr.y-ptr.sy)>max(80,W*.10)&&to>=0&&to<=LAST)return flip(to);
  /* 箭頭和攤位哪個近就算哪個 */let ar=null,ad=1e9;for(const q of arrs(w.pg)){const d=Math.hypot(ptr.x-q[0],ptr.y-q[1]);if(d<max(74,q[2]*1.35)&&d<ad){ad=d;ar=q}}if(ar)return flip(w.pg+ar[3]);if(!w.pg)return u0.call(this);
  const Q=PGS[w.pg],q=Q.S();let b=0,bd=1e9;q.forEach((c,i)=>{const d=Math.hypot(ptr.x-c[0],ptr.y-c[1])/c[2];if(d<bd){bd=d;b=i}});if(bd>1.5)return;w.sel=b;w.st=0;S.pop();party(q[b][0],q[b][1],16);nen(Q.E[b],'park');later(.8,()=>go(Q.G[b]))};
 P.hint=function(p){const w=D;if(w.sel!==undefined)return null;if(!ok1()||!ok2())return h0.call(this,p);const n=Math.floor(T/1.7);if(!w.pg){const[ax,ay,r]=arrXY(0);return n%4===2?p(ax-r*.1,ay+r*.2):h0.call(this,p)}const L=PGS[w.pg].S(),c=L[n%L.length];return p(c[0]+c[2]*.62,c[1]+c[2]*.1)}}
