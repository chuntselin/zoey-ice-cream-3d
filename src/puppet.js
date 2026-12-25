/* ========== 小羽公仔：頭、辮子、身體、手、腳是分開的圖，動作由這裡轉 ==========
 圖和位置在 zoey.js（art3d/zoey.py 算出來）。座標：腳底中間是 (250,925)，一格 .285 倍；五官由程式畫，表情不用另外算圖 */
const ZI={},ZP=window.ZPOS||{};
{const a=window.ZART||{},ks=Object.keys(a);let n=0;for(const k of ks){const i=new Image(),ok=()=>{if(++n===ks.length){GI=ZI;DI=ZI}};i.onload=()=>i.decode?i.decode().then(ok,ok):ok();i.src=a[k];ZI[k]=i}}
const zpic=(k,x=0,y=0)=>{const i=ZI[k];if(i&&i.complete&&i.naturalWidth)g.drawImage(i,ZP[k][0]+x,ZP[k][1]+y)};
const zrot=(px,py,a,fn)=>{g.save();g.translate(px,py);g.rotate(a);g.translate(-px,-py);fn();g.restore()};
/* 眼睛和嘴巴：m 是臉上的位置和兩個方向（正面、側面各一組） */
function qEye(m,o,k){g.save();g.translate(250+m[0]+(o.look?o.look[0]*3:0),286+m[1]+(o.look?o.look[1]*3:0));g.transform(m[2],m[3],m[4],m[5],0,0);
 if(o.happy||o.blink){const u=o.happy?-1:1,y=o.happy?.34:-.05;g.beginPath();g.moveTo(-1,y);g.bezierCurveTo(-.62,y+u*.98,.62,y+u*.98,1,y);g.restore();g.strokeStyle='#4a2a20';g.lineWidth=10.5;g.lineCap='round';g.stroke();return}
 const c=(x,y,a,b,f)=>{g.beginPath();g.ellipse(x,y,a,b,0,0,7);g.fillStyle=f;g.fill()};c(0,0,1,1,'#38201a');g.save();g.beginPath();g.ellipse(0,0,.9,.91,0,0,7);g.clip();c(0,.95,.95,.62,'#9a5a30');g.restore();c(-.31,-.37,.33,.32,'#fff');c(.35,.4,.155,.137,'#fff');g.restore()}
function qMouth(m,kind,q=1){g.save();g.translate(250+m[0],286+m[1]);g.transform(m[2],m[3],m[4],m[5],0,0);g.translate(0,-15);g.scale(.95,.95);const P=()=>{g.beginPath();g.moveTo(-37,-9);g.bezierCurveTo(-18,-1,18,-1,37,-9);g.bezierCurveTo(45,-11,46,-2,44,7);g.bezierCurveTo(39,38*q,20,51*q,0,51*q);g.bezierCurveTo(-20,51*q,-39,38*q,-44,7);g.bezierCurveTo(-46,-2,-45,-11,-37,-9);g.closePath()};
 if(kind==='smile'){g.beginPath();g.moveTo(-25,0);g.bezierCurveTo(-15,18,15,18,25,0);g.strokeStyle='#7a3f33';g.lineWidth=7;g.lineCap='round';g.stroke()}
 else if(kind==='oh'){g.beginPath();g.ellipse(0,12,15,18,0,0,7);g.fillStyle='#a93c3c';g.fill();g.save();g.clip();g.beginPath();g.ellipse(0,28,12,9,0,0,7);g.fillStyle='#ff9a94';g.fill();g.restore()}
 else{P();g.fillStyle='#a93c3c';g.fill();g.save();P();g.clip();g.beginPath();g.ellipse(0,48*q,29,21*q,0,0,7);g.fillStyle='#ff9a94';g.fill();g.restore()}g.restore()}
/* 頭：v 是 f 正面或 s 側面 */
function qHead(o,v='f'){const F=ZP.face&&ZP.face[v],ta=(tail[0].a||0)*.55,tb=(tail[1].a||0)*.55;if(!F)return;const back=()=>v==='s'?zrot(479,326,tb,()=>zpic('tsF')):(zrot(-25,326,ta,()=>zpic('tfR')),zrot(525,326,tb,()=>zpic('tfL')));
 zrot(250,510,(o.tilt||0)+sin(T*1.6)*.02,()=>{if(o.part!=='face')back();if(o.part==='back')return;zpic(v==='s'?'hs':'hf');if(v==='s')zrot(35,326,ta,()=>zpic('tsN'));const e={happy:o.happy,blink:!o.happy&&(o.blink||blinkOf(1)),look:o.look};for(const k of['eR','eL'])qEye(F[k],e);
  const m=o.say||(o.happy||o.cheer||o.push||o.open?'open':'smile');qMouth(F.m,m,o.happy?1.06:1);if(o.crown)at(v==='s'?262:250,20,2.25,()=>CR[o.crown].draw(),v==='s'?.05:0)})}
