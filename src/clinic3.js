/* ========== 3D 的看診工具、機器、救護車 ==========
 每一樣都先看圖載好沒，沒有就用原本畫的。圖的原點就是工具碰到動物的那一點，1 公尺＝100 */
const barF=(x0,y0,x1,y1,c,vert)=>{const e=vert?g.createLinearGradient(x0,0,x1,0):g.createLinearGradient(0,y0,0,y1);e.addColorStop(0,blend(c,'#ffffff',.30));e.addColorStop(.35,blend(c,'#ffffff',.10));e.addColorStop(1,blend(c,'#5a3040',.26));return e};
const barS=(x,y,w,h,r,c,vert)=>{g.beginPath();g.roundRect(x,y,w,h,r);g.fillStyle=barF(x,y,x+w,y+h,c,vert);g.fill()};
/* 軟管：深、中、亮三層 */
const tubeS=(p,w,c)=>{g.lineCap='round';g.lineJoin='round';const L=[[1.34,blend(c,'#4a3040',.38)],[1,c]];for(const[k,q]of L){p();g.strokeStyle=q;g.lineWidth=w*k;g.stroke()}g.save();g.translate(-w*.14,-w*.20);p();g.strokeStyle='rgba(255,255,255,.42)';g.lineWidth=w*.26;g.stroke();g.restore()};
const has=n=>!RCO&&picOn(n);
{const C=(k,n,f)=>{const d0=CT[k];CT[k]=function(p,w){const N=Array.isArray(n)?n:[n];if(RCO||!allPic(N))return d0(p,w);f(p,w)}},one=(k,n)=>C(k,n,()=>pic3(n,0,0,100));
 one('sponge','tspg');one('shower','tshw');one('leafy','tleaf');one('swab','tswb');one('comb','tcmb');one('tissue','ttis');one('palm','tplm');one('fanT','tfan');one('probeT','tprb');one('roll','trol');
 C('cotton',['tcot0','tcot1'],p=>pic3(p>.55?'tcot1':'tcot0',0,0,100));C('tweez',['ttwz0','ttwz1'],p=>pic3(p*4<1?'ttwz0':'ttwz1',0,0,100));
 C('ice','ticb',()=>at(0,-6,1+.04*sin(T*5),()=>pic3('ticb',0,0,100)));C('drop','tdrp',()=>pic3('tdrp',0,-34,100));
 C('spoon','tspn',(p,w)=>{pic3('tspn',0,0,100);if(p<.93){const c=SYC[(w&&w.m&&w.m.syr||0)%3];g.save();g.rotate(.2);const e=g.createRadialGradient(-6,-6,1,0,-3,18);e.addColorStop(0,'#fff');e.addColorStop(.25,c[0]);e.addColorStop(1,c[1]);g.beginPath();g.ellipse(0,-4,17,8.6,0,0,7);g.fillStyle=e;g.fill();g.restore()}});
 C('tbrush','tbrs',(p,w)=>{g.translate(sin(T*26)*3*(w&&w.act||0),0);pic3('tbrs',0,0,100)});C('cup','tcup',p=>{g.rotate(-.35-.55*p);pic3('tcup',0,0,100)});
 C('torch','ttch',()=>{const e=g.createLinearGradient(-54,0,30,0),a=.62+.2*sin(T*6);e.addColorStop(0,'rgba(255,244,160,'+a+')');e.addColorStop(1,'rgba(255,244,160,'+a*.25+')');g.fillStyle=e;g.beginPath();g.moveTo(-54,-20);g.lineTo(28,-36);g.lineTo(28,36);g.lineTo(-54,20);g.closePath();g.fill();pic3('ttch',0,0,100)});
 C('temp','ttmp',p=>{g.rotate(-.42);pic3('ttmp',0,0,100);barS(4,-5,16+112*p,10,5,'#f5485f');if(p>=1){if(has('str0'))at(142,-34,.42,()=>pic3('str0',0,0,100),T*2);else at(142,-34,1,()=>star(15,'#ffd34d'),T*2)}});
 C('shot',['tsh0','tsh1','tsh2'],p=>{const s=-54-62*(1-p),X=-150-46*(1-p);barS(X,-5.5,s-X,11,5,'#ffd45e');pic3('tsh1',X,0,100);const e=g.createLinearGradient(0,-22,0,22);for(const[o,c]of[[0,'rgba(196,226,240,.92)'],[.16,'rgba(248,253,255,.86)'],[.6,'rgba(238,248,253,.80)'],[1,'rgba(172,208,226,.95)']])e.addColorStop(o,c);g.beginPath();g.roundRect(-130,-22,90,44,10);g.fillStyle=e;g.fill();g.save();g.beginPath();g.roundRect(-128,-19,86,38,8);g.clip();if(s<-43)barS(s,-19,-42-s,38,0,'#ff93c2');barS(s-9,-19,11,38,4,'#8f7fa6');g.restore();for(let i=0;i<4;i++)ln([[-60-i*16,-20],[-60-i*16,-11]],'rgba(110,80,90,.55)',2.2);eyeT(-92,3,4.2);eyeT(-76,3,4.2);cheekT(-100,9,5);cheekT(-68,9,5);g.beginPath();g.arc(-84,6,4.4,.3,PI-.3);st('#6a4030',2);g.beginPath();g.roundRect(-122,-17,72,5,2.5);g.fillStyle='rgba(255,255,255,.85)';g.fill();pic3('tsh2',-131,0,100);pic3('tsh0',0,0,100)})}
{const p0=plaster;plaster=function(x,y,s,i=0,r=0,pop=1){const n='tpl'+i%3;if(!has(n))return p0(x,y,s,i,r,pop);at(x,y,s*pop,()=>pic3(n,0,0,100),r)}}
{const c0=coolP;coolP=(x,y,s,i,r=0)=>{const n='tco'+i%3;if(!has(n))return c0(x,y,s,i,r);at(x,y,s,()=>pic3(n,0,0,100),r)}}
{const b0=bunny;bunny=(x,y,s,r=0)=>has('tbun')?at(x,y,s,()=>pic3('tbun',0,0,100),r):b0(x,y,s,r)}
{const b0=toothB;toothB=(x,y,s,r=0)=>has('ttbg')?at(x,y+sin(T*9)*1.5*s,s,()=>pic3('ttbg',0,0,104),r+sin(T*9)*.08):b0(x,y,s,r)}
{const b0=ladyb;ladyb=(x,y,s,f=0,rot=0)=>has('tldy')?at(x,y,s,()=>{if(f)for(const k of[-1,1])el(k*(12+4*sin(T*40)),-5,13,7,'rgba(235,248,255,.85)',k*-.5);pic3('tldy',0,0,104)},rot):b0(x,y,s,f,rot)}
{const b0=capN;capN=(x,y,s,r=0)=>has('tcap')?at(x,y,s,()=>pic3('tcap',0,4,104),r):b0(x,y,s,r)}
{const b0=nlamp;nlamp=(x,y,s,on)=>has('tlmp')?at(x,y,s,()=>{if(on>0)glowS(0,-40,104*(1+.03*sin(T*3)),.9*on);pic3('tlmp',0,0,100);if(on>.02){g.globalCompositeOperation='lighter';g.globalAlpha=.34*on;pic3('tlmp',0,0,100);g.globalAlpha=1;g.globalCompositeOperation='source-over'}}):b0(x,y,s,on)}
{const b0=pinwh;pinwh=(x,y,s,a,L=96)=>has('tpin')?at(x,y,s,()=>{barS(-3.6,0,7.2,L,3,'#fff3e4',1);at(0,0,1,()=>pic3('tpin',0,0,100),a)}):b0(x,y,s,a,L)}
{const b0=syBot;syBot=function(x,y,s,i,r=0,fo=0,lv=1){const n='tsy'+i%3;if(!has(n))return b0(x,y,s,i,r,fo,lv);at(x,y,s,()=>{g.translate(0,-44);g.rotate(r);g.translate(0,44);pic3(n,0,0,100);if(fo>.02)for(let q=0;q<14*fo;q++){const a=(T*.7+sr(q))%1,X=-22+sr(q+7)*44,Y=mix(-6,-54,a);if(X*X+(Y+28)*(Y+28)<300)continue;el(X,Y,2+sr(q+3)*3,2+sr(q+3)*3,'rgba(255,255,255,'+.75*sin(a*PI)+')')}})}}
{const b0=dollA;dollA=function(x,y,s,o={}){if(!has('tdol'))return b0(x,y,s,o);at(x,y,s,()=>{pic3('tdol',0,0,100);for(const k of[-1,1])eyeT(k*8.6,-76,3.8,o.ok);g.beginPath();g.arc(0,-70,4.6,.25,PI-.25);st('#8a4a40',2);if(o.ok===1)plaster(23,-42,.42,1,.55);if(o.ok===2&&has('str0'))pic3('str0',24,-40,30)})}}
{const b0=medalA;medalA=function(x,y,s,i,on=1,r=0){const n='tmd'+(on?i%7:7);if(!has(n))return b0(x,y,s,i,on,r);at(x,y,s,()=>pic3(n,0,0,100),r)}}
{const b0=steth;steth=function(x0,y0,x,y,s,pr){if(!has('tste'))return b0(x0,y0,x,y,s,pr);tubeS(()=>{g.beginPath();g.moveTo(x0,y0);g.bezierCurveTo(x0+(x-x0)*.25,y0+150*s,x-90*s,y+130*s,x,y)},9.4*s,'#62c4ba');shadS(x+3*s,y+7*s,27*s,25*s,.22);at(x,y,s*(1+pr*.07),()=>pic3('tste',0,0,100))}}
/* X 光片的框 */
const xrF=(x,y,s)=>{if(!has('txry'))return 0;pic3('txry',x,y,103*s);return 1};
/* 救護車：車身的窗戶是空的，後面先畫坐在裡面的。圖切成車尾、一節窗戶、車頭，中間那一節重複畫 */
{const a0=ambuCar;ambuCar=function(x,y,s,o={}){if(RCO||!allPic(['tamb','tamw','tama']))return a0(x,y,s,o);const M=ambuL(o);at(x,y,s,()=>{const wb=sin((o.d||0)*.06)*1.4,L=(o.si||0)%1<.5,B=M.l-20;shadS((B+158)/2,3,(162-B)/2,12,.30);g.translate(0,wb);
 const w1=()=>{g.beginPath();g.roundRect(6.5,-122,65,58,13)},w2=()=>{g.beginPath();g.moveTo(9,-122);g.lineTo(56,-122);g.quadraticCurveTo(76,-120,84,-104);g.lineTo(97,-78);g.lineTo(97,-65);g.lineTo(9,-65);g.closePath()},
 gl=(f,q)=>{g.save();f();g.clip();g.fillStyle='rgba(255,255,255,.26)';g.beginPath();g.moveTo(q,-130);g.lineTo(q+20,-130);g.lineTo(q-14,-56);g.lineTo(q-34,-56);g.closePath();g.fill();g.restore()},
 cut=(a,b)=>{g.save();g.beginPath();g.rect(a,-215,b-a,240);g.clip();pic3('tamb',0,0,100);g.restore()},ws=M.w.map(q=>({...q,f:max(.02,q.f)}));
 for(const q of ws){g.save();g.translate(q.x,0);g.scale(q.f,1);w1();g.fillStyle=lg(-122,-64,'#a9d9ee','#dff3fb');g.fill();w1();g.clip();if(q.c)ambuA(q.c);g.restore()}
 g.save();w2();g.fillStyle=lg(-122,-64,'#b6e0f2','#e6f6fc');g.fill();w2();g.clip();zoeyDoc(49,-17,.425,{happy:o.happy});g.restore();
 g.save();g.translate(M.l+80,0);cut(-165,-79.4);g.restore();for(const q of ws){g.save();g.translate(q.x,0);g.scale(q.f,1);g.translate(80,0);cut(-80.3,-1.7);g.restore()}cut(-2.3,165);
 for(const q of ws){g.save();g.translate(q.x,0);g.scale(q.f,1);gl(w1,30);g.restore()}gl(w2,30);
 for(const[k,z]of[...M.wh,[92,1]])at(k,-16,max(.02,z),()=>{pic3('tama',0,0,100);g.rotate((o.d||0)/27);pic3('tamw',0,0,106)});
 if(o.on){g.globalCompositeOperation='lighter';const c=L?'255,90,120':'70,150,255',e=g.createRadialGradient(33,-152,4,33,-152,62);e.addColorStop(0,'rgba('+c+',.85)');e.addColorStop(.4,'rgba('+c+',.35)');e.addColorStop(1,'rgba('+c+',0)');g.fillStyle=e;g.fillRect(-31,-216,128,128);g.globalCompositeOperation='source-over'}})}}
