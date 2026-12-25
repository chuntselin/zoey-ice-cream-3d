/* ========== 三輪玩法：一座島玩三輪，每一輪只多一個新點子 ==========
 第一輪「跟著做」：跟以前一樣，手指會示範
 第二輪「自己選」：動物舉起圖卡（口味＋一種配料），小羽從三個大的裡面挑一樣的。沒有選錯：別的給小羽嚐一口，再看一次圖卡
 第三輪起「招待大家」：兩三隻一起來，做好一份再分給大家，邊分邊數 one two three，然後一起吃
 輪數直接看 PX.rd（這座島完成過幾輪），沒有新的存檔欄位；步驟的順序和數目不變，做到一半的冰照樣接得回來 */
const roundOf=lv=>runOf(lv)?min(3,(PX.rd[isl(lv)]||0)+1):1;
/* 還沒錄音的句子先不念（alt：先用一句錄好的代替），錄好以後就會自己念。沒錄的記在 window.__todo */
const nsay=(t,alt)=>{if(VZH[t])return say(t);(window.__todo=window.__todo||{})[t]=1;if(alt)say(alt)};
const nen=(k,alt,gap)=>{if(VOICE[k])return en(k,gap);(window.__todo=window.__todo||{})['en:'+k]=1;if(alt)en(alt,gap)};
const giggle=()=>[880,1050,930,1110,990,1180].forEach((f,i)=>tone(f,.09,.1,'triangle',f*1.12,ac&&ac.currentTime+i*.1));
/* 手掌壓著不動、又有別的手指點下來：手掌不算 */
const palmOn=()=>PT.has(ptr.id)&&ptr.mv<20;
const TAU={}; /* 這次打開遊戲後，示範過的新動作 */

/* ---------- 第二輪：圖卡 ---------- */
const kindOf=k=>({pour:'jug',hot:'jug',wafer:'wafer',stack:'tub',petal:'fruit',...TOOLK,sauce:'sauce',shake:'shake',top:'fruit',scoop:'tub'})[k];
/* 一次要放好幾種的（圍巾帽子鼻子、三顆寶石）和丟給牠吃的，不用選 */
const NOPICK=new Set(['dress','gem','toss','cubes']),manyOf=s=>(s[2]||{stack:5}[s[0]]||0)>=4;
const ALIKE=[['berry','cherry','apple'],['mango','orangef','peach','caramel','cheese'],['blue','grape'],['milk','coco','coc','sugar','pcorn'],['lemon','honey','cheese'],['pist','pist2','matcha','kiwi'],['choco','nut','sesame','caramel'],['stickw','heartw']],alike=(a,b)=>ALIKE.some(g=>g.includes(a)&&g.includes(b));
const POOLK={jug:['berry','mango','blue','matcha','choco','milk','lemon'],shake:['rainbow','sesame','stars','sugar','pcorn'],wafer:['umb','flag','heartw']};
EXF.stars=EXF.stars||(()=>{star(25,'#ffd34d');st();star(13,'#fff0a8')});
EXF.sugar=EXF.sugar||(()=>{for(const[x,y]of[[-11,8],[12,9],[0,-9]]){rr(x-10,y-10,20,20,4,'#fff');st(INK,2.2);rr(x-6,y-6,6,6,2,'#dbe9f5')}});
/* 這一關圖卡上的口味和配料：F 選口味的步驟、G 選配料的步驟（-1 = 沒有） */
function orderOf(lv){const l=LEVELS[lv],C=l.steps.map((s,i)=>i).filter(i=>{const[k,o]=l.steps[i];return o&&o.length>1&&!NOPICK.has(k)&&kindOf(k)}),F=C.find(i=>l.steps[i][1].includes(l.fav)),rk={top:0,sauce:1,wafer:2,shake:3};
 const G=C.filter(i=>i!==F&&l.steps[i][0]in rk).sort((a,b)=>rk[l.steps[a][0]]-rk[l.steps[b][0]])[0],q=G===undefined?null:l.steps[G];
 return{F:F===undefined?-1:F,f:l.fav.endsWith('_w')?null:l.fav,G:G===undefined?-1:G,t:q&&(a=>a[Math.floor(sr(lv*3.7+1)*a.length)])(q[1].filter(x=>x!==l.fav)),tk:q&&kindOf(q[0])}}
