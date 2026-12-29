/* ========== 真 3D 的布景和大玩具 ==========
 圖由 art3d/sets 用 Blender 算好，放在 pics/。PICL 是名單，由 build.py 寫進來：p=大玩具 [寬, 上, 下]（公尺，原點在底部中央），s=每種風景 [地面深度, 是不是晚上]。
 用到才載；還沒載到或載不到，就照原本的畫 */
const PICL=/*@PICS@*/{p:{},s:{}},PIC={},PERR={};
/* 圖先畫進畫布再用，Safari 才不會畫到一半又重新解碼 */
function picGet(f,ok){const t=performance.now();if((PERR[f]||0)>t)return;PERR[f]=t+15000;const i=new Image();i.onload=()=>{const go=()=>{const c=mkc(i.naturalWidth,i.naturalHeight);c.getContext('2d').drawImage(i,0,0);PERR[f]=0;ok(c);i.src='';rimT=performance.now()+160};i.decode?i.decode().then(go,go):go()};i.src=U(f)}
const picOn=n=>{const q=PIC[n];if(q){q.t=T;return q}const d=PICL.p[n];if(d)picGet('p_'+n+'.webp',c=>{PIC[n]={c,w:d[0],u:d[1],d:d[2],t:T};picTrim()});return null};
/* 太久沒用的圖放掉，記憶體才不會一直長。Safari 要把畫布縮成 0 才會馬上還回去 */
const cFree=c=>{if(c&&c.getContext)c.width=c.height=0},PMAX=90e6,picB=q=>q.c.width*q.c.height*4;
let PKEEP=new Set();/* 這個場景要用的圖不放掉，就算現在沒畫到（例如還沒裝雪的鏟子） */
function picTrim(){let s=0;for(const n in PIC)s+=picB(PIC[n]);if(s<PMAX)return;for(const n of Object.keys(PIC).sort((a,b)=>PIC[a].t-PIC[b].t)){if(PKEEP.has(n))continue;if(T-PIC[n].t<3||s<PMAX*.7)break;s-=picB(PIC[n]);cFree(PIC[n].c);delete PIC[n];for(const k in TNT)if(k.startsWith(n+'#')){cFree(TNT[k]);delete TNT[k]}}}
/* 名字、底部中央、一公尺是幾點 */
function pic3(n,x,y,k,r=0){const q=picOn(n);if(!q)return false;if(r){g.save();g.translate(x,y);g.rotate(r);x=y=0}g.drawImage(q.c,x-q.w/2*k,y-q.u*k,q.w*k,(q.u+q.d)*k);if(r)g.restore();return true}
/* ---- 風景 ---- */
setInterval(()=>{if(!document.hidden)picTrim()},2000);
const STAGE={},SKEEP=3;
const stageOn=k=>{const d=PICL.s[k];if(!d)return null;let S=STAGE[k];if(!S){S=STAGE[k]={};const a=Object.keys(STAGE);if(a.length>SKEEP){a.sort((x,y)=>(STAGE[x].t||0)-(STAGE[y].t||0));const o=a[0]===k?a[1]:a[0];for(const q in STAGE[o])cFree(STAGE[o][q]);delete STAGE[o]}}S.t=T+.001;for(const q of['m','f'])if(!S[q])picGet('s'+q+'_'+k+'.webp',c=>{S[q]=c});return S.m&&S.f?S:null};
/* 背景失焦：縮小再一步一步放大，不用濾鏡（Safari 沒有）。留一半大小就夠 */
function soften(c0){let c=c0,w=c0.width,h=c0.height;if(w>2000){h*=1764/w;w=1764}/* 中景的圖放大過：從原來的大小開始縮，糊的程度才一樣 */const A=[],go=(W,H)=>{const o=mkc(W,H),x=o.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(c,0,0,W,H);c=o};for(let k=0;k<2;k++){w=Math.ceil(w/2);h=Math.ceil(h/2);A.push([w,h]);go(w,h)}go(...A[0]);return c}
/* 天空：白天有太陽和雲，晚上有星星月亮和每個地方自己的（極光、煙火、天燈） */
function skyBack(k,wx,gy,s,p,N){g.fillStyle=lg(0,gy,...p.sky);g.fillRect(0,0,W,H);if(N){for(let i=0;i<60;i++){const r=.8+sr(i+9)*1.7;el(sr(i)*W,sr(i+70)*gy*.75,r,r,'rgba(255,255,255,'+(.3+.5*abs(sin(T*.8+i)))+')')}
  const x=W*.82,y=H*.13;let q=g.createRadialGradient(x,y,10*s,x,y,170*s);q.addColorStop(0,'rgba(255,240,200,.55)');q.addColorStop(.3,'rgba(255,232,190,.16)');q.addColorStop(1,'rgba(255,230,190,0)');g.fillStyle=q;g.fillRect(x-170*s,y-170*s,340*s,340*s);el(x,y,32*s,32*s,'#fff1cc');el(x-9*s,y-6*s,7*s,6*s,'rgba(226,200,150,.35)');el(x+10*s,y+9*s,5*s,4*s,'rgba(226,200,150,.35)');
  if(AIR[k])AIR[k](W,gy,s);else if(k==='camp'||k==='forest2')for(let i=0;i<16;i++)el(W*(sr(i+4)+sin(T*.5+i)*.03),gy*(.45+sr(i+9)*.5)+sin(T*.9+i)*12,3.4*s,3.4*s,'rgba(255,240,140,'+(.25+.7*abs(sin(T*1.6+i*2)))+')');else if(k==='etna')for(let i=0;i<4;i++)hotair(W*(sr(i+4)*1.1),gy*(.12+sr(i+9)*.35)+sin(T*.7+i)*8,(.3+sr(i)*.3)*s,i);else if(k==='night'||p.night)for(let i=0;i<7;i++){const q=(T*.018+sr(i+3))%1;balloon((sr(i+20)*1.1)*W,gy-q*gy*1.1,(.3+sr(i)*.3)*s,i)}return}
 if(k==='cave'||k==='tomb'||k==='kitchen'||k==='reef')return;
 const sx=W*.84,sy=H*.13,q=g.createRadialGradient(sx,sy,10*s,sx,sy,300*s);q.addColorStop(0,'rgba(255,248,220,.8)');q.addColorStop(.25,'rgba(255,244,214,.3)');q.addColorStop(1,'rgba(255,240,210,0)');g.fillStyle=q;g.fillRect(0,0,W,gy);el(sx,sy,40*s,40*s,'#fff8dc');
 for(let i=0;i<5;i++){const z=(.62+sr(i+8)*.6)*s,x=((sr(i)*1.4*W-wx*.05*s+T*5)%(W*1.4)+W*1.4)%(W*1.4)-W*.2,y=gy*(.08+sr(i+5)*.30);if(!pic3('cloud'+i%2,x,y+40*z,95*z))at(x,y,z,()=>lit('cloud',cloudP,'prop'))}}
