/* ========== 畫畫（paint）：手指就是果醬筆，畫在裙子、蝴蝶、車子、白紙上，畫好就活起來 ==========
 白色的圖和「哪裡可以畫」的遮罩在 art3d/sets/dio_g1paint.py，裙子是 art3d/zoey.py stage。用 tbooth.py LP paint 測
 畫：每一根手指都會畫；點一下蓋一個印章（愛心、星星、小花）；沒有挑過顏色，每一筆自己換一個顏色。顏料只留在圖上面，不會塗出去；蝴蝶的左右翅膀一起畫
 好了：點魔法棒，或放著二十秒。裙子：小羽穿上（PX.o.d 變成 mine，衣櫃裡也有）；蝴蝶：跟著手指飛，之後住在首頁；車子：按住就開；白紙：長出眼睛和腳
 畫好的存在 zoeyq.art（顏料那一層的 PNG，每種留最後幾張），跟進度分開，進度代碼裡沒有。讀不到就當作沒畫過
 畫布：P 顏料（每種一張，換去畫別的再回來還在）、B 白色的圖、M 遮罩、C 合起來的。畫一筆只重算那一小塊 */
/* （用變數選的句子寫在這裡：say('幫小羽畫一件漂亮的裙子！手指畫一畫！') say('幫蝴蝶的翅膀塗顏色吧！') say('這台車子，塗什麼顏色好呢？') say('這張白紙，想畫什麼都可以喔！')
 say('哇！新裙子穿上囉！好漂亮喔！') say('蝴蝶飛起來囉！跟著手指飛喔！') say('車子開走囉！叭叭！') say('哇！它長出眼睛，跳起來囉！') say('再畫一張吧！')） */
const PTK=['dress','fly','car','paper'],PTN={dress:'dressw',fly:'butter',car:'carw',paper:'paperw'},
 PTZ={dress:['幫小羽畫一件漂亮的裙子！手指畫一畫！','哇！新裙子穿上囉！好漂亮喔！'],fly:['幫蝴蝶的翅膀塗顏色吧！','蝴蝶飛起來囉！跟著手指飛喔！'],car:['這台車子，塗什麼顏色好呢？','車子開走囉！叭叭！'],paper:['這張白紙，想畫什麼都可以喔！','哇！它長出眼睛，跳起來囉！']},
 PTC=[['pink','#ff7db2'],['red','#f4485e'],['orange','#ff9c38'],['yellow','#ffd02e'],['green','#7fcf5a'],['cblue','#4faaf2'],['purple','#9b7bee'],['rainbowsky','']],
 /* 每種圖：[白色的圖, 遮罩, 顏料畫布一單位幾點]；一單位 = 圖的 1 公分，左上角是 (0,0) */PTS={dress:['pt_dress','pt_dressm',1.8],fly:['pt_fly','pt_fly',3],car:['pt_car','pt_carm',3.2],paper:['','',2.4]},
 ptSz=k=>{if(k==='paper')return[420,400,400];const d=PICL.p[PTS[k][0]];return d?[d[0]*100,(d[1]+d[2])*100,d[1]*100]:[300,300,300]},
 ptCol=(i,h)=>i===7?`hsl(${h%360},92%,66%)`:PTC[i][1];
/* ---- 存起來的畫 ---- */
const ART={dress:[],fly:[],car:[],paper:[]},ARTN={dress:2,fly:2,car:2,paper:3};let ARTX={v:1};
try{const q=JSON.parse(localStorage.getItem('zoeyq.art')||'null');if(q&&typeof q==='object'){ARTX=q;for(const k in ART)if(Array.isArray(q[k]))ART[k]=q[k].filter(a=>a&&typeof a.i==='string'&&a.i.startsWith('data:image/')).slice(0,ARTN[k]).map(a=>({...a}))}}catch(e){}
/* 空間不夠就少留幾張，還是不行就算了，不能影響進度 */
const artSave=()=>{for(let n=3;n>0;n--)try{const q={...ARTX};for(const k in ART)q[k]=ART[k].slice(0,n).map(({m,c,...a})=>a);localStorage.setItem('zoeyq.art',JSON.stringify(q));return true}catch(e){}return false};
/* 顏料那一層：剛畫的是畫布，存過的是圖（要等它解碼） */
const artInk=a=>{if(!a)return null;if(a.m)return a.m.ok?a.m:null;const i=new Image();a.m=i;i.onload=()=>{i.ok=1};i.onerror=()=>{for(const k in ART){const n=ART[k].indexOf(a);if(n>=0)ART[k].splice(n,1)}};i.src=a.i;return null};
/* 上好色的整張圖（賽車、首頁、小圖示用）：第一次用到才合 */
function artPic(k,n=0){const a=ART[k][n],I=artInk(a);if(!I)return null;return a.c||(a.c=artMix(k,I))}
function artMix(k,I){const[w,h]=ptSz(k),z=512/max(w,h),c=mkc(w*z,h*z),x=c.getContext('2d');if(k!=='paper'){const B=picOn(PTS[k][0]),M=picOn(PTS[k][1]);if(!B||!M)return null;const m=mkc(c.width,c.height),y=m.getContext('2d');y.drawImage(I,0,0,c.width,c.height);y.globalCompositeOperation='destination-in';y.drawImage(M.c,0,0,c.width,c.height);x.drawImage(m,0,0);x.globalCompositeOperation='multiply';x.drawImage(B.c,0,0,c.width,c.height);cFree(m)}else x.drawImage(I,0,0,c.width,c.height);return c}
/* 裙子的花布：小羽的座標（腳底中間 250,925），一塊 460 寬接著鋪 */
function mineT(){const I=artInk(ART.dress[0]),c=mkc(460,1000),x=c.getContext('2d');x.fillStyle='#fffdfb';x.fillRect(0,0,460,1000);if(I){const[w,h,u]=ptSz('dress');for(const o of[0,-460])x.drawImage(I,250-w/2+o,925-u,w,h)}return c}
const mineNew=()=>{DR.mine.p=null;for(const k in GC)if(k.startsWith('mine')){cFree(GC[k]);delete GC[k]}};
/* 圖晚一點才解碼好：好了再換上去 */
{const f=()=>{if(!ART.dress.length)return;if(artInk(ART.dress[0]))mineNew();else setTimeout(f,120)};f()}

