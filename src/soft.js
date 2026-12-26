/* ========== 霧面公仔的畫法：沒有黑框，每個形狀自己帶柔光 ==========
 所有的動物、冰品、機器、風景都用 el rr pa st ln blob 這幾支畫，換掉這幾支就整個遊戲一起換 */
const SFT={},SFO={};let sfL=null,sfB=null;
const sfRGB=h=>{if(h.length===4)h='#'+h[1]+h[1]+h[2]+h[2]+h[3]+h[3];return[1,3,5].map(i=>parseInt(h.slice(i,i+2),16))};
const sfMix=(a,b,t)=>'rgb('+a.map((v,i)=>Math.round(v+(b[i]-v)*t)).join(',')+')';
/* 一個顏色一份漸層，用單位圓畫好，之後只要縮放，不用每一格重做 */
function softG(f){let q=SFT[f];if(q)return q;const c=sfRGB(f),l=(c[0]*.3+c[1]*.59+c[2]*.11)/255,hot=[255,250,240],deep=[c[0]*.80-6,c[1]*.68-6,c[2]*.70].map(v=>max(0,v));q=g.createRadialGradient(-.34,-.46,.05,-.12,-.16,1.42);q.addColorStop(0,sfMix(c,hot,.20+.16*(1-l)));q.addColorStop(.34,sfMix(c,hot,.05));q.addColorStop(.62,sfMix(c,deep,.10));q.addColorStop(1,sfMix(c,deep,.62));return SFT[f]=q}
const softLine=f=>SFO[f]||(SFO[f]=(()=>{const c=sfRGB(f),d=[c[0]*.70,c[1]*.55,c[2]*.55].map(v=>Math.round(v));return`rgba(${d},.42)`})());
const isHex=f=>typeof f==='string'&&f[0]==='#'&&(f.length===7||f.length===4);
/* 只有真的蓋住一塊面積的形狀才打光；小點維持平塗 */
function softFill(f,x,y,rx,ry){softFill1(f,x,y,rx,ry);sfB='shape';sfL=f}
function softFill1(f,x,y,rx,ry){if(!isHex(f)||max(rx,ry)<5){g.fillStyle=f;g.fill();return}g.save();g.translate(x,y);g.scale(max(rx,.5),max(ry,.5));g.fillStyle=softG(f);g.fill();g.restore()}
el=function(x,y,rx,ry,f,r=0){g.beginPath();g.ellipse(x,y,max(rx,.01),max(ry,.01),r,0,7);if(f){sfL=f;if(min(rx,ry)>30&&isHex(f))sfFace=f;softFill(f,x,y,rx,ry)}sfB='shape'};
rr=function(x,y,w,h,r,f){g.beginPath();g.roundRect(x,y,w,h,r);if(f){sfL=f;softFill(f,x+w/2,y+h/2,w*.62,h*.62)}sfB='shape'};
/* 路徑的範圍邊畫邊記，不用另外量 */
let bx0=0,bx1=0,by0=0,by1=0,trk=0,sfC=0;
{const P=CanvasRenderingContext2D.prototype,see=(x,y)=>{if(x<bx0)bx0=x;if(x>bx1)bx1=x;if(y<by0)by0=y;if(y>by1)by1=y};
 for(const[n,k]of[['moveTo',[0]],['lineTo',[0]],['quadraticCurveTo',[0,2]],['bezierCurveTo',[0,2,4]]]){const o=P[n];P[n]=function(...a){if(trk)for(const i of k)see(a[i],a[i+1]);return o.apply(this,a)}}
 const a=P.arc;P.arc=function(x,y,r,...q){if(q[1]-q[0]>6.2||q[0]-q[1]>6.2)sfC=1;if(trk){see(x-r,y-r);see(x+r,y+r)}return a.call(this,x,y,r,...q)};const e=P.ellipse;P.ellipse=function(x,y,rx,ry,...q){if(abs(q[2]-q[1])>6.2)sfC=1;if(trk){see(x-rx,y-ry);see(x+rx,y+ry)}return e.call(this,x,y,rx,ry,...q)};
 for(const n of['closePath','roundRect','rect']){const o=P[n];P[n]=function(...q){sfC=1;return o.apply(this,q)}}
 const f=P.fill;P.fill=function(...q){const t=this.fillStyle;sfB='shape';sfL=typeof t==='string'&&t[0]==='#'?t:null;return f.apply(this,q)}}
