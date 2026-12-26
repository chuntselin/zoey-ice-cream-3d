/* ========== 立體公仔：先把要畫的形狀記下來，交給 puff.js 打光，再貼回畫面 ==========
 lit(名字, 畫法, 種類)：有光圖就貼立體的，沒有就照 soft.js 的畫法畫。光圖和顏色分開，所以換口味、換顏色不用重算 */
class RC{constructor(){this.m=[1,0,0,1,0,0];this.S=[];this.out=[];this.clips=[];this.k=null;this.globalAlpha=1;this.fillStyle=this.strokeStyle='#000000';this.lineWidth=1;this.lineCap=this.lineJoin='round';this.font='';this.textAlign='left';this.textBaseline='alphabetic';this.bg()}
 mul(n){const m=this.m;this.m=[m[0]*n[0]+m[2]*n[1],m[1]*n[0]+m[3]*n[1],m[0]*n[2]+m[2]*n[3],m[1]*n[2]+m[3]*n[3],m[0]*n[4]+m[2]*n[5]+m[4],m[1]*n[4]+m[3]*n[5]+m[5]]}
 P(x,y){const m=this.m;return[m[0]*x+m[2]*y+m[4],m[1]*x+m[3]*y+m[5]]}bg(){this.sub=[];this.cur=null;this.n=0;this.bx=0}
 save(){this.S.push([this.m,this.k,this.globalAlpha,this.fillStyle,this.strokeStyle,this.lineWidth])}restore(){const q=this.S.pop();if(q)[this.m,this.k,this.globalAlpha,this.fillStyle,this.strokeStyle,this.lineWidth]=q}
 translate(x,y){this.mul([1,0,0,1,x,y])}rotate(a){const c=cos(a),s=sin(a);this.mul([c,s,-s,c,0,0])}scale(x,y){this.mul([x,0,0,y===undefined?x:y,0,0])}transform(...a){this.mul(a)}
 setTransform(...a){this.m=typeof a[0]==='object'?[a[0].a,a[0].b,a[0].c,a[0].d,a[0].e,a[0].f]:a}getTransform(){const m=this.m;return{a:m[0],b:m[1],c:m[2],d:m[3],e:m[4],f:m[5]}}resetTransform(){this.m=[1,0,0,1,0,0]}
 beginPath(){this.bg();sfB='free';sfC=0}nw(){this.sub.push(this.cur=[]);return this.cur}
 moveTo(x,y){this.n++;this.nw().push(this.P(x,y));this.l=[x,y]}lineTo(x,y){this.n++;if(!this.cur)return this.moveTo(x,y);this.cur.push(this.P(x,y));this.l=[x,y]}
 quadraticCurveTo(a,b,x,y){this.n++;if(!this.cur)this.moveTo(a,b);const[u,v]=this.l;for(let i=1;i<=12;i++){const t=i/12,q=1-t;this.cur.push(this.P(q*q*u+2*q*t*a+t*t*x,q*q*v+2*q*t*b+t*t*y))}this.l=[x,y]}
 bezierCurveTo(a,b,c,d,x,y){this.n++;if(!this.cur)this.moveTo(a,b);const[u,v]=this.l;for(let i=1;i<=18;i++){const t=i/18,q=1-t;this.cur.push(this.P(q*q*q*u+3*q*q*t*a+3*q*t*t*c+t*t*t*x,q*q*q*v+3*q*q*t*b+3*q*t*t*d+t*t*t*y))}this.l=[x,y]}
 ellipse(x,y,rx,ry,r,a,b,cc){this.n++;const full=abs(b-a)>6.2;if(full){a=0;b=PI*2}if(cc&&b>a)b-=PI*2;if(!cc&&b<a)b+=PI*2;if(full||!this.cur)this.nw();const N=max(6,Math.ceil(abs(b-a)/6.283*48)),c=cos(r),s=sin(r);for(let i=0;i<=N;i++){const t=a+(b-a)*i/N,X=cos(t)*rx,Y=sin(t)*ry;this.cur.push(this.P(x+X*c-Y*s,y+X*s+Y*c));if(i===N)this.l=[x+X*c-Y*s,y+X*s+Y*c]}if(full)sfC=1}
 arc(x,y,r,a,b,cc){this.ellipse(x,y,r,r,0,a,b,cc)}arcTo(x,y,X,Y){this.lineTo(x,y);this.lineTo(X,Y)}closePath(){sfC=1;const f=this.cur&&this.cur[0];if(f)this.cur.push(f)}
 rect(x,y,w,h){if(!this.n)this.bx=1;this.moveTo(x,y);this.lineTo(x+w,y);this.lineTo(x+w,y+h);this.lineTo(x,y+h);this.closePath()}
 roundRect(x,y,w,h,r){const n0=this.n;let R=Array.isArray(r)?r.slice():[r,r,r,r];while(R.length<4)R.push(R[R.length-2]||0);R=R.map(v=>max(0,min(v||0,abs(w)/2,abs(h)/2)));const[a,b,c,d]=R,k=.5523;this.moveTo(x+a,y);this.lineTo(x+w-b,y);this.bezierCurveTo(x+w-b+b*k,y,x+w,y+b-b*k,x+w,y+b);this.lineTo(x+w,y+h-c);this.bezierCurveTo(x+w,y+h-c+c*k,x+w-c+c*k,y+h,x+w-c,y+h);this.lineTo(x+d,y+h);this.bezierCurveTo(x+d-d*k,y+h,x,y+h-d+d*k,x,y+h-d);this.lineTo(x,y+a);this.bezierCurveTo(x,y+a-a*k,x+a-a*k,y,x+a,y);this.closePath();if(!n0)this.bx=1}
 col(c){return typeof c==='string'?c:c&&c.st||'#888888'}put(q){q.a=this.globalAlpha;q.k=this.k;this.out.push(q)}
 path(p){this.bg();for(const s of p.rs||[])this.sub.push(s.map(v=>this.P(v[0],v[1])));this.bx=0}
 fill(p){if(p&&p.rs)this.path(p);if(!this.sub.length||this.globalAlpha<=0)return;this.put({t:'f',p:this.sub.slice(),b:this.bx,c:this.col(this.fillStyle)});sfB='shape'}
 stroke(p){if(p&&p.rs)this.path(p);if(!this.sub.length||this.globalAlpha<=0)return;const m=this.m;this.put({t:'s',p:this.sub.slice(),w:this.lineWidth*Math.sqrt(abs(m[0]*m[3]-m[1]*m[2])),c:this.col(this.strokeStyle)})}
 clip(p){if(p&&p.rs)this.path(p);this.clips.push({p:this.sub.slice(),up:this.k});this.k=this.clips.length-1}
 fillRect(x,y,w,h){const s=[this.sub,this.cur,this.n,this.bx];this.bg();this.rect(x,y,w,h);this.fill();[this.sub,this.cur,this.n,this.bx]=s}clearRect(){}strokeRect(){}drawImage(){}strokeText(){}setLineDash(){}isPointInPath(){return false}measureText(s){return{width:s.length*12}}
 fillText(s,x,y){this.put({t:'t',s,x,y,m:this.m,c:this.col(this.fillStyle),f:this.font,al:this.textAlign,bl:this.textBaseline})}
 createRadialGradient(){return{st:null,al:[],addColorStop(o,c){this.al.push([o,c]);this.st=this.al[this.al.length>>1][1]}}}createLinearGradient(){return this.createRadialGradient()}createPattern(){return'#888888'}}
