/* ========== 3D 的地圖、小島、遊樂園、爆米花機、手指 ========== */
const MTH=['green','green','savanna','green','tropic','snow','desert','desert','savanna','desert','green','tropic','green','desert','green','green','tropic','green','savanna','snow'];
/* 同一張圖的剪影：白的當浪花、深藍的當影子 */
const SIL={};function silOf(n,c){const k=n+c;if(SIL[k])return SIL[k];const q=PIC[n],o=mkc(q.c.width>>1,q.c.height>>1),x=o.getContext('2d');x.drawImage(q.c,0,0,o.width,o.height);x.globalCompositeOperation='source-in';x.fillStyle=c;x.fillRect(0,0,o.width,o.height);return SIL[k]=o}
function landPic(b,mid,u){const n='m_'+MTH[b]+(port?'P':'L');if(!picOn(n))return false;const c=mXY(mid,0),q=PIC[n],k=100*u,put=(i,z,dy)=>{const e=k*z;g.drawImage(i,c[0]-q.w/2*e,c[1]-(q.u-(q.u-q.d)/2*(1-1/z))*e+dy,q.w*e,(q.u+q.d)*e)};g.save();g.globalAlpha=.20;put(silOf(n,'#0f5f80'),1.03,20*u);for(const[z,a]of[[1.075,.22],[1.04,.5]]){g.globalAlpha=a*(.75+.25*sin(T*1.3+z*40+b));put(silOf(n,'#ffffff'),z+sin(T*1.1+z*30)*.006,3*u)}g.restore();put(q.c,1,0);return true}
/* 地圖上的一站：立體的小圓盤 */
function nodeDisc(i,ok){const n=i<done?'tokg':ok?'tokp':'tokx';if(!picOn(n))return false;el(0,10,56,52,'rgba(60,60,40,.22)');return pic3(n,0,0,100)}
{const s0=star;star=function(r,c){if(!RCO&&r>=12&&(c==='#ffc531'||c==='#e3dccf'||c==='#e6dccf')){const n=c==='#ffc531'?'stargold':'stargrey',q=picOn(n);if(q){pic3(n,0,0,r*2.42);sfB='line';return}}s0(r,c)}}
{const i0=isleIcon;isleIcon=function(b){if(ISLI[b]&&ISLI[b].z)return ISLI[b];const q=picOn('isle'+b);if(!q)return i0(b);const c=mkc(260,260),x=c.getContext('2d'),k=260/3.0;x.imageSmoothingQuality='high';x.drawImage(q.c,130-q.w/2*k,260*.655-q.u*k,q.w*k,(q.u+q.d)*k);c.z=1;return ISLI[b]=c};
 for(let b=0;b<ISLE.length;b++){const a0=ISLE[b].art;ISLE[b].art=()=>{if(RCO||!pic3('isle'+b,0,0,166))a0&&a0()}}
 const h0=homeA;homeA=function(){if(RCO||!picOn('st_castle')||!picOn('clinic'))return h0();pic3('st_castle',-40,30,112);pic3('clinic',118,38,62)}}
/* 小島列的底：一條木頭層架 */
{const s0=isleStrip;isleStrip=function(cur,any){const f=g.fillRect,h=stH(),R0=g.fillStyle;s0(cur,any)}}
/* ---- 遊樂園 ---- */
const PARKP=()=>['st_ice','st_corn','st_bub','st_bal'];
{const d0=SCN.park.draw;SCN.park.draw=function(dt){if(!allPic(PARKP()))return d0(dt);const s=wS(),y=port?H*.44:H*.60;scenery('garden',60,y,s);
 stands(homeSpots(),D.sel,dt,PARKP(),['#f28a5f','#ee6a66','#4f9fe0','#9a74e0'],(i,R,u,fy)=>{
  if(i===0){const n=Math.floor(T/2.4)%LEVELS.length;zoey(-R*.30,fy+R*.12,u*.50,{cheer:true,happy:true});drawPop(goal(n),R*.02,fy-R*.42+sin(T*2.4)*R*.03,u*.30,.12)}
  if(i===1)animal(LEVELS[0].a,R*.0,fy+R*.20,u*.40,{happy:1,hop:.7});
  if(i===2){animal(LEVELS[min(3,LEVELS.length-1)].a,-R*.10,fy+R*.12,u*.44,{happy:1,hop:.6});for(let k=0;k<10;k++)bubble(-R*.8+sr(k)*R*1.6,fy-((T*.10+sr(k+5))%1)*R*1.55,R*(.07+sr(k+2)*.10),k)}
  if(i===3){for(let k=0;k<4;k++)balloon((k-1.5)*R*.36,fy-R*(k%2?.86:1.10)+sin(T*1.5+k)*R*.05,u*.50,k+2);animal(LEVELS[2].a,0,fy+R*.12,u*.44,{happy:1,hop:.8})}},port?[0,1,2,3]:[1,3,0,2])}}