const HZ=d=>(d+.9)*48.38;
/* 直的螢幕地面比圖長：拿最下面那一段草地接下去，上緣淡入才看不到接縫 */
function footOf(m){const k=m.height/900,h=Math.round(140*k),c=mkc(m.width,h),x=c.getContext('2d');x.drawImage(m,0,m.height-h,m.width,h,0,0,m.width,h);const q=x.createLinearGradient(0,0,0,40*k);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'#000');x.globalCompositeOperation='destination-in';x.fillStyle=q;x.fillRect(0,0,m.width,h);return c}
{const s0=scenery;scenery=function(k,wx,gy,s){const S=stageOn(k);if(!S)return s0(k,wx,gy,s);const[by,N,fw,fu,fd]=PICL.s[k],p=PAL[k],d=scene==='make'||scene==='free'||scene==='gather';skyBack(k,wx,gy,s,p,N);
 if(d&&!S.mb){S.mb=soften(S.m);S.fb=soften(S.f)}const G=gy+(d?90*s:0),
 run=(c,w,h,par,y)=>{w*=s;let x=-((wx*par*s)%w);if(x>0)x-=w;for(;x<W;x+=w)g.drawImage(c,x,y,w+.7,h*s)};
 const hz=G-(HZ(by)-16)*s;fw?run(d?S.fb:S.f,fw,fu+fd,.15,G-(22+fu)*s):run(d?S.fb:S.f,1209.6,460.8,.15,hz-446.4*s);const u=p.sky[2]||'#fff1dc';g.save();g.globalAlpha=N?.22:.34;g.fillStyle=lg(hz-190*s,hz+6*s,rgb0(u),u);g.fillRect(0,hz-190*s,W,196*s);g.restore();
 run(d?S.mb:S.m,1680,900,1,G+9*s-600*s);/* 採食材時背景放得低，雨林的樹頂會被切平：把最上面那一段倒過來接上去 */const yT=G+9*s-600*s;if(k==='jungle'&&yT>0&&S.m){const c=d?S.mb:S.m,h=min(yT,300*s);g.save();g.translate(0,yT*2);g.scale(1,-1);g.beginPath();g.rect(0,yT,W,h);g.clip();run(c,1680,900,1,yT);g.restore()}if(G+300*s<H){const m=d?S.mb:S.m,x=S[d?'xb':'xm']||(S[d?'xb':'xm']=footOf(m));let y=G+(309-40)*s,i=1;for(;y<H;y+=100*s,i++){const w=1680*s;let X=-(((wx+i*430)*s)%w);if(X>0)X-=w;for(;X<W;X+=w)g.drawImage(x,X,y,w+.7,140*s)}}
 if(d){g.fillStyle=N?'rgba(70,50,110,.18)':'rgba(255,240,226,.24)';g.fillRect(0,0,W,H)}}}
