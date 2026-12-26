/* ========== 先去採食材，再回來做冰：每座島的第一關 ==========
 走到客人那裡搖完鈴 → 採食材 8–10 秒 → 廚房。GATH[關]＝玩哪一種；有採食材的關卡，路上就不放小事件
 honey 挖蜂蜜：沾一沾蜂巢，流到罐子裡　milk 擠牛奶：往下拉或一直點　berry 採草莓：點一顆、數一顆
 這個檔是前三種和共用的流程，其他十七座島在 gather2.js。要多一種：GA 加一項（say、end、en、N、pics、geo、down、upd、hint、draw），GATH 填關卡 */
const GATH={0:'honey',5:'milk',15:'berry'},GA={};
/* 整個遊戲的第一關維持最簡單，第一次玩時不去採 */
const gatherOf=lv=>GATH[lv]&&(lv>0||done>0)?GATH[lv]:null;
const gatG=()=>{const s=wS(),y=H*(port?.72:.84);return{s,y}};
SCN.gather={song:'farm',lim:()=>D.st!=='go'?99:TAU['g_'+D.k]?3:.9,
 init(lv){const k=GATH[lv]||'honey';D={lv,k,t:0,n:0,N:GA[k].N,st:'go',f:0,q:0,lvl:0,pr:0};if(GA[k].init)GA[k].init(D,gatG());later(.5,()=>nsay(GA[k].say))},
 upd(dt){const w=D,E=GA[w.k],G=gatG();w.t+=dt;w.lvl=mix(w.lvl,w.n/w.N,1-Math.exp(-5*dt));w.pr*=Math.exp(-3.4*dt);E.upd(dt,w,G);
  if(w.st==='go'){if(w.n>=w.N&&(!E.busy||!E.busy(w))){w.st='fin';S.yay();giggle();party(W/2,H*.4,26);nen(E.en);nsay(E.end)}else if(idle>9&&(!ptr.down||ptr.mv<20)){idle=6.6;const h=E.hint((x,y)=>({x,y}),w,G),o=[ptr.x,ptr.y];ptr.x=h.x;ptr.y=h.y;E.down(w,G,1);ptr.x=o[0];ptr.y=o[1]}}
  else{w.f+=dt;if(w.f>1.7&&!w.out){w.out=1;go('make',w.lv)}}},
 down(){const w=D;if(w.st!=='go'){party(ptr.x,ptr.y,10);return}TAU['g_'+w.k]=1;GA[w.k].down(w,gatG())},
 move(dx,dy){const w=D,E=GA[w.k];if(w.st==='go'&&E.move)E.move(w,gatG(),dx,dy)},
 up(){const w=D,E=GA[w.k];if(E.up)E.up(w,gatG())},
 hint(P){const w=D;return w.st==='go'?GA[w.k].hint(P,w,gatG()):P(W/2,H*.4)},
 draw(){const w=D,G=gatG(),fin=w.st==='fin';scenery(LEVELS[w.lv].bg,420,G.y,G.s);GA[w.k].draw(w,G);const Z=GA[w.k].zoey(G,w);zoey(Z[0],Z[1],G.s*Z[2],GA[w.k].pose?GA[w.k].pose(w,fin):{push:!fin,walk:0,cheer:fin,happy:fin||w.pr>.5});if(GA[w.k].front)GA[w.k].front(w,G)}};