pa=function(f,fn){g.beginPath();if(f&&isHex(f)){bx0=by0=1e9;bx1=by1=-1e9;trk=1;fn();trk=0;sfL=f;if(min(bx1-bx0,by1-by0)>64)sfFace=f;softFill(f,(bx0+bx1)/2,(by0+by1)/2,(bx1-bx0)*.58,(by1-by0)*.58);sfB='shape'}else{fn();if(f){g.fillStyle=f;g.fill();sfB='shape';sfL=null}else sfB='open'}};
/* 黑框改成同色系的淡淡一圈；真正的線（嘴巴、鬍鬚、電線）照畫 */
st=function(c=INK,w=2.4){const k=sfB;if(c===INK){if(k==='shape'){if(!sfL||!isHex(sfL)||w<1)return;c=softLine(sfL);w=min(w,2.6)*.8}else if(w>=8){c='rgba(105,58,44,.30)';w*=.97}else if(sfC&&k!=='line'){c='rgba(110,62,46,.34)';w=min(w,3)*.8}else c='#7d5038'}g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke()};
ln=function(p,c,w){g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));sfB='line';st(c,w)};
{const o=CanvasRenderingContext2D.prototype.beginPath;CanvasRenderingContext2D.prototype.beginPath=function(){sfB='free';sfC=0;return o.call(this)}}
blob=function(x,y,rx,ry,c,d,r=0){if(REC)REC.b.push(recP(x,y,rx,ry));el(x,y,rx,ry,c,r);st()};
/* 五官：跟小羽同一種大圓眼，沒有眼白；深色的動物眼睛外面墊一圈淺色，才看得清楚 */
let sfFace='#ffffff';
const sfDark=f=>{if(!isHex(f))return 0;const c=sfRGB(f);return(c[0]*.3+c[1]*.59+c[2]*.11)/255<.42};
eye=function(x,y,r,o,white=true){if(REC)REC.e.push(recP(x,y,r,r));const E='#3a2119',L=(c,w,fn)=>{g.beginPath();fn();g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke()},dk=o.ec?1:sfDark(sfFace),lc=o.ec||(dk?'#fff3df':'#4a2a20');
 if(o.sad&&!o.happy){const k=x<0?-1:1;L(lc,r*.26,()=>{g.moveTo(x-k*r*.8,y-r*1.75);g.quadraticCurveTo(x,y-r*1.72,x+k*r*.7,y-r*1.28)})}
 if(o.wink&&x*o.wink>0&&!o.happy)return L(lc,r*.3,()=>{g.moveTo(x-r*.78,y+r*.1);g.quadraticCurveTo(x,y+r*.72,x+r*.78,y+r*.1)});
 if(o.happy)return L(lc,r*.32,()=>{g.moveTo(x-r*.88,y+r*.34);g.bezierCurveTo(x-r*.55,y-r*.66,x+r*.55,y-r*.66,x+r*.88,y+r*.34)});
 if(o.blink)return L(lc,r*.3,()=>{g.moveTo(x-r*.84,y);g.quadraticCurveTo(x,y+r*.6,x+r*.84,y)});
 const l=o.look||[0,0],a=x+l[0]*r*.13,b=y+l[1]*r*.12,q=white?1:1.12,c=(X,Y,A,B,f)=>{g.beginPath();g.ellipse(X,Y,A,B,0,0,7);g.fillStyle=f;g.fill()};if(dk)c(x,y,r*1.22*q,r*1.30*q,o.ec||'#e9cba6');
 const A=r*.86*q,B=r*.98*q;c(a,b,A,B,E);g.save();g.beginPath();g.ellipse(a,b,A*.9,B*.91,0,0,7);g.clip();c(a,b+B*.95,A*.95,B*.6,'#9a5a30');g.restore();c(a-A*.31+l[0]*r*.05,b-B*.37,A*.33,B*.32,'#fff');c(a+A*.35,b+B*.4,A*.155,B*.137,'#fff')};
