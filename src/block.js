/* ========== 遊樂園第三頁：積木 ==========
 從下面拖一塊上去，放開就自己對齊、掉下去疊好；點一下也會自己找位子。積木不會倒：拿走下面的，上面的就乖乖掉下來；屋頂、冰淇淋球、旗子永遠在最上面
 有圓窗戶的房間蓋好，動物會搬進去住；再蓋上屋頂，房子就完成。想重新蓋：點大象，牠打一個噴嚏，積木嘩啦啦倒光光
 蓋好的會留著，下次進來還在（zoeyq.blk，跟進度分開，進度代碼裡沒有）
 圖在 art3d/sets/dio_g4block.py，用 tfree.py LP block 測
 （用變數選的句子寫在這裡，lines2.py 才找得到：say('拖一塊積木，放上去看看！') say('上次蓋的還在喔！') say('哇！好高好高喔！')） */
const BKN=5,/* w 幾格寬、h 幾個半格高、r 越大越要在上面、e 英文、t 大概多高（公尺，畫小圖用） */
 BKD={ba:{w:1,h:2,r:0,e:'heartw',t:1},bb:{w:1,h:2,r:0,e:'starw',t:1},bc:{w:1,h:2,r:0,e:'circlew',t:1},by:{w:1,h:2,r:0,e:'wafflew',t:1},bl:{w:2,h:1,r:0,e:'longw',t:.5},bm:{w:2,h:1,r:0,e:'longw',t:.5},br:{w:2,h:2,r:0,e:'archw',t:1},bw:{w:2,h:4,r:0,e:'roomw',t:2},bx:{w:2,h:4,r:0,e:'roomw',t:2},bt:{w:2,h:2,r:1,e:'roofw',t:1.1},bd:{w:1,h:2,r:2,e:'icecw',t:.98},be:{w:1,h:2,r:2,e:'icecw',t:.98},bf:{w:1,h:2,r:3,e:'flagw',t:1.3}},
 /* 下面的八格；同一格有好幾種就輪流 */BKT=[['ba','bb','bc'],['by'],['bl','bm'],['br'],['bw','bx'],['bt'],['bd','be'],['bf']],
 BKC={ba:'#ff96a8',bb:'#ffd166',bc:'#8fc6f7',by:'#f2c078',bl:'#a5dda0',bm:'#ffb98f',br:'#ffb37a',bw:'#cdb4f6',bx:'#9ed8f2',bt:'#ff7f8f',bd:'#ffb3cc',be:'#b4e6cf',bf:'#ff7388'},
 /* 一開始先給一點，不從空白開始 */BKS=[[['ba',1],['br',2],['bb',4]],[['by',1],['by',2],['bl',1],['bc',3]],[['bw',1],['ba',3]],[['br',0],['bc',2],['br',3]]],BKMAX=40;
let BKO=null;/* 存起來的積木；看不懂的欄位原樣留著 */
const bkLoad=()=>{try{const q=JSON.parse(localStorage.getItem('zoeyq.blk')||'null');if(q&&typeof q==='object'&&!Array.isArray(q)){BKO=q;if(Array.isArray(q.b))return q.b.filter(b=>Array.isArray(b)&&BKD[b[0]]&&b[1]>=0&&b[1]+BKD[b[0]].w<=BKN+.01).slice(0,BKMAX)}}catch(e){}return[]},
 bkSave=L=>{try{localStorage.setItem('zoeyq.blk',JSON.stringify({...(BKO||{}),v:1,b:L.map(b=>[b.k,b.x,b.y,b.a||0])}))}catch(e){}};
const BKQ=[];for(const[n,c]of[['pointerdown','d'],['pointermove','m'],['pointerup','u'],['pointercancel','u']])cv.addEventListener(n,e=>{if(scene==='block'&&!tr&&D&&D.fg)BKQ.push([c,e.pointerId,e.clientX,evY(e)])});

