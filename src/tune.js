/* ========== 遊樂園第三頁：樂器 ==========
 冰棒木琴、鼓和餅乾鈸、豎琴、冰淇淋沙鈴。怎麼敲都好聽：全部只有 C D E G A 五個音
 敲一敲，停下來，動物樂團就照她敲的順序再演一次（只記她敲了哪些音，不用麥克風），演完換下一個樂器
 每一根手指都算，十根手指一起敲也可以；手指滑過去就一排一起響
 圖在 art3d/sets/dio_g3tune.py，聲音 x_xy* x_hp* x_dr* x_sk* x_mb* 在 music/tune_s.py，用 tfree.py LP tune 測
 （用變數選的句子寫在這裡，lines2.py 才找得到：say('敲敲看！每一個都很好聽喔！') say('打鼓囉！咚咚咚！') say('手指滑過去，好像在下雨喔！') say('抓住甜筒搖一搖！沙沙沙！')
 say('動物樂團要演奏你的歌囉！') say('換動物來演奏囉！')） */
const TNI=['xylo','drum','harp','shak'],TNE=['xylow','drumw','harpw','shakw'],TNL=['敲敲看！每一個都很好聽喔！','打鼓囉！咚咚咚！','手指滑過去，好像在下雨喔！','抓住甜筒搖一搖！沙沙沙！'],
 TNC=['#ff7388','#ff9f52','#f2bd2e','#7fc95c','#43b894','#4fa5ea','#9a86ee','#ee79ba'],
 /* 五聲音階：C D E G A C D E，離 C 幾個半音 */TNN=[0,2,4,7,9,12,14,16],
 /* 冰棒的長短 */TNH=[1,.955,.91,.865,.82,.775,.73,.685],
 /* 錄了哪幾個音（離 C 幾個半音）；其他的用最近的那一個調 */TNP={xy:[[0,'xy1'],[7,'xy2'],[12,'xy3']],hp:[[0,'hp1'],[4,'hp2'],[8,'hp3'],[12,'hp4'],[16,'hp5']],mb:[[-12,'mb1'],[-1,'mb2'],[12,'mb3']]},
 TNX=['xy1','xy2','xy3','hp1','hp2','hp3','hp4','hp5','mb1','mb2','mb3','dr0','dr1','dr2','sk0','sk1','sk2','sk3','clap'],
 /* 鼓的三個地方：大鼓、小鼓、餅乾鈸的顏色 */TND=['#ff8fa8','#6fbdf0','#d99a55'],TNM=['#ff9fbe','#8fd9b8'],
 /* 大豎琴：上緣和下緣（公尺），弦在中間 */TNHT=[[-1.52,2.42],[-1.24,2.58],[-.92,2.50],[-.52,2.24],[-.08,2.02],[.40,1.94],[.86,2.00],[1.24,1.98],[1.50,1.76]],TNHB=[[-1.50,.20],[-.60,.34],[.40,.82],[1.10,1.32],[1.50,1.76]],
 tnAt=(P,x)=>{for(let i=1;i<P.length;i++)if(x<=P[i][0]){const q=(x-P[i-1][0])/(P[i][0]-P[i-1][0]);return mix(P[i-1][1],P[i][1],q)}return P[P.length-1][1]};
/* 放一個音。w：幾秒後（樂團演奏時對準拍子） */
const tnS=(n,r=1,v=1,w=0)=>{if(!ac||mute)return;const b=mLoad('x:'+n);if(!b)return 0;const s=ac.createBufferSource(),q=ac.createGain();s.buffer=b;s.playbackRate.value=r;q.gain.value=v;s.connect(q).connect(mg);s.start(ac.currentTime+max(0,w));return 1},
 tnP=(k,st,v,w)=>{const A=TNP[k];let b=A[0];for(const a of A)if(abs(a[0]-st)<abs(b[0]-st))b=a;return tnS(b[1],2**((st-b[0])/12),v,w)},
 tnNote=(i,n,v=1,w=0)=>i===0?tnP('xy',TNN[n],1.8*v,w)||tone(523*2**(TNN[n]/12),.35,.16*v,'triangle',0,ac?ac.currentTime+w:0):i===2?tnP('hp',TNN[n],1.8*v,w)||tone(262*2**(TNN[n]/12),.8,.16*v,'triangle',0,ac?ac.currentTime+w:0):i===1?tnS('dr'+n,1,[1.9,1.7,1.3][n]*v,w)||hiss(.12,[200,420,3000][n],.4):tnS('sk'+n,1,1.7*v,w)||hiss(.07,4200,.3);