/* ---------- 挖蜂蜜 ---------- */
const beeS=(x,y,s,f=1)=>at(x,y,s,()=>{g.scale(f,1);for(const k of[-1,1])el(k*6-2,-17,8,13,'rgba(225,244,255,.9)',k*.4+sin(T*40)*.25),st(INK,2);el(0,0,19,15,'#ffd23f');st(INK,2.8);for(const k of[-5,5])ln([[k,-12],[k,12]],'#4a3a34',5);el(13,-3,2.4,3,INK);el(12,4,3.4,2.2,'rgba(255,120,120,.6)')});
const jarS=(x,y,s,q,c,d,ic)=>at(x,y,s,()=>{g.fillStyle='rgba(80,45,30,.18)';el(0,4,72,11);g.fill();const p=()=>{g.beginPath();g.roundRect(-62,-122,124,122,[24,24,28,28])};p();g.fillStyle='rgba(232,246,250,.82)';g.fill();g.save();p();g.clip();if(q>.01){pa(c,()=>{const y=-4-q*104;g.moveTo(-70,10);g.lineTo(-70,y);for(let i=-70;i<=70;i+=14)g.lineTo(i,y+sin(i*.08+T*4)*2.4);g.lineTo(70,10)});g.fillStyle=d;g.globalAlpha=.3;g.fillRect(26,-8-q*104,50,130);g.globalAlpha=1}g.restore();p();st(INK,3.4);ln([[-44,-96],[-44,-34]],'rgba(255,255,255,.85)',7);rr(-56,-140,112,22,9,'#fff6e6');st(INK,3);el(0,-54,27,27,'#fffaf2');st(INK,2.4);at(0,-54,.8,()=>fruit(ic))});
GA.honey={N:4,say:'沾一沾，挖蜂蜜！',end:'蜂蜜裝滿了，好甜喔！',en:'honey',
 geo(G){const z=G.s;return port?{hx:W*.62,hy:H*.33,hs:z*1.24,jx:W*.7,jy:G.y+104*z,js:z*1.24,rx:W*.42,ry:H*.57}:{hx:W*.74,hy:H*.42,hs:z*1.26,jx:W*.45,jy:G.y+20*z,js:z*1.24,rx:W*.56,ry:H*.62}},
 zoey:G=>port?[W*.23,G.y+20*G.s,1.12]:[W*.17,G.y+14*G.s,1.12],
 init(w,G){const q=GA.honey.geo(G);Object.assign(w,{x:q.rx,y:q.ry,ld:0,act:null,pt:0,fol:0})},busy:w=>w.act==='pour',
 down(w){if(!w.act)w.act='load';else w.more=1;S.wob();en('honey')},
 move(w,G){if(ptr.mv<18)return;const q=GA.honey.geo(G);w.fol=1;if(!w.ld&&Math.hypot(ptr.x-q.hx,ptr.y-q.hy)<150*q.hs){w.ld=1;S.glug()}if(w.ld&&Math.hypot(ptr.x-q.jx,ptr.y-(q.jy-170*q.js))<120*q.js&&w.act!=='pour'){w.act='pour';w.pt=0}},
 up(w){if(w.fol){w.fol=0;if(w.act!=='pour')w.act=w.ld?'pour':'load'}},
 upd(dt,w,G){const q=GA.honey.geo(G);let x,y;if(w.fol&&ptr.down&&w.act!=='pour'){x=ptr.x;y=ptr.y}else if(w.act==='load'){x=q.hx-12*q.hs;y=q.hy+18*q.hs;if(Math.hypot(w.x-x,w.y-y)<16*G.s){w.ld=1;w.act='pour';w.pt=0;S.glug()}}else if(w.act==='pour'){x=q.jx;y=q.jy-196*q.js;if(Math.hypot(w.x-x,w.y-y)<18*G.s){w.pt+=dt;if(rnd()<dt*12)S.glug();if(w.pt>.5){w.act=w.more&&w.n<w.N-1?'load':null;w.more=0;w.ld=0;w.n=min(w.N,w.n+1);w.pr=1;S.plop();en('n'+w.n,0);puff(q.jx,q.jy-90*q.js,9,['#ffd34d','#fff'],{v:190,k:'star',s:7})}}}else{x=q.rx;y=q.ry+sin(T*2.4)*8*G.s}
  const f=1-Math.exp(-(w.fol?16:8.5)*dt);w.x=mix(w.x,x,f);w.y=mix(w.y,y,f)},
 hint(P,w,G){const q=GA.honey.geo(G);return P(q.hx,q.hy+20*q.hs,k=>[mix(q.hx,q.jx,ez(k)),mix(q.hy+20*q.hs,q.jy-190*q.js,ez(k))])},
 draw(w,G){const q=GA.honey.geo(G),s=G.s;/* 樹枝和蜂巢 */pa('#9a6b43',()=>{const y=q.hy-150*q.hs;g.moveTo(W+20,y-34*s);g.quadraticCurveTo(W*.8,y-6*s,q.hx-210*q.hs,y-22*s);g.quadraticCurveTo(W*.8,y+34*s,W+20,y+30*s)});st(INK,3.4);for(let i=0;i<5;i++)at(q.hx+(-190+i*92)*q.hs,q.hy-(166+(i%2)*16)*q.hs,q.hs,()=>{el(0,0,30,14,i%2?'#8cc97a':'#6fae5a',-.4);st(INK,2.6)});
  at(q.hx,q.hy,q.hs,()=>{const L=[[-122,62,30],[-88,92,34],[-48,112,36],[-4,120,38],[40,110,36],[78,84,32],[106,50,24]];for(const[y,a,b]of L){el(0,y,a+2,b*.78+2,'#c9822a')}for(const[y,a,b]of L){el(0,y,a,b*.78,'#f0ab3c')}for(const[y,a]of L){g.beginPath();g.ellipse(0,y-3,a*.86,15,0,PI*.12,PI*.88);st('#d18a22',5)}el(-44,-60,16,34,'rgba(255,240,190,.65)',.3);
   el(-12,16,62,54,'#c97f1a');st(INK,3.4);g.save();el(-12,16,60,52);g.clip();for(let r=-2;r<3;r++)for(let c=-3;c<4;c++){const X=-12+c*26+(r%2?13:0),Y=16+r*22;pa('#ffc63d',()=>{for(let i=0;i<6;i++){const a=i*PI/3+PI/6;g.lineTo(X+cos(a)*13,Y+sin(a)*13)}g.closePath()});st('#d9921e',3)}g.restore();for(let i=0;i<3;i++){const z=(T*.35+i*.34)%1;ln([[-44+i*32,54],[-44+i*32,60+z*22]],'#ffb52e',9)}});
  for(let i=0;i<3;i++)beeS(q.hx+cos(T*1.1+i*2.1)*(150+i*20)*q.hs,q.hy+sin(T*1.7+i*2.1)*96*q.hs,G.s*1.15,sin(T*1.1+i*2.1)>0?-1:1)},
 front(w,G){const q=GA.honey.geo(G);jarS(q.jx,q.jy,q.js,w.lvl,'#f7b733','#d98d14','honey');if(w.act==='pour'&&w.pt>.02)ln([[w.x,w.y+20*G.s],[w.x+sin(T*20)*2,q.jy-(8+w.lvl*104)*q.js]],'#f7b733',13*G.s);
  at(w.x,w.y,G.s*1.24,()=>{ln([[0,-26],[34,-140]],INK,18);ln([[0,-26],[34,-140]],'#c98d55',11);const c=w.ld?'#ffbe3b':'#dba870';for(let i=0;i<4;i++){el(0,-24+i*13,28-abs(i-1.5)*5,9,c);st(INK,2.8)}if(w.ld)ln([[0,22],[sin(T*8)*2,40]],'#ffb52e',8)},w.act==='pour'?-.35:0)}};