zHead=o=>qHead(o,o.push?'s':'f');
/* 三種衣服共用同一套動作 */
const zShade=(x,y,w,h)=>{g.fillStyle='rgba(80,45,30,.16)';g.beginPath();g.ellipse(x,y,w,h,0,0,7);g.fill()};
function zFig(x,y,s,o,fit){const k=.285*s,w=o.walk||0,ph=o.ph||0,up=o.cheer||o.wave||o.tw!==undefined,bob=o.push&&w>.12?-abs(sin(ph))*7:sin(T*2.2)*2.4,img=(n,dx=0,dy=0)=>fit.d?g.drawImage(gowned(n,fit.d),ZP[n][0]+dx,ZP[n][1]+dy):zpic(n,dx,dy);
 zShade(x,y+2,60*s,10*s);g.save();g.translate(x,y);g.scale(k,k);if(o.tw!==undefined){const c=cos(o.tw);g.scale((c<0?-1:1)*max(.3,abs(c)),1)}g.translate(-250,-925);
 if(o.push){const q=w>.12?sin(ph)*.44:0,l=w>.12?cos(ph):0;for(const[n,m]of[[36,-1],[-36,1]])zrot(250+n,758,-q*m,()=>zpic(fit.leg,n,m>0?-max(0,l)*16:-max(0,-l)*16));qHead({...o,part:'back'},'s');img(fit.side,0,bob);g.translate(0,bob);qHead({...o,part:'face'},'s');g.restore();return}
 qHead({...o,part:'back'});const a=up?.02+.17*sin(T*8.5):0;
 if(o.hug){zpic('chL',0,bob);img(fit.front);g.translate(0,bob);qHead({...o,part:'face'});zpic('chR',0,sin(T*3)*3);g.restore();return}
 if(up){const one=o.wave&&!o.cheer;zrot(202,560,a+.06,()=>zpic(fit.arm+'uR'));zrot(298,560,-a-.06,()=>{if(fit.w)at(512,470,2.3,()=>WD[fit.w].draw(),.2);zpic(fit.arm+'uL')})}
 else{zpic(fit.arm+'rR');zpic(fit.arm+'rL')}
 img(o.tw!==undefined&&fit.twirl?fit.twirl:fit.front);if(!up)zpic('ih');g.translate(0,bob);qHead({...o,part:'face'});g.restore()}
const FITS={day:{front:'sf',side:'ss',arm:'s',leg:'lp'},coat:{front:'cf',side:'ss',arm:'c',leg:'lp'}};
zoey=function(x,y,s,o={}){const W2=wearing(o);if(W2)return zoeyGown(x,y,s,o,W2);zFig(x,y,s,o,FITS.day)};
zoeyGown=function(x,y,s,o,W2){if(gKey!==W2.d){gKey=W2.d;trimGC(gKey)}zFig(x,y,s,{...o,crown:W2.c,happy:o.happy||o.tw!==undefined},{front:'gf',side:'gs',twirl:'gt',arm:'g',leg:'lw',d:W2.d,w:W2.w})};
zoeyDoc=function(x,y,s,o={}){if(!DI)return zoey(x,y,s,{cheer:o.cheer,happy:o.happy});zFig(x,y,s,{...o,crown:PX.o&&PX.o.c},FITS.coat)};
zoeyHands=function(x,y,s){const k=.285*s;g.save();g.translate(x,y);g.scale(k,k);g.translate(-250,-925);zpic('ih');g.restore()};
/* 衣服的花布：底圖留皺褶，花樣和滾邊各用一張遮罩疊上去 */
gowned=function(n,d){const k=d+n;if(GC[k])return GC[k];const b=ZI[n],w=b.naturalWidth,h=b.naturalHeight,c=document.createElement('canvas'),m=document.createElement('canvas');c.width=m.width=w;c.height=m.height=h;const x=c.getContext('2d'),y=m.getContext('2d');x.drawImage(b,0,0);x.globalCompositeOperation='multiply';const D=DR[d];
 for(const[s,f]of[['_a',D.p||(D.p=D.t())],['_b',D.b]]){y.globalCompositeOperation='source-over';y.clearRect(0,0,w,h);y.drawImage(ZI[n+s],0,0,w,h);y.globalCompositeOperation='source-in';const ox=ZP[n][0],oy=ZP[n][1];y.save();y.translate(-ox,-oy);y.fillStyle=typeof f==='string'?f:y.createPattern(f,'repeat');y.fillRect(ox,oy-20,w,h+40);y.restore();x.drawImage(m,0,0)}return GC[k]=c};
/* 一家三口：爸爸、媽媽牽著小羽 */
family=function(x,y,s){s*=1.04;const k=.285*s,hop=(q)=>-abs(sin(T*3+q))*10;zShade(x-131*s,y+2,74*s,11*s);zShade(x+131*s,y+2,62*s,11*s);g.save();g.translate(x,y);g.scale(k,k);g.translate(-250,-925);zpic('dad',-460,-178+hop(.5));zpic('mom',460,-178+hop(1.1));g.restore();zoey(x,y,s,{cheer:1,happy:1,wear:null})};