/* 音符 */
const tnMark=(x,y,z,c,r=0,two=1)=>at(x,y,z,()=>{for(const[q,w]of[['#fffdf8',9],[c,0]]){g.fillStyle=g.strokeStyle=q;g.lineCap=g.lineJoin='round';for(const d of two?[0,40]:[0]){g.beginPath();g.ellipse(d,d*-.12,13+w*.5,10+w*.5,-.35,0,PI*2);g.fill();g.beginPath();g.moveTo(d+11,d*-.12-3);g.lineTo(d+11,-52-d*.12);g.lineWidth=5+w;g.stroke()}g.beginPath();if(two){g.moveTo(11,-52);g.lineTo(51,-57);g.lineWidth=11+w}else{g.moveTo(11,-52);g.quadraticCurveTo(30,-44,27,-26);g.lineWidth=6+w}g.stroke()}},r);
const TNQ=[];for(const[n,c]of[['pointerdown','d'],['pointermove','m'],['pointerup','u'],['pointercancel','u']])cv.addEventListener(n,e=>{if(scene==='tune'&&!tr&&D&&D.fg)TNQ.push([c,e.pointerId,e.clientX,evY(e)])});

SCN.tune={song:'twinkle',lim:()=>!D||D.st!=='play'?2:D.all>3?6:1.2,
 pics:()=>['r_ball'+(port?'P':'L'),...[0,1,2,3,4,5,6,7].map(i=>'tn_l'+i),'tn_drum','tn_tom','tn_cook','tn_stand','tn_stk','tn_harp','tn_mr0','tn_mr1','tn_xys','tn_hps'],
 init(o,rd=0){const an=pals(4).slice(1);for(const k of['bear','cat','deer','bird','pang'])if(an.length<4&&!an.includes(k))an.push(k);D={rd,t:0,st:'play',s0:0,i:0,ti:-9,fg:new Map(),an,rec:[],nt:[],hb:Array(8).fill(-9),hd:Array(8).fill(-9),hc:0,mr:[{x:0,y:0,r:0,v:0,d:0,s:0,t:-9},{x:0,y:0,r:0,v:0,d:0,s:0,t:-9}],hp:[-9,-9,-9,-9,-9],zh:-9,all:0,seen:{},ap:0,ev:null};const w=D;TNQ.length=0;for(const k of TNX)mLoad('x:'+k);
  later(.4,()=>nen('tunew'));later(1.6,()=>{if(D===w&&w.i===0&&!w.seen[0]){w.seen[0]=1;say(TNL[0])}})},
 /* ---- 位置 ---- */
 geo(){const s=wS(),ic=port?{y:H*.170,r:46*s,d:127*s}:{y:H*.088,r:50*s,d:132*s},n=port?5:8,dx=port?W*.186:W*.1155,x0=W/2-dx*(n-1)/2,by=H*(port?.93:.968),k=port?dx/.93:dx/.76;
  return{s,ic,xy:{n,dx,x0,y:by,k},dr:port?[[W*.44,H*.945,228*s],[W*.215,H*.735,170*s],[W*.775,H*.775,176*s]]:[[W*.5,H*.955,232*s],[W*.20,H*.90,180*s],[W*.80,H*.86,192*s]],hp:{x:W*(port?.50:.515),y:H*(port?.90:.975),k:port?W*.94/3.7:min(W*.655/3.7,H*.80/2.92)},mr:port?[[W*.28,H*.90,250*s],[W*.72,H*.90,250*s]]:[[W*.30,H*.955,226*s],[W*.70,H*.955,226*s]],fy:H*(port?.60:.62)}},
 /* 豎琴第 i 條弦：[x, 上, 下] */
 str(i,G=this.geo()){const q=G.hp,x=-1.16+i*.325;return[q.x+x*q.k,q.y-(tnAt(TNHT,x)-.06)*q.k,q.y-(tnAt(TNHB,x)+.08)*q.k]},
 icon(i,G=this.geo()){return[W/2+(i-1.5)*G.ic.d,G.ic.y,G.ic.r]},
 /* 動物和小羽站在哪裡：[x, 腳, 大小] */
 who(j,G=this.geo()){const s=G.s;return port?[W*[.115,.315,.70,.89,.51][j],H*[.615,.590,.590,.615,.605][j],s*[.92,.86,.86,.92,1.06][j]]:[W*[.085,.275,.725,.915,.5][j],H*[.60,.565,.565,.60,.575][j],s*[1.02,.98,.98,1.02,1.06][j]]},
 /* 手指在哪一個上面。沒有就是 -1 */
 key(x,y,G=this.geo()){const w=D,i=w.i;if(i===0){const q=G.xy,n=cl(Math.round((x-q.x0)/q.dx),0,q.n-1);return y>q.y-2.25*TNH[n]*q.k-26*G.s?n:-1}
  if(i===1){let b=-1,bd=1e9;G.dr.forEach(([X,Y,k],j)=>{const d=Math.hypot(x-X,(y-(Y-[.95,.80,1.55][j]*k))*1.15)/k;if(d<bd){bd=d;b=j}});return bd<1.45?b:-1}
  if(i===2){let b=-1,bd=1e9;for(let j=0;j<8;j++){const d=abs(this.str(j,G)[0]-x);if(d<bd){bd=d;b=j}}const[,a,c]=this.str(b,G);return bd<90*G.s&&y>a-90*G.s&&y<c+120*G.s?b:-1}
  return y>H*(port?.52:.42)?(x<W/2?0:1):-1},
 /* 敲一下。v：多大聲；q：自己示範的，不記下來 */
 hit(n,v=1,q){const w=D,i=w.i,G=this.geo(),s=G.s;let x,y,c;
  if(i===0){x=G.xy.x0+n*G.xy.dx;y=G.xy.y-2.05*TNH[n]*G.xy.k;c=TNC[n]}else if(i===1){const d=G.dr[n];x=d[0];y=d[1]-[1.2,1.05,1.75][n]*d[2];c=TND[n]}else if(i===2){const q=this.str(n,G);x=q[0];y=q[1];c=TNC[n]}else{const d=G.mr[n>1?1:0];x=d[0]+w.mr[n>1?1:0].x;y=d[1]-1.9*d[2]+w.mr[n>1?1:0].y;c=TNM[n>1?1:0]}
  if(w.t-w.hb[n]<.055)return;w.hb[n]=w.t;if(i===1)w.hd[n]=max(0,w.hd[n])+1;tnNote(i,n,v);const J=w.hc++%5;w.hp[J]=w.t;if(w.hc%2)w.hp[(J+2)%5]=w.t;if(w.nt.length<14)w.nt.push({x:x+(rnd()-.5)*30*s,y:y-10*s,c,t:0,r:(rnd()-.5)*.5,two:rnd()<.6,v:(rnd()-.5)*60*s});
  if(!q){w.all++;w.rec.push({t:w.t,i,n});if(w.rec.length>40)w.rec.shift()}},
 set(i){const w=D;if(w.st!=='play'||i===w.i){nen(TNE[i],null,2);return}w.i=i;w.ti=w.t;w.hb.fill(-9);for(const f of w.fg.values())f.k=-1;S.pop();nen(TNE[i]);if(!w.seen[i]){w.seen[i]=1;later(1.1,()=>{if(D===w&&w.i===i&&w.st==='play')say(TNL[i])})}},
 tap(x,y,f){const w=D,G=this.geo();if(w.st==='play')for(let i=0;i<4;i++){const q=this.icon(i,G);if(Math.hypot(x-q[0],y-q[1])<68*G.s){this.set(i);return}}
  if(w.st!=='play'){/* 樂團演奏的時候也可以一起玩 */const P=this.band(G);let b=null,bd=1e9;for(const q of P){const d=Math.hypot(x-q[1],y-(q[2]-90*q[3]));if(d<bd){bd=d;b=q}}if(b&&bd<100*b[3]){w.hp[b[0]]=w.t;b[0]===4?giggle():palEn(w.an[b[0]])}else tnP('hp',TNN[2+Math.floor(rnd()*6)],.5);puff(x,y,7,['#ffe27a','#fff','#ffb7d6','#bfe3ff'],{v:200,k:'star',s:9*G.s,l:.7});return}
  const n=this.key(x,y,G);f.k=n;if(w.i===3&&n>=0){f.m=n;f.sx=w.mr[n].x;f.sy=w.mr[n].y;f.d=0;this.shake(n,1);return}if(n>=0){this.hit(n);return}
  for(let j=0;j<5;j++){const q=this.who(j,G);if(Math.hypot(x-q[0],y-(q[1]-95*q[2]))<92*q[2]){w.hp[j]=w.t;j===4?giggle():palEn(w.an[j]);return}}},
 /* 沙鈴搖一下：兩個聲音輪流 */
 shake(m,v){const w=D,q=w.mr[m];if(w.t-q.t<.085)return;q.t=w.t;q.s^=1;q.v+=(q.s?1:-1)*9*v;w.hb[m*2+q.s]=-9;this.hit(m*2+q.s,min(1,.45+.55*v))},
 fingers(){const w=D,G=this.geo();for(const[c,id,x,y]of TNQ.splice(0)){if(c==='d'){if(btnDraw.on&&id===ptr.id)continue;idle=0;const f={x,y,x0:x,y0:y,k:-1,d:0};w.fg.set(id,f);this.tap(x,y,f);continue}
   const f=w.fg.get(id);if(!f)continue;if(c==='u'){w.fg.delete(id);continue}const dx=x-f.x,dy=y-f.y,d=Math.hypot(dx,dy);if(d>1.5)idle=0;if(w.st==='play'&&f.k>=0){if(w.i===3){const q=w.mr[f.m];if(q){q.fx=cl(f.sx+x-f.x0,-90*G.s,90*G.s);q.fy=cl(f.sy+y-f.y0,-110*G.s,60*G.s);f.d+=d;if(f.d>44*G.s){f.d=0;this.shake(f.m,cl(d/(26*G.s),.3,1))}}}
     else if(w.i===2){/* 滑過去：中間每一條弦都要響 */const a=this.key(x,y,G);if(a>=0&&a!==f.k){const st=a>f.k?1:-1;for(let j=f.k+st;j!==a+st;j+=st)this.hit(j,.85);f.k=a}}
     else{const a=this.key(x,y,G);if(a!==f.k&&a>=0){this.hit(a,.9);f.k=a}}}
    f.x=x;f.y=y}},
 upd(dt){const w=D;w.t+=dt;if(boothWait(w,'tune'))return;this.fingers();const G=this.geo(),s=G.s;
  for(const q of w.nt)q.t+=dt;w.nt=w.nt.filter(q=>q.t<1.5);
  w.mr.forEach((q,m)=>{const on=[...w.fg.values()].some(f=>f.m===m&&f.k>=0)&&w.i===3&&w.st==='play',tx=on&&q.fx!==undefined?q.fx:0,ty=on&&q.fy!==undefined?q.fy:0;if(!on)q.fx=q.fy=undefined;q.x=mix(q.x,tx,1-Math.exp(-18*dt));q.y=mix(q.y,ty,1-Math.exp(-18*dt));q.v+=(-q.r*260-q.v*13)*dt;q.r=cl(q.r+q.v*dt,-.5,.5)});
  if(w.st==='play'){/* 敲了五下以上，停下來一會兒，樂團就接著演 */if(w.fg.size)w.q0=w.t;const last=w.rec.length?w.rec[w.rec.length-1].t:-9;if(w.rec.length>=5&&idle>2.3&&w.t-last>2.3&&!w.fg.size||w.rec.length>=5&&w.t-last>9)return this.play();
   /* 太久沒有人玩：自己敲幾下給她看 */if(idle>7&&w.t-w.ap>5.5){w.ap=w.t;const P=[[0,2,4,2],[0,1,0,2],[0,2,4,6],[0,1,2,3]][w.i],m=G.xy.n;P.forEach((n,j)=>later(j*.32,()=>{if(D===w&&w.st==='play'&&idle>6)this.hit(w.i===0?min(n,m-1):n,.7,1)}))}
   /* 停在那邊的紀錄太舊就忘掉，不要把很久以前敲的接在一起 */if(w.rec.length&&w.rec.length<5&&w.t-last>9)w.rec=[]}
  else if(w.st==='band'){const u=w.t-w.s0,E=TNEI;while(w.pi<w.pl.length&&w.pl[w.pi].s*E<=u+.03){const q=w.pl[w.pi++],d=q.s*E-u;if(q.k==='n'){tnNote(q.i,q.n,1,d);w.cu=q.o;w.hp[q.i]=w.t;w.bi=w.t;const P=this.band(G).find(p=>p[0]===q.i);if(P&&w.nt.length<16)w.nt.push({x:P[1]+(rnd()-.5)*50*s,y:P[2]-205*P[3],c:q.c,t:0,r:(rnd()-.5)*.5,two:rnd()<.6,v:(rnd()-.5)*60*s})}else if(q.k==='b')tnP('mb',q.n,.85,d);else if(q.k==='h')tnP('hp',q.n,.42,d);else if(q.k==='d')tnS('dr0',1,.62,d);else if(q.k==='s')tnS('sk'+(q.n?1:0),1,.45,d);else if(q.k==='z'){tnS('dr2',1,.9,d);for(const n of[0,4,7,12])tnP('mb',n,.6,d+n*.004)}if(q.k==='d')w.zh=w.t}
   if(u>w.pe*E+.7&&!w.bw){w.bw=w.t;w.st='bow';w.s0=w.t;S.yay();party(W/2,H*.32,40);for(let i=0;i<11;i++)tnS('clap',.92+rnd()*.2,.45+.45*rnd(),.1+i*.17+rnd()*.05);say('好棒喔！大家拍拍手！');later(1.6,()=>nen('bravow'))}}
  else if(w.st==='bow'){if(rnd()<dt*8)puff(rnd()*W,-10,1,['#ff8fb4','#ffd24a','#8fd6e8','#a7e08a','#c9a6f5'],{v:20,g:130,s:9*s,l:3});if(w.t-w.s0>3.4){w.rd++;w.st='play';w.s0=w.t;w.rec=[];w.bw=0;w.nt=[];idle=0;w.ap=w.t;const i=(w.i+1)%4;w.i=-1;this.set(i);if(!(w.rd>1)&&w.seen[i]!==2){w.seen[i]=2}}}},
 /* 她敲的 → 拍子：先後順序不變，間隔對到八分音符上；底下鋪和弦、鼓和沙鈴 */
 play(){const w=D,R=w.rec.slice(-26);let s=0;const N=R.map((q,i)=>{if(i){const d=q.t-R[i-1].t;s+=d<.09?0:cl(Math.round(d/.26),1,3)}return{k:'n',s,i:q.i,n:q.n,o:i,c:q.i===1?TND[q.n]:q.i===3?TNM[q.n>1?1:0]:TNC[q.n]}});
  let L=Math.ceil((s+1)/8)*8;const A=[...N];if(L<=8){for(const q of N)A.push({...q,s:q.s+8,o:q.o});L=16}const bars=L/8,C=[[-12,[0,4,7]],[-15,[0,4,9]],[-7,[0,5,9]],[-5,[2,7,11]]];
  for(let b=0;b<bars;b++){const c=b===bars-1&&bars>1?C[3]:C[b%4],o=b*8;A.push({k:'b',s:o,n:c[0]+(c[0]<-12?12:0)},{k:'b',s:o+4,n:c[0]+(c[0]<-12?12:0)},{k:'d',s:o},{k:'d',s:o+4});for(const[j,n]of c[1].entries()){A.push({k:'h',s:o+2+j*.5,n},{k:'h',s:o+6+j*.5,n})}for(const j of[1,3,5,7])A.push({k:'s',s:o+j,n:j%4===3})}
  A.push({k:'z',s:L},{k:'d',s:L});A.sort((a,b)=>a.s-b.s);w.pl=A;w.pi=0;w.pe=L;w.dots=N;w.cu=-1;w.st='band';/* 話講完了才開始演奏：一次說中文、一次說英文、一次換四隻動物 */const nx=pals(9).slice(1).filter(k=>!w.an.includes(k)).slice(0,4),r=w.rd%3===2&&nx.length<4?0:w.rd%3;if(r===2)w.an=nx;w.s0=w.t+[2.65,1.7,2.2][r];w.fg.clear();w.nt=[];w.op=w.t;S.pop();hiss(.4,700,.14);r===1?nen('bandw'):say(r?'換動物來演奏囉！':'動物樂團要演奏你的歌囉！')},
 /* 樂團站的位置：[誰, x, 腳, 大小] 0 木琴、1 鼓、2 豎琴、3 沙鈴、4 小羽 */
 band(G=this.geo()){const s=G.s;return(port?[[3,.27,.600,1.08],[1,.73,.600,1.08],[2,.265,.835,1.04],[0,.76,.835,1.04],[4,.50,.965,1.14]]:[[3,.130,.745,1.10],[2,.338,.755,1.12],[1,.665,.755,1.18],[0,.875,.755,1.14],[4,.50,.955,1.26]]).map(([j,x,y,z])=>[j,W*x,H*y,s*z])},
 down(){},up(){},
 hint(P){const w=D;if(w.fg&&w.fg.size||w.st!=='play'||w.t-w.ti<.6)return null;const G=this.geo(),s=G.s,i=w.i;if(i===0){const q=G.xy,n=[0,2,4,2][Math.floor(w.t/1.6)%4];return P(q.x0+n*q.dx+8*s,q.y-.95*q.k)}
  if(i===1){const n=[0,0,1,2][Math.floor(w.t/1.6)%4],d=G.dr[n];return P(d[0]+10*s,d[1]-[.95,.78,1.55][n]*d[2])}
  if(i===2){const a=this.str(0,G),b=this.str(7,G),y=(a[1]+a[2])/2;return P(a[0]-10*s,y,q=>[mix(a[0]-20*s,b[0]+20*s,ez(q)),mix(y,(b[1]+b[2])/2,ez(q))])}
  const d=G.mr[0],y=d[1]-.95*d[2];return P(d[0],y,q=>[d[0]+sin(q*PI*4)*58*s,y-abs(cos(q*PI*4))*14*s])},
 /* ---- 畫 ---- */
 /* 城堡的舞廳，白天，上面不掛東西（要放換樂器的按鈕） */
 room(s,fy){g.fillStyle=lg(0,fy,'#8fd3f7','#c4ebfb','#fff0dc');g.fillRect(0,0,W,fy+4);for(let i=0;i<4;i++)pic3('cloud'+i%2,((sr(i)*1.3*W+T*6)%(W*1.4))-W*.2,fy*(.34+sr(i+5)*.4),80*s);const n='r_ball'+(port?'P':'L');if(picOn(n))pic3(n,W/2,fy,port?max(H/5.665,W/4.25):max(H/3.72,W/8.35))},
 jump(j){const w=D,u=(w.t-w.hp[j])/.34;return u>=0&&u<1?sin(u*PI):0},
 crowd(G){const w=D;for(const j of[1,2,4,0,3]){const[x,y,z]=this.who(j,G),h=this.jump(j),r=sin(w.t*2.1+j*1.3)*.03+(h?sin((w.t-w.hp[j])*18)*.05:0);at(x,y-h*30*z,1,()=>j===4?zoey(0,0,z,{cheer:h>0||w.t-w.zh<.4,happy:w.t-w.hp[4]<1.4}):animal(w.an[j],0,0,z,{happy:w.t-w.hp[j]<1.2||sin(w.t*.6+j*2)>.5,mouth:h>.1?.8:0,hop:0}),r)}},
 xylo(G,e){const w=D,q=G.xy,n=q.n,s=G.s,oy=(1-e)*q.k*2.6;for(const[a,b]of[[1.52,1.52-.50],[.32,.32]]){const y0=q.y-a*q.k+oy,y1=q.y-b*q.k*(b>1?1:1)+oy,h=.15*q.k,xa=q.x0-q.dx*.64,xb=q.x0+q.dx*(n-1+.64);g.fillStyle='rgba(80,40,40,.20)';g.beginPath();g.moveTo(xa,y0+7*s);g.lineTo(xb,y1+7*s);g.lineTo(xb,y1+h+7*s);g.lineTo(xa,y0+h+7*s);g.closePath();g.fill();const f=g.createLinearGradient(0,min(y0,y1),0,max(y0,y1)+h);f.addColorStop(0,'#f6d7a8');f.addColorStop(1,'#cf9a5c');g.fillStyle=f;g.lineJoin='round';g.beginPath();g.moveTo(xa,y0);g.lineTo(xb,y1);g.lineTo(xb,y1+h);g.lineTo(xa,y0+h);g.closePath();g.fill();for(const[x,y]of[[xa,y0+h/2],[xb,y1+h/2]]){el(x,y,h*.62,h*.62,'#ffd24a')}}
  for(let i=0;i<n;i++){const u=w.t-w.hb[i],on=u<.5?Math.exp(-u*9):0,x=q.x0+i*q.dx,b=u<.5?sin(u*42)*on:0;at(x,q.y+oy+on*11*s,1,()=>{g.scale(1+on*.05,TNH[i]*(1-on*.03));pic3('tn_l'+i,0,0,q.k*.98);if(on>.03){g.globalAlpha=on*.55;g.globalCompositeOperation='lighter';pic3('tn_l'+i,0,0,q.k*.98);g.globalCompositeOperation='source-over';g.globalAlpha=1}},b*.02);if(u<.42)for(let j=0;j<3;j++){const R=q.k*(.50+j*.10+u*.55);g.strokeStyle=`rgba(255,255,255,${(.85-j*.24)*(1-u/.42)})`;g.lineWidth=6*s;g.lineCap='round';g.beginPath();g.arc(x,q.y+oy-1.72*TNH[i]*q.k,R,-2.5,-.64);g.stroke()}}},
 /* 敲下去的那一圈 */
 ring(x,y,r,u,c='#fff'){if(u<.45){g.strokeStyle=c;g.globalAlpha=.9*(1-u/.45);g.lineWidth=7*wS();g.beginPath();g.ellipse(x,y,r*(.7+u*1.3),r*(.7+u*1.3)*.36,0,0,PI*2);g.stroke();g.globalAlpha=1}},
 drums(G,e){const w=D,s=G.s;for(const j of port?[1,2,0]:[1,2,0]){const[X,Y0,k]=G.dr[j],Y=Y0+(1-e)*k*2.4,u=w.t-w.hb[j],q=u<.5?Math.exp(-u*10):0;g.fillStyle='rgba(70,40,60,.22)';el(X,Y+.02*k,(j===2?.52:.86)*k,.16*k);g.fill();
   if(j===2){pic3('tn_stand',X,Y,k);at(X,Y-1.56*k,1,()=>pic3('tn_cook',0,0,k),q?sin(u*22)*.16*Math.exp(-u*3.2):0);this.ring(X,Y-1.62*k,.72*k,u)}
   else{at(X,Y,1,()=>{g.scale(1+q*.05,1-q*.07);pic3(j?'tn_tom':'tn_drum',0,0,k)});this.ring(X,Y-(j?.86:1.0)*k,(j?.58:.72)*k,u)}
   /* 鼓棒：敲的時候落下來 */const top=[1.02,.88,1.72][j]*k,a=u<.30?1-u/.30:0,rest=j===2?0:1;if(j<2)for(const d of[-1,1]){const on=(d>0)===(w.hd[j]>0?w.hd[j]%2===1:true),z=on?a:0;at(X+d*(j?.44:.54)*k,Y-top-(1-z)*.42*k-(rest?0:0),1,()=>{g.rotate(d*(.62-z*.18)+PI);g.translate(0,1.40*k*.62);pic3('tn_stk',0,0,k*.62)})}}},
 harp(G,e){const w=D,q=G.hp,s=G.s,oy=(1-e)*q.k*3;g.fillStyle='rgba(70,40,60,.20)';el(q.x-.75*q.k,q.y+oy+.01*q.k,1.15*q.k,.12*q.k);g.fill();g.lineCap='round';for(let i=0;i<8;i++){const[x,a,b]=this.str(i,G),u=w.t-w.hb[i],m=u<1.3?Math.exp(-u*3.4)*13*s:0,d=sin(u*62)*m;for(const[c,z,o]of[['rgba(80,40,50,.22)',10,4*s],[TNC[i],8.5,0],['rgba(255,255,255,.55)',2.6,-2*s]]){g.beginPath();g.moveTo(x+o,a+oy);g.quadraticCurveTo(x+o+d*2,(a+b)/2+oy,x+o,b+oy);g.strokeStyle=c;g.lineWidth=(z+(u<.25?3*(1-u/.25):0))*s;g.stroke()}}pic3('tn_harp',q.x,q.y+oy,q.k)},
 maras(G,e){const w=D;G.mr.forEach(([X,Y,k],m)=>{const q=w.mr[m],y=Y+(1-e)*k*2.4,b=sin(w.t*1.8+m*2)*.03;g.fillStyle='rgba(70,40,60,.20)';el(X+q.x*.6,Y+.05*k+(1-e)*k*2.4,.46*k,.10*k);g.fill();at(X+q.x,y+q.y,1,()=>{g.translate(0,-.2*k);g.rotate(q.r+b);g.translate(0,.2*k);pic3('tn_mr'+m,0,0,k)})})},
 draw(dt){const w=D,G=this.geo(),s=G.s;this.room(s,G.fy);if(!allPic(this.pics()))return;
  if(w.st!=='play')return this.bandDraw(G,s);
  this.crowd(G);const e=pop0((w.t-max(w.ti,w.s0))*2.6);[this.xylo,this.drums,this.harp,this.maras][w.i].call(this,G,e);
  for(const q of w.nt)tnMark(q.x+q.v*q.t,q.y-q.t*150*s,s*1.05*min(1,q.t*6)*(q.t>1.1?(1.5-q.t)/.4:1),q.c,q.r+sin(q.t*5)*.12,q.two);
  /* 上面：換樂器 */for(let i=0;i<4;i++){const[x,y,r]=this.icon(i,G),on=w.i===i,u=w.t-(on?w.ti:-9),z=1+(u<.4?sin(u/.4*PI)*.16:0)+(on?.06:0);at(x,y,z,()=>{el(0,r*.10,r,r,'rgba(90,50,80,.24)');el(0,0,r,r,on?'#ffd45e':'#f7ecff');el(0,0,r*.90,r*.90,on?'#fff6cf':'#fffdf8');const k=r*[.62,.72,.44,.62][i];i===0?[2,5].forEach((n,j)=>at((j?.36:-.36)*r,r*.62,1,()=>pic3('tn_l'+n,0,0,r*.58),j?.10:-.10)):i===1?pic3('tn_drum',0,r*.50,k):i===2?pic3('tn_hps',r*.04,r*.56,k*1.10):at(0,r*.62,1,()=>pic3('tn_mr0',0,0,k),.30)})}},
 bandDraw(G,s){const w=D,P=this.band(G),bow=w.st==='bow',e=pop0((w.t-w.op)*2.2),E=TNEI,u=w.t-w.s0,bt=w.st==='band'&&u>0?(u/E/2)%1:0,bb=w.st==='band'&&u>0?abs(sin(bt*PI))*7*s:0;
  /* 舞台的光 */for(const q of[.18,.5,.82]){g.fillStyle='rgba(255,250,205,.12)';g.beginPath();g.moveTo(W*q-26*s,0);g.lineTo(W*q+26*s,0);g.lineTo(W*q+(port?120:150)*s,H*.95);g.lineTo(W*q-(port?120:150)*s,H*.95);g.closePath();g.fill()}
  for(const[j,x,y,z]of P){const h=this.jump(j),r=bow?ez(cl(sin(w.t*2.6+j)*1.4))*.16:sin(w.t*3+j)*.03,o={happy:bow||h>0||sin(w.t*.7+j)>.2,mouth:h>.1?.8:bow?.5:0,hop:0};
   at(x,y-h*26*z-bb-(bow?abs(sin(w.t*6+j))*16*z:0),e,()=>{if(j===4){zoey(0,0,z,{cheer:true,happy:true});return}
     if(j===3){const a=w.t-w.hp[3]<.4?sin((w.t-w.hp[3])*32)*.35:0;animal(w.an[3],0,0,z,o);for(const d of[-1,1])at(d*70*z,-60*z,1,()=>pic3(d<0?'tn_mr0':'tn_mr1',0,0,78*z),d*(.42+a));return}animal(w.an[j],0,0,z,o)},r);
   /* 他們的樂器站在前面，不跟著跳 */const q=w.t-w.hp[j],sq=q<.4?Math.exp(-q*11):0;at(x,y,e,()=>{if(j===0)at(0,46*z,1,()=>{g.scale(1+sq*.03,1-sq*.05);pic3('tn_xys',0,0,84*z)});if(j===1){at(0,52*z,1,()=>{g.scale(1+sq*.05,1-sq*.08);pic3('tn_drum',0,0,96*z)});for(const d of[-1,1])at(d*58*z,-58*z+sq*20*z*(d>0?1:.4),1,()=>{g.rotate(d*.62+PI);g.translate(0,56*z);pic3('tn_stk',0,0,58*z)})}if(j===2)at((port?-74:-68)*z,(port?46:80)*z,1,()=>pic3('tn_hps',0,0,(port?82:88)*z),q<.5?sin(q*30)*.02*(1-q*2):0)})}
  for(const q of w.nt)tnMark(q.x+q.v*q.t,q.y-q.t*120*s,s*1.0*min(1,q.t*6)*(q.t>1.1?(1.5-q.t)/.4:1),q.c,q.r+sin(q.t*5)*.12,q.two);
  /* 上面一條：她敲的音，一顆一顆，輪到的會跳 */const N=w.dots.length,wd=W*(port?.90:.70),x0=W/2-wd/2,y0=H*(port?.105:.045),hh=(port?96:88)*s,gp=min(62*s,(wd-70*s)/max(1,N-1)),X0=W/2-gp*(N-1)/2,rb=min(24*s,gp*.46);at(W/2,y0+hh/2,e,()=>{g.translate(-W/2,-(y0+hh/2));g.fillStyle='rgba(90,50,80,.20)';g.beginPath();g.roundRect(x0,y0+7*s,wd,hh,hh/2);g.fill();g.fillStyle='rgba(255,253,248,.95)';g.beginPath();g.roundRect(x0,y0,wd,hh,hh/2);g.fill();
   w.dots.forEach((q,i)=>{const on=i===w.cu&&w.t-w.bi<.30,dn=i<=w.cu,x=X0+i*gp,y=y0+hh/2+sin(i*1.9)*hh*.14-(on?sin((w.t-w.bi)/.30*PI)*15*s:0),r=rb*(on?1.45:1);g.globalAlpha=dn||bow?1:.42;el(x,y+r*.16,r,r,'rgba(90,40,60,.22)');el(x,y,r,r,q.c);el(x-r*.32,y-r*.36,r*.30,r*.20,'rgba(255,255,255,.75)',-.5);g.globalAlpha=1})})}};
/* 樂團的八分音符有多長 */
const TNEI=.25;
for(const f of Object.keys(SCN.tune))if(typeof SCN.tune[f]==='function')SCN.tune[f]=SCN.tune[f].bind(SCN.tune);
