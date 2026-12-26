/* ========== 去下一座島：走彩虹橋、坐船、坐火車輪流 ==========
 不點也會到，點了會快一點。船：點水面海豚跳出來，點帆吹風；火車：點一下嘟嘟叫，中間過一個山洞，出來就是下一座島的風景。
 圖在 art3d/sets/dio_b1play.py。玩完一座島回家（home）還是走彩虹橋
 （這兩句是用變數選的，寫在這裡 lines2.py 才找得到：say('坐船出發囉！') say('火車要開囉！大家坐好！')） */
const tripOf=a=>{const h=a&&typeof a==='object',b=h?a.isl||0:a||0;return h&&a.home||b>=ISLE.length-1?0:b%3};
const TRIPP=[[],['bot0','bot1'],['loco','wag0','wag1','wag2','twhl','prtl']],tripBg=b=>[LEVELS[b*5+4].bg,LEVELS[min(LEVELS.length-1,b*5+5)].bg];
{const i0=INIT.bridge;
 SCN.bridge={get song(){return D&&D.trip===2?'old':'row'},init(a){i0(a);const w=D;w.trip=tripOf(a);if(!w.trip)return;const b=w.isl*5;Object.assign(w,{p:0,v:0,sc:0,k:[0,1,2,3,4].map(i=>LEVELS[b+i].a),dl:[],sm:[],hp:{},tn:0});later(3.3,()=>say(w.trip===1?'坐船出發囉！':'火車要開囉！大家坐好！'));later(.2,()=>nen(w.trip===1?'boatw':'trainw'));if(w.trip===2)later(4.6,choo)},
 down(){const w=D;if(!w.trip){S.note(Math.floor(rnd()*6));return}if(w.e)return party(ptr.x,ptr.y,10);let b=null,bd=1e9;for(const k in w.hp){const q=w.hp[k];if(!q.x)continue;const d=Math.hypot(ptr.x-q.x,ptr.y-q.y);if(d<bd){bd=d;b=k}}
  if(b&&bd<52*wS()){w.hp[b].t=w.t;b==='zoey'?giggle():en(b);w.v=min(1,w.v+.3);return}
  if(w.trip===2){choo();w.v=min(1,w.v+.55);return}
  if(ptr.y>H*.60)dolph(ptr.x,ptr.y);else{hiss(.7,700,.22);hiss(.5,1300,.12);w.gu=w.t;nen('wheew',null,3)}w.v=min(1,w.v+.45)},
 move(dx){const w=D;if(w.trip&&dx>0&&!w.e)w.v=min(1,w.v+dx/W*1.2)},
 hint(P){const w=D;if(!w.trip||w.e||w.t<3.6)return null;return w.trip===1?P(W*(port?.70:.74),H*.80):P(W*(port?.77:.82)+.15*wS()*(port?80:106),H*(port?.70:.80)+61*wS()-1.15*wS()*(port?80:106))}}}