/* ---------- 擠牛奶 ---------- */
GA.milk={N:6,say:'往下拉，擠牛奶！',end:'牛奶裝滿了，謝謝乳牛！',en:'cow',
 geo:G=>port?{x:W*.55,y:G.y+30*G.s,k:G.s*.98}:{x:W*.6,y:G.y+22*G.s,k:G.s*1.2},zoey:G=>port?[W*.14,G.y+56*G.s,.96]:[W*.17,G.y+22*G.s,1.1],
 init(w){w.side=0},add(w,v){const a=Math.floor(w.q);w.q=min(w.N,w.q+v);w.pr=1;if(Math.floor(w.q)>a){w.n=Math.floor(w.q);w.side^=1;S.plop();S.note(w.n)}},
 down(w,G){GA.milk.add(w,1);hiss(.16,3200,.22);tone(300,.07,.1);en('milkit',2)},move(w,G,dx,dy){const d=Math.hypot(dx,dy);w.d=(w.d||0)+d;if(w.d>90*G.s){w.d=0;GA.milk.add(w,.5);hiss(.12,3200,.18)}},
 upd(dt,w){if(rnd()<dt*.16)tone(150,.7,.13,'sawtooth',118)},
 hint(P,w,G){const q=GA.milk.geo(G),x=q.x-18*q.k,y=q.y-118*q.k;return P(x,y,k=>[x,y+abs(sin(k*PI*3))*62*q.k])},
 draw(w,G){const q=GA.milk.geo(G),p=w.pr;at(q.x,q.y,q.k,()=>{g.fillStyle='rgba(80,45,30,.18)';el(-10,2,200,15);g.fill();
  /* 尾巴、後面的腿、身體 */pa(0,()=>{g.moveTo(-168,-236);g.bezierCurveTo(-216,-216,-206+sin(T*3)*14,-150,-196+sin(T*3)*20,-120)});st(INK,13);pa(0,()=>{g.moveTo(-168,-236);g.bezierCurveTo(-216,-216,-206+sin(T*3)*14,-150,-196+sin(T*3)*20,-120)});st('#fffaf2',7);el(-196+sin(T*3)*20,-112,12,19,'#4a4550');st(INK,2.8);
  for(const x of[-116,92]){rr(x-20,-110,40,112,12,'#e9ddcd');st(INK,3.2)}rr(-178,-262,316,170,78,'#fffaf2');st(INK,3.6);g.save();g.beginPath();g.roundRect(-176,-260,312,166,76);g.clip();el(-112,-226,54,40,'#4a4550',.3);el(36,-128,46,32,'#4a4550',-.2);el(100,-246,40,30,'#4a4550');el(-60,-86,200,26,'rgba(190,170,150,.35)');g.restore();rr(-178,-262,316,170,78);st(INK,3.6);
  pa('#f7bcc0',()=>{g.moveTo(-78,-98);g.quadraticCurveTo(-76,-52,-18,-52);g.quadraticCurveTo(40,-52,42,-98);g.closePath()});st(INK,3.2);for(const k of[0,1]){const y=k===w.side?p*17:0,x=-42+k*48;rr(x-11,-62,22,32+y,10,'#f29aa2');st(INK,3);if(k===w.side&&p>.25)ln([[x,-30+y],[mix(x,-18,.6),-6]],'#fff',8)}
  for(const x of[-158,128]){rr(x-22,-112,44,114,13,'#fffaf2');st(INK,3.4);rr(x-22,-18,44,20,8,'#6b5a52');st(INK,3)}
  /* 桶子 */pa('#c5d3d8',()=>{g.moveTo(-66,-34);g.lineTo(30,-34);g.lineTo(20,14);g.lineTo(-56,14);g.closePath()});st(INK,3.4);el(-18,-34,48,12,'#8fa0aa');st(INK,3);g.save();el(-18,-34,46,10.5);g.clip();el(-18,mix(-18,-33,w.lvl),46,11,'#fff');g.restore();ln([[-52,-20],[-46,2]],'rgba(255,255,255,.75)',5);
  /* 頭：借乳牛的臉 */pa('#fffaf2',()=>{g.moveTo(84,-250);g.quadraticCurveTo(150,-268,206,-226);g.lineTo(204,-176);g.quadraticCurveTo(160,-150,126,-150)});g.save();g.translate(176,-120);g.scale(1.06,1.06);g.beginPath();g.rect(-110,-240,220,146);g.clip();AN.cow({look:[-.6,.4],blink:blinkOf(3),mouth:w.st==='fin'?.7:p*.4});g.restore();at(176,-120,1.06,()=>{ln([[-32,-96],[0,-84],[32,-96]],INK,12);ln([[-32,-96],[0,-84],[32,-96]],'#e8455a',7);pa('#ffd34d',()=>{g.moveTo(-10,-84);g.lineTo(10,-84);g.lineTo(15,-62);g.lineTo(-15,-62);g.closePath()});st(INK,2.8);el(0,-59,4.4,4.4,INK)},sin(T*5)*.03)})}};