/* ---- 印章：點一下就有一個 ---- */
const ptStamp=(x,n,X,Y,r,c)=>{x.save();x.translate(X,Y);x.rotate((sr(n*3+1)-.5)*.6);x.fillStyle=c;x.beginPath();const k=n%4;if(k===0){x.moveTo(0,r*.95);x.bezierCurveTo(-r*1.45,-r*.05,-r*.82,-r*1.12,0,-r*.40);x.bezierCurveTo(r*.82,-r*1.12,r*1.45,-r*.05,0,r*.95)}else if(k===1)for(let i=0;i<10;i++){const a=i*PI/5-PI/2,q=i%2?r*.52:r*1.08;x.lineTo(cos(a)*q,sin(a)*q)}else if(k===2)for(let i=0;i<5;i++){const a=i*PI*.4-PI/2;x.moveTo(cos(a)*r*.58+r*.46,sin(a)*r*.58);x.arc(cos(a)*r*.58,sin(a)*r*.58,r*.46,0,PI*2)}else x.arc(0,0,r*.92,0,PI*2);x.closePath();x.lineJoin='round';x.lineWidth=r*.16;x.strokeStyle=c;x.stroke();x.fill();if(k===2){x.beginPath();x.arc(0,0,r*.34,0,PI*2);x.fillStyle=c==='#ffd02e'?'#ff9c38':'#ffe27a';x.fill()}x.restore()};
/* ---- 畫筆的聲音：沙沙沙，手指越快越大聲；一格一格說「馬上停」，離開畫面自己就停 ---- */
let PTB=null;
const ptBrush=v=>{if(!ac||mute)return;const t=ac.currentTime;if(!PTB){if(v<.05)return;const n=ac.createBufferSource(),b=ac.createBiquadFilter(),q=ac.createGain();n.buffer=noiseBuf;n.loop=true;b.type='bandpass';b.Q.value=.9;b.frequency.value=2100;q.gain.value=0;n.connect(b).connect(q).connect(mg);n.start(t,rnd()*.5);const me=PTB={n,b,q};n.onended=()=>{if(PTB===me)PTB=null}}PTB.q.gain.cancelScheduledValues(t);PTB.q.gain.setTargetAtTime(v*.055,t,.04);PTB.q.gain.setTargetAtTime(0,t+.10,.05);PTB.b.frequency.setTargetAtTime(1500+v*1500,t,.05);PTB.n.stop(t+.5)};
/* 從零彈出來的大小。back(0) 會差一點點變成負的，拿去畫橢圓就出錯 */
const pop0=v=>max(.001,back(cl(v)));
const PTNOTE=[523,587,659,784,880,1047,1175,1319,1568];

/* ---- 手指的動作排隊，一格一起處理 ---- */
const PTQ=[];for(const[n,c]of[['pointerdown','d'],['pointermove','m'],['pointerup','u'],['pointercancel','u']])cv.addEventListener(n,e=>{if(scene==='paint'&&!tr&&D&&D.fg)PTQ.push([c,e.pointerId,e.clientX,evY(e)])});
/* 畫布：P 每種一張，其他三張共用。離開這裡就放掉 */
const PTW={P:{},B:null,M:null,C:null,k:''};
setInterval(()=>{if(scene!=='paint'&&PTW.C&&!tr){for(const k in PTW.P)cFree(PTW.P[k]);PTW.P={};for(const k of'BMC'){cFree(PTW[k]);PTW[k]=null}PTW.k=''}},4000);
const ptCv=(o,w,h)=>{if(!o)return mkc(w,h);if(o.width!==Math.floor(w)||o.height!==Math.floor(h)){o.width=w;o.height=h}else o.getContext('2d').clearRect(0,0,w,h);return o};
function ptOpen(k){const W0=PTW,[w,h]=ptSz(k),q=PTS[k][2],a=Math.round(w*q),b=Math.round(h*q);if(!W0.P[k])W0.P[k]=mkc(a,b);W0.B=ptCv(W0.B,a,b);W0.M=ptCv(W0.M,a,b);W0.C=ptCv(W0.C,a,b);W0.k=k;const x=W0.B.getContext('2d'),y=W0.M.getContext('2d');
 if(k==='paper'){for(const z of[x,y]){z.save();z.scale(q,q);z.beginPath();z.roundRect(3,3,w-6,h-6,16);z.fillStyle='#fffefb';z.fill();z.restore()}}else{x.drawImage(picOn(PTS[k][0]).c,0,0,a,b);y.drawImage(picOn(PTS[k][1]).c,0,0,a,b)}ptMix()}
/* 白色的圖 × 顏料。r：只重算這一塊（單位） */
function ptMix(r){const{B,M,C,k}=PTW,P=PTW.P[k],q=PTS[k][2],x=C.getContext('2d'),R=r?[max(0,Math.floor(r[0]*q)-2),max(0,Math.floor(r[1]*q)-2),min(C.width,Math.ceil(r[2]*q)+2),min(C.height,Math.ceil(r[3]*q)+2)]:[0,0,C.width,C.height],w=R[2]-R[0],h=R[3]-R[1];if(w<1||h<1)return;const d=(o,m)=>{x.globalCompositeOperation=m;x.drawImage(o,R[0],R[1],w,h,R[0],R[1],w,h)};
 x.save();x.beginPath();x.rect(R[0],R[1],w,h);x.clip();x.clearRect(R[0],R[1],w,h);/* 先只留遮罩裡的顏料，再把白色的圖乘上去：有顏料的地方亮暗就回來了，沒顏料的地方就是白色的圖 */d(P,'source-over');d(M,'destination-in');d(B,'multiply');x.restore()}