SCN.block={song:'mary',lim:()=>D&&D.n>2?7:1.2,
 pics:()=>Object.keys(BKD).map(k=>'bk_'+k),
 init(o,rd=0){const L=bkLoad(),w=D={rd,t:0,n:0,b:[],fg:new Map(),v:BKT.map(()=>0),pt:BKT.map(()=>-9),zm:1,top:0,ac:-9,st:'go',id:0,home:[...new Set(pals(24).slice(1))],hh:{}};BKQ.length=0;while(w.home.length<6){const k=LEVELS[w.home.length].a;if(w.home.includes(k))break;w.home.push(k)}
  if(L.length){for(const[k,x,y,a]of L)w.b.push(this.mk(k,x,y,LEVELS.some(l=>l.a===a)?a:0));this.settle(1);w.n=3;later(.6,()=>say('上次蓋的還在喔！'))}else{this.base(0);later(.6,()=>say('拖一塊積木，放上去看看！'))}later(3,()=>{if(D===w)nen('blockw')})},
 mk(k,x,y,a){const w=D;return{k,x,y,cx:x,cy:y,vy:0,a:a||0,at:a?-9:0,sq:0,id:w.id++,hp:-9}},
 base(i){const w=D;for(const[k,x]of BKS[i%BKS.length]){const b=this.mk(k,x,0);w.b.push(b)}this.settle(1);for(const b of w.b){b.cy=b.y+9+b.x}},
 /* ---- 位置 ---- */
 geo(){const s=wS(),u0=port?W*.170:W*.1200,gy=H*(port?.700:.800),z=D?D.zm:1;return{s,u0,u:u0*z,gy,ty:H*(port?.812:.838),nr:port?2:1,nc:port?4:8}},
 X(c,G=this.geo()){return W/2+(c-BKN/2)*G.u},Y(h,G=this.geo()){return G.gy-h*G.u/2},
 slot(i,G=this.geo()){const c=i%G.nc,r=Math.floor(i/G.nc),sw=W/G.nc,sh=(H-G.ty)/G.nr;return[(c+.5)*sw,G.ty+(r+.5)*sh+4*G.s,sw,sh]},
 kid(i){const s=wS();return i?(port?[W*.885,H*.800,s*.62]:[W*.905,H*.815,s*1.12]):(port?[W*.115,H*.800,s*.60]:[W*.095,H*.815,s*1.02])},
 /* ---- 疊積木 ---- */
 /* 有沒有疊在同一格上面 */
 over:(a,b)=>a.x<b.x+BKD[b.k].w-.01&&b.x<a.x+BKD[a.k].w-.01,
 /* 每一塊重新掉一次：先放一般的，再放屋頂、冰淇淋球、旗子。放在屋頂上的球和旗子要在屋頂正中間 */
 settle(now){const w=D,L=w.b.filter(b=>!b.up).sort((a,b)=>BKD[a.k].r-BKD[b.k].r||a.y-b.y||a.id-b.id),P=[];for(const b of L){if(b.x%1)b.x=cl(Math.floor(b.x+.01),0,BKN-BKD[b.k].w);const q=this.fit(b.k,b.x,P);b.x=q.x;b.y=q.y;b.on=q.on;P.push(b);if(now){b.cx=b.x;b.cy=b.y}}w.top=max(0,...P.map(b=>b.y+BKD[b.k].h))},
 /* 放在第 x 格，P 是已經放好的：會落在哪裡。球和旗子放在屋頂或另一顆球上面時，要對準它的正中間 */
 fit(k,x,P){let q={k,x},y=0,on=null;const f=()=>{y=0;for(const o of P)if(this.over(q,o)&&o.y+BKD[o.k].h>y){y=o.y+BKD[o.k].h;on=o}};f();for(let n=0;n<4&&on&&BKD[on.k].r&&BKD[k].w===1;n++){const X=on.k==='bt'?on.x+.5:on.x;if(X===q.x)break;q.x=X;f()}return{x:q.x,y,on}},
 at_(k,c,skip){const r=BKD[k].r;return this.fit(k,c,D.b.filter(o=>o!==skip&&!o.up&&BKD[o.k].r<=r))},
 /* 放在第 c 格的話，會落在多高 */
 land(k,c,skip){return this.at_(k,c,skip).y},
 /* 點一下：自己找位子。房間找平的地方，屋頂找房間，球和旗子找高的地方 */
 auto(k){const w=D,q=BKD[k];let b=0,bs=1e9;for(let c=0;c<=BKN-q.w;c++){const y=this.land(k,c),T=[...Array(q.w)].map((_,i)=>max(0,...w.b.filter(o=>!o.up&&BKD[o.k].r<=q.r&&o.x<c+i+.99&&o.x+BKD[o.k].w>c+i+.01).map(o=>o.y+BKD[o.k].h))),flat=T.every(t=>t===T[0]),un=w.b.find(o=>!o.up&&o.x===c&&BKD[o.k].w===q.w&&o.y+BKD[o.k].h===y&&y>0),dup=w.b.some(o=>!o.up&&o.k===k&&q.r&&this.over({k,x:c},o));
   let v=q.r?-y*1.2+(dup?30:0)+(k==='bt'?(un&&/b[wx]/.test(un.k)?-20:un?-6:0):0):y*3+(q.w>1&&!flat?7:0);v+=abs(c+q.w/2-BKN/2)*.5+rnd()*.3;if(v<bs){bs=v;b=c}}return b},
 full(){return D.b.length>=BKMAX||D.top>=17},
 put(k,c,from,f){const w=D,G=this.geo();if(this.full()&&!from){S.wob();if(!(w.t-(w.fs||-9)<7)){w.fs=w.t;say('蓋得好高喔！點大象，再蓋一個新的吧！')}return}const b=from||this.mk(k,c,99);b.x=c;b.up=0;b.y=BKD[k].r?98:97;b.hp=-9;if(!from){w.b.push(b);w.n++}
  if(f){b.cx=(f.x-W/2)/G.u+BKN/2-BKD[k].w/2;b.cy=max(0,(G.gy-f.y)*2/G.u-BKD[k].h*.5)}this.settle();/* 自己找位子的從畫面上緣掉下來，不要等太久 */if(f)b.cy=max(b.cy,b.y+.6);else{b.cx=b.x;b.cy=max(b.y+3,min(b.y+7,G.gy*2/G.u))}b.vy=0;b.fl=1;bkSave(w.b);return b},
 /* 有新的房間：等它落地，動物搬進去 */
 landed(b){const w=D,G=this.geo(),s=G.s;b.fl=0;b.sq=1;bkTok(.9+.05*min(8,b.y),BKD[b.k].w>1?1:0);S.note(min(8,Math.floor(b.y/2)));puff(this.X(b.x+BKD[b.k].w/2,G),this.Y(b.y,G),8,['#fff',BKC[b.k]],{v:170*w.zm,a:-PI/2,sp:2.6,g:420,s:7*s,l:.5});
  if(/b[wxr]/.test(b.k)&&b.k!=='bt'&&!b.a){const u=w.b.map(o=>o.a),k=w.home.find(a=>!u.includes(a));if(k){later(b.k==='br'?.9:.7,()=>{if(D!==w||b.up||!w.b.includes(b)||b.a)return;b.a=k;b.at=w.t;S.pop();palEn(k);bkSave(w.b);if(b.k!=='br'&&!(w.t-(w.ms||-9)<9)){w.ms=w.t;later(.9,()=>{if(D===w)say('有人搬進去住囉！')})}})}}
  /* 屋頂蓋在房間上：房子完成 */if(b.k==='bt'){const o=w.b.find(o=>/b[wx]/.test(o.k)&&!o.up&&o.x===b.x&&o.y+BKD[o.k].h===b.y);if(o&&!o.dn){o.dn=1;w.hs=w.t;S.yay();party(this.X(b.x+1,G),this.Y(b.y+3,G),34);for(const c of w.b)c.hp=w.t+rnd()*.2;later(.4,()=>{if(D===w)say('房子蓋好囉！好漂亮喔！')})}}
  if(w.top>=9&&!w.hi){w.hi=1;S.yay();party(W/2,H*.2,30);later(.3,()=>{if(D===w)say('哇！好高好高喔！')})}},
 /* ---- 大象打噴嚏 ---- */
 achoo(){const w=D;if(w.st!=='go')return;if(!w.b.length){palEn('ele');return}w.st='ach';w.ac=w.t;w.fg.clear();for(const b of w.b)b.up=0;tone(260,.9,.12,'triangle',620);say('大象要打噴嚏囉！')},
 blow(){const w=D,G=this.geo(),s=G.s;w.st='fall';w.s0=w.t;nen('achoo');hiss(.7,900,.55);hiss(.35,2600,.35);const[x,y,z]=this.kid(1);for(let i=0;i<26;i++)puff(x-60*z,y-(80+rnd()*60)*z,1,['#ffffff','#dff3ff'],{v:760*(.5+rnd()*.6),a:PI+(rnd()-.5)*.5+(port?.55:.12),sp:.2,g:-40,s:(12+rnd()*12)*s,l:.8});
  const H1=max(...w.b.map(b=>b.y+1));for(const b of w.b){const e=b.y/H1;b.fy={x:this.X(b.x+BKD[b.k].w/2,G),y:this.Y(b.y,G),vx:-(120+380*e+rnd()*200)*s,vy:-(120+260*rnd()+220*e)*s,r:0,vr:(rnd()-.7)*5,d:(1-e)*.10+rnd()*.06,n:0,u:G.u}}
  for(let i=0;i<9;i++)later(.25+i*.13+rnd()*.08,()=>bkTok(.75+rnd()*.5,i%2,.8))},
 /* ---- 手指 ---- */
 hitB(x,y){const w=D,G=this.geo();let r=null;for(const b of w.b){if(b.up||b.fl)continue;const q=BKD[b.k],X=this.X(b.cx,G),Y=this.Y(b.cy,G);if(x>X-4&&x<X+q.w*G.u+4&&y<Y+3&&y>Y-q.h*G.u/2-4&&(!r||b.y>r.y))r=b}return r},
 tap(x,y,f){const w=D,G=this.geo();if(w.st!=='go')return;const[ex,ey,ez_]=this.kid(1),[zx,zy,zz]=this.kid(0);
  if(y>G.ty){let i=0,bd=1e9;for(let j=0;j<8;j++){const q=this.slot(j,G),d=Math.hypot((x-q[0])/q[2],(y-q[1])/q[3]);if(d<bd){bd=d;i=j}}const L=BKT[i],k=L[w.v[i]%L.length];Object.assign(f,{k,sl:i,t:w.t});w.pt[i]=w.t;S.pop();nen(BKD[k].e,null,2.2);return}
  const b=this.hitB(x,y);if(b){Object.assign(f,{k:b.k,b,t:w.t,ox:x-this.X(b.cx+BKD[b.k].w/2,G),oy:y-this.Y(b.cy,G)});return}
  if(Math.hypot(x-ex,y-(ey-90*ez_))<max(80*G.s,105*ez_)){this.achoo();return}if(Math.hypot(x-zx,y-(zy-110*zz))<max(74*G.s,110*zz)){w.zh=w.t;giggle();return}puff(x,y,6,['#ffe27a','#fff','#ffb7d6'],{v:160,k:'star',s:8*G.s,l:.6});S.note(Math.floor(rnd()*6))},
 col(f,G){const q=BKD[f.k];return cl(Math.round((f.x-(f.b?0:0)-W/2)/G.u+BKN/2-q.w/2),0,BKN-q.w)},
 fingers(){const w=D,G=this.geo();for(const[c,id,x,y]of BKQ.splice(0)){if(c==='d'){if(btnDraw.on&&id===ptr.id)continue;idle=0;const f={x,y,x0:x,y0:y,m:0};w.fg.set(id,f);this.tap(x,y,f);continue}
   const f=w.fg.get(id);if(!f)continue;if(c==='m'){if(Math.hypot(x-f.x,y-f.y)>1.5)idle=0;f.x=x;f.y=y;f.m=max(f.m,Math.hypot(x-f.x0,y-f.y0));if(f.b&&!f.b.up&&f.m>22*G.s&&w.b.includes(f.b)){/* 真的拿起來了，上面的才掉下來 */f.b.up=1;f.b.on=null;this.settle();S.pop()}continue}
   w.fg.delete(id);if(!f.k||w.st!=='go')continue;idle=0;const k=f.k;
   if(f.b){const b=f.b;if(!w.b.includes(b))continue;if(!b.up){/* 只是點一下：動一動、說名字 */b.hp=w.t;bkTok(1.2,0,.6);b.a?(b.at=min(b.at,w.t-9),palEn(b.a)):nen(BKD[k].e);continue}this.put(k,this.col(f,G),b,f);continue}
   /* 拖到上面放開；沒拖出去（只是按一下、按很久）就自己找位子 */const up=f.y<G.ty-10*G.s,b=this.put(k,up?this.col(f,G):this.auto(k),null,up?f:null);if(b){w.v[f.sl]++}}},
 upd(dt){const w=D;w.t+=dt;if(boothWait(w,'block'))return;this.fingers();const G=this.geo(),s=G.s;
  /* 蓋高了就退後一點，看得到全部 */const room=(G.gy-(port?H*.115:H*.075))/G.u0*2,z=w.st==='fall'?w.zm:min(1,room/(w.top+1.7));w.zm=mix(w.zm,z,1-Math.exp(-3*dt));
  if(w.st==='ach'&&w.t-w.ac>1.75)this.blow();
  if(w.st==='fall'){for(const b of w.b){const f=b.fy;if(!f)continue;if((f.d-=dt)>0)continue;f.vy+=1500*s*dt;f.x+=f.vx*dt;f.y+=f.vy*dt;f.r+=f.vr*dt;const lim=G.gy-2;if(f.y>lim&&f.vy>0){f.y=lim;f.vy*=-.42;f.vx*=.6;f.vr*=.5;if(f.n++<2&&abs(f.vy)>60)bkTok(.8+rnd()*.4,0,.4);if(abs(f.vy)<60*s)f.vy=0}if(f.x<40*s){f.x=40*s;f.vx=abs(f.vx)*.5}if(f.x>W-40*s){f.x=W-40*s;f.vx=-abs(f.vx)*.5}}
   if(w.t-w.s0>1.5&&!w.gg){w.gg=1;giggle();later(.5,()=>{if(D===w)say('全部倒下來囉！再蓋一次！')})}if(w.t-w.s0>3.1){w.b=[];w.top=0;w.gg=0;w.hi=0;w.st='go';w.rd++;this.base(w.rd);bkSave(w.b);w.n=max(w.n,1);idle=0}return}
  for(const b of w.b){b.sq=max(0,b.sq-dt*4);if(b.up)continue;b.cx=mix(b.cx,b.x,1-Math.exp(-16*dt));if(b.cy>b.y+.001){b.vy+=42*dt;b.cy-=b.vy*dt;b.fl=b.fl||0;if(b.cy<=b.y){b.cy=b.y;const v=b.vy;b.vy=0;if(b.fl)this.landed(b);else if(v>3){b.sq=.7;bkTok(1,0,.5)}}}else if(b.cy<b.y){b.cy=mix(b.cy,b.y+.02,1-Math.exp(-14*dt));b.vy=0;if(b.y-b.cy<.03)b.cy=b.y}}
  if(w.t-(w.hs||-9)<2.4&&rnd()<dt*10)puff(rnd()*W,-10,1,['#ff8fb4','#ffd24a','#8fd6e8','#a7e08a','#c9a6f5'],{v:20,g:140,s:9*s,l:2.6})},
 down(){},up(){},
 hint(P){const w=D;if(w.st!=='go'||w.fg&&w.fg.size||w.t<1.6)return null;const G=this.geo(),i=w.n<1?4:[0,5,2,6][w.n%4],q=this.slot(i,G),k=BKT[i][w.v[i]%BKT[i].length],c=this.auto(k);if(w.hc===undefined||w.hk!==i+'.'+w.n){w.hc=c;w.hk=i+'.'+w.n}const x1=this.X(w.hc+BKD[k].w/2,G),y1=this.Y(this.land(k,w.hc)+BKD[k].h*.5,G);return P(q[0],q[1],e=>{const u=ez(cl(e*1.25));return[mix(q[0],x1,u),mix(q[1],y1,u)-sin(u*PI)*30*G.s]})},
 /* ---- 畫 ---- */
 /* 一塊積木：x 中間、y 底下、u 一格幾點 */
 blk(b,x,y,u,o={}){const w=D,k=b.k,q=BKD[k],z=u/100,e=w.t-(b.hp||-9),h=e>=0&&e<.45?sin(e/.45*PI)*.10:0,sq=b.sq?sin(b.sq*PI)*.07:0;at(x,y-h*u,1,()=>{g.scale(1+sq,1-sq);
   if(k==='bw'||k==='bx'){const c=g.createRadialGradient(0,-u,u*.1,0,-u,u*.78);c.addColorStop(0,'#fff4d2');c.addColorStop(1,b.a?'#f6c98c':'#c9a184');g.fillStyle=c;g.beginPath();g.arc(0,-u,u*.77,0,PI*2);g.fill();
     if(b.a){const a=w.t-b.at,p=a<.5?back(cl(a*2)):1;g.save();g.beginPath();g.arc(0,-u,u*.745,0,PI*2);g.clip();animal(b.a,0,-u+(1.02+(1-p)*1.5)*u*.70,u/100*.80,{happy:a<2||sin(w.t*.6+b.id)>.3||w.st==='ach'&&0,mouth:a<1?.7:0,hop:0,look:o.look||[sin(w.t*.5+b.id)*.6,0]});g.restore()}}
   if(k==='br'){g.fillStyle='rgba(96,56,70,.34)';g.beginPath();g.ellipse(0,-u*.12,u*.53,u*.61,0,PI,0);g.lineTo(u*.53,0);g.lineTo(-u*.53,0);g.closePath();g.fill();if(b.a){const a=w.t-b.at,p=a<.5?back(cl(a*2)):1;g.save();g.beginPath();g.ellipse(0,-u*.12,u*.52,u*.60,0,PI,0);g.lineTo(u*.52,0);g.lineTo(-u*.52,0);g.closePath();g.clip();animal(b.a,0,u*.03+(1-p)*u*.8,u/100*.36,{happy:a<2||sin(w.t*.7+b.id)>.2,hop:0,look:[sin(w.t*.6+b.id)*.6,0]});g.restore()}}
   pic3('bk_'+k,0,0,u)},o.r||0)},
 draw(){const w=D,G=this.geo(),{s,u,gy,ty}=G;scenery('meadow',905,gy-14*s,s);if(!allPic(this.pics()))return;
  const kid=i=>{const[x,y,z]=this.kid(i);if(i){const e=w.t-w.ac,wind=w.st==='ach'?min(1,e/1.6):0,bl=w.st==='fall'?max(0,1-(w.t-w.s0)*1.6):0;at(x+bl*-26*z,y,1,()=>{g.scale(1+wind*.10+bl*.05,1+wind*.12-bl*.10);animal('ele',0,0,z,{happy:bl>0,mouth:wind*.8+bl,hop:0,look:[-.8,wind*-.6]})},wind*.10*sin(e*13)*.4+wind*.07-bl*.16)}
   else zoey(x,y,z,{cheer:w.t-(w.hs||-9)<2.6||w.t-(w.zh||-9)<1||w.b.some(b=>b.sq>.2),happy:w.st==='fall'||w.t-(w.hs||-9)<3||sin(w.t*.8)>.5,look:[.7,-.3]})};
  if(!port){kid(0);kid(1)}
  /* 地上的影子 */{const L=w.b.filter(b=>!b.up&&b.y===0&&w.st!=='fall');for(const b of L){const X=this.X(b.cx+BKD[b.k].w/2,G);g.fillStyle='rgba(60,70,40,.22)';el(X,gy+2*s,BKD[b.k].w*u*.54,9*s);g.fill()}}
  if(w.st==='fall'){for(const b of w.b){const f=b.fy,q=min(1,max(0,(3.0-(w.t-w.s0))*2.6));at(f.x,f.y-BKD[b.k].h*f.u/4*0,1,()=>{g.translate(0,-BKD[b.k].h*f.u/4);g.rotate(f.r);g.scale(q,q);g.translate(0,BKD[b.k].h*f.u/4);this.blk({...b,a:b.a,sq:0,hp:-9},0,0,f.u)})}}
  else{const L=w.b.filter(b=>!b.up).sort((a,b)=>a.cy-b.cy||a.cx-b.cx);for(const b of L)this.blk(b,this.X(b.cx+BKD[b.k].w/2,G),this.Y(b.cy,G),u)}
  if(port){kid(0);kid(1)}
  /* 下面的積木盤 */g.fillStyle='rgba(110,70,60,.20)';g.beginPath();g.roundRect(8*s,ty-2*s,W-16*s,H,30*s);g.fill();g.fillStyle='#fff6ea';g.beginPath();g.roundRect(8*s,ty-9*s,W-16*s,H,30*s);g.fill();g.fillStyle='#ffffff';g.beginPath();g.roundRect(18*s,ty,W-36*s,H,24*s);g.fill();
  for(let i=0;i<8;i++){const[x,y,sw,sh]=this.slot(i,G),L=BKT[i],k=L[w.v[i]%L.length],q=BKD[k],held=[...w.fg.values()].some(f=>f.sl===i&&f.m>16*s),e=w.t-w.pt[i],kz=min(sw*.80/q.w,sh*.76/q.t,G.u0*.92),r=e<.35?1+sin(e/.35*PI)*.14:1;g.globalAlpha=held?.35:1;at(x,y+q.t*kz*.5,r*pop0(w.t*2.6-i*.10),()=>this.blk({k,id:i,a:0},0,0,kz));g.globalAlpha=1}
  /* 手指拿著的：先看得到會落在哪裡 */for(const f of w.fg.values()){if(!f.k||f.b&&!f.b.up||w.st!=='go')continue;const q=BKD[f.k];if(!f.b&&f.m<14*s&&f.y>ty)continue;const q_=this.at_(f.k,this.col(f,G),f.b),c=q_.x,h=q_.y;if(f.y<ty-10*s||f.b){const X=this.X(c,G),Y=this.Y(h,G),hh=q.h*u/2,i=5*s;g.save();g.beginPath();g.roundRect(X+i,Y-hh+i,q.w*u-2*i,hh-2*i,14*s);g.fillStyle='rgba(255,255,255,.34)';g.fill();g.setLineDash([16*s,12*s]);g.lineDashOffset=-w.t*40;g.lineWidth=6*s;g.lineCap='round';g.strokeStyle='#ffffff';g.stroke();g.restore()}
   const x=f.x-(f.ox||0)*.6,y=f.y+(f.b?q.h*u*.25-f.oy*0:q.h*u*.25)-24*s;g.fillStyle='rgba(60,40,50,.16)';el(x,y+16*s,q.w*u*.5,10*s);g.fill();this.blk({...(f.b||{}),k:f.k,id:f.b?f.b.id:0,a:f.b?f.b.a:0,at:f.b?f.b.at:0},x,y,u*1.06,{r:sin(w.t*6)*.03})}}};
/* 木頭碰到木頭。r 音高、b 大塊的、v 大小聲 */
const bkTok=(r=1,b=0,v=1)=>{if(!smp2('tk'+(b?1:0),v,r))tone(b?250:380,.09,.22*v,'triangle',b?170:260)},
 smp2=(n,v,r)=>{if(!ac||mute)return true;const b=mLoad('x:'+n);if(!b)return false;const s=ac.createBufferSource(),q=ac.createGain();s.buffer=b;s.playbackRate.value=r;q.gain.value=v;s.connect(q).connect(mg);s.start();return true};
for(const f of Object.keys(SCN.block))if(typeof SCN.block[f]==='function')SCN.block[f]=SCN.block[f].bind(SCN.block);