/* 超音波的外框（螢幕是空的，內容先畫） */
const echoF=()=>{if(!has('tech'))return 0;pic3('tech',0,0,100);return 1};
/* 身高體重 */
{const o=CS.hw,b0=o.bg,f0=o.fg,P=['thwb','thwf','thwc','tsc0','tsc1','tsc2','tsc3','tsc4'];o.bg=(w,G,c)=>allPic(P)?pic3('thwb',G.ax,G.ay,100*G.as):b0(w,G,c);
 o.fg=(w,G,c)=>{if(!allPic(P))return f0(w,G,c);const as=G.as,p=w.st==='ok'?1:w.pg,n=w.st==='ok'?5:w.cnt,X=rx(G,102,30);at(G.ax,G.ay,as,()=>{pic3('thwf',0,0,100);const a=PI*mix(1.08,1.5,p)+sin(T*7)*.05;ln([[0,20],[cos(a)*14,20+sin(a)*14]],'#f0506a',3.4);el(0,20,3.4,3.4,'#6a4a44')});
  at(X,G.ay,as,()=>{pic3('thwc',0,0,100);for(let i=0;i<n;i++){const z=i===n-1&&w.st==='do'?back(cl((T-(w.lt||0))*3+.4)):1;at(0,-54-i*33,z,()=>pic3('tsc'+i,0,0,100))}if(n>4){const e=g.createRadialGradient(-3,-216,1,0,-212,10);e.addColorStop(0,'#ffb0b8');e.addColorStop(.35,'#f0506a');e.addColorStop(1,'#b92c48');g.beginPath();g.arc(0,-212,9,0,7);g.fillStyle=e;g.fill()}});
  if(n>4){const y=G.ay-198*as;g.setLineDash([9*as,8*as]);ln([[G.ax-60*as,y],[X,y]],'#f0506a',4*as);g.setLineDash([])}}}