/* 圖卡上那一份冰的樣子；一次只留一份，換關就把畫布還回去 */
const ORDG={lv:-1,p:null};
function ordGoal(lv,o){if(ORDG.lv===lv)return ORDG.p;if(ORDG.p)for(const c of[ORDG.p.D,ORDG.p.C])c.width=c.height=0;const l=LEVELS[lv];ORDG.lv=lv;return ORDG.p=goalOf({...l,steps:l.steps.map((s,i)=>{const x=i===o.F?o.f:i===o.G?o.t:null;return x&&!manyOf(s)?[s[0],[x,x,x],s[2]]:s})})}
function roundSetup(m){if(m.free)return m;m.R=roundOf(m.lv);m.cz=0;
 if(m.R===2){const o=m.ord=orderOf(m.lv);m.L={...m.L,steps:m.L.steps.map((s,i)=>(i===o.F||i===o.G)&&!manyOf(s)?[s[0],[i===o.F?o.f:o.t],s[2]]:s)}}
 if(m.R===3)m.gs=[m.lv,...guestsOf(m.lv)];return m}
/* 選東西的大圖：每種工具都畫成差不多大（半徑約 62），上面有水果或配料的圖 */
function pickArt(kd,f){const tag=(y,q=1)=>{el(0,y,25*q,25*q,'#fffaf2');st(INK,2.4);at(0,y,.74*q,()=>fruit(f))};
 if(kd==='jug')at(-5,60,.94,()=>jug(f));else if(kd==='tub')at(0,56,.9,()=>tub(f));else if(kd==='wafer')at(0,4,1.02,()=>wafer(f));
 else if(kd==='sauce'){at(0,66,.98,()=>sauceB(f));tag(-10)}else if(kd==='shake'){at(0,58,1.14,()=>shaker(f));tag(-6)}else at(0,0,2.05,()=>fruit(f))}
const wordOf=f=>({stickw:'wafer',heartw:'wafer'})[f]||f;
/* 圖卡：平常在動物旁邊（A），要選的時候翻面、放大到中間（B） */
const cardA=()=>port?[W*(W<500?.56:.5),H*.122,min(W/390,H/800)*.5]:[W*.645,H*.245,H/760*.84],cardB=()=>port?[W*.5,H*.585,min(W/390,H/800)*.86]:[W*.5,H*.325,H/760*1.3];
function cardPos(m){const A=cardA(),B=cardB(),z=ez(m.cz||0),q=m.i<0?(port?1.3:1.2)*back(m.t*1.7):1;return[mix(A[0],B[0],z),mix(A[1]+(m.i<0&&port?H*.012:0),B[1],z),mix(A[2]*q,B[2],z)]}
/* 圖卡的棍子要畫在動物後面，看起來才像拿在手上 */
function cardStick(m,L){if(!m.ord||m.win||m.eat)return;const[x,y,u]=cardPos(m),h=geo(m.L.a).hand,X=L.ax-(h?52:61)*L.as,Y=L.ay-(h?70:112)*L.as;for(const[c,w]of[[INK,17],['#c98d55',10]])ln([[X,Y],[x+(port?18:54)*u,y+(m.cz>.5&&port?-70:70)*u]],c,w*min(1.1,u+.25))}
function cardDraw(m){const[x,y,u]=cardPos(m),z=m.cz||0,k=m.pk,o=m.ord,pop=k&&k.show?abs(sin(k.show*9))*.09*cl(k.show):0,fl=max(.06,abs(cos(ez(z)*PI)));if(u<.02)return;
 at(x,y,u*(1+pop),()=>{g.scale(fl,1);rr(-90,-104,186,218,24,'rgba(90,50,30,.22)');rr(-93,-110,186,218,24,'#fffaf0');st(INK,3.4);rr(-81,-98,162,194,16,z>.5?'#fff0c4':'#ffe3ea');
  if(z<=.5){drawPop(ordGoal(m.lv,o),0,-32,.42);const B=[];if(o.f)B.push(()=>fruit(o.f));if(o.t)B.push(()=>o.tk==='wafer'?at(0,2,.56,()=>wafer(o.t)):fruit(o.t));B.forEach((f,i)=>{const X=(i-(B.length-1)/2)*70;el(X,68,29,29,'#fff');st(INK,2.6);at(X,68,.8,f)})}
  else{el(0,-2,76,80,'rgba(255,255,255,.75)');at(0,-2,1.12,()=>pickArt(k?k.kd:m.lk||'jug',k?k.f:m.lf||o.f))}},sin(T*1.8)*.025+(k&&k.show?sin(k.show*18)*.05:0))}