/* 亂畫的一團：量它有多大，找一個放眼睛的地方（中間偏上、顏料最多的地方） */
function ptMeasure(P){const w=84,h=80,c=mkc(w,h),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(P,0,0,w,h);const A=x.getImageData(0,0,w,h).data,on=(i,j)=>i>=0&&j>=0&&i<w&&j<h&&A[(j*w+i)*4+3]>90;let x0=w,y0=h,x1=0,y1=0;for(let j=0;j<h;j++)for(let i=0;i<w;i++)if(on(i,j)){x0=min(x0,i);x1=max(x1,i+1);y0=min(y0,j);y1=max(y1,j+1)}cFree(c);if(x1<=x0)return null;const bw=x1-x0,bh=y1-y0;let b=null,bs=-1e9;for(let j=y0;j<y1;j++)for(let i=x0;i<x1;i++){let n=0;for(let v=-4;v<=4;v+=2)for(let u=-8;u<=8;u+=2)n+=on(i+u,j+v)?1:0;const s=n/45-abs((i-(x0+x1)/2)/bw)*1.1-abs((j-(y0+bh*.40))/bh)*1.1;if(s>bs){bs=s;b=[i,j]}}/* 兩隻腳：這兩個地方的顏料最低到哪裡，腿就從那裡長出來 */const F=[-1,1].map(d=>{const c=(x0+x1)/2+d*bw*.23;for(let r=0;r<bw*.27;r++)for(const i of[Math.round(c+r),Math.round(c-r)]){for(let j=y1;j>=y0;j--)if(on(i,j))return[i+.5,j+1]}return[c,y1]});const z=420/w;return{b:[x0*z,y0*z,x1*z,y1*z],e:[b[0]*z,b[1]*z],f:F.map(q=>[q[0]*z,q[1]*z])}}
/* 變成厚厚的一塊：下面墊一層深色的，上面亮、下面暗，看起來像公仔 */
function ptThick(src){const w=src.width,h=src.height,n=Math.max(3,Math.round(w/64)),c=mkc(w,h+n),x=c.getContext('2d'),t=mkc(w,h),y=t.getContext('2d');y.drawImage(src,0,0);y.globalCompositeOperation='source-atop';y.fillStyle='rgba(84,34,74,.36)';y.fillRect(0,0,w,h);for(let i=n;i>0;i--)x.drawImage(t,0,i);y.globalCompositeOperation='source-over';y.clearRect(0,0,w,h);y.drawImage(src,0,0);y.globalCompositeOperation='source-atop';const q=y.createLinearGradient(w*.2,0,w*.5,h);q.addColorStop(0,'rgba(255,255,255,.30)');q.addColorStop(.45,'rgba(255,255,255,0)');q.addColorStop(1,'rgba(90,30,80,.20)');y.fillStyle=q;y.fillRect(0,0,w,h);x.drawImage(t,0,0);cFree(t);return c}
/* 畫一隻：src 是顏料那一層，q 是 ptMeasure 量的，R 是高（或寬）幾點 */
function doodle(src,q,x,y,R,o={}){const[x0,y0,x1,y1]=q.b,w=x1-x0,h=y1-y0,z=R/max(h,w*.80,60),W1=w*z,H1=h*z,hop=o.hop||0,sq=o.sq||0,kx=src.width/420,ky=(src.th||src.height)/400,f=R/210,up=30*f,ed=(src.th?src.height-src.th:0);
 g.fillStyle='rgba(60,40,30,.22)';el(x,y+3*f,min(W1*.42,120*f)*(1-hop*.35),12*f*(1-hop*.35));g.fill();
 at(x,y-hop*R*.62,1,()=>{g.scale(1+sq,1-sq);const F=q.f||[[(x0+x1)/2-w*.23,y1],[(x0+x1)/2+w*.23,y1]],a=hop>.05?9*f:0;F.forEach(([fx,fy],i)=>{const X=(fx-(x0+x1)/2)*z,Y=(fy-y1)*z-up,d=i?1:-1,X2=X+d*a*.5;g.beginPath();g.moveTo(X,Y-6*f);g.lineTo(X2,-13*f+a);g.lineCap='round';st('#e79a52',15*f);el(X2+d*3*f,-9*f+a,24*f,14*f,'#f7b26a',d*a*.03);el(X2+d*3*f-6*f,-13*f+a,8*f,4*f,'rgba(255,255,255,.5)')});
  g.drawImage(src,x0*kx,y0*ky,w*kx,h*ky+ed,-W1/2,-H1-up,W1,H1+ed/ky*z);const ex=(q.e[0]-x0)*z-W1/2,ey=(q.e[1]-y0)*z-H1-up,lk=o.look||[0,0];
  /* 五官像貼紙，外面有一圈奶油色，什麼顏色上面都看得清楚 */const arc=(X,Y,r,a,b,W)=>{for(const[c,w]of[['#fffaf0',W+7*f],['#4a3634',W]]){g.beginPath();g.arc(X,Y,r,a,b);g.lineCap='round';st(c,w)}};
  for(const d of[-1,1]){const X=ex+(d*32+lk[0]*4)*f,Y=ey+lk[1]*3*f;cheekT(ex+d*60*f,ey+25*f,18*f);if(o.happy)arc(X,Y+7*f,19*f,PI*1.08,PI*1.92,8*f);else{el(X,Y,24*f,24*f,'#fffaf0');eyeT(X,Y,20*f,false)}}
  if(o.happy){for(const[r,c]of[[19,'#fffaf0'],[15,'#a8453f']]){g.beginPath();g.ellipse(ex,ey+(27-(19-r)*0)*f,r*f,r*f,0,0,PI);g.closePath();g.fillStyle=c;g.fill();if(r===19)st('#fffaf0',5*f)}g.beginPath();g.ellipse(ex,ey+37*f,8*f,4.6*f,0,0,7);g.fillStyle='#ff9a94';g.fill()}else arc(ex,ey+20*f,12*f,.2*PI,.8*PI,5.5*f)},o.r||0)}
/* 蝴蝶：左右翅膀各半張，拍的時候變窄 */
function flyWith(src,x,y,z,flap,r=0){const w=334,h=276,u=152,a=.62+.38*abs(cos(flap));at(x,y,z,()=>{for(const d of[-1,1]){g.save();g.scale(a,1+.03*sin(flap*2));g.drawImage(src,d<0?0:src.width/2,0,src.width/2,src.height,d<0?-w/2:0,-u,w/2,h);g.restore()}pic3('pt_flyb',0,0,100);for(const d of[-1,1]){eyeT(d*11.5,-62,7.6,false);cheekT(d*20,-52,6)}g.beginPath();g.arc(0,-55,6,.2*PI,.8*PI);g.lineCap='round';st('#4a3664',2.8)},r)}
/* 車子：身體是上好色的圖，輪子會轉。who(x,y)：畫坐在裡面的人，要在車身後面 */
function carWith(src,x,y,z,o={}){const k=100*z,ry=o.ry||0;g.fillStyle='rgba(60,40,50,.25)';el(x,y+4*z,160*z,15*z);g.fill();at(x,y,1,()=>{if(o.who)o.who(-22*z,-58*z+ry);g.drawImage(src,-155*z,-162*z+ry,310*z,164*z);for(const d of[-86,86])pic3w('pt_whl',d*z,-39*z,96*z,o.rot||0)},o.r||0)}
const pic3w=(n,x,y,k,r)=>{const q=picOn(n);if(!q)return;g.save();g.translate(x,y);g.rotate(r);g.drawImage(q.c,-q.w/2*k,-q.u*k,q.w*k,(q.u+q.d)*k);g.restore()};