/* 量血壓 */
{const o=CS.bp,f0=o.fg;o.fg=(w,G,c)=>{if(!allPic(['tbpc','tbpb','tbpg']))return f0(w,G,c);const as=G.as,ok=w.st==='ok',p=ok?1-ez(w.s*1.4):w.pg,A=armOf(c.k),a=[G.ax+A[0]*as,G.ay+A[1]*as],X=rx(G,port?92:106,32),Y=G.ay-22*as,dx=rx(G,port?96:112,36),dy=G.ay-108*as,z=1-.24*w.act*abs(sin(T*13)),e=back(cl(w.s*2.4+(ok?9:0)));
  tubeS(()=>{g.beginPath();g.moveTo(...a);g.quadraticCurveTo(mix(a[0],X,.5),Y+26*as,X-16*as,Y+6*as)},5*as,'#93a3b3');tubeS(()=>{g.beginPath();g.moveTo(X,Y-16*as);g.quadraticCurveTo(X+10*as,mix(Y,dy,.5),dx,dy+28*as)},5*as,'#93a3b3');
  at(a[0],a[1],as*e*(1+p*.18),()=>pic3('tbpc',0,0,100),-.12);at(X,Y,as*1.2*e,()=>{g.scale(1/z**.6,z);pic3('tbpb',0,0,100)});
  at(dx,dy,as*1.02*e,()=>{pic3('tbpg',0,0,100);const q=PI*(.8+1.15*p)+sin(T*18)*.05*p;ln([[0,0],[cos(q)*19,sin(q)*19]],'#f0506a',4);el(0,0,4.4,4.4,'#6a4a44')})}}