let RCO=null;
/* 記錄時的畫法：平塗、沒有描邊；眼睛和嘴巴只記位置，之後才畫 */
function record(fn,t){const o=g,T0=T,r=new RC(),S=[softFill1,st,eye,mouth,ln,paws,RCO,REC,sfFace];g=RCO=r;if(t!==undefined)T=t;REC={e:[],b:[],p:0,w:0,m:null};
 softFill1=f=>{g.fillStyle=f;g.fill()};st=(c=INK,w=2.4)=>{if(c===INK){if(sfB==='shape'||sfB==='free'&&sfC||w>=8)return}g.strokeStyle=c;g.lineWidth=w;g.stroke()};
 ln=(p,c,w)=>{if(c===INK&&w>=8)return;g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.strokeStyle=c;g.lineWidth=w;g.stroke();sfB='line'};
 eye=(x,y,q,e,white)=>{REC.e.push(recP(x,y,q,q));r.out.push({t:'eye',x:r.P(x,y),r:q*Math.hypot(r.m[0],r.m[1]),sf:sfFace,wh:white,s:x<0?-1:1})};
 mouth=(x,y,w)=>{REC.m=recP(x,y,w,w);r.out.push({t:'mouth',x:r.P(x,y),r:w*Math.hypot(r.m[0],r.m[1])})};
 paws=(e,c)=>{if(c[0]==='r'&&c.endsWith(',0)'))return;REC.p=1;for(const k of[-1,1])el(k*24,-6,21,12,c);const u=e.happy?sin(T*10)*8:0,up=e.happy||e.ask;for(const k of[-1,1]){g.beginPath();if(up){g.moveTo(k*34,-74);g.bezierCurveTo(k*60,-64,k*84,-76,k*86,-112+u*k)}else{g.moveTo(k*36,-80);g.bezierCurveTo(k*50,-74,k*55,-58,k*40,-44)}g.strokeStyle=c;g.lineWidth=22;g.stroke()}};
 let er=null;try{fn()}catch(e){er=e}const R=REC;g=o;T=T0;[softFill1,st,eye,mouth,ln,paws,RCO,REC,sfFace]=S;if(er)throw er;return{Q:r.out,C:r.clips,R}}