const rgb0=c=>{const h=c.length===4?'#'+[1,2,3].map(i=>c[i]+c[i]).join(''):c;return'rgba('+[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)).join()+',0)'};
/* ---- 換場景時，等布景載好才打開（最多等三秒） ---- */
const HOMEP=()=>[port?'homeP':'homeL','moonb','st_cart','st_castle','st_park','clinic','cartb','wheel','bellc',...[0,1,2,3,4,5,6].map(i=>'ltr'+i)];
const CLP=()=>['exam','recep'].map(n=>'r_'+n+(port?'P':'L')).concat(['b_exam','board',port?'deskP':'deskL'],clinicNeed());
const needOf=(s,a)=>{const l=typeof a==='number'&&a>=0&&LEVELS[a];return{p:s==='home'?HOMEP():s==='clinic'?CLP():s==='castle'?HALLP():s==='closet'||s==='dress'?BOUDP():s==='gala'?['r_ball'+(port?'P':'L')]:s==='gem'||s==='tale'?['crown','gem0']:s==='park'?[...PARKP(),'st_slide','st_caro',...PARK2P,...PARK3P,'arrw']:['rain','mole','track','worm','toss','juice','paint','race','tune','block'].includes(s)?SCN[s].pics(a):s==='slide'?['sldb','sldf','poolb','poolf']:s==='caro'?['crbb','crbc','crbt','hrs0','hrs1','hrs2']:s==='sleep'?SCN.sleep.pics():s==='map'?['m_'+MTH[isl(min(LEVELS.length-1,a&&a.auto!==undefined?a.auto:nextLv()))]+(port?'P':'L'),'cartb','wheel','tokg','tokp','tokx']:s==='bridge'?['isle'+min(19,1+(a&&a.isl!==undefined?a.isl:a||0)),'cartb','sunf',...TRIPP[tripOf(a)]]:s==='corn'?['cornm','cornt']:s==='clear'?['stargold','stargrey']:s==='gather'?(GA[GATH[a]]||{}).pics||[]:['cartb','wheel','bellc',...(s==='walk'&&l?roadNeed(a):[]),...(s==='make'&&l?makeNeed(a):[])],s:l&&(s==='walk'||s==='make'||s==='gather')?[l.bg]:s==='party'?[ISLE[a&&a.isl!==undefined?a.isl:0].bg]:s==='block'?['meadow']:s==='race'&&a&&a.car?[RCBG[a.is[0]]]:['park','garden','corn','bub','ball','slide','caro','rain','mole','track','worm','toss','juice','paint','race'].includes(s)?['garden']:s==='bridge'&&tripOf(a)===2?tripBg(a&&a.isl!==undefined?a.isl:a||0):[]}};
const worldReady=(s,a)=>{const n=needOf(s,a);PKEEP=new Set(n.p);let ok=true;for(const q of n.p)if(PICL.p[q]&&!picOn(q))ok=false;for(const q of n.s)if(PICL.s[q]&&!stageOn(q))ok=false;return ok};
/* ---- 名牌 ---- */
function sign3(t,x,y,f,c){g.font=f+'px Huninn,"PingFang TC",ui-rounded,sans-serif';g.textAlign='center';g.textBaseline='middle';const w=g.measureText(t).width+f*1.25,h=f*1.6,R=h/2,box=(o,q)=>{g.beginPath();g.roundRect(x-w/2-o,y-R-o,w+o*2,h+o*2,R+o);g.fillStyle=q;g.fill()};g.save();g.translate(0,f*.13);box(f*.17,'rgba(96,48,40,.26)');g.restore();box(f*.17,lg(y-R,y+R*1.2,'#fffdf8','#f3dcc8'));box(0,lg(y-R,y+R,blend(c,'#ffffff',.28),blend(c,'#7a2a4a',.10)));
 g.beginPath();g.roundRect(x-w/2+f*.24,y-R+f*.12,w-f*.48,h*.36,h*.18);g.fillStyle='rgba(255,255,255,.26)';g.fill();g.fillStyle='rgba(90,30,40,.30)';g.fillText(t,x,y+f*.10);g.fillStyle='#fffdf8';g.fillText(t,x,y+f*.03)}
