/* ========== 晚安模式：首頁左上角的月亮 ==========
 幫大家蓋被子 → 關燈 → 點星星（一顆一句小星星）→ 說晚安，畫面在半分鐘裡慢慢變暗，音樂越來越小聲，最後全部安靜。
 不點也會自己一步一步走完（大約一分半），可以拿來當睡前的結尾。變暗以後點螢幕只有一點點星光，不會再說話；左上角的小房子還在，只是很淡。
 圖在 art3d/sets/dio_b1play.py，窗戶的位置（SLW）跟那裡的 window3 一樣 */
const SLW={L:[0,1.70,3.7,1.60],P:[0,2.02,2.95,2.1]},SLC=['#ff9fb5','#ffd45e','#8fd6a8','#c4a5f7'];
/* 小星星的六句，一拍幾秒 */
const TWK=['C C G G A A G:2','F F E E D D C:2','G G F F E E D:2','G G F F E E D:2','C C G G A A G:2','F F E E D D C:2'].map(t=>t.split(' ').map(q=>{const[n,b]=q.split(':');return[{C:0,D:2,E:4,F:5,G:7,A:9}[n],+(b||1)]})),TWB=.44;
const moonXY=()=>{const r=max(46,min(W,H)*.076);return port?[W-r*1.42,H*.228+SAT*.8,r]:[r*1.36,r*1.72+SAT*.8,r]};
SCN.sleep={song:'twinkle',lim:()=>2.4,
 pics:()=>['r_bed'+(port?'P':'L'),'bedz','bedb','cush','blnk','nlmp0','nlmp1'],
 geo(){const s=wS(),fy=H*(port?.60:.70),k=port?max(H/5.665,W/4.25):max(H/3.72,W/8.35),q=SLW[port?'P':'L'],wx=W/2+q[0]*k,wy=fy-q[1]*.970*k,ww=q[2]*k,wh=q[3]*.970*k;
  return{s,fy,k,wx,wy,ww,wh,bed:port?[W*.30,H*.775,s*128]:[W*.185,H*.905,s*136],lamp:port?[W*.83,H*.725,s*104]:[W*.905,H*.90,s*112],F:(port?[.17,.5,.83]:[.40,.565,.73]).map((x,i)=>[W*x,H*(port?.945:.945)+(i%2?8:0)*s,s*(port?.74:.76)])}},
 init(){const c=pals(3).slice(1);D={st:'tuck',t:0,f:c,b:[0,0,0,0],lamp:1,ld:0,dk:0,s:Array(6).fill(0),q:[],nt:null,pu:-1,zz:[],n:0};songW=0;later(.7,()=>say('天黑了，大家要睡覺囉！'));later(3.6,()=>{if(D.st==='tuck'&&D.b.some(b=>!b))say('幫大家蓋被子吧。')})},
 starXY(i,G=this.geo()){const n=port?2:3,c=i%n,r=Math.floor(i/n),m=6/n;return[G.wx+((c+.5)/n-.5)*G.ww*.90+(r%2?1:-1)*G.ww*(port?.03:.035),G.wy+((r+.5)/m-.5)*G.wh*.86+(c%2?1:-1)*G.wh*.045]},
 tuck(i){const w=D;if(w.b[i])return;w.b[i]=.001;w.n++;S.pop();hiss(.35,900,.10);S.note(w.n-1);const k=i<3?w.f[i]:'zoey';if(k!=='zoey')cluck(k,.28);if(w.b.every(b=>b)){later(1.3,()=>{say('蓋好了，好溫暖喔。')});later(4.2,()=>{if(D===w){w.st='lamp';w.a=0;say('把燈關掉吧。')}})}},
 off(){const w=D;if(!w.lamp)return;w.lamp=0;S.tick();tone(240,.1,.16,'triangle',150);w.st='';later(.5,()=>nen('lightoff'));later(2.2,()=>{if(D===w){w.st='star';w.a=0;say('點點星星，一閃一閃亮晶晶。')}})},
 star(i){const w=D;if(w.s[i])return;w.s[i]=1;w.q.push(i);const p=this.starXY(i);puff(p[0],p[1],10,['#fff6c8','#ffe28a','#fff'],{v:120,g:0,k:'star',s:6,l:.9})},
 play(dt){const w=D;if(!w.nt&&w.q.length){w.nt={i:w.q.shift(),j:0,u:0,p:w.ph||0};w.ph=(w.ph||0)+1}const n=w.nt;if(!n)return;n.u-=dt;if(n.u<=0){const q=TWK[n.p%6][n.j];if(!q){w.nt=null;w.pu=-1;if(w.ph>=6&&!w.q.length)this.night();return}const f=523.25*Math.pow(2,q[0]/12);tone(f,min(1.15,q[1]*TWB*1.5),.15,'sine');tone(f*2,.7,.022,'triangle');w.pu=n.i;w.pt=w.t;n.u=q[1]*TWB;n.j++}},
 night(){const w=D;if(w.st==='night')return;w.st='night';w.a=0;later(.8,()=>say('星星也想睡覺了。'));later(4.4,()=>say('晚安，小羽。做個好夢喔。'));later(8.4,()=>nen('sweetd'))},
 upd(dt){const w=D;w.t+=dt;w.a=(w.a||0)+dt;for(let i=0;i<4;i++)if(w.b[i])w.b[i]=min(1,w.b[i]+dt*1.7);w.ld=mix(w.ld,w.lamp?0:1,1-Math.exp(-3*dt));this.play(dt);
  if(!allPic(this.pics())){if(w.t>9&&!w.out){w.out=1;go('home')}return}
  /* 沒有人點：自己慢慢做下去 */const lazy=idle>7&&w.a>4;
  if(w.st==='tuck'&&lazy&&w.t>7){const i=w.b.findIndex(b=>!b);if(i>=0){this.tuck(i);idle=4.2}}
  else if(w.st==='lamp'&&lazy)this.off();else if(w.st==='star'&&lazy&&!w.nt){const i=w.s.findIndex(x=>!x);if(i>=0)this.star(i)}
  if(w.st==='night'){w.dk=min(1,w.dk+dt/(w.a<6?60:27))}
  /* 點星星時只聽得到小星星；變暗的時候音樂跟著變小聲 */if(bandS&&bandN==='lull'&&ac&&T-(w.vt||-9)>.4&&w.t>3){w.vt=T;bandS.q.gain.setTargetAtTime((bandVol.lull||.3)*(w.st==='star'||w.ph?w.st==='night'?max(0,1-w.dk*1.05)**1.4:0:1),ac.currentTime,.6)}
  if(['night','star'].includes(w.st)&&rnd()<dt*.7*(1-w.dk)&&w.zz.length<5){const i=Math.floor(rnd()*4);w.zz.push({i,t:0})}for(const z of w.zz)z.t+=dt;w.zz=w.zz.filter(z=>z.t<3)},
 down(){const w=D,G=this.geo();if(w.st==='night'){if(w.dk<.97)tone([523,587,659,784,880][Math.floor(rnd()*5)],.8,.05*(1-w.dk),'sine');puff(ptr.x,ptr.y,4,['#fff6c8','#fff'],{v:50,g:0,k:'star',s:5,l:.8});return}
  if(w.st==='tuck'){let b=-1,bd=1e9;for(let i=0;i<4;i++){if(w.b[i])continue;const p=i<3?G.F[i]:G.bed,d=Math.hypot(ptr.x-p[0],ptr.y-(p[1]-(i<3?85*p[2]:95*G.s)));if(d<bd){bd=d;b=i}}if(b>=0&&bd<190*G.s)this.tuck(b);else S.wob()}
  else if(w.st==='lamp'){const p=G.lamp;if(Math.hypot(ptr.x-p[0],ptr.y-(p[1]-1.1*p[2]))<190*G.s)this.off();else S.wob()}
  else if(w.st==='star'){let b=-1,bd=1e9;for(let i=0;i<6;i++){if(w.s[i])continue;const p=this.starXY(i,G),d=Math.hypot(ptr.x-p[0],ptr.y-p[1]);if(d<bd){bd=d;b=i}}if(b>=0&&bd<G.ww*.34)this.star(b);else tone(1046,.4,.05)}},
 move(){const w=D;if(w.st==='star'&&ptr.mv>24){const G=this.geo();for(let i=0;i<6;i++)if(!w.s[i]){const p=this.starXY(i,G);if(Math.hypot(ptr.x-p[0],ptr.y-p[1])<60*G.s)this.star(i)}}},
 hint(P){const w=D,G=this.geo();if(w.st==='tuck'){const i=w.b.findIndex(b=>!b);if(i<0)return null;const p=i<3?G.F[i]:G.bed;return P(p[0]+10*G.s,p[1]-(i<3?60*p[2]:70*G.s))}if(w.st==='lamp')return P(G.lamp[0]+8*G.s,G.lamp[1]-1.35*G.lamp[2]);if(w.st==='star'&&!w.nt){const i=w.s.findIndex(x=>!x);if(i<0)return null;const p=this.starXY(i,G);return P(p[0]+6*G.s,p[1]+8*G.s)}return null},
 draw(){const w=D,G=this.geo(),s=G.s;if(!allPic(this.pics())){g.fillStyle=lg(0,H,'#33427f','#5a63a0','#7f83bd');g.fillRect(0,0,W,H);return}
  roomPic('bed',G.fy);/* 窗外的星星 */g.save();g.beginPath();g.rect(G.wx-G.ww/2,G.wy-G.wh/2,G.ww,G.wh);g.clip();for(let i=0;i<34;i++){const a=.35+.35*sin(T*(1+sr(i))+i*2);el(G.wx+(sr(i+3)-.5)*G.ww,G.wy+(sr(i+40)-.62)*G.wh*.9,(1.2+sr(i)*1.5)*s,(1.2+sr(i)*1.5)*s,'rgba(255,255,235,'+a+')')}g.restore();
  const big=i=>{const p=this.starXY(i,G),on=w.s[i],pl=w.pu===i?max(0,1-(w.t-w.pt)/.5):0,R=(on?34:26)*s*(1+pl*.34+sin(T*2+i)*.03),A=w.st==='star'||on?1:.0;if(A<=0)return;const e=g.createRadialGradient(p[0],p[1],R*.2,p[0],p[1],R*(on?3.4:2)*(1+pl*.4));e.addColorStop(0,'rgba(255,244,180,'+(on?.85:.34)+')');e.addColorStop(1,'rgba(255,236,150,0)');g.fillStyle=e;g.fillRect(p[0]-R*4.6,p[1]-R*4.6,R*9.2,R*9.2);at(p[0],p[1],1,()=>star(R,on?'#ffc531':'#e3dccf'),sin(T*1.3+i)*.10)};
  const cross=()=>{g.fillStyle='#fdf8f4';g.fillRect(G.wx-.0175*G.k,G.wy-G.wh/2,.035*G.k,G.wh);g.fillRect(G.wx-G.ww/2,G.wy-.017*G.k,G.ww,.034*G.k)};
  /* 檯燈和燈光 */const l=G.lamp;pic3(w.lamp?'nlmp1':'nlmp0',l[0],l[1],l[2]);if(w.ld<.98){const x=l[0],y=l[1]-1.45*l[2],R=2.6*l[2],e=g.createRadialGradient(x,y,l[2]*.3,x,y,R);e.addColorStop(0,'rgba(255,226,150,'+.55*(1-w.ld)+')');e.addColorStop(1,'rgba(255,214,130,0)');g.fillStyle=e;g.fillRect(x-R,y-R,R*2,R*2)}
  /* 小羽的床 */const b=G.bed,bk=b[2],bz=w.b[3],br=sin(T*1.5)*.012;pic3('bedz',b[0],b[1],bk);const sl=bz>.6;zoey(b[0],b[1]-.20*bk,bk/100*.60,sl||w.st===''?{blink:1}:{happy:0,look:[.4,0]});{const o=ez(bz);at(b[0],b[1]+(1-o)*.46*bk,1,()=>{g.scale(1,1+(bz>=1?br:0));pic3('bedb',0,0,bk)})}
  /* 朋友坐在墊子上，蓋小被子 */w.f.forEach((k,i)=>{const[x,y,z]=G.F[i],o=ez(w.b[i]),q=w.b[i]>.6;ticT('cush',SLC[(i+1)%4],x,y+4*s,118*z)||pic3('cush',x,y+4*s,118*z);animal(k,x,y-12*z,z*.92,{blink:q?1:0,happy:0,look:[-.3,-.2],mouth:0});if(o>0)at(x,y+8*z+(1-o)*70*z,1,()=>{g.globalAlpha=min(1,o*2.2);g.scale(1,1+br);ticT('blnk',SLC[i],0,0,116*z)||pic3('blnk',0,0,116*z);g.globalAlpha=1})});
  /* 關燈以後：房間變藍，星星浮在上面 */const d=w.ld*.52;if(d>.01){g.fillStyle='rgba(22,28,78,'+d+')';g.fillRect(0,0,W,H)}if(w.st==='star'||w.s.some(x=>x)){for(let i=0;i<6;i++)big(i)}
  for(const z of w.zz){const p=z.i<3?[G.F[z.i][0]+50*G.F[z.i][2],G.F[z.i][1]-190*G.F[z.i][2]]:[b[0]+.45*bk,b[1]-1.35*bk],u=z.t/3;g.save();g.globalAlpha=sin(u*PI)*.8*(1-w.dk);g.translate(p[0]+sin(z.t*2)*12*s+u*22*s,p[1]-u*70*s);g.font='700 '+(20+u*20)*s+'px Huninn,sans-serif';g.fillStyle='#e8ecff';g.textAlign='center';g.fillText('z',0,0);g.restore()}
  if(w.st==='night'){g.fillStyle='rgba(5,7,22,'+.975*ez(w.dk)+')';g.fillRect(0,0,W,H);for(let i=0;i<6;i++){const p=this.starXY(i,G),a=.30*w.dk*(.5+.5*sin(T*.9+i*1.7));el(p[0],p[1],3.4*s,3.4*s,'rgba(255,244,200,'+a+')')}}}};