/* ---------- 採草莓 ---------- */
GA.berry={N:5,say:'草莓紅了，採草莓！',end:'哇！好多草莓喔！',en:'berry',
 geo(G){const s=G.s;return port?{z:s*2,R:[H*.27,H*.47],x0:W*.32,P:[[W*.43,H*.27+88*s],[W*.65,H*.27+88*s],[W*.87,H*.27+88*s],[W*.54,H*.47+88*s],[W*.78,H*.47+88*s]],b:[W*.54,H*.92,s*1.25]}:{z:s*1.9,R:[H*.2,H*.54],x0:W*.43,P:[[W*.53,H*.2+88*s],[W*.7,H*.2+88*s],[W*.87,H*.2+88*s],[W*.61,H*.54+88*s],[W*.79,H*.54+88*s]],b:[W*.3,H*.93,s*1.2]}},
 zoey:G=>port?[W*.17,G.y+20*G.s,1.02]:[W*.13,G.y+14*G.s,1.12],init(w){w.it=[0,1,2,3,4].map(()=>({st:0,u:0}));w.sel=-1},busy:w=>w.it.some(q=>q.st===1),
 down(w,G,self){const q=GA.berry.geo(G);let b=-1,bd=1e9;q.P.forEach((p,i)=>{if(w.it[i].st)return;const d=Math.hypot(ptr.x-p[0],ptr.y-p[1]);if(d<bd){bd=d;b=i}});if(b<0||bd>max(W*.2,170)&&!self)return;w.sel=b;S.plop();if(self)GA.berry.up(w,G,1)},
 up(w,G,self){if(w.sel<0)return;const i=w.sel,q=GA.berry.geo(G);w.sel=-1;if(!self&&palmOn()||w.it[i].st||w.st!=='go')return;const m=ptr.mv>20&&!self,p=m?[ptr.x,ptr.y]:q.P[i],c=w.it.filter(a=>a.st).length;w.it[i]={st:1,u:0,x:p[0],y:p[1],k:c};en('n'+(c+1),0);S.pop();w.pr=1;idle=0;puff(q.P[i][0],q.P[i][1],8,['#8cc97a','#fff'],{v:200,k:'leaf',s:8})},
 upd(dt,w,G){if(w.sel>=0&&!ptr.down)GA.berry.up(w,G);for(const a of w.it)if(a.st===1){a.u=min(1,a.u+dt*1.8);if(a.u>=1){a.st=2;w.n++;S.note(w.n)}}},
 hint(P,w,G){const q=GA.berry.geo(G),i=w.it.findIndex(a=>!a.st),p=q.P[max(0,i)];return P(p[0]+6*G.s,p[1]+10*G.s)},
 draw(w,G){const q=GA.berry.geo(G),s=G.s;/* 高架草莓：葉子在槽上面，草莓垂下來 */const X1=W+30*s;for(const x of[q.x0+26*s,W*.965])for(const r of[0,1])rr(x-8*s,q.R[r],16*s,H-q.R[r]-(port?H*.06:H*.05),5*s,'#e9dcc4'),st(INK,3);
  for(const r of[0,1]){const y=q.R[r],I=r?[3,4]:[0,1,2];for(const i of I)for(let k=0;k<9;k++){const a=-PI*.98+k*PI*.12;at(q.P[i][0]+cos(a)*52*s,y+sin(a)*40*s+8*s,s,()=>{el(0,0,34.6,19.6,'#4d8f4a',a);el(0,0,33,18,k%2?'#7cc46c':'#5fae5a',a);ln([[-20*cos(a),-20*sin(a)],[18*cos(a),18*sin(a)]],'rgba(255,255,255,.35)',3)})}for(const i of I)at(q.P[i][0],y-8*s,s,()=>{el(0,0,46,24,'#5fae5a');el(-16,-8,20,12,'#7cc46c',-.4);for(const[a,b]of[[-34,-22],[30,-28]]){for(let k=0;k<5;k++){el(a+cos(k*PI*.4)*9,b+sin(k*PI*.4)*9,7.5,7.5,'#fff');st('rgba(90,56,37,.45)',1.5)}el(a,b,5.4,5.4,'#ffd34d')}});
   rr(q.x0,y,X1-q.x0,34*s,10*s,'#fff8ea');st(INK,3.4);rr(q.x0+6*s,y+20*s,X1-q.x0,10*s,5*s,'#ecdcc0');for(const i of I){const p=q.P[i];if(!w.it[i].st)ln([[p[0]-6*s,y+22*s],[p[0],p[1]-30*s]],'#6fae5a',5*s)}}
  const nx=w.it.findIndex(a=>!a.st);q.P.forEach((p,i)=>{if(w.it[i].st)return;const h=w.sel===i&&ptr.mv>14&&ptr.down,x=h?ptr.x:p[0],y=h?ptr.y:p[1];if(i===nx&&w.sel<0)el(x,y,(60+sin(T*5)*5)*s,(60+sin(T*5)*5)*s,'rgba(255,246,190,.7)');at(x,y+(i===nx?-abs(sin(T*3.4))*7*s:0),q.z,()=>fruit('berry'),sin(T*2+i)*.09)})},
 front(w,G){const q=GA.berry.geo(G),[x,y,z]=q.b,B=(k)=>[x+[-34,2,38,-16,22][k]*z,y-(k<3?66:92)*z];at(x,y,z,()=>{g.fillStyle='rgba(80,45,30,.18)';el(0,4,84,12);g.fill();pa(0,()=>{g.moveTo(-66,-62);g.bezierCurveTo(-60,-168,60,-168,66,-62)});st(INK,15);pa(0,()=>{g.moveTo(-66,-62);g.bezierCurveTo(-60,-168,60,-168,66,-62)});st('#c98d55',9)});
  w.it.filter(a=>a.st===2).sort((a,b)=>b.k-a.k).forEach(a=>{const p=B(a.k);at(p[0],p[1],z*1.12,()=>fruit('berry'),(a.k-2)*.2)});
  at(x,y,z,()=>{pa('#dba870',()=>{g.moveTo(-80,-58);g.lineTo(80,-58);g.lineTo(62,0);g.quadraticCurveTo(0,10,-62,0);g.closePath()});g.save();g.clip();for(let i=-5;i<6;i++)ln([[i*18-8,-62],[i*15-6,12]],'#b9824c',4);for(const v of[-38,-16])ln([[-90,v],[90,v]],'#b9824c',4);g.restore();pa(0,()=>{g.moveTo(-80,-58);g.lineTo(80,-58);g.lineTo(62,0);g.quadraticCurveTo(0,10,-62,0);g.closePath()});st(INK,3.4);rr(-88,-70,176,17,8,'#e8bf85');st(INK,3)});
  for(const a of w.it)if(a.st===1){const p=B(a.k),u=ez(a.u);at(mix(a.x,p[0],u),mix(a.y,p[1],u)-sin(a.u*PI)*H*.13,mix(q.z,z*1.12,u),()=>fruit('berry'),a.u*6)}}};