mouth=function(x,y,w,o){const m=o.chew?.25+.25*sin(T*16):(o.mouth||0),L=(fn,W2)=>{g.beginPath();fn();g.strokeStyle='#7a3f33';g.lineWidth=W2;g.lineCap=g.lineJoin='round';g.stroke()};
 if(m>.06||o.happy){const q=max(m,o.happy?.6:0),h=w*2*q,P=()=>{g.beginPath();g.moveTo(x-w*.86,y-w*.04);g.quadraticCurveTo(x,y+w*.12,x+w*.86,y-w*.04);g.quadraticCurveTo(x+w*1.1,y-w*.04,x+w*1.02,y+h*.24);g.quadraticCurveTo(x+w*.82,y+h,x,y+h);g.quadraticCurveTo(x-w*.82,y+h,x-w*1.02,y+h*.24);g.quadraticCurveTo(x-w*1.1,y-w*.04,x-w*.86,y-w*.04);g.closePath()};P();g.fillStyle='#a93c3c';g.fill();g.save();P();g.clip();g.beginPath();g.ellipse(x,y+h,w*.66,w*.7*q+2,0,0,7);g.fillStyle='#ff9a94';g.fill();g.restore()}
 else if(o.sad)L(()=>{g.moveTo(x-w*.6,y+w*.46);g.quadraticCurveTo(x,y-w*.3,x+w*.6,y+w*.46)},2.8);else L(()=>{g.moveTo(x-w*.72,y);g.quadraticCurveTo(x,y+w*.74,x+w*.72,y)},2.8)};
/* 手臂：一條圓滑的軟管，不是折線 */
paws=function(o,c){if(c[0]==='r'&&c.endsWith(',0)'))return;if(REC)REC.p=1;for(const k of[-1,1]){el(k*24,-6,21,12,c);st()}const u=o.happy?sin(T*10)*8:0,up=o.happy||o.ask,d=isHex(c)?sfMix(sfRGB(c),[90,45,40],.22):c;
 for(const k of[-1,1]){const P=()=>{g.beginPath();if(up){g.moveTo(k*36,-78);g.bezierCurveTo(k*52,-80,k*63,-92,k*62,-116+u*k)}else{g.moveTo(k*36,-80);g.bezierCurveTo(k*50,-74,k*55,-58,k*40,-44)}};g.lineCap=g.lineJoin='round';P();g.strokeStyle=d;g.lineWidth=23;g.stroke();P();g.strokeStyle=c;g.lineWidth=20.5;g.stroke();g.save();g.translate(-1.6,-1.8);P();g.strokeStyle='rgba(255,250,240,.16)';g.lineWidth=11;g.stroke();g.restore()}sfB='line'};
/* 畫得太慢（平均一格超過 27 毫秒）就把解析度降一點；快的機器不受影響 */
let sfQ=0,sfN=0,sfS=0,sfP=0;
/* 進度卡一定用完整的解析度，QR code 才夠清楚 */
{const e0=enter;enter=function(s,a){const c=scene==='card';e0(s,a);if(window.sfLow&&c!==(s==='card'))size()}}
function sfPace(ms){const d=ms-sfP;sfP=ms;if(sfQ)return;if(d>250||d<=0||document.hidden||tr){sfN=sfS=0;return}sfN++;sfS+=d;if(sfN>=150){const a=sfS/sfN;sfN=sfS=0;if(a>27&&(devicePixelRatio||1)>1.5){sfQ=1;window.sfLow=1;size()}}}