/* 嘟嘟 */
function choo(){const w=D;if(w.trip!==2||w.t-(w.ch||-9)<.7)return;w.ch=w.t;const n=ac?ac.currentTime:0;for(const[t,d]of[[0,.22],[.32,.55]]){for(const f of[466,587,740])tone(f,d,.085,'triangle',f*.985,n+t);later(t,()=>hiss(d,2600,.10))}nen('choow',null,3);for(let i=0;i<6;i++)w.sm.push({a:-i*.09,b:1})}
function dolph(x,y){const w=D;if(w.dl.length>2)return;w.dl.push({x:cl(x,W*.12,W*.88),t:0,f:x<W/2?1:-1});S.plop();hiss(.3,800,.25);puff(x,max(y,H*.72),16,['#cdeefa','#8fd6de','#fff'],{v:330,a:-PI/2,sp:1.3,g:640,s:8});if(!w.dn){w.dn=1;later(.5,()=>say('海豚來跟我們玩耶！'))}else later(.25,()=>cluck('dolph',.4))}
{const u0=bridgeUpd,d0=bridgeDraw;
 bridgeUpd=function(dt){const w=D;if(!w.trip||w.home)return u0(dt);w.t+=dt;const go1=w.t>1.6;w.v*=Math.exp(-.75*dt);
  if(go1&&!w.e){const P=TRIPP[w.trip];if(!allPic(P)&&w.t<9)return;w.p+=dt*(1/14.5+w.v*.10)}w.sc+=dt*(go1&&!(w.e&&w.trip===2)?150+230*w.v:0)*(w.e?max(0,1-(w.t-w.e)*1.2):1);
  if(w.trip===1){for(const q of w.dl)q.t+=dt;w.dl=w.dl.filter(q=>q.t<1.5);if(w.p>.42&&!w.dn)dolph(W*(port?.78:.80),H*.8)}
  else{for(const q of w.sm)q.a+=dt;w.sm=w.sm.filter(q=>q.a<2.4);if(go1&&!w.e&&w.t-(w.st2||0)>.42-.2*w.v){w.st2=w.t;w.sm.push({a:0,b:0});hiss(.07,620+rnd()*160,.10)}if(w.p>.40&&!w.tn){w.tn=1;say('過山洞囉！');nen('tunnelw')}}
  if(w.p>=1&&!w.e){w.e=w.t;S.yay();party(W/2,H*.35,40);say('到囉！好漂亮喔！');if(w.trip===2)choo()}
  if(w.e&&w.t-w.e>3.4&&!w.out){w.out=1;(w.isl+1)*5<LEVELS.length?go('map',{auto:(w.isl+1)*5}):go('map')}};
 bridgeDraw=function(){const w=D;if(!w.trip||w.home||!allPic(TRIPP[w.trip]))return d0();w.trip===1?boatDraw(w):trainDraw(w)}}
/* 車上、船上的人 */
const rider=(w,k,x,y,s,o)=>{const q=w.hp[k]=w.hp[k]||{t:-9},h=w.t-q.t,j=h<.7?abs(sin(h/.7*PI*2))*(1-h/.7)*34*s:0;q.x=x+(o.gx||0);q.y=y-95*s+(o.gy||0);k==='zoey'?zoey(x,y-j,s*.88,{cheer:o.cheer,happy:o.happy||h<1}):animal(k,x,y-j,s,{happy:h<1.2||o.happy,mouth:h<.5?.7:0,hop:0,look:o.look})};
function waveBand(y,A,L,v,c0,c1,c2,ph){const f=x=>y+sin((x+w_(v))/L+ph)*A+sin((x+w_(v)*1.6)/L*2.3+ph*2)*A*.35;g.beginPath();g.moveTo(0,H);for(let x=0;x<=W+14;x+=14)g.lineTo(x,f(x));g.lineTo(W+14,H);g.closePath();g.fillStyle=lg(y-A,y+H*.22,c0,c1,c2);g.fill();for(const[dy,c,z]of[[2,'rgba(255,255,255,.75)',5],[11,'rgba(255,255,255,.28)',4]]){g.beginPath();for(let x=0;x<=W+14;x+=14)x?g.lineTo(x,f(x)+dy*wS()):g.moveTo(x,f(x)+dy*wS());g.strokeStyle=c;g.lineWidth=z*wS();g.stroke()}return f}
const w_=v=>D.sc*v+D.t*26*v;
function boatDraw(w){const s=wS(),y0=H*(port?.50:.51),k=s*(port?98:101);g.fillStyle=lg(0,y0,'#8fd0f2','#c9ecf5','#fff0d6');g.fillRect(0,0,W,y0+20);if(!sunBig(W*.22,H*.15,s*.9))el(W*.22,H*.15,56*s,56*s,'#fff3c4');
 for(let i=0;i<6;i++){const x=((sr(i)*W*1.5-(w.sc*.10+w.t*7)*(1+sr(i+3)))%(W*1.5)+W*1.5)%(W*1.5)-W*.25;pic3('cloud'+i%2,x,H*(.10+sr(i+6)*.22),(70+50*sr(i))*s)}
 const p=ez(cl(w.p)),is=s*mix(.34,port?.92:1.12,p),ix=W*mix(.93,port?.70:.80,p),iy=mix(y0+4*s,y0-24*s,p);at(ix,iy,is,()=>ISLE[w.isl+1].art());
 waveBand(y0+4*s,5*s,70*s,.35,'#a5e2ee','#8fd6e8','#7cc9e2',0);waveBand(y0+(port?70:54)*s,8*s,96*s,.6,'#93dbea','#77c9e0','#63bad8',1.7);
 const by=y0+(port?150:140)*s,bx=W*(port?.45:.42)+sin(w.t*.5)*14*s+ez(cl(w.p*3-2))*40*s,b=sin(w.t*1.7)*8*s,r=sin(w.t*1.35)*.035-(w.t-(w.gu||-9)<1?sin((w.t-w.gu)*PI)*.05:0);
 for(const q of w.dl)if(q.f>0)dolD(q,by,s);
 at(bx,by+b,1,()=>{pic3('bot0',0,0,k);w.k.forEach((a,i)=>rider(w,a,(-1.92+i*.66)*k,-.42*k+(i%2?.05:0)*k,k/100*.47,{gx:bx,gy:by+b,happy:w.e||w.v>.5}));rider(w,'zoey',1.62*k,-.50*k,k/100*.52,{cheer:w.v>.25||w.e||w.t%5<2,happy:1,gx:bx,gy:by+b});pic3('bot1',0,0,k)},r);
 /* 船邊的浪花 */for(let i=0;i<9;i++){const u=((w.t*.55+i/9)%1);el(bx+(2.2-u*4.9)*k,by+(26+sin(i*2)*5)*s,(20+26*sin(u*PI))*s,(6+8*sin(u*PI))*s,'rgba(255,255,255,'+(.55*sin(u*PI))+')')}
 for(const q of w.dl)if(q.f<0)dolD(q,by,s);
 waveBand(by+34*s,11*s,128*s,.95,'#7fd0e6','#5fb9da','#4aa6cf',3.1);waveBand(by+(port?150:112)*s,14*s,170*s,1.35,'#69c3e0','#4eacd3','#3d98c6',4.6)}