/* ---------- 第二輪：三選一 ---------- */
const pickGeo=()=>{const R=port?min(W*.145,H*.1):min(W*.112,H*.162),y=port?H*.835:H*.812,d=port?W*.315:min(W*.27,R*2.6);return{R,y,d,X:[0,1,2].map(i=>W*.5+(i-1)*d)}};
/* 這一步要不要先選；要的話，選好了才會回到原本的步驟 */
function pickNew(m){const o=m.ord;if(!o||m.picked===m.i||m.i!==o.F&&m.i!==o.G)return false;const s=LEVELS[m.lv].steps[m.i],f=m.i===o.F?o.f:o.t,kd=kindOf(s[0]);
 const c=[...s[1],...(POOLK[kd]||POOLK.jug)].filter((x,i,a)=>x!==f&&a.indexOf(x)===i),a=[...c.filter(x=>!alike(x,f)),...c.filter(x=>alike(x,f))].slice(0,2),r=Math.floor(sr(m.lv*5+m.i*3+2+(PX.rd[isl(m.lv)]||0))*3);a.splice(r,0,f);
 const G=pickGeo();m.pk={f,kd,o:a,r,t:0,st:'ask',tt:0,n:0,show:0,sel:-1,it:a.map((_,i)=>({x:G.X[i],y:H*1.2,s:1,on:1}))};m.lf=f;m.lk=kd;idle=0;nsay('牠想要哪一個？');return true}
/* 手指離哪一個最近；點在旁邊也算，太遠就不算 */
function pickAt(k,G){let b=-1,bd=1e9;k.it.forEach((q,i)=>{if(!q.on)return;const d=Math.hypot(ptr.x-G.X[i],ptr.y-G.y);if(d<bd){bd=d;b=i}});return bd>max(G.R*1.75,G.d*.95)?-1:b}
function pickDown(){const m=D,k=m.pk,G=pickGeo();if(k.st!=='ask'||k.t<.35)return;const[cx,cy,u]=cardPos(m);k.dn=1;
 if(abs(ptr.x-cx)<95*u&&abs(ptr.y-cy)<112*u&&ptr.y<G.y-G.R){k.show=1;S.wob();en(wordOf(k.f));return}
 const b=pickAt(k,G);if(b<0)return;k.sel=b;S.plop();en(wordOf(k.o[b]),.3)}
function pickUp(){const k=D.pk;if(!k||!k.dn)return;let i=k.sel;k.dn=0;k.sel=-1;if(k.st!=='ask'||palmOn())return;/* 照著手指示範的，從圖卡滑到下面那一個才放開，也算選了 */if(i<0&&ptr.mv>20)i=pickAt(k,pickGeo());if(i<0)return;TAU.pick=1;k.w=i;k.tt=0;idle=0;const q=k.it[i];
 if(i===k.r){k.st='ok';S.yay();S.bell();party(q.x,q.y,14);puff(q.x,q.y,10,['#ffd34d','#fff'],{v:300,k:'star',s:8});nsay('就是這個！')}
 else{k.st='no';q.x0=q.x;q.y0=q.y;tone(420,.18,.14,'sine',760)}}