SCN.paint={song:'lav',lim:()=>!D||!D.fg?2:D.st==='live'?4.5:D.n[D.k]?7:1.6,
 pics:()=>['pt_dress','pt_dressm','pt_fly','pt_flyb','pt_car','pt_carm','pt_whl',...[0,1,2,3,4,5,6,7].map(i=>'pt_j'+i)],
 geo(){const s=wS(),r0=btnR(),top=SAT*.8;if(port){const p=(W-r0*2.7)/4,tr=min(64,p*.45),ty=max(r0*1.22+top+4,tr+top+8),ph=min(H*.120,W/4*.92),x0=14,x1=W-14,y0=ty+tr+16,y1=H-ph*2-26;return{s,th:[0,1,2,3].map(i=>[r0*2.7+p*(i+.5),ty,tr]),pt:[...Array(8)].map((_,i)=>[W/4*(i%4+.5),H-ph*(1.5-(i>>2))-8,ph*.50]),x0,x1,y0,y1}}
  const t0=r0*2.45+top,p=min(140,(H-t0-8)/4),tr=min(64,p*.46),ph=(H-top-12)/4,cw=min(ph*.96,W*.125),x0=max(r0*2.6,tr*2+26),x1=W-cw*2-24,y0=16+top*.6,y1=H-16;return{s,th:[0,1,2,3].map(i=>[x0/2,t0+p*(i+.5),tr]),pt:[...Array(8)].map((_,i)=>[W-cw*(1.5-i%2)-8,top+6+ph*((i>>1)+.5),min(ph,cw)*.50]),x0,x1,y0,y1}},
 /* 圖在螢幕上哪裡：[左, 上, 一單位幾點] */
 box(k=D.k){const G=this.geo(),[w,h]=ptSz(k),cw=G.x1-G.x0,ch=G.y1-G.y0,b=k==='car'?h+34:h,z=min((cw-44)/w,(ch-(k==='dress'?26:44))/b);return[(G.x0+G.x1)/2-w*z/2,(G.y0+G.y1)/2-b*z/2,z]},
 wand(){const G=this.geo(),r=min(66,(G.x1-G.x0)*.12);return[G.x1-r*1.02,G.y1-r*1.02,r]},
 init(a,rd=0){PTQ.length=0;D={rd,t:0,st:'wait',k:PTK.includes(a)?a:'dress',s0:0,fg:new Map(),n:{},ln:{},auto:1,ci:0,hue:0,cw:-9,v:0,sp:[],th:{},an:pals(4).slice(1),tw:-9,wd:0,ck:-1,ct:-9,sn:0};for(const k of PTK){D.n[k]=0;D.ln[k]=0}for(const k in PTW.P){cFree(PTW.P[k]);delete PTW.P[k]}PTW.k=''},
 /* 開始畫這一張；之前畫到一半的還在 */
 open(k,q){const w=D;w.k=k;w.st='draw';w.s0=w.t;w.fg.clear();idle=0;w.auto=1;ptOpen(k);w.op=w.t;if(!q){say(PTZ[k][0]);if(!w.p0){w.p0=1;later(4.2,()=>{if(D===w&&!w.any)nen('paintw')})}}},
 /* ---- 顏料 ---- */
 dirty(x0,y0,x1,y1,e){const w=D,[sw]=ptSz(w.k),A=[min(x0,x1)-e,min(y0,y1)-e,max(x0,x1)+e,max(y0,y1)+e],B=w.dr;w.dr=B?[min(A[0],B[0]),min(A[1],B[1]),max(A[2],B[2]),max(A[3],B[3])]:A;if(w.k==='fly')w.dr=[min(w.dr[0],sw-w.dr[2]),w.dr[1],max(w.dr[2],sw-w.dr[0]),w.dr[3]]},
 pen(f){const q=PTS[D.k][2],x=PTW.P[D.k].getContext('2d');x.setTransform(q,0,0,q,0,0);x.lineCap=x.lineJoin='round';return x},
 /* 左右翅膀一起畫 */
 both(x,f){f(x);if(D.k==='fly'){const[w]=ptSz('fly');x.save();x.translate(w,0);x.scale(-1,1);f(x);x.restore()}},
 seg(f,x,y){const w=D,z=this.box()[2],lw=f.w/z,[ax,ay]=f.m,[bx,by]=f.l,mx=(bx+x)/2,my=(by+y)/2,c=ptCol(f.c,w.hue);this.both(this.pen(),X=>{X.strokeStyle=c;X.lineWidth=lw;X.beginPath();X.moveTo(ax,ay);X.quadraticCurveTo(bx,by,mx,my);X.stroke()});this.dirty(min(ax,bx),min(ay,by),max(ax,bx),max(ay,by),lw);this.dirty(mx,my,mx,my,lw);f.m=[mx,my];f.l=[x,y];f.col=c},
 dot(f,x,y,r){const c=ptCol(f.c,D.hue);this.both(this.pen(),X=>{X.fillStyle=c;X.beginPath();X.arc(x,y,r,0,PI*2);X.fill()});this.dirty(x,y,x,y,r+1);f.col=c},
 /* 這一點有沒有畫在圖上 */
 onPic(x,y){const[w,h]=ptSz(D.k),k=D.k;if(x<0||y<0||x>w||y>h)return false;if(k==='paper')return true;const q=PTS[k][2],m=PTW.M;if(!D.mk||D.mk.k!==k){const c=mkc(70,70),X=c.getContext('2d',{willReadFrequently:true});X.drawImage(m,0,0,70,70);D.mk={k,d:X.getImageData(0,0,70,70).data};cFree(c)}return D.mk.d[(Math.floor(y/h*69.9)*70+Math.floor(x/w*69.9))*4+3]>60},
 hit(x,y){const w=D,G=this.geo();const near=(A,m)=>{let b=-1,bd=m;A.forEach((q,i)=>{const d=Math.hypot(q[0]-x,q[1]-y)/q[2];if(d<bd){bd=d;b=i}});return b};
  if(w.st==='draw'&&w.rdy){const q=this.wand();if(Math.hypot(q[0]-x,q[1]-y)<q[2]*1.12)return['w']}const inC=x>G.x0&&x<G.x1&&y>G.y0&&y<G.y1;if(w.st==='draw'&&inC)return null;const t=near(G.th,1.45);if(t>=0)return['t',t];if(w.st==='draw'){const p=near(G.pt,1.9);if(p>=0)return['p',p]}return null},
 fingers(){const w=D;w.v=0;for(const[c,id,x,y]of PTQ.splice(0)){if(c==='d'){if(btnDraw.on&&id===ptr.id)continue;idle=0;const h=this.hit(x,y);if(h){this.ui(h);continue}if(w.st==='live'){this.poke(x,y);w.fg.set(id,{k:'live',x,y});continue}if(w.st!=='draw'||w.t-w.op<.25)continue;
    /* 新的一筆：沒挑過顏色就換下一個；第二根手指也用不一樣的顏色 */
    if(w.auto){if(w.any)w.ci=(w.ci+1)%8;w.any=1}let ci=w.ci;if(!w.auto){w.any=1;for(const f of w.fg.values())if(f.k==='ink'&&f.c===ci)ci=(ci+3)%8}
    const[X0,Y0,z]=this.box(),lx=(x-X0)/z,ly=(y-Y0)/z,f={k:'ink',c:ci,w:min(46,max(30,40*wS())),l:[lx,ly],m:[lx,ly],x,y,x0:x,y0:y,L:0,mx:0,t:w.t,tr:[[x,y,w.t]],nd:0};w.fg.set(id,f);this.dot(f,lx,ly,f.w/z*.5);
    if(this.onPic(lx,ly)){f.in=1;w.ln[w.k]+=30}if(w.auto&&T-w.cw>2.4||ci!==w.sc&&T-w.cw>1.6){w.cw=T;w.sc=ci;en(PTC[ci][0])}w.ck=ci;w.ct=w.t;tone(PTNOTE[cl(Math.floor((1-y/H)*9),0,8)]/2,.16,.06,'triangle');continue}
   const f=w.fg.get(id);if(!f)continue;if(c==='u'){w.fg.delete(id);if(f.k==='ink')this.lift(f,x,y);continue}
   const d=Math.hypot(x-f.x,y-f.y);if(d<(f.k==='ink'?2.2:1))continue;idle=0;if(f.k!=='ink'){f.x=x;f.y=y;continue}
   const[X0,Y0,z]=this.box(),lx=(x-X0)/z,ly=(y-Y0)/z,on=this.onPic(lx,ly);f.L+=d;f.mx=max(f.mx,Math.hypot(x-f.x0,y-f.y0));f.nd+=d;w.v+=d;w.hue+=d*.62;this.seg(f,lx,ly);f.x=x;f.y=y;f.tr.push([x,y,w.t]);if(f.tr.length>26)f.tr.shift();if(on){f.in=1;w.ln[w.k]+=d}else if(rnd()<.35)puff(x,y,1,[f.col,'#fff'],{v:60,s:6*wS(),l:.5,k:'star',g:80});
   /* 往上畫聲音變高，往下畫變低 */if(f.nd>105){f.nd=0;tone(PTNOTE[cl(Math.floor((1-y/H)*9),0,8)],.24,.045,'sine')}}},
 /* 放開：幾乎沒動，就蓋一個印章 */
 lift(f,x,y){const w=D,[X0,Y0,z]=this.box();if(w.st!=='draw')return;w.n[w.k]++;/* 按很久、手指會晃也算：看離按下去的地方最遠到哪裡，不看總共動了多少 */if(f.mx<24){const lx=(f.x0-X0)/z,ly=(f.y0-Y0)/z,r=f.w/z*1.02,n=w.sn++;this.both(this.pen(),X=>ptStamp(X,n,lx,ly,r,ptCol(f.c,w.hue)));w.hue+=47;this.dirty(lx,ly,lx,ly,r*1.4);S.plop();tone(PTNOTE[n%9],.3,.10,'triangle');puff(f.x0,f.y0,9,[f.col,'#fff'],{v:170,s:7*wS(),l:.6,k:n%4===0?'heart':n%4===1?'star':'dot',g:240});if(f.in)w.ln[w.k]+=70}else this.seg(f,...f.l);
  if(f.in)w.ink=w.t;if(w.ln[w.k]>260&&!w.rdy)this.ready()},
 ready(){const w=D;w.rdy=1;w.rt=w.t;S.pop();if(!w.r1){w.r1=1;later(.5,()=>{if(D===w&&w.st==='draw')say('畫好了嗎？點一點魔法棒！')})}},
 ui([k,i]){const w=D;if(k==='p'){w.auto=0;w.ci=i;w.ck=i;w.ct=w.t;w.cw=T;w.sc=i;S.plop();en(PTC[i][0]);const q=this.geo().pt[i];puff(q[0],q[1]-q[2]*.5,8,[PTC[i][1]||'#ffd02e','#fff'],{v:150,s:7*wS(),l:.6});return}
  if(k==='w')return this.magic();const n=PTK[i];w.tw=w.t;w.ti=i;S.pop();en(PTN[n]);if(w.st==='draw'&&n===w.k||w.st==='magic')return;/* 換一張：畫到一半的留著，下次回來接著畫 */if(w.st==='live')this.fresh();w.rdy=0;this.open(n);if(w.ln[n]>260)w.rdy=1},
 /* 活起來以後，那一張變回白的 */
 fresh(){const w=D,P=PTW.P[w.lk];if(P)P.width=P.width;w.n[w.lk]=0;w.ln[w.lk]=0;w.rdy=0},
 /* ---- 魔法：存起來，活起來 ---- */
 magic(){const w=D,k=w.k,P=PTW.P[k];if(w.st!=='draw')return;for(const f of w.fg.values())if(f.k==='ink')w.n[k]++;w.fg.clear();if(w.dr){ptMix(w.dr);w.dr=null}w.st='magic';w.s0=w.t;w.lk=k;w.rdy=0;S.yay();en('poof');
  const z=512/max(P.width,P.height),c=mkc(P.width*z,P.height*z);c.getContext('2d').drawImage(P,0,0,c.width,c.height);const q=k==='paper'?ptMeasure(P):null;w.q=q||{b:[120,100,300,300],e:[210,180]};let i='';try{i=c.toDataURL('image/png')}catch(e){}c.ok=1;const a={i,t:Date.now(),m:c,...(q?{q}:{})};ART[k].unshift(a);for(const o of ART[k].splice(ARTN[k]))for(const r of['c','m'])if(o[r]&&o[r].getContext)cFree(o[r]);if(i)artSave();delete w.th[k];
  if(k==='dress'){mineNew();PX.o={d:'mine',c:PX.o&&CR[PX.o.c]?PX.o.c:'flo',w:PX.o&&WD[PX.o.w]?PX.o.w:'star'};PX.chg=1;try{save()}catch(e){}}},
 begin(){const w=D;w.st='live';w.s0=w.t;idle=0;if(w.dd){cFree(w.dd);w.dd=null}w.lx=W/2;w.ly=H*.5;w.vx=0;w.hp=-9;w.sx=0;w.sp1=0;w.dn=0;w.px=.5;w.tx=.5;say(PTZ[w.k][1]);S.bell();party(W/2,H*.45,30);if(w.k==='dress')later(3.4,()=>{if(D===w)nen('mydressw','sopretty')});if(w.k==='paper')later(3.2,()=>{if(D===w)nen('doodlew')})},
 poke(x,y){const w=D;w.dn++;if(w.k==='dress'){const b=this.zAt();if(Math.hypot(b[0]-x,b[1]-110*b[2]-y)<190*b[2]){w.hp=w.t;S.yay();en('sopretty');magic(x,y,12)}else{const i=this.anNear(x,y);if(i>=0){w['a'+i]=w.t;palEn(w.an[i])}else{magic(x,y,10);S.note(w.dn)}}}
  else if(w.k==='fly'){S.note(w.dn);puff(x,y,6,['#fff6c8','#ffd8ec','#d8f0ff'],{v:80,g:60,k:'star',s:8*wS(),l:.9});if(w.dn%3===1)en('butter')}else if(w.k==='car'){w.hp=w.t;tone(392,.16,.16,'square');tone(494,.16,.12,'square');later(.2,()=>{tone(392,.2,.16,'square');tone(494,.2,.12,'square')});if(w.dn%3===1)en('beepw')}
  else{w.hp=w.t;w.tx=cl(x/W,.16,.84);tone(420+rnd()*160,.16,.16,'sine',900);if(w.dn%2)giggle();else S.wob();if(w.dn%4===2)nen('hopw')}},
 zAt(){const s=wS();return[W*.5,H*(port?.70:.915),s*(port?1.75:1.85)]},
 anAt(i){const s=wS();return port?[[W*.17,H*.86],[W*.83,H*.86],[W*.5,H*.93]][i].concat(s*1.02):[[W*.245,H*.93],[W*.80,H*.93],[W*.92,H*.80]][i].concat(s*1.12)},
 anNear(x,y){for(const i of[0,1]){const q=this.anAt(i);if(Math.hypot(q[0]-x,q[1]-80*q[2]-y)<105*q[2])return i}return-1},
 upd(dt){const w=D;w.t+=dt;if(boothWait(w,'paint'))return;if(w.st==='wait')this.open(w.k);this.fingers();const s=wS();
  if(w.st==='draw'){if(w.dr){ptMix(w.dr);w.dr=null}ptBrush(cl(w.v/max(dt,.008)/1500));if(w.ln[w.k]>1800&&!w.p1){w.p1=1;later(.3,()=>{if(D===w&&w.st==='draw')say('好多漂亮的顏色喔！')})}/* 手掌一直壓著也算有在畫；都沒有人動了，自己變魔法 */if(w.rdy&&idle>20&&!w.fg.size)this.magic()}
  w.wd=cl(w.wd+(w.rdy&&w.st==='draw'?dt*3:-dt*5));
  if(w.st==='magic'){const u=w.t-w.s0,[X0,Y0,z]=this.box(),[a,b]=ptSz(w.k);if(u<1.1&&rnd()<dt*70){const r=rnd()*7,R=(.3+rnd()*.3)*max(a,b)*z;puff(X0+a*z/2+cos(r)*R,Y0+b*z/2+sin(r)*R,1,['#fff','#ffe27a','#ffb7d6','#bfe3ff'],{v:120,s:10*s,l:.8,k:'star',g:-60})}if(u>1.25)this.begin()}
  if(w.st==='live'){const u=w.t-w.s0,dn=[...w.fg.values()].find(f=>f.k==='live');
   if(w.k==='fly'){let tx=W*(.5+.33*sin(u*.8)),ty=H*(.42+.16*sin(u*1.7));if(dn){tx=dn.x;ty=dn.y-70*s;w.fq=w.t}else if(w.fq&&w.t-w.fq<1.2){tx=w.lx;ty=w.ly}const k=1-Math.exp(-3.2*dt),x0=w.lx;w.lx=mix(w.lx,tx,k);w.ly=mix(w.ly,cl(ty,H*.12,H*.86),k);w.vx=mix(w.vx,(w.lx-x0)/max(dt,.004)/W,.12);if(rnd()<dt*9)puff(w.lx+(rnd()-.5)*160*s,w.ly+50*s,1,['#fff6c8','#ffd8ec','#d8f0ff'],{v:30,g:70,k:'star',s:7*s,l:1})}
   if(w.k==='car'){const v=(dn?620:300)*ez(cl(u*.8));w.sp1=mix(w.sp1,v,1-Math.exp(-3*dt));w.sx+=w.sp1*dt;if(w.sp1>380&&rnd()<dt*16)puff(W*.5-190*s,H*(port?.735:.865),1,['#ffffff','#ffe3ee'],{v:60,a:PI,sp:.6,g:-60,k:rnd()<.4?'heart':'dot',s:9*s,l:.8})}
   if(w.k==='paper'){const e=w.t-w.hp;if(e>1.7&&u>1.2){w.hp=w.t;S.wob()}w.px+=cl(w.tx-w.px,-dt*.42,dt*.42)}
   if(w.k==='dress'&&rnd()<dt*4){const q=this.zAt();puff(q[0]+(rnd()-.5)*220*q[2]*.6,q[1]-rnd()*260*q[2]*.8,1,['#ffe27a','#ffb7d6','#fff'],{v:20,g:-20,k:'star',s:8*s,l:1.2})}
   /* 玩夠了，換下一張白的 */if(u>11&&idle>4||u>45&&idle>1.5){this.fresh();const n=PTK[(PTK.indexOf(w.k)+1)%4];w.rd++;this.open(n,1);say(w.rd===1?'再畫一張吧！':PTZ[n][0]);if(w.rd===1)later(2.6,()=>{if(D===w&&w.k===n&&!w.n[n])say(PTZ[n][0])})}}},
 down(){},
 hint(P){const w=D;if(w.st==='live')return w.k==='dress'?(q=>P(q[0]+20*q[2],q[1]-120*q[2]))(this.zAt()):w.k==='car'?P(W*.5,H*(port?.66:.76)):w.k==='paper'?P(w.px*W+20,H*(port?.62:.74)):P(W*.62,H*.45,q=>[W*(.62-.24*q),H*(.45+.16*sin(q*5))]);if(w.st!=='draw'||w.fg.size)return null;if(w.rdy){const q=this.wand();return P(q[0],q[1])}
  const[X0,Y0,z]=this.box(),[a,b]=ptSz(w.k),c={dress:[.5,.66,.24,.07],fly:[.27,.36,.14,.12],car:[.5,.62,.28,.10],paper:[.5,.5,.26,.18]}[w.k],f=q=>[X0+a*z*(c[0]+c[2]*(q*2-1)),Y0+b*z*(c[1]+c[3]*sin(q*PI*3))];return P(...f(0),f)},
 /* ---- 畫面 ---- */
 thumb(k){const w=D;if(w.th[k])return w.th[k];const src=ART[k].length?artPic(k):null;if(ART[k].length&&!src)return null;const[a,b]=ptSz(k),c=mkc(200,200),x=c.getContext('2d'),z=min(176/a,176/b),X=100-a*z/2,Y=100-b*z/2;if(k==='paper'){x.fillStyle='rgba(120,90,70,.22)';x.beginPath();x.roundRect(X+2,Y+6,a*z,b*z,12);x.fill();x.fillStyle='#fffefb';x.beginPath();x.roundRect(X,Y,a*z,b*z,12);x.fill();if(src)x.drawImage(src,X,Y,a*z,b*z);else{const o=g;g=x;x.save();x.translate(X,Y);x.scale(z,z);ptStamp(x,0,130,150,56,'#ff7db2');ptStamp(x,1,290,170,58,'#ffd02e');ptStamp(x,2,205,290,62,'#4faaf2');x.restore();g=o}}
  else{const B=src||picOn(PTS[k][0]).c;x.drawImage(B,X,Y-(k==='car'?10:0),a*z,b*z);const o=g;g=x;if(k==='fly')pic3('pt_flyb',100,Y+152*z,100*z);if(k==='car')for(const d of[-86,86])pic3w('pt_whl',100+d*z,Y-10+(162-39)*z,96*z,0);g=o}return w.th[k]=c},
 draw(dt){const w=D,G=this.geo(),s=G.s;scenery('garden',760+(w.k==='car'&&w.st==='live'?w.sx/s:0),H*(port?.60:.62),s);if(!allPic(this.pics())||!PTW.C||w.st==='wait')return;const[X0,Y0,z]=this.box(),[a,b]=ptSz(w.k),u=w.t-w.s0,live=w.st==='live';
  /* 畫板：畫好的時候縮小、轉一轉，變不見 */
  if(!live){const m=w.st==='magic'?ez(cl((u-.35)/.75)):0,e=w.st==='draw'?pop0((w.t-w.op)*3.4):1,cx=(G.x0+G.x1)/2,cy=(G.y0+G.y1)/2;at(cx,cy,(.92+.08*e)*(1-m*.86),()=>{const f=1-m;g.globalAlpha=1;softFrame(G.x0-cx+12,G.y0-cy+8,G.x1-G.x0-24,G.y1-G.y0-26,34,12,'#fff9f0','#e9b98a');
    if(w.k!=='paper'){const q=g.createRadialGradient(0,0,20,0,0,(G.y1-G.y0)*.6);q.addColorStop(0,{dress:'#ffe9f1',fly:'#e6f3ff',car:'#fff2d2'}[w.k]);q.addColorStop(1,'rgba(255,249,240,0)');g.fillStyle=q;g.beginPath();g.roundRect(G.x0-cx+12,G.y0-cy+8,G.x1-G.x0-24,G.y1-G.y0-26,34);g.fill()}
    if(w.k==='car'){g.fillStyle='rgba(90,60,50,.16)';el(0,Y0-cy+(b+3)*z,a*z*.46,10*z);g.fill()}else if(w.k==='paper'){g.fillStyle='rgba(110,70,50,.16)';g.beginPath();g.roundRect(X0-cx+4,Y0-cy+9,a*z,b*z,18*z);g.fill()}
    g.drawImage(PTW.C,X0-cx,Y0-cy,a*z,b*z);if(w.k==='fly'){const y=Y0-cy+152*z;pic3('pt_flyb',0,y,100*z);for(const d of[-1,1]){eyeT(d*11.5*z,y-62*z,7.6*z,w.t-(w.ink||-9)<1.2);cheekT(d*20*z,y-52*z,6*z)}g.beginPath();g.arc(0,y-55*z,6*z,.2*PI,.8*PI);g.lineCap='round';st('#4a3664',2.8*z)}
    if(w.k==='car')for(const d of[-86,86])pic3w('pt_whl',d*z,Y0-cy+(162-39)*z,96*z,0)},m*2.2+(w.st==='draw'?0:sin(u*30)*.02*(1-m)));
   /* 還沒乾的果醬：手指後面一小段亮亮的 */for(const f of w.fg.values())if(f.k==='ink'){const A=f.tr.filter(p=>w.t-p[2]<.42);g.save();g.beginPath();g.rect(G.x0+10,G.y0+6,G.x1-G.x0-20,G.y1-G.y0-22);g.clip();g.lineCap=g.lineJoin='round';for(let i=1;i<A.length;i++){const o=1-(w.t-A[i][2])/.42;g.strokeStyle=`rgba(255,255,255,${.62*o})`;g.lineWidth=f.w*.17;g.beginPath();g.moveTo(A[i-1][0]-f.w*.13,A[i-1][1]-f.w*.19);g.lineTo(A[i][0]-f.w*.13,A[i][1]-f.w*.19);g.stroke()}el(f.x,f.y,f.w*.60,f.w*.60,f.col);el(f.x-f.w*.17,f.y-f.w*.20,f.w*.17,f.w*.12,'rgba(255,255,255,.75)',-.6);g.restore()}}
  else this.live(w,G,s,u);
  /* 左邊：四種圖 */
  G.th.forEach(([x,y,r],i)=>{const k=PTK[i],on=w.k===k,e=w.t-(w.ti===i?w.tw:-9),q=1+(e<.4?sin(e/.4*PI)*.14:0)+(on?.03:0);at(x,y,q,()=>{el(0,r*.10,r,r,'rgba(110,60,50,.22)');el(0,0,r,r,on?'#ffd45e':'#fff3e2');el(0,0,r*.90,r*.90,on?'#fff6cf':'#fffdf8');const c=this.thumb(k);if(c)g.drawImage(c,-r*.80,-r*.80,r*1.6,r*1.6)})});
  /* 右邊：果醬。選到的跳一跳 */
  if(!live)G.pt.forEach(([x,y,r],i)=>{const on=w.ck===i&&w.st==='draw',e=w.t-w.ct,j=on&&e<.5?abs(sin(e/.5*PI*2))*(1-e*2)*22*s:0,k=r*(on?1.60:1.44);if(on){el(x,y,r*.98,r*.98,'rgba(255,250,205,.75)');el(x,y,r*.80,r*.80,'rgba(255,246,170,.75)')}g.fillStyle='rgba(60,40,30,.20)';el(x,y+r*.66,r*.60,r*.13);g.fill();pic3('pt_j'+i,x,y+r*.62-j,k)});
  /* 魔法棒 */
  if(w.wd>0){const[x,y,r]=this.wand(),e=back(w.wd),p=1+abs(sin(T*3))*.06*(idle>2?1.6:1);at(x,y,e*p,()=>{el(0,r*.10,r,r,'rgba(110,60,50,.26)');el(0,0,r,r,'#ff8fb4');el(0,0,r*.88,r*.88,'#ffc3d6');el(-r*.22,-r*.42,r*.42,r*.20,'rgba(255,255,255,.55)',-.4);g.rotate(.5+sin(T*4)*.10);const k=r/120;g.scale(k,k);g.translate(0,34);WD.star.draw()});if(rnd()<dt*5)puff(x+(rnd()-.5)*r*1.6,y+(rnd()-.5)*r*1.6,1,['#fff','#ffe27a'],{v:40,s:8*s,l:.7,k:'star',g:-30})}},
 /* ---- 活起來 ---- */
 live(w,G,s,u){const an=(i,o={})=>{const q=this.anAt(i),k=w.an[i],e=w.t-(w['a'+i]||-9);if(k)animal(k,q[0],q[1],q[2]*pop0(u*1.6-.2-i*.15),{happy:e<1.6||sin(u*1.3+i)>.2,hop:e<1?.9:.55,ask:0,...o})};
  if(w.k==='dress'){const[x,y,z]=this.zAt(),e=w.t-w.hp,tw=u<1.9?ez(u/1.9)*PI*4:e<1.4?ez(e/1.4)*PI*4:undefined,o=PX.o&&PX.o.d==='mine'?PX.o:{d:'mine',c:'flo',w:'star'};an(0);an(1);zoey(x,y,z*pop0(u*2.2),{wear:o,...(tw!==undefined?{tw}:{cheer:1,happy:1})})}
  else if(w.k==='fly'){an(0,{look:[.6,-.7]});an(1,{look:[-.6,-.7]});if(!port)zoey(W*.5,H*.95,s*1.1,{cheer:1,happy:1});const c=artPic('fly');if(c){const e=pop0(u*1.8);flyWith(c,w.lx,w.ly+sin(u*3)*8*s,s*(port?.98:1.08)*(.5+.5*e),u*9,cl(w.vx*.8,-.35,.35))}}
  else if(w.k==='car'){const c=artPic('car'),y=H*(port?.755:.885),x=W*.5-(1-ez(cl(u/1.3)))*W*.8,e=w.t-w.hp,j=e<.55?sin(e/.55*PI)*64*s:0,b=sin(w.sx*.045)*2.6*s;for(let i=0;i<3;i++){const k=w.an[i%w.an.length],L=W+300*s,X=((i*L/3+W*.9-w.sx*.82)%L+L)%L-150*s;if(k)animal(k,X,y-74*s,s*.94,{happy:1,hop:.8})}
   g.fillStyle='rgba(255,255,255,.55)';for(let i=0;i<5;i++){const L=W+200,X=((i*L/5-w.sx*1.0)%L+L)%L-100;g.beginPath();g.roundRect(X,y+17*s,70*s,7*s,4*s);g.fill()}
   if(c)carWith(c,x,y-j,s*1.5,{rot:w.sx/(58*s),ry:b,r:e<.55?-sin(e/.55*PI*2)*.06:0,who:(a,b)=>zoey(a,b,s*1.5,{cheer:1,happy:1})})}
  else{const a=ART.paper[0],e=(w.t-w.hp),h=e<.62?sin(e/.62*PI):0,q=e>=.62&&e<.86?sin((e-.62)/.24*PI)*.16:0;an(0,{look:[.5,.1]});an(1,{look:[-.5,.1]});if(a&&artInk(a)&&!w.dd){w.dd=ptThick(artInk(a));w.dd.th=artInk(a).height}if(w.dd)doodle(w.dd,w.q,w.px*W,H*(port?.76:.90),min(H*.40,W*.42)*pop0(u*1.7),{hop:h,sq:q-(h>0?.05*h:0),happy:e<1.1,look:[sin(u*.9)*.8,0]})}}};