/* 海豚：從水裡跳出來，畫一個彎 */
function dolD(q,by,s){const u=q.t/1.35;if(u>1)return;const x=q.x+(u-.5)*230*s*q.f,y=by+70*s-sin(u*PI)*230*s,r=(u-.5)*1.9*q.f;g.save();g.beginPath();g.rect(0,0,W,by+62*s);g.clip();at(x,y,1,()=>{g.scale(q.f,1);animal('dolph',0,60*s,s*.62,{happy:1,mouth:.6})},r);g.restore();if(q.t>1.2&&!q.sp){q.sp=1;hiss(.25,700,.2);puff(x,by+50*s,12,['#cdeefa','#fff'],{v:260,a:-PI/2,sp:1.4,g:620,s:7})}}
function trainDraw(w){const s=wS(),gy=H*(port?.70:.80),k=s*(port?80:106),[A,B]=tripBg(w.isl),TL=W*1.45+420,S1=2050+W*.2,x1=W*1.02+(S1-w.sc)*1,x2=x1+TL,inn=x1<W&&x2>0;
 /* 前一座島的風景 → 山洞 → 下一座島的風景。山洞的位置跟著進度走 */const P1=.40,P2=.70,pr=w.p,tx=pr<P1?W+60:mix(W+60,-TL-60,(pr-P1)/(P2-P1)),t1=tx,t2=tx+TL;
 if(t1>0)scenery(A,w.sc*.8,gy,s);if(t2<W){g.save();g.beginPath();g.rect(max(0,t2),0,W,H);g.clip();scenery(B,w.sc*.8+900,gy,s);g.restore()}
 if(t1<W&&t2>0){g.save();g.beginPath();g.rect(t1,0,TL,H);g.clip();g.fillStyle=lg(0,H,'#4b3f5e','#5d4d6d','#3c3250');g.fillRect(max(0,t1),0,W,H);for(let r=0;r<Math.ceil(H/(46*s));r++)for(let c=-1;c<W/(92*s)+2;c++){const bw=92*s,x=((c*bw+(r%2)*bw/2+t1)%(W+bw*2)+W+bw*2)%(W+bw*2)-bw;g.beginPath();g.roundRect(x+2*s,r*46*s+2*s,bw-4*s,42*s,9*s);g.fillStyle=['rgba(255,235,255,.055)','rgba(255,235,255,.085)','rgba(255,235,255,.035)'][(r*3+c*7+99)%3];g.fill()}
  for(let i=0;i<9;i++){const x=t1+(i+.6)*230*s,y=H*(port?.36:.28);if(x<-140||x>W+140)continue;const e=g.createRadialGradient(x,y,0,x,y,170*s);e.addColorStop(0,'rgba(255,232,160,.75)');e.addColorStop(.3,'rgba(255,214,130,.28)');e.addColorStop(1,'rgba(255,200,110,0)');g.fillStyle=e;g.fillRect(x-170*s,y-170*s,340*s,340*s);el(x,y,15*s,18*s,'#fff3c4')}g.restore()}
 /* 鐵軌 */const ry=gy+58*s;g.fillStyle=lg(ry-22*s,ry+34*s,'#dcc6a4','#c7ac86','#a98c68');g.beginPath();g.roundRect(-20,ry-18*s,W+40,50*s,16*s);g.fill();const sp=52*s;for(let x=-((w.sc)%sp)-sp;x<W+sp;x+=sp){g.beginPath();g.roundRect(x,ry-10*s,26*s,32*s,6*s);g.fillStyle=lg(ry-10*s,ry+22*s,'#a9764f','#8a5c3a');g.fill()}for(const y of[-4,12]){g.fillStyle='#8d8894';g.fillRect(0,ry+y*s,W,7*s);g.fillStyle='#dcd9e2';g.fillRect(0,ry+y*s,W,2.6*s)}
 const y=ry+3*s,X=W*(port?.77:.82),J=i=>sin(w.sc*.05+i*1.7)*1.5*s*(w.sc?1:0),n=port?2:3,G=port?[[0,1,2],[3,4]]:[[0,1],[2,3],[4]],wh=(x,r)=>at(x,y-r*.36*k*1.18,1,()=>pic3('twhl',0,0,k*r),w.sc/(.36*r*k));
 for(let i=0;i<n;i++){const cx=X-(2.42+i*1.98)*k,q=G[i],m=q.length;at(cx,y+J(i)-.02*k,1,()=>{q.forEach((a,j)=>rider(w,w.k[a],(j-(m-1)/2)*(m>2?.50:.72)*k,-.70*k,k/100*(m>2?.44:.50),{gx:cx,gy:y,happy:w.e||w.v>.5}));pic3('wag'+i,0,0,k)});for(const u of[-.48,.48])wh(cx+u*k,.72)}
 at(X,y+J(9),1,()=>{rider(w,'zoey',-.72*k,-.66*k,k/100*.56,{cheer:w.t-(w.ch||-9)<1.2||w.e,happy:1,gx:X,gy:y});pic3('loco',0,0,k)});for(const u of[-.80,-.02,.76])wh(X+u*k,1);{const a=w.sc/(.36*k),dx=cos(a)*.17*k,dy=sin(a)*.17*k,yy=y-.425*k;ln([[X-.80*k+dx,yy+dy],[X+.76*k+dx,yy+dy]],'#d9a32c',9*s);ln([[X-.80*k+dx,yy+dy-1.5*s],[X+.76*k+dx,yy+dy-1.5*s]],'#ffe08a',3.4*s)}
 if(inn||t1<X&&t2>X){const e=g.createLinearGradient(X+1.3*k,0,X+4.6*k,0);e.addColorStop(0,'rgba(255,244,190,.55)');e.addColorStop(1,'rgba(255,244,190,0)');if(t1<X+1.4*k&&t2>X)pa(e,()=>{g.moveTo(X+1.28*k,y-1.55*k);g.lineTo(X+4.6*k,y-2.3*k);g.lineTo(X+4.6*k,y-.2*k);g.lineTo(X+1.28*k,y-1.40*k);g.closePath()})}
 /* 煙 */for(const q of w.sm){if(q.a<0)continue;const u=q.a/2.4,r=(q.b?20:13)*s*(1+u*3.2),x=X+.86*k-q.a*(70+170*w.v)*s,yy=y-2.12*k-q.a*46*s;g.globalAlpha=(1-u)*.8;el(x+r*.16,yy+r*.16,r,r,'rgba(196,188,204,.5)');el(x,yy,r,r,'#ffffff');g.globalAlpha=1}
 /* 洞口的石柱在火車前面 */for(const[x,f]of[[t1,1],[t2,-1]])if(x>-150*s&&x<W+150*s)at(x,ry+30*s,1,()=>{g.scale(f,1);pic3('prtl',0,0,H*1.02/6.5)})}
/* 坐船時小小聲的海浪 */
{const a0=ambOf;ambOf=function(){return scene==='bridge'&&D&&D.trip===1?['sea',.9]:a0()}}