function pickUpd(dt,m,L){const k=m.pk,G=pickGeo();k.t+=dt;k.tt+=dt;k.show=max(0,k.show-dt*.8);m.gig=max(0,(m.gig||0)-dt);if(k.dn&&!ptr.down)pickUp();
 k.it.forEach((q,i)=>{if(!q.on)return;const h=i===k.sel&&ptr.down;let x=G.X[i],y=G.y+(k.st==='ok'&&i!==k.w?H*.4:0)+(1-ez((k.t-i*.1)*2.6))*H*.45;if(h){x=ptr.x;y=ptr.y-G.R*.2}if(k.st==='ok'&&i===k.w)y-=G.R*.35;if(k.st==='no'&&i===k.w)return;const f=1-Math.exp(-(h?16:9)*dt);q.x=mix(q.x,x,f);q.y=mix(q.y,y,f);q.s=mix(q.s,h||k.st==='ok'&&i===k.w?1.16:1,f)});
 if(k.st==='ok'&&k.tt>.8){const q=k.it[k.r],s=LEVELS[m.lv].steps[m.i],many=manyOf(s);m.picked=m.i;m.pk=null;m.i--;nextStep();const t=m.tools.find(t=>t.f===k.f);if(t){t.x=q.x;t.y=q.y+40;if(many&&['fruit','tub'].includes(t.k))launch(t,s[0])}return}
 if(k.st==='no'){const q=k.it[k.w],u=cl(k.tt/.5),zx=L.zx+32*L.zs,zy=L.zy-196*L.zs;q.x=mix(q.x0,zx,ez(u));q.y=mix(q.y0,zy,ez(u))-sin(u*PI)*H*.1;q.s=mix(1,.34,u);
  if(k.tt>.5&&!k.bit){k.bit=1;q.on=0;m.gig=1.5;S.bite();giggle();puff(zx,zy,16,[(FL[k.o[k.w]]||FL.milk).c,'#fff'],{v:200,s:7});puff(zx,zy-40,5,'#ff8fa8',{v:150,k:'heart',s:9});nsay('嘻嘻，小羽先吃一口！')}
  if(k.tt>1.35){k.bit=0;k.st='ask';k.n++;k.show=1.4;idle=0;S.wob();nsay('看看牠的卡片！')}}}
function pickDraw(m){const k=m.pk,{R,y,d,X}=pickGeo(),oy=(1-ez(k.t*3))*(H-y+R*1.4)+(k.st==='ok'?ez((k.tt-.42)*2.8)*(H-y+R*1.4):0),x0=X[0]-R*1.28,w=d*2+R*2.56,top=y-R*1.16+oy;
 rr(x0+3,top+8,w,H,34,'rgba(110,60,30,.25)');rr(x0,top,w,H,34,'#d99a5c');st(INK,3.4);rr(x0+9,top+9,w-18,H,27,'#f3c98f');
 k.it.forEach((q,i)=>{el(X[i],y+R*.1+oy,R*1.02,R*1.02,'rgba(110,60,30,.22)');el(X[i],y+oy,R,R,'#fffaf2');st(INK,3);if(i===k.r&&k.n&&k.st==='ask'){el(X[i],y+oy,R*(.93+sin(T*6)*.03),R*(.93+sin(T*6)*.03),'#fff0b0')}else el(X[i],y+oy,R*.86,R*.86,['#ffeaf0','#e8f4ff','#fff4d6'][i])});
 k.it.map((q,i)=>[q,i]).filter(([q])=>q.on).sort((a,b)=>(a[1]===k.sel||a[1]===k.w)-(b[1]===k.sel||b[1]===k.w)).forEach(([q,i])=>{const wg=i===k.r&&k.n&&k.st==='ask';at(q.x,q.y+(i===k.sel?0:-abs(sin(T*2.4+i*1.3))*R*.05-(wg?abs(sin(T*7))*R*.13:0)),R/76*q.s,()=>pickArt(k.kd,k.o[i]),wg?sin(T*13)*.13:i===k.sel?sin(T*9)*.05:0)})}