/* 看圖卡的板子 */
{const o=CS.chart,f0=o.fg;o.fg=(w,G,c)=>{if(!has('tste')&&!picOn('board'))return f0(w,G,c);const A=picP(c,G),R=picR(),e=back(cl(w.s*2.2+(w.st==='ok'?9:0))),x0=min(...A.map(a=>a[0]))-R*1.2,x1=max(...A.map(a=>a[0]))+R*1.2,y0=min(...A.map(a=>a[1]))-R*1.24,y1=max(...A.map(a=>a[1]))+R*1.24,mx=(x0+x1)/2,my=(y0+y1)/2;g.save();g.translate(mx,my);g.scale(e,e);g.translate(-mx,-my);
   if(!port)for(const k of[-1,1])tubeS(()=>{g.beginPath();g.moveTo(mx+k*R*.55,y1-R*.2);g.lineTo(mx+k*R*1.0,H*.985)},R*.14,'#dfa574');
   softFrame(x0+R*.1,y0+R*.1,x1-x0-R*.2,y1-y0-R*.2,R*.24,R*.13,'#ffe0b4','#dba066');g.beginPath();g.roundRect(x0+R*.1,y0+R*.1,x1-x0-R*.2,y1-y0-R*.2,R*.24);g.fillStyle=lg(y0,y1,'#fffdf7','#fbf1e2');g.fill();
   A.forEach(([x,y],i)=>{const n=w.hit.indexOf(i),t=n>=0?T-(n===w.hit.length-1?w.ht:-9):0,z=n>=0?1+.22*Math.exp(-t*3):1+.05*sin(T*4+i*2),q=n>=0?['#ffeaa0','#ffd0de','#c9e6ff'][i]:'#f3eadd',r=R*.98;g.beginPath();g.arc(x,y+R*.05,r,0,7);g.fillStyle=blend(q,'#8a5a40',.30);g.fill();g.beginPath();g.arc(x,y,r,0,7);g.fillStyle=lg(y-r,y+r,blend(q,'#ffffff',.65),q);g.fill();if(n>=0){g.lineWidth=R*.07;g.strokeStyle='#ffc04a';g.stroke()}at(x,y,R/46*z,()=>picsOf(c)[i][1]())});g.restore();
   if(w.sy&&T-w.sy[1]<1.5){const u=back(cl((T-w.sy[1])*4)),as=G.as,h=geo(c.k).h,X=G.ax+(h[0]-h[2]*.4)*as,Y=max(G.ay+(h[1]-h[3]-54)*as,46*as);at(X,Y,as*u,()=>{const b=(dy,f)=>{g.beginPath();g.roundRect(-46,-40+dy,92,72,26);g.moveTo(4,28+dy);g.lineTo(26,52+dy);g.lineTo(28,26+dy);g.fillStyle=f;g.fill()};b(3.5,'rgba(120,70,60,.22)');b(0,'#fffefb');at(0,-4,.72,()=>picsOf(c)[w.sy[0]][1]())})}}}