const blend=(a,b,t)=>{const v=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),p=v(a),q=v(b);return'rgb('+p.map((x,i)=>Math.round(x+(q[i]-x)*t)).join()+')'};
/* 圓台底下的光：現在該點哪一個 */
const under=(x,y,r,a)=>{g.save();g.translate(x,y);g.scale(1,.30);const q=g.createRadialGradient(0,0,r*.2,0,0,r);q.addColorStop(0,'rgba(255,250,205,'+a+')');q.addColorStop(.62,'rgba(255,246,190,'+a*.75+')');q.addColorStop(1,'rgba(255,246,190,0)');g.fillStyle=q;g.beginPath();g.arc(0,0,r,0,PI*2);g.fill();g.restore()};
/* ---- 小車：車身、輪子、鈴鐺分開，輪子會轉、鈴鐺會搖 ---- */
{const c0=cart;cart=function(x,y,s,o={}){if(RCO||!PICL.p.cartb||!picOn('cartb')||!picOn('wheel'))return c0(x,y,s,o);at(x,y,s,()=>{const wb=sin((o.d||0)*.07)*1.2;if(scene==='bridge'){/* 在彩虹上：不要旁邊地上的影子 */g.save();g.beginPath();g.rect(-200,-420,309,440);g.clip();pic3('cartb',0,wb,200);g.restore()}else pic3('cartb',0,wb,200);
  for(const k of[-1,1])at(k*68,-29.4+wb*.3,1,()=>g.drawImage(PIC.wheel.c,-34,-34,68,68),(o.d||0)/30);
  at(82,-220+wb,1,()=>pic3('bellc',0,0,200),sin(T*26)*bellA*.5+(o.d?sin(o.d*.07)*.05:0));
  g.font='600 27px Huninn,"PingFang TC",ui-rounded,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillStyle='rgba(150,60,50,.25)';g.fillText('Zoey',0,-91.5+wb);g.fillStyle='#ee6b62';g.fillText('Zoey',0,-93+wb);
  const n=o.flags||0;for(let i=0;i<n;i++)at(-88+i*44,-47+wb,1,()=>lit('hrt'+i,()=>heart(8,['#ff7f86','#fff6e6','#ff7fa8','#7f97ea','#ffc94a'][i])))})}}