/* 第一次先示範：看圖卡 → 點一樣的；之後讓她自己想，停久了才提示 */
function pickHint(P){const m=D,k=m.pk,G=pickGeo(),c=cardPos(m),x=G.X[k.r]+G.R*.12,y=G.y+G.R*.12;return k.st==='ask'&&k.t>.4?P(x,y,q=>{const z=ez((q-.24)/.42),b=q>.72?abs(sin((q-.72)*PI/.28*2)):0;return[mix(c[0],x,z),mix(c[1]+30*c[2],y,z)-b*G.R*.22]}):null}

/* ---------- 第三輪：招待大家 ---------- */
/* 一起來的客人：同一座島後面的一或兩隻（後面的多半還沒吃到冰） */
const guestsOf=lv=>[1,2].slice(0,lv%5===0||lv%5===3?1:2).map(k=>isl(lv)*5+(lv%5+k)%5);
/* 走路時站在主角旁邊等；直向沒有位置，站在前面 */
function roundGuests(w,ax,s,y){if(!w.gs)return;const cm=w.st==='come';w.gs.forEach((lv,i)=>{const k=LEVELS[lv].a,X=port?ax-(i?8:122)*s:ax+(108+i*84)*s,Y=port?y+(140+i*22)*s:y-(4-i*10)*s,h=owA(lv,1);animal(k,X,Y,s*(port?.8:.76),{hop:cm?1:0,ask:w.st!=='go',happy:cm&&(!h.ow||w.t>2.2),...h})})}
/* 廚房裡：幾隻一起站在櫃台後面，主角離機器最近 */
function crewLay(L,m){const n=m.gs.length,z=L.as*(port?(n>2?.63:.8):(n>2?.76:.9)),X=port?(n>2?[.5,.69,.875]:[.58,.84]):(n>2?[.69,.81,.93]:[.725,.89]);L.as0=L.as;L.crew=m.gs.map((lv,i)=>({lv,k:LEVELS[lv].a,s:z,x:W*X[i],y:L.cy+46*z}));const c=L.crew[0];L.ax=c.x;L.ay=c.y;L.as=z;L.mx=c.x;L.my=c.y-114*z}
function crewDraw(m,L,sh){const v=m.sv;L.crew.forEach((c,i)=>{if(!i)return;const has=v&&v.got[i];animal(c.k,c.x-sh,c.y,c.s,{...owA(c.lv),mouth:v&&v.st==='eat'?1:has?.35:0,chew:v&&v.ch>0,happy:m.win>0,ask:m.i<0||v&&!has&&v.st!=='eat',fx:m.fx?{t:m.fx.t,miss:false}:null})})}
/* 分冰：one＝變出一樣多份，一隻一份；cup＝從大份挖到小杯子。冰棒、甜筒這種拿在手上的用 one */
const CUPT=new Set(['ice','snow','gel','lem','aff','melon','giant','parf','split','acai','jelly','treas','pav','pav2','mum','sandg','trif','cake100','lamp','bakl','butt','teac','lassi','boat','igloo','octo','bucket','nest3','wool','crumb','ricem','lotus','souf','berg','hive','tower','pyra','swanp','cocob']);
function shareNew(m){const L=lay(),n=m.gs.length;m.sv={st:'in',t:0,n,cup:CUPT.has(m.L.type),cnt:0,got:Array(n).fill(0),it:Array.from({length:n},()=>({x:L.x,y:L.y,s:.9,st:0,u:0})),sel:-1,e:0,ch:0};S.bell();if(m.sv.cup)nsay('分一分，一人一杯！','拿給牠吃！');else nsay('一人一個，請大家吃！','拿給牠吃！')}
/* 每一份的位置：home 等著被拿、to 到客人手上 */
function shareGeo(m,L){const v=m.sv,n=v.n,c=v.cup;return{big:port?[W*.5,H*.6,L.s*.86]:[W*.3,H*.725,L.s*.8],k:L.s*(c?(port?.92:.8):port?.68:.62),home:i=>c?(port?[W*(.5+(i-(n-1)/2)*.29),H*.865]:[W*(.5+(i+(n>2?0:.4))*.155),H*.835]):(port?[W*(.5+(i-(n-1)/2)*.305),H*.725]:[W*(.5+(i-(n-1)/2)*(n>2?.165:.2)),H*.79]),to:i=>{const f=L.crew[i],z=.62*f.s/L.as0*(c?1.15:1);return[f.x,f.y-108*f.s+((c?52:100)-(c?16:48)*min(v.e,4))*L.s*z,z*L.s]}}}
const shareNext=v=>v.got.findIndex(x=>!x);
function shareDown(){const m=D,v=m.sv,L=lay(),G=shareGeo(m,L);if(v.st!=='go'||m.win)return;let b=-1,bd=1e9;v.it.forEach((q,i)=>{if(q.st)return;const h=G.home(i),d=Math.hypot(ptr.x-h[0],(ptr.y-h[1])*.8);if(d<bd){bd=d;b=i}});if(b<0)return;v.sel=b;S.plop();en(v.cup?'carve':'feed')}
function shareUp(){const m=D,v=m.sv;if(!v||v.sel<0)return;const i=v.sel;v.sel=-1;if(palmOn()||v.st!=='go')return;const L=lay(),q=v.it[i];TAU.share=1;v.cnt++;idle=0;en('n'+v.cnt,0);S.note(v.cnt*2-1);
 if(v.cup){/* 哪個杯子離手指近就裝哪個 */let j=i;if(ptr.mv>30){const G=shareGeo(m,L);let bd=1e9;v.it.forEach((p,z)=>{const h=G.home(z),d=Math.hypot(ptr.x-h[0],ptr.y-h[1]);if(!p.st&&d<bd){bd=d;j=z}})}const p=v.it[j];p.st=1;p.u=0;p.bx=ptr.mv>30?ptr.x:undefined;p.by=ptr.y;m.pop.bites.push(...(v.cnt>=v.n?[[0,-104,74],[0,-30,99],[0,56,99]]:v.cnt<2?[[-6,-122,66],[-44,-66,50]]:[[24,-96,66],[46,-46,48]]));hiss(.12,900,.2)}
 else{let j=shareNext(v),bd=max(120,W*.09);L.crew.forEach((c,z)=>{const d=Math.hypot(ptr.x-c.x,ptr.y-(c.y-100*c.s));if(ptr.mv>30&&!v.got[z]&&d<bd){bd=d;j=z}});v.got[j]=1;q.to=j;q.st=1;q.u=0;q.x0=q.x;q.y0=q.y;q.s0=q.s}}