/* 鈴鐺 */
const bellP=(on,a)=>{if(!has('tbel'))return 0;at(0,4,.92,()=>pic3('tbel',0,0,100),0);return 1};
/* 蒸氣機的機身 */
const nebP=()=>{if(!has('tneb'))return 0;pic3('tneb',0,0,100);return 1};
/* 星星點滴：淡的星星慢慢變成金色 */
const dripStar=q=>{if(!allPic(['tdr0','tdr1']))return 0;pic3('tdr0',0,0,100);g.save();g.beginPath();const y=mix(-46,30,q);g.moveTo(-60,y);for(let i=-60;i<=60;i+=12)g.lineTo(i,y+sin(i*.09+T*4)*2.4);g.lineTo(60,60);g.lineTo(-60,60);g.closePath();g.clip();pic3('tdr1',0,0,100);g.restore();for(const k of[-1,1]){eyeT(k*10,2,4.6);cheekT(k*19,11,6)}g.beginPath();g.arc(0,9,6,.25,PI-.25);st('#6a4030',2.6);barS(-7,36,14,18,4,'#d8eef7',1);return 1};
/* 診所先要載好的圖：依看診的步驟 */
const TPIC={heart:['tste'],ice:['ticb'],wrap:['trol'],pull:['ttwz0','ttwz1'],cream:['tswb'],wash:['tcot0','tcot1'],band:['tpl0','tpl1','tpl2'],soap:['tspg'],shower:['tshw'],xray:['txry','str0'],look:['ttch','tldy'],bug:['tleaf','tldy'],drop:['tdrp'],comb:['tcmb'],shot:['tsh0','tsh1','tsh2','tpl1'],aah:['ttch'],temp:['ttmp','str0'],wipe:['ttis'],syrc:['tsy0','tsy1','tsy2'],syrg:['tspn'],pat:['tplm'],steam:['tneb'],brush:['tbrs'],tbug:['ttbg'],rinse:['tcup'],echo:['tech','tprb'],rub:['tplm'],dab:['tswb'],pinw:['tpin'],fan:['tfan'],patch:['tco0','tco1','tco2'],tuck:['tlmp'],drip:['tdr0','tdr1','str0','tpol'],light:['tlmp'],doll:['tdol','tsh0','tsh1','tsh2','str0'],plush:['tbun'],hw:['thwb','thwf','thwc','tsc0','tsc1','tsc2','tsc3','tsc4'],bp:['tbpc','tbpb','tbpg'],bell:['tbel']};
/* 打開診所時，先載前兩位病人要用的；其他的進去以後慢慢載 */
const clinicNeed=()=>['tamb','tamw','tama','tcap','tste'];
let tpT=0;const tpLoad=w=>{if(performance.now()<tpT)return;tpT=performance.now()+120;for(let j=0;j<w.q.length;j++){const c=w.q[(w.i+j)%w.q.length];if(!c||j&&w.i+j>=w.q.length)break;for(const z of c.z)for(const n of TPIC[z]||[])if(PICL.p[n]&&!PIC[n]){picOn(n);return}}for(let i=0;i<8;i++){const n='tmd'+i;if(PICL.p[n]&&!PIC[n]){picOn(n);return}}};
{const u0=SCN.clinic.upd;SCN.clinic.upd=function(dt){if(D.q)tpLoad(D);return u0.call(this,dt)}}