/* ---- 首頁 ---- */
const HORDER=[0,1,2];
function homeSky(){g.fillStyle=lg(0,H*.62,'#7fcdf3','#bfe8f7','#fdf3dc');g.fillRect(0,0,W,H);const s=min(W,H)/744,sx=W*(port?.80:.70),sy=H*.12,q=g.createRadialGradient(sx,sy,12*s,sx,sy,260*s);q.addColorStop(0,'rgba(255,250,220,.95)');q.addColorStop(.2,'rgba(255,246,205,.4)');q.addColorStop(1,'rgba(255,246,205,0)');g.fillStyle=q;g.fillRect(0,0,W,H*.6);
 for(let i=0;i<6;i++){const z=(.7+sr(i+8)*.7)*s,x=((sr(i)*1.4*W+T*(4+i))%(W*1.4))-W*.2,y=H*(.05+sr(i+5)*.22);if(!pic3('cloud'+i%2,x,y+40*z,100*z))at(x,y,z,cloudP)}
 for(let i=0;i<2;i++){const x=W*(port?[.13,.87][i]:[.315,.70][i])+sin(T*.23+i*2)*W*.012,y=H*(port?[.30,.27][i]:[.33,.30][i])+sin(T*.6+i*3)*8*s;pic3('hota'+i,x,y,(port?92:86)*s)}}
{const d0=homeDraw;homeDraw=function(dt){if(!PICL.p.homeL||!worldReady('home')&&T>4.5)return d0(dt);homeSky();if(!worldReady('home')){const s=min(W,H)/744;bellA=0;zoey(W/2,H*.72,s*1.1,{happy:1,cheer:1});return}
 const q=homeSpots(),ball=ballOf()>=0,wq=waitQ();{const n=port?'homeP':'homeL',k=port?max(W/3.72,H*.46/4.9):H/3.72;pic3(n,W/2,port?H*.54:H*.668,k)}
 const turn=Math.floor(T/1.7)%3;D.st=(D.st||0)+dt;for(const i of HORDER){let[x,Y,R,name]=q[i];if(i===0&&SV.cur&&SV.cur.i>0)name='繼續！';const on=D.sel===undefined&&i===turn?sin(((T/1.7)%1)*PI):0,z=1+on*.035+(D.sel===i?back(cl(D.st*4))*.10:0),b=Y+R*.98,k=R*.92;
  under(x,b+R*.02,R*1.62,.45+on*.5);if(i===1&&ball)under(x,Y,R*2.4,.6);
  at(x,b,z,()=>{pic3(['st_cart','st_castle','st_park'][i],0,0,k);if(i===0){const c=R/100*.415,fy=-.415*k;cart(R*.29,fy+R*.05,c,{d:T*60,flags:min(5,done)});OPN||zoey(R*.29-222*c,fy+R*.05+2*c,c,{push:true,walk:1,ph:T*7})}
   if(i===1&&ball)for(let j=0;j<8;j++){const a=T*.7+j*.785,v=.5+.5*sin(T*3+j*2);at(cos(a)*R*1.05,-R*1.15+sin(a)*R*.95,R/100*(.35+v*.35),()=>star(20,'#ffe27a'))}
   sign3(name,0,R*(i?-.02:.02),R*(i?.27:.215),['#f2776e','#b07fdc','#4fb39b'][i])})}
 const c=clinXY(),pr=D.sel===3?back(cl(D.st*4))*.1:0,ck=104*c.k;under(c.x,c.y-4*c.k,190*c.k,wq.length?.75+.2*sin(T*4):.35);at(c.x,c.y-8*c.k,1+pr,()=>{if(wq.length){const e=g.createRadialGradient(0,-ck*1.1,ck*.3,0,-ck*1.1,ck*1.75);e.addColorStop(0,'rgba(255,244,170,'+(.75+.2*sin(T*4))+')');e.addColorStop(1,'rgba(255,244,170,0)');g.fillStyle=e;g.fillRect(-ck*1.8,-ck*2.9,ck*3.6,ck*3.6)}pic3('clinic',0,0,ck);sign3('診所',0,-ck*1.33,27*c.k,'#2f9c89')});
 for(const f of homeFr()){const[lv,x,Y,z,sick]=f,k=LEVELS[lv].a,t=D.fx&&D.fx[lv];animal(k,x,Y,z,sick?{ow:owOf(lv),hop:.16}:t!==undefined?{fx:{t}}:{hop:.3})}
 if(D.fx)for(const k in D.fx)if((D.fx[k]+=dt)>3.1)delete D.fx[k];
 titleDraw();
 if(mute)at(W*(port?.5:.5),H*(port?.262:.185),.8,()=>{el(0,0,24,24,'rgba(255,249,239,.9)');pa(INK,()=>{g.moveTo(-13,-5);g.lineTo(-6,-5);g.lineTo(3,-12);g.lineTo(3,12);g.lineTo(-6,5);g.lineTo(-13,5)});ln([[8,-6],[16,6]],'#d9594c',4);ln([[16,-6],[8,6]],'#d9594c',4)})}}
/* 立體的標題字，一個一個輕輕跳 */
function titleDraw(){const{fs,y0,L:LL}=titleG();homeSong();LL.forEach((L,j)=>{const n=L.length,st=fs*1.0;L.forEach((i,a)=>{const u=(a-(n-1)/2),v=u/((n-1)/2);{const z=ltrUp(i);pic3('ltr'+i,W/2+u*st,y0+j*fs*1.10+v*v*fs*.16+sin(T*2+i*.7)*fs*.035-z*fs*.17,fs/1.02*(1+z*.17),v*.09+sin(T*1.6+i)*.02)}})})}