function shareUpd(dt,m,L){const v=m.sv,p=m.pop,G=shareGeo(m,L),c=(FL[mainF(p)]||FL.milk).c;v.t+=dt;v.ch=max(0,v.ch-dt);if(v.sel>=0&&!ptr.down)shareUp();if(v.st==='in'&&v.t>.75){v.st='go';idle=0}
 v.it.forEach((q,i)=>{const h=G.home(i),f=1-Math.exp(-(i===v.sel?16:9)*dt);if(q.st===0){const drag=i===v.sel&&!v.cup;q.x=mix(q.x,drag?ptr.x:h[0],f);q.y=mix(q.y,drag?ptr.y:h[1],f);q.s=mix(q.s,1,f)}
  else if(q.st===1&&v.cup){q.x=mix(q.x,h[0],f);q.y=mix(q.y,h[1],f);q.u=min(1,q.u+dt*2.2);if(q.u>=1){q.st=2;S.plop();puff(q.x,q.y-30*G.k,8,c,{v:170,s:6})}}
  else if(q.st===1||q.st===3){q.u=min(1,q.u+dt*(v.cup?2:1.7));const t=G.to(q.to),z=ez(q.u);q.x=mix(q.x0,t[0],z);q.y=mix(q.y0,t[1],z)-sin(q.u*PI)*H*.12;q.s=mix(1,t[2]/G.k,z);if(q.u>=1){q.st=4;S.tick();puff(t[0],t[1]-60*G.k,7,['#ffd34d','#fff'],{v:170,k:'star',s:6})}}
  else if(q.st===4){const t=G.to(q.to);q.x=t[0];q.y=mix(q.y,t[1],f);q.s=t[2]/G.k}});
 if(v.st==='go'){if(v.cup&&v.it.every(q=>q.st>=2)&&(v.w=(v.w||0)+dt)>.4){v.st='give';v.it.forEach((q,i)=>later(i*.16,()=>{q.st=3;q.u=0;q.to=i;q.x0=q.x;q.y0=q.y;v.got[i]=1;S.tick()}))}if(!v.cup&&v.it.every(q=>q.st===4)){v.st='give'}}
 if(v.st==='give'&&v.it.every(q=>q.st===4)&&(v.g=(v.g||0)+dt)>.35){v.st='eat';v.et=0;nsay('大家一起吃！')}
 if(v.st==='eat'&&!m.win){v.et+=dt;if(v.et>.3+v.e*.48&&v.e<4){if(!v.cup){p.bites.push([(v.e%2?-14:14),-118+v.e*62,62]);if(v.e===3)p.bites.push([0,60,99],[0,120,99])}v.e++;v.ch=.34;S.bite();for(const f of L.crew)puff(f.x,f.y-108*f.s,5,c,{v:170,s:6})}
  if(v.e>=4&&v.et>2.1){const mf=mainF(p),lv=LEVELS[m.lv],miss=mf!==lv.fav;m.win=.001;m.fx={t:0,miss};m.eat={k:m.L.a,t:9,n:4,ch:0,f:{x:L.ax,y:L.ay,s:L.as},lv,mf};if(!miss)react(m.eat);else hiss(.7,1400,.1);L.crew.slice(1).forEach((f,i)=>later(.2+i*.25,()=>{if(RXA[f.k])RXA[f.k]({k:f.k,f,lv:LEVELS[f.lv],mf});party(f.x,f.y-150*f.s,16)}))}}}
