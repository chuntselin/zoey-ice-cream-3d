/* ========== 會變形的東西（機器、做到一半的冰品）的立體感 ==========
 沒辦法先算好光圖，所以每一格先畫到旁邊的畫布，用剪影模糊一點再錯開，左上角補亮、右下角補暗，看起來就是厚厚的。畫的時候不描黑邊 */
const RLC=[];let RLon=0,RLoff=0;
const rlCan=(i,w,h)=>{let c=RLC[i];if(!c||c.width<w||c.height<h)c=RLC[i]=mkc(max(w,c?c.width:0),max(h,c?c.height:0));const x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-over';x.globalAlpha=1;x.clearRect(0,0,w+1,h+1);return x};
function relief(fn,b,R=11,k=1){if(RCO||RLon||RLoff||window.sfLow)return fn();const z=min(2.4,zNow()),w=Math.ceil(b[2]*z),h=Math.ceil(b[3]*z);if(w<8||h<8)return fn();const f=rlCan(0,w,h),o=g,s0=st;f.setTransform(z,0,0,z,-b[0]*z,-b[1]*z);f.lineCap=f.lineJoin='round';g=f;RLon=1;
 st=(c=INK,w=2.4)=>{if(c===INK&&(sfB==='shape'||sfB==='free'&&sfC)){g.strokeStyle='rgba(110,62,46,.13)';g.lineWidth=min(w,2.4)*.8;g.lineCap=g.lineJoin='round';g.stroke();return}s0(c,w)};
 let er=null;try{fn()}catch(e){er=e}g=o;st=s0;RLon=0;if(er)throw er;
 const q=.25,mw=Math.ceil(w*q),mh=Math.ceil(h*q),sw=Math.ceil(mw/4),sh=Math.ceil(mh/4),d=R*z*q,F=RLC[0],m=rlCan(1,mw,mh);m.drawImage(F,0,0,w,h,0,0,mw,mh);m.globalCompositeOperation='source-in';m.fillStyle='#ffffff';m.fillRect(0,0,mw,mh);
 const s=rlCan(2,sw,sh);s.imageSmoothingQuality='high';s.drawImage(RLC[1],0,0,mw,mh,0,0,sw,sh);
 const a=rlCan(3,mw,mh);a.drawImage(RLC[1],0,0,mw,mh,0,0,mw,mh);a.globalCompositeOperation='source-in';a.fillStyle='#6a2c3c';a.fillRect(0,0,mw,mh);a.globalCompositeOperation='destination-out';a.drawImage(RLC[2],0,0,sw,sh,-d*.8,-d,mw,mh);
 const l=rlCan(4,mw,mh);l.drawImage(RLC[1],0,0,mw,mh,0,0,mw,mh);l.globalCompositeOperation='destination-out';l.drawImage(RLC[2],0,0,sw,sh,d*.7,d*.9,mw,mh);
 const sm=.30+.70*cl((max(w,h)-130)/300);f.setTransform(1,0,0,1,0,0);f.globalCompositeOperation='source-atop';f.globalAlpha=.40*k*sm;f.drawImage(RLC[3],0,0,mw,mh,0,0,w,h);f.globalAlpha=.62*k*sm;f.drawImage(RLC[4],0,0,mw,mh,0,0,w,h);f.globalCompositeOperation='source-over';f.globalAlpha=1;
 g.drawImage(F,0,0,w,h,b[0],b[1],b[2],b[3])}
/* 機器有多大：第一次和每半秒量一次，只會變大 */
const RLB={};function reliefM(key,fn){let q=RLB[key];if(!q||T-q.t>.5||T<q.t){let b=[-130,-175,260,340];try{const r=record(fn),e=r.Q.length?allBox(r.Q,14):b,x0=min(b[0],e[0]),y0=min(b[1],e[1]);b=[x0,y0,max(b[0]+b[2],e[0]+e[2])-x0,max(b[1]+b[3],e[1]+e[3])-y0]}catch(e){}if(q){const c=q.b,x0=min(b[0],c[0]),y0=min(b[1],c[1]);b=[x0,y0,max(b[0]+b[2],c[0]+c[2])-x0,max(b[1]+b[3],c[1]+c[3])-y0]}b[2]=min(b[2],760);b[3]=min(b[3],760);q=RLB[key]={b,t:T}}relief(fn,q.b)}
{const d0=drawPop;drawPop=function(p,x,y,s,r=0){if(RCO||RLon||RLoff)return d0(p,x,y,s,r);at(x,y,s,()=>relief(()=>d0(p,0,0,1,0),[-190,-232,380,464],12),r)}}