const qBox=q=>{let a=1e9,b=1e9,c=-1e9,d=-1e9;const z=q.t==='s'?q.w/2:0;for(const p of q.p||[])for(const v of p){a=min(a,v[0]);b=min(b,v[1]);c=max(c,v[0]);d=max(d,v[1])}if(q.t==='t'){const n=q.s.length*18;a=q.m[4]+q.x-n;c=q.m[4]+q.x+n;b=q.m[5]+q.y-20;d=q.m[5]+q.y+20}return[a-z,b-z,c+z,d+z]};
const allBox=(Q,pad)=>{let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const q of Q){if(q.t==='eye'||q.t==='mouth'){const r=q.r*1.5;a=min(a,q.x[0]-r);b=min(b,q.x[1]-r);c=max(c,q.x[0]+r);d=max(d,q.x[1]+r);continue}const e=qBox(q);a=min(a,e[0]);b=min(b,e[1]);c=max(c,e[2]);d=max(d,e[3])}a=Math.floor(a-pad);b=Math.floor(b-pad);return[a,b,Math.ceil(c+pad)-a,Math.ceil(d+pad)-b]};
/* Q 版比例：頭大一點、身體小一點、眼睛大一點低一點。回傳每個形狀換過位置的清單，和一樣的換算給看診用 */
const CH={h:1.18,b:.90,e:1.22,ey:5,ex:1.06};
const inPoly=(p,x,y)=>{let c=false;for(let i=0,j=p.length-1;i<p.length;j=i++){const a=p[i],b=p[j];if(a[1]>y!==b[1]>y&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
function headOf(Q){let h=null;for(const q of Q)if(q.t==='f'&&q.p.length===1&&q.p[0].length>40){const[a,b,c,d]=qBox(q),x=(a+c)/2,y=(b+d)/2,rx=(c-a)/2,ry=(d-b)/2;if(abs(x)<16&&rx>=34&&y<-118&&y>-172&&(!h||rx*ry>h[2]*h[3]))h=[x,y,rx,ry]}return h}
function chibi(r){const hd=headOf(r.Q);if(!hd)return{...r,hd:null};const ny=hd[1]+hd[3]*.86,H=(x,y)=>[x*CH.h,(y-ny)*CH.h+ny*CH.b+4],B=(x,y)=>[x*CH.b*1.04,y*CH.b],isH=y=>y<ny-6;
 /* 眼睛底下是什麼顏色：深色的臉眼睛外面才墊淺色 */
 r.Q.forEach((q,i)=>{if(q.t!=='eye')return;for(let j=i-1;j>=0;j--){const f=r.Q[j];if(f.t!=='f'||!isHex(f.c)||f.a<.6||!f.p.some(p=>inPoly(p,q.x[0],q.x[1]))||f.k!==null&&!r.C[f.k].p.some(p=>inPoly(p,q.x[0],q.x[1])))continue;q.sf=f.c;break}});
 const EY=r.Q.filter(q=>q.t==='eye'),pat=(b)=>{const x=(b[0]+b[2])/2,y=(b[1]+b[3])/2,R=max(b[2]-b[0],b[3]-b[1])/2;return EY.find(e=>Math.hypot(e.x[0]-x,e.x[1]-y)<5&&R>e.r*.9&&R<e.r*2.3)};
 const Q=r.Q.map(q=>{if(q.t==='eye')return{...q,x:H(q.x[0]*CH.ex,q.x[1]+CH.ey),r:q.r*CH.h*CH.e,hd:1};if(q.t==='mouth')return{...q,x:H(q.x[0],q.x[1]+1),r:q.r*CH.h,hd:1};const b=qBox(q),e=(q.t==='f'||q.t==='s'&&q.p.length===1&&q.p[0].length>20)&&pat(b);if(e){const o=H(e.x[0]*CH.ex,e.x[1]+CH.ey),k=CH.h*(1+(CH.e-1)*.8);e.pc=q.c;return{...q,p:q.p.map(s=>s.map(v=>[o[0]+(v[0]-e.x[0])*k,o[1]+(v[1]-e.x[1])*k])),w:(q.w||0)*k,hd:1}}const h=isH((b[1]+b[3])/2),f=h?H:B,z=h?CH.h:CH.b;if(q.t==='t'){const m=q.m.slice(),p=f(m[4],m[5]);for(let i=0;i<4;i++)m[i]*=z;m[4]=p[0];m[5]=p[1];return{...q,m,hd:h?1:0}}return{...q,p:q.p.map(s=>s.map(v=>f(v[0],v[1]))),w:(q.w||0)*z,hd:h?1:0}});
 const C=r.C.map((c,i)=>{const u=Q.find(q=>q.k===i),f=u&&u.hd===0?B:H;return{...c,p:c.p.map(s=>s.map(v=>f(v[0],v[1])))}});return{Q,C,R:r.R,hd:[...H(hd[0],hd[1]),hd[2]*CH.h,hd[3]*CH.h],H,B,isH,ny}}
/* ---- 光圖 ---- LM[名字]={c:畫布或圖片（上半是光、下半是反光）, w,h, box} */
const LM={},LC=new Map(),LPK=/*@LITS@*/{a:{},m:{}},LAT={};let LSYNC=0;
const mkc=(w,h)=>{const c=document.createElement('canvas');c.width=max(1,w);c.height=max(1,h);return c};
function bakeNow(key,r,box,kind,S=2){const o=PUFF.bake({Q:r.Q,C:r.C,box,S,kind,hd:r.hd,q:1});if(!o)return LM[key]={none:1,box};const c=mkc(o.w,o.h*2),x=c.getContext('2d');x.putImageData(new ImageData(o.px,o.w,o.h*2),0,0);return LM[key]={c,w:o.w,h:o.h,H:o.h,ox:0,oy:0,box,kind}}
function paint(x,Q,C,sel){const P=q=>{x.beginPath();for(const s of q.p){s.forEach((v,i)=>i?x.lineTo(v[0],v[1]):x.moveTo(v[0],v[1]))}},K=k=>{if(k===null||k===undefined)return;K(C[k].up);P(C[k]);x.clip()};x.lineCap=x.lineJoin='round';
 for(const q of Q){if(sel&&!sel(q))continue;if(q.t==='f'||q.t==='s'){x.save();K(q.k);x.globalAlpha=q.a;P(q);if(q.t==='f'){x.fillStyle=q.c;x.fill()}else{x.strokeStyle=q.c;x.lineWidth=q.w;x.stroke()}x.restore()}else if(q.t==='t'){x.save();x.transform(...q.m);x.globalAlpha=q.a;x.fillStyle=q.c;x.font=q.f;x.textAlign=q.al;x.textBaseline=q.bl;x.fillText(q.s,q.x,q.y);x.restore()}}}
/* 平塗的顏色 × 光 + 反光。邊緣先往外多塗一點，乘上去才不會有白邊。給了 out 就畫在那張畫布上，不開新的 */
let SCF=null;const wipe=(c,w,h,grow)=>{if(grow?c.width<w||c.height<h:c.width!==w||c.height!==h){c.width=grow?max(c.width,w):w;c.height=grow?max(c.height,h):h}const x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.imageSmoothingQuality='low';x.clearRect(0,0,w,h);return x};
function compose3(r,m,box,z,sel,out){const w=Math.ceil(box[2]*z),h=Math.ceil(box[3]*z),nl=!m||m.none,F=out?nl?out:SCF||(SCF=mkc(w,h)):mkc(w,h),f=out?wipe(F,w,h,!nl):F.getContext('2d');f.setTransform(z,0,0,z,-box[0]*z,-box[1]*z);paint(f,r.Q,r.C,sel);if(nl)return F;
 const A=out||mkc(w,h),a=out?wipe(A,w,h):A.getContext('2d'),sx=(box[0]-m.box[0])/m.box[2]*m.w,sy=(box[1]-m.box[1])/m.box[3]*m.h,sw=box[2]/m.box[2]*m.w,sh=box[3]/m.box[3]*m.h;for(const[u,v]of[[-1,0],[1,0],[0,-1],[0,1],[0,0]])a.drawImage(F,0,0,w,h,u,v,w,h);a.imageSmoothingQuality='high';
 a.globalCompositeOperation='multiply';a.drawImage(m.c,sx+m.ox,sy+m.oy,sw,sh,0,0,w,h);a.globalCompositeOperation='lighter';a.drawImage(m.c,sx+m.ox,sy+m.oy+m.H,sw,sh,0,0,w,h);a.globalCompositeOperation='destination-in';a.drawImage(F,0,0,w,h,0,0,w,h);return A}
const zNow=()=>{const m=g.getTransform();return Math.hypot(m.a,m.b)},zFit=k=>{for(const z of[.5,.75,1,1.4,2,2.8,4])if(k<=z*1.08)return z;return 4};
/* lk：光圖的名字。口味、顏色不同但形狀一樣的共用一張，算的時候不畫上面的水果 */
function lit(key,fn,kind='prop',t=.35,pad=4,lk=key){if(RCO||LIT0)return fn();let c=LC.get(key);if(!c){const r=record(fn,t);c={r,box:allBox(r.Q,pad)};LC.set(key,c)}let m=LM[lk];if(!m){if(LSYNC){let q=c;if(lk!==key){const f0=fruit;fruit=()=>{};try{const u=record(fn,t);q={r:u,box:allBox(u.Q,pad)}}finally{fruit=f0}}m=bakeNow(lk,q.r,q.box,kind)}else{want(lk);return fn()}}c.u=T;
 const z=zFit(zNow());if(c.z!==z||c.m!==m||!c.pic){lcTrim();c.z=z;c.m=m;c.pic=compose3(c.r,m,c.box,z,0,c.pic||mkc(1,1))}g.drawImage(c.pic,c.box[0],c.box[1],c.box[2],c.box[3])}
/* 光圖檔：每隻動物一張（四個姿勢並排），其他小東西合成一張。用到才載，太久沒用的先丟掉 */
let LIT0=0;function want(key){const an=key.startsWith('an:'),k=an?key.split(':')[1]:'*',B=an?LPK.a[k]:LPK.m[key];if(!B)return 0;const A=LAT[k];if(A&&A.c){A.t=T;if(!LM[key])packIn(k,A.c);return 1}if(!A||A.e<performance.now()){LAT[k]={e:performance.now()+15000,s:performance.now(),t:T};picGet(an?'a_'+k+'.webp':'a__.webp',c=>{LAT[k]={c,t:T};packIn(k,c);const a=Object.keys(LAT).filter(q=>q!=='*'&&LAT[q].c);if(a.length>11){a.sort((x,y)=>LAT[x].t-LAT[y].t);for(const q of a.slice(0,a.length-10)){if(T-LAT[q].t<6)break;/* 正在畫面上的不能丟 */if(LAT[q].c)cFree(LAT[q].c);delete LAT[q];for(const p of['i','a','h0','h1'])delete LM['an:'+q+':'+p]}}})}return performance.now()-LAT[k].s<1600?2:0}
function packIn(k,c){if(k==='*'){for(const q in LPK.m){const[ox,oy,w,h,...box]=LPK.m[q];LM[q]={c,w,h,H:LPK.H,ox,oy,box}}return}let x=0;const B=LPK.a[k],H=c.height/2;['i','a','h0','h1'].forEach((p,i)=>{const b=B[i],w=b[2]*2,h=b[3]*2;LM['an:'+k+':'+p]={c,w,h,H,ox:x,oy:0,box:b};x+=w})}
/* 上好色的圖最多留七十份 */
function lcTrim(){let n=0;for(const c of LC.values())if(c.pic||c.body)n++;if(n<70)return;[...LC.values()].filter(c=>c.pic||c.body).sort((a,b)=>(a.u||0)-(b.u||0)).slice(0,24).forEach(c=>{for(const q of[c.pic,...(c.cv||[])])if(q)q.width=q.height=0;c.cv=c.pic=c.body=c.head=c.post=null;c.z=0;c.m=null})}
/* ---- 動物 ---- 姿勢固定的先畫好存著；頭和身體分開，頭會輕輕晃。會變形的動作（滾、噴水、張嘴）另外畫，光用同一張 */
/* 頭、身體、蓋在臉上的東西各一張。cv 是可以重複用的畫布 */
function partsOf(A,r,m,box,z,cv){const last=r.Q.map(q=>q.t==='eye'||q.t==='mouth').lastIndexOf(true),face=r.Q.filter(q=>q.t==='eye'||q.t==='mouth'),post=r.Q.filter((q,i)=>i>last&&last>=0&&q.p&&face.some(e=>{const b=qBox(q),R=e.r*1.15;return b[0]<e.x[0]+R&&b[2]>e.x[0]-R&&b[1]<e.x[1]+R&&b[3]>e.x[1]-R})),ps2=new Set(post),o=i=>cv&&(cv[i]||(cv[i]=mkc(1,1)));
 A.face=face;A.body=compose3(r,m,box,z,q=>!q.hd&&!ps2.has(q),o(0));A.head=r.hd?compose3(r,m,box,z,q=>q.hd&&!ps2.has(q),o(1)):null;A.post=post.length?compose3(r,m,box,z,q=>ps2.has(q),o(2)):null}
/* 會變形的：畫的時候記下它看了哪些設定（張嘴、開心……），那些設定沒變就用上次畫好的，不必每一格重畫。一個姿勢最多留三份，畫布輪著用 */
const LV=new Map(),nv=v=>v===true?1:v||0;
function liveOf(ck,f,o,t,c,m,z){let L=LV.get(ck);if(!L)LV.set(ck,L=[]);for(const e of L)if(e.z===z&&e.m===m&&e.rd.every(q=>nv(o[q[0]])===q[1])){e.u=T;return e}
 const rd=new Map(),r=chibi(record(()=>f(new Proxy(o,{get:(q,p)=>{const v=q[p];if(typeof p==='string')rd.set(p,nv(v));return v}})),t));let e=L.length<3?null:L.reduce((a,b)=>a.u<b.u?a:b);if(!e)L.push(e={cv:[]});partsOf(e,r,m,c.box,z,e.cv);e.z=z;e.m=m;e.r=r;e.rd=[...rd];e.u=T;return e}
function lvTrim(){for(const[k,L]of LV){for(let i=L.length;i--;)if(T-L[i].u>3||L[i].u>T){for(const c of L[i].cv)if(c)c.width=c.height=0;L.splice(i,1)}if(!L.length)LV.delete(k)}}
setInterval(()=>{if(!document.hidden)lvTrim()},2000);
const AN0={},SIMPLE=new Set(['happy','ask','look','blink','wink','mouth','chew','sad','ec','u','bob']),AMOUTH={};
const poseOf=o=>o.happy?'h'+(Math.floor(T*6)&1):o.ask?'a':'i',POSE={i:[{},.35],a:[{ask:1},.35],h0:[{happy:1},PI/20],h1:[{happy:1},PI*3/20]};
function toyAnimal(k,o){const f=AN0[k];if(RCO||LIT0)return f(o);
 if(REC){const R0=REC,G=g,r=chibi(record(()=>f(o),.35)),M=(q,e)=>{const h=r.hd?e||r.isH(q[1]):0,p=!r.hd?[q[0],q[1]]:h?r.H(e?q[0]*(e===2?CH.ex:1):q[0],q[1]+(e===2?CH.ey:0)):r.B(q[0],q[1]),z=!r.hd?1:h?CH.h*(e===2?CH.e:1):CH.b;return recP(p[0],p[1],q[2]*z,q[3]*z)};g=G;for(const e of r.R.e)R0.e.push(M(e,2));for(const b of r.R.b)R0.b.push(M(b,0));R0.p=R0.p||r.R.p;R0.w=R0.w||r.R.w;if(r.R.m)R0.m=M(r.R.m,1);return}
 const col=LOOK[k]||'',odd=Object.keys(o).some(q=>o[q]!==undefined&&!SIMPLE.has(q)),ps=poseOf(o),key='an:'+k+':'+ps,ck=key+':'+col;if(AMOUTH[k]===undefined){const a=record(()=>f({mouth:.7}),.35).Q,b=record(()=>f({}),.35).Q;AMOUTH[k]=a.length!==b.length||a.some((q,i)=>q.p&&JSON.stringify(q.p)!==JSON.stringify(b[i].p))?1:0}
 let c=LC.get(ck);if(!c){const r=chibi(record(()=>f(POSE[ps][0]),POSE[ps][1]));c={r,box:allBox(r.Q,6)};LC.set(ck,c)}let m=LM[key];if(!m){if(LSYNC)m=bakeNow(key,c.r,c.box,'toy');else{if(want(key)===2&&g===main)return;if(!(m=LM[key]))return f(o)}}c.u=T;if(LAT[k])LAT[k].t=T;
 const z=zFit(zNow()),live=odd||AMOUTH[k]&&((o.mouth||0)>.05||o.chew||o.happy);let r=c.r,A=c;
 if(live){A=liveOf(ck,f,o,POSE[ps][1],c,m,z);r=A.r}else if(c.z!==z||c.m!==m||!c.body){lcTrim();c.z=z;c.m=m;partsOf(c,r,m,c.box,z,c.cv||(c.cv=[]))}
 const b=c.box,D=p=>p&&g.drawImage(p,b[0],b[1],b[2],b[3]);D(A.body);g.save();if(r.hd){const y=r.ny*CH.b;g.translate(0,y);g.rotate(o.bob===0?0:sin(T*1.7+k.length)*.028);g.translate(0,-y)}D(A.head);const sf=sfFace;for(const q of A.face){if(q.t==='eye'){sfFace=q.sf;eye(q.x[0],q.x[1],q.r,o,q.wh)}else mouth(q.x[0],q.x[1],q.r,o)}sfFace=sf;D(A.post);g.restore()}
for(const k in AN){AN0[k]=AN[k];AN[k]=o=>toyAnimal(k,o||{})}
/* 風景：每種風景的小物件輪著用，才不用每一格都算新的 */
for(const k in DECO)for(const[q,n]of[['f',13],['m',6],['h',2]]){const f=DECO[k][q];if(!f)continue;DECO[k][q]=i=>{const j=m4(i,n);lit('de:'+k+':'+q+j,()=>f(j),'prop')}}
{const c0=cart;cart=function(x,y,s,o={}){if(RCO||LIT0)return c0(x,y,s,o);const b=bellA;at(x,y,s,()=>{bellA=0;lit('cart'+(o.flags||0),()=>c0(0,0,1,{flags:o.flags}),'prop');bellA=b})}}
/* ---- 其他小東西 ---- 畫在原點的：litO；第一到第三個參數是 x、y、大小的：litP */
const litO=(n,f,lk)=>(...a)=>RCO||LIT0?f(...a):lit(n+a.join(),()=>f(...a),'prop',.35,4,lk||n+a.join()),litP=(n,f,key=a=>a.join())=>(x,y,s,...a)=>RCO||LIT0?f(x,y,s,...a):at(x,y,s,()=>lit(n+key(a),()=>f(0,0,1,...a)));
jug=litO('jug:',jug,'jug');sauceB=litO('sau:',sauceB,'sau');tub=litO('tub:',tub,'tub');shaker=litO('shk:',shaker,'shk');ball=litO('bal:',ball,'bal');
{const f0=fruit;fruit=function(k,s=1){if(RCO||LIT0)return f0(k,s);at(0,0,s,()=>lit('fru:'+k,()=>f0(k,1)))}}
castleArt=litP('cas:',castleArt);slide=litP('sli:',slide);cornBox=litP('cor:',cornBox);
{const b0=balloon;balloon=function(x,y,s,i=0,face=true){if(RCO||LIT0)return b0(x,y,s,i,face);const j=m4(i,35);at(x,y,s,()=>{g.beginPath();g.moveTo(0,46);g.bezierCurveTo(-10,70,12,86,sin(T*2+i)*8,118);g.strokeStyle='rgba(120,80,60,.65)';g.lineWidth=2.4;g.stroke();lit('blo:'+j+(face?1:0),()=>{const S0=st;st=(c,w)=>{if(c==='rgba(120,80,60,.65)')return;if(c===undefined&&sfB==='open'){sfB='shape';sfL=BC[((j%7)+7)%7][2]}S0(c,w)};try{b0(0,0,1,j,face)}finally{st=S0}},'prop',.35,4,'blo:'+j%5+(face?1:0))},sin(T*1.3+i)*.08)}}
{const c0=clinicB;clinicB=function(x,y,s,on=0,label=1){if(RCO||LIT0)return c0(x,y,s,on,label);at(x,y,s,()=>{if(on)el(0,-90,176+sin(T*4)*7,136+sin(T*4)*6,'rgba(255,240,150,.5)');lit('clb:'+on+label,()=>{const e0=el;el=(...a)=>a[4]==='rgba(255,240,150,.5)'?0:e0(...a);try{c0(0,0,1,on,label)}finally{el=e0}},'prop')})}}
{const b0=btnDraw;btnDraw=function(){for(const[k,x,y,r0]of btns()){const r=r0*(btnDraw.on===k?.9:1);el(x,y+r*.14,r*1.02,r*1.02,'rgba(90,50,30,.22)');at(x,y,r/34,()=>lit('btn:'+k,()=>{const B=btns,o=btnDraw.on;btns=()=>[[k,0,0,34]];btnDraw.on=0;const e0=el;el=(...a)=>a[4]==='rgba(90,50,30,.3)'?0:e0(...a);try{b0()}finally{btns=B;btnDraw.on=o;el=e0}},'prop'))}};btnDraw.on=b0.on}
{const a0=awning;awning=function(x,y,w,h,n){if(RCO||LIT0||w<400)return a0(x,y,w,h,n);const k=560/w;at(x,y,1/k,()=>lit('awn:'+n+':'+Math.round(h*k),()=>a0(0,0,560,h*k,n)))}}
/* 櫃台：一條一條的木板，前緣圓圓的，中間有一圈光 */
const TBL={};function table(y,h=H-y){const d=min(devicePixelRatio||1,2),k=[W,Math.round(h),d].join();let c=TBL[k];if(!c){for(const q in TBL)delete TBL[q];c=TBL[k]=mkc(W*d,(h+10)*d);const x=c.getContext('2d');x.scale(d,d);x.translate(0,8);const G=(a,b,...s)=>{const q=x.createLinearGradient(0,a,0,b);s.forEach((v,i)=>q.addColorStop(i/(s.length-1),v));return q};
  x.fillStyle=G(0,h,'#f4d2a0','#eebf85','#dfa468');x.fillRect(0,0,W,h);const n=max(3,Math.round(h/74)),H2=h/n;for(let i=0;i<n;i++){const a=i*H2;x.fillStyle=G(a,a+H2,'rgba(255,240,212,.34)','rgba(255,236,200,.05)','rgba(150,84,40,.13)');x.fillRect(0,a,W,H2);x.fillStyle='rgba(120,64,30,.26)';x.fillRect(0,a+H2-2,W,2);x.fillStyle='rgba(255,246,226,.5)';x.fillRect(0,a+H2,W,1.6);
   for(let j=0;j<3;j++){const X=(sr(i*7+j)*1.3-.1)*W;x.fillStyle='rgba(120,64,30,.18)';x.fillRect(X,a,1.6,H2-2);x.fillStyle='rgba(255,246,226,.35)';x.fillRect(X+1.6,a,1.2,H2-2)}
   for(let j=0;j<9;j++){const Y=a+H2*(.15+sr(i*31+j)*.7),X=sr(i*17+j)*W,L=60+sr(i*5+j)*200;x.strokeStyle='rgba(150,86,44,'+(.05+sr(i+j)*.08)+')';x.lineWidth=1.2+sr(j+i*3)*1.6;x.beginPath();x.moveTo(X,Y);x.quadraticCurveTo(X+L/2,Y+(sr(i+j*9)-.5)*9,X+L,Y);x.stroke()}}
  let q=x.createRadialGradient(W/2,h*.42,20,W/2,h*.42,W*.55);q.addColorStop(0,'rgba(255,250,232,.50)');q.addColorStop(.55,'rgba(255,240,210,.12)');q.addColorStop(1,'rgba(120,60,40,.16)');x.fillStyle=q;x.fillRect(0,0,W,h);
  x.fillStyle=G(8,34,'rgba(110,56,26,.26)','rgba(110,56,26,0)');x.fillRect(0,8,W,26);x.fillStyle=G(-8,10,'#ffe2b4','#eab87c','#c98a50','#b0703c');x.beginPath();x.roundRect(-20,-8,W+40,18,9);x.fill();x.fillStyle='rgba(255,250,236,.6)';x.fillRect(0,-5.5,W,2)}
 g.drawImage(c,0,y-8,W,h+10)}