/* 小杯子：q＝裝了多少（0–1） */
function cupS(x,y,s,q,f,p){at(x,y,s,()=>{if(q>0){const c=FL[f]||FL.milk;at(0,-14,q,()=>{blob(0,-14,46,42,c.c,c.d);el(-16,-30,11,6,'rgba(255,255,255,.6)',-.4);if(p.tops[0])at(4,-52,.66,()=>fruit(p.tops[0]));else for(let i=0;i<9;i++)at(-30+sr(i)*60,-44+sr(i+9)*34,1,()=>rr(-5,-2,10,4,2,['#f7708a','#ffd166','#7bc9a4','#7187dc','#fff'][i%5]),i)})}
  pa('#fff6e6',()=>{g.moveTo(-54,-8);g.lineTo(54,-8);g.lineTo(38,62);g.quadraticCurveTo(0,72,-38,62);g.closePath()});st(INK,3);rr(-60,-16,120,14,7,'#f2867c');st(INK,2.8);at(0,28,1,()=>heart(13,'#ff8fa8'))})}
/* 同一份冰畫好幾次：只算一次（drawPop 每次都重算） */
function popAt(p,x,y,s,r=0){at(x,y,s,()=>{const X=DISH[p.type];if(X&&X.back)X.back(p);if(p.type==='pop')stick();if(p.type==='tar'||p.type==='giant'||(p.type==='stripe'&&p.cut))plate();g.drawImage(p.C,-PW/2,-PH/2,PW,PH);if(p.type==='ice'||p.type==='snow')glassB();if(p.type==='gel')cupG();if(p.type==='lem')lemS();if(p.type==='melon')melS();if(X&&X.front)X.front(p)},r)}
const shadY=p=>DISH[p.type]&&DISH[p.type].sh||{cake:84,bri:84,sun:122,tar:106,giant:106,stripe:106,pop:204}[p.type]||150;
function shareDraw(m,L){const v=m.sv,p=m.pop,G=shareGeo(m,L),f=mainF(p);if(m.win>0)return;compose(p);
 if(v.cup){const[bx,by,bs]=G.big,z=ez(v.t*1.6),out=v.st==='go'||v.st==='in'?0:ez((v.g||0)*3+(v.st==='eat'?1:0));if(out<1){el(mix(L.x,bx,z),by+shadY(p)*bs+out*H*.6,104*bs,13*bs,'rgba(110,60,30,.2)');popAt(p,mix(L.x,bx,z),mix(L.y,by,z)+out*H*.6,mix(L.s,bs,z),v.cnt<v.n&&v.st==='go'?sin(T*3)*.03:0)}
  v.it.forEach((q,i)=>{const w=v.st==='go'&&!q.st&&i===v.it.findIndex(a=>!a.st)?1:0;if(q.st<3)el(q.x,q.y+64*G.k,58*G.k,9*G.k,'rgba(110,60,30,.2)');if(w)el(q.x,q.y,(82+sin(T*5)*5)*G.k,(82+sin(T*5)*5)*G.k,'rgba(255,246,190,.75)');const eat=v.st==='eat'?1-v.e/4:1;cupS(q.x,q.y,G.k*q.s*cl(v.t*3-i*.3),q.st>=2?eat:0,f,p)});
  v.it.forEach((q,i)=>{if(q.st!==1)return;const z=q.u,x0=q.bx===undefined?bx:q.bx,y0=q.bx===undefined?by-40*bs:q.by;at(mix(x0,q.x,ez(z)),mix(y0,q.y-26*G.k,ez(z))-sin(z*PI)*H*.13,G.k,()=>ballG(0,0,46,f))});
  if(v.sel>=0&&ptr.mv>16)at(ptr.x,ptr.y,G.k,()=>{ln([[14,14],[84,96]],INK,19);ln([[14,14],[84,96]],'#8fc9b0',12);ballG(0,0,46,f)})}
 else v.it.map((q,i)=>[q,i]).sort((a,b)=>(a[1]===v.sel)-(b[1]===v.sel)).forEach(([q,i])=>{const nx=v.st==='go'&&!q.st&&i===v.it.findIndex(a=>!a.st);if(q.st<3&&q.st!==1)el(q.x,q.y+shadY(p)*G.k,(p.type==='pop'?40:92)*G.k,12*G.k,'rgba(110,60,30,.18)');if(nx&&v.sel<0)el(q.x,q.y,(128+sin(T*5)*6)*G.k,(150+sin(T*5)*6)*G.k,'rgba(255,246,190,.6)');popAt(p,q.x,q.y-(nx?abs(sin(T*3.4))*7:0),G.k*q.s*(i===v.sel?1.08:1),q.st?0:sin(T*1.8+i)*.03)})}
function shareHint(P,L){const m=D,v=m.sv,G=shareGeo(m,L);if(v.st!=='go')return null;const i=v.it.findIndex(q=>!q.st);if(i<0)return null;const h=G.home(i);if(v.cup)return P(h[0],h[1],q=>{const z=ez(q);return[mix(G.big[0],h[0],z),mix(G.big[1]-40*G.big[2],h[1]-20*G.k,z)-sin(z*PI)*H*.08]});const j=shareNext(v),c=L.crew[max(0,j)];return P(h[0],h[1],q=>[mix(h[0],c.x,ez(q)),mix(h[1],c.y-80*c.s,ez(q))])}
/* 停多久才出現手指 */
const playLim=()=>D.pk?(TAU.pick?D.pk.n?1.6:4.6:1):TAU.share?3:.5;
/* 過關畫面：客人也一起來 */
function roundClear(w,s,y,q){if(roundOf(w.lv)!==3)return;guestsOf(w.lv).forEach((lv,i)=>animal(LEVELS[lv].a,port?W*(i?.12:.88):W*(i?.055:.945),port?H*.985:y,s*q*(port?.7:.8),{happy:1,hop:1,...owA(lv)}))}