/* 睡著以後平板自己關了，隔天打開不要還是黑的：直接回首頁 */
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&scene==='sleep'&&D&&D.st==='night'&&D.dk>.5&&!tr)enter('home')});
/* 變暗以後，小房子也變淡 */
{const b0=btnDraw;btnDraw=function(){const n=scene==='sleep'&&D&&D.st==='night';if(n){g.save();g.globalAlpha=mix(1,.16,D.dk)}b0();if(n)g.restore()}}
/* 首頁的月亮 */
function moonDraw(){const[x,y,r]=moonXY(),h=new Date().getHours(),nt=h>=19||h<6,b=D.sel===7?back(cl(D.st*4))*.16:0,e=g.createRadialGradient(x,y,r*.4,x,y,r*(nt?2.0:1.5));e.addColorStop(0,'rgba(255,244,190,'+(nt?.85:.5)+')');e.addColorStop(1,'rgba(255,244,190,0)');g.fillStyle=e;g.fillRect(x-r*2,y-r*2,r*4,r*4);at(x,y,1+b,()=>{if(!pic3('moonb',0,r*.06,r*1.62)){el(0,0,r*.8,r*.8,'#ffd96a');el(r*.3,-r*.1,r*.62,r*.62,'#bfe3f5')}},sin(T*1.1)*.07)}
const onMoon=()=>{const[x,y,r]=moonXY();return Math.hypot(ptr.x-x,ptr.y-y)<max(64,r*1.32)};
{const d0=homeDraw;homeDraw=function(dt){d0(dt);if(D&&scene==='home')moonDraw()};const u0=homeUp;homeUp=function(){if(!tr&&D.sel===undefined&&hold<1.2&&onMoon()){hold=0;D.sel=7;D.st=0;S.bell();const[x,y]=moonXY();party(x,y,14);nen('moonw');later(.9,()=>go('sleep'));return}return u0()}}
/* 畫圖那一行叫的時候沒有帶著自己，先綁好 */
for(const k of['slide','caro','sleep'])SCN[k].draw=SCN[k].draw.bind(SCN[k]);