/* ---- 爆米花機：機身、裡面的東西、玻璃的反光、上面的布棚 ---- */
{const c0=cornMachine;cornMachine=function(x,y,s,m){if(RCO||!picOn('cornm')||!picOn('cornt'))return c0(x,y,s,m);at(x,y,s,()=>{pic3('cornm',0,0,200);g.save();g.beginPath();g.rect(-160,-428,320,276);g.clip();if(m){for(const q of m.h)pc(q.f,q.x,q.y,.98,q.r,q.v)}else for(let i=0;i<70;i++)pc('plain',-150+sr(i)*300,-156-sr(i+9)*sr(i+20)*110,.98,i,i);g.restore();
  const sh=m?sin(T*46)*m.heat*4:0;ln([[0,-436],[0,-398]],'#c9a24a',7);at(sh,-364,1,()=>{for(const k of[-1,1])ln([[k*52,-20],[k*80,-46]],'#c9a24a',6);const t=m?m.lid:.15;at(-52,-26,1,()=>lit('klid',()=>{rr(0,-14,104,14,6,'#e8eff2');el(52,-18,9,6,'#f0605a')}),-t*.9);lit('kett',()=>pa('#c5d3d8',()=>{g.moveTo(-56,-24);g.lineTo(56,-24);g.quadraticCurveTo(54,34,0,36);g.quadraticCurveTo(-54,34,-56,-24)}));ln([[-38,-10],[-32,14]],'rgba(255,255,255,.7)',6);if(m&&m.k>0)for(let i=0;i<min(9,m.k);i++)el(-32+i*8,-26-(i%2)*4,4.4,5.4,'#ffc22e')});
  if(m&&m.heat>.05)for(let i=0;i<3;i++){const f=sin(T*14+i*2)*3;pa(lg(-346,-316,'#ffd84f','#ff7a3a'),()=>{g.moveTo(-26+i*20,-316);g.quadraticCurveTo(-30+i*20,-330,-17+i*20+f,-338-m.heat*8);g.quadraticCurveTo(-4+i*20,-330,-8+i*20,-316)})}
  const q=g.createLinearGradient(-160,-430,150,-150);for(const[o,a]of[[0,.34],[.16,.10],[.24,.38],[.32,.06],[.62,.02],[.70,.20],[.78,.02],[1,.08]])q.addColorStop(o,'rgba(255,255,255,'+a+')');g.fillStyle=q;g.fillRect(-160,-428,320,276);pic3('cornt',0,-464,200)})}}
/* ---- 手指 ---- 外面一圈白邊，畫一次存起來 */
let FNG=null;function fingPic(x,y,k){const q=picOn('fing');if(!q)return false;if(!FNG){const z=q.c.width/110,p=Math.ceil(9*z),o=mkc(q.c.width+p*2,q.c.height+p*2),w=mkc(q.c.width,q.c.height),X=w.getContext('2d'),O=o.getContext('2d');X.drawImage(q.c,0,0);X.globalCompositeOperation='source-in';X.fillStyle='#ffffff';X.fillRect(0,0,w.width,w.height);for(let i=0;i<28;i++){const a=i*PI/14;O.drawImage(w,p+cos(a)*6.2*z,p+sin(a)*6.2*z)}O.drawImage(q.c,p,p);FNG={c:o,p:p/z}}
 g.save();g.translate(x,y);g.rotate(-.28);g.scale(k,k);const w=q.w*100+FNG.p*2,h=(q.u+q.d)*100+FNG.p*2;g.shadowColor='rgba(90,40,30,.28)';g.shadowBlur=9*k;g.shadowOffsetY=5*k;g.drawImage(FNG.c,-w/2,-q.u*100-FNG.p,w,h);g.restore();return true}