for(const f of Object.keys(SCN.paint))if(typeof SCN.paint[f]==='function')SCN.paint[f]=SCN.paint[f].bind(SCN.paint);
/* ---- 她畫的蝴蝶住在首頁，飛來飛去；點牠會繞一圈 ---- */
const artFly=()=>{const s=min(W,H)/744,a=T*.23+1,e=T-(artFly.t||-9),k=e<1.6?sin(e/1.6*PI)*46*s:0;return[W*(.5+(port?.34:.40)*sin(a))+cos(e*8)*k,H*(port?.345:.40)+(sin(T*.9)*24+sin(T*.37+2)*20)*s+sin(e*8)*k,s*(port?.40:.38),cos(a)*.30]};
{const d0=homeDraw;homeDraw=function(dt){d0(dt);if(!D||scene!=='home'||!ART.fly.length)return;const c=artPic('fly');if(!c||!picOn('pt_flyb'))return;const[x,y,z,v]=artFly();flyWith(c,x,y,z,T*8,v)};
 const u0=homeUp;homeUp=function(){if(!tr&&D.sel===undefined&&hold<500&&ART.fly.length&&ART.fly[0].c){const[x,y,z]=artFly();if(Math.hypot(ptr.x-x,ptr.y-y)<max(58,170*z)){hold=0;artFly.t=T;S.note(4);party(x,y,8);nen('butter');return}}return u0()}}
