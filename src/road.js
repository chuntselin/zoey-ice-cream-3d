/* ========== 路上的小事件：推車走到一半停下來玩一下，每關最多一個，6–12 秒 ==========
 ROAD[事件]={say 旁白, init, upd, down, move, up, hint, back 畫在推車後面, front 畫在推車前面, free 自己管推車位置}
 e＝這一次的狀態（D.ev），w＝走路畫面的 D，G＝{s 大小, y 地面, cx 推車在哪, dx 還沒走到時要往右挪多少}
 每個動作都能拖也能一直點；沒有失敗；停久了手指會示範，再久一點小羽就自己動一下，不會卡住 */
/* 錄音清單：lines2.py 只找得到直接寫在 say 裡的句子，依情況換的和結尾的句子列在這裡才錄得到。
 say('下雨了，快撐傘！') say('雨停了，有彩虹耶！') say('下雪了，快撐傘！') say('雪停了，有彩虹耶！') say('帶小鴨過馬路喔！') say('小鴨找到媽媽了！') say('帶小企鵝過馬路喔！') say('小企鵝找到媽媽了！')
 say('過橋了，好棒喔！') say('找到了！') say('太陽公公出來了！') say('星星出來了！') say('抓到了！') say('路通了，出發！') say('一人一個，請大家吃！') say('分一分，一人一杯！')
 say('蜂蜜裝滿了，好甜喔！') say('牛奶裝滿了，謝謝乳牛！') say('哇！好多草莓喔！') */
const ROAD={},EVK=['rain','ducks','bridge','peek','cloud','pick3','balloon','stone'];
const ICEB=new Set(['onsen','snowy','glacier','floe','cabin','aurora','icep','party100']),SEAB=new Set(['sea','amalfi','beach','beachth','bay','reef']),WOODB=new Set(['bamboo','jungle','gum','forest2','fern','park2','cloudf','falls','creek','machu']);
const nightB=b=>PAL[b].night||['night','etna','camp'].includes(b),NOEV={reef:['rain','cloud','bridge','ducks'],cave:['rain','cloud'],tomb:['rain','cloud'],kitchen:['rain','cloud','bridge']};
/* 輪流：隔壁關不一樣，同一關下一輪也不一樣；整個遊戲的第一關沒有。山洞、海底、廚房裡不會下雨 */
const evRaw=(lv,r)=>EVK[(((lv-1+3*r)%8)+8)%8],roadOf=(lv,r=PX.rd[isl(lv)]||0)=>{if(!lv&&!r||gatherOf(lv))return null;const k=evRaw(lv,r),no=NOEV[LEVELS[lv].bg];if(!no||!no.includes(k))return k;const A=['peek','pick3','balloon','stone'];return A.find(c=>c!==evRaw(lv-1,r)&&c!==evRaw(lv+1,r)&&!(r&&c===roadOf(lv,r-1))&&c!==evRaw(lv,r+1))||A[r%4]};
const roadSet=(w,k)=>{w.ev=k?{k,x:k==='bridge'?70:300,t:0,on:0,fin:0,done:0,cam:0,bg:LEVELS[w.lv].bg,ice:ICEB.has(LEVELS[w.lv].bg),night:nightB(LEVELS[w.lv].bg),r:sr(w.lv*3.3+(PX.rd[isl(w.lv)]||0)+.7),who:0}:null;if(k==='peek')w.ev.who=peekWho(w);return w};
const roadNew=w=>{if(roundOf(w.lv)===3)w.gs=guestsOf(w.lv);return roadSet(w,roadOf(w.lv))};
/* 事件進行時鏡頭往前挪，讓出推車前面的位置 */
const roadCx=(w,c)=>w.ev?mix(c,W*(port?.5:.42),ez(w.ev.cam)):c;
/* 跟在後面的朋友站哪裡；直向有客人在等的時候往左讓一點 */
const felX=(w,i)=>(w.gs?-70:40)-i*108;
const roadG=w=>{const s=wS(),cx=roadCx(w,W*mix(port?.66:.6,port?.55:.48,ez((w.x-700)/450)));return{s,y:gY(),cx,dx:(w.ev.x-w.x)*s}};
const roadOn=()=>scene==='walk'&&D.st==='ev'&&D.ev&&!D.ev.fin?D.ev:null,roadJoy=w=>!!(w.ev&&w.ev.fin&&!w.ev.done);
/* 結尾的小驚喜：亮晶晶、笑一笑、一個英文字 */
function roadFin(e,x,y,word,line){if(e.fin)return;e.fin=.001;S.yay();giggle();party(x,y,18);puff(x,y,14,['#ffd34d','#fff'],{v:330,k:'star',s:9,l:1.2});if(line)nsay(line);if(word)nen(word)}
function roadUpd(w,dt){const e=w.ev;if(!e||e.done)return false;const E=ROAD[e.k];e.cam=mix(e.cam,e.on||w.x>e.x-230?1:0,1-Math.exp(-2.6*dt));
 if(!e.on){if(w.st!=='go'||w.x<e.x-70)return false;e.on=1;w.st='ev';w.t=0;idle=0;E.init&&E.init(e,w,roadG(w));nsay(typeof E.say==='function'?E.say(e):E.say)}
 e.t+=dt;if(!E.free){const x0=w.x;w.x+=(e.x-w.x)*(1-Math.exp(-3.4*dt));w.v=mix(w.v,(w.x-x0)/dt,.3)}
 const G=roadG(w);E.upd(dt,e,w,G);
 if(e.fin){e.fin+=dt;if(e.fin>1.4){e.done=1;w.st='go';idle=0}}
 else if(idle>8.5&&(!ptr.down||ptr.mv<20)){/* 很久沒有動：小羽自己動一下 */idle=6.4;const h=E.hint((x,y)=>({x,y}),e,w,G);if(h){const o=[ptr.x,ptr.y];ptr.x=h.x;ptr.y=h.y;E.down(e,w,G,1);if(E.up)E.up(e,w,G,1);ptr.x=o[0];ptr.y=o[1]}}
 w.ph+=min(w.v,270)*dt*.0805;return true}
const roadDown=()=>{const e=roadOn();if(e){TAU[e.k]=1;ROAD[e.k].down(e,D,roadG(D))}},roadMove=(dx,dy)=>{const e=roadOn();if(e&&ROAD[e.k].move)ROAD[e.k].move(e,D,roadG(D),dx,dy)},roadUp=()=>{const e=roadOn();if(e&&ROAD[e.k].up)ROAD[e.k].up(e,D,roadG(D))};
const roadHint=P=>{const e=roadOn();return e&&ROAD[e.k].hint(P,e,D,roadG(D))||(tr?null:P(W/2,H*.3))},roadLim=()=>!D.ev||D.ev.fin||D.ev.k==='rain'&&D.ev.q>1/* 傘撐好了，等雨停，不用再比 */?99:TAU[D.ev.k]?3.2:.9;
const roadBack=(w,s,y,cx)=>{const e=w.ev;if(e&&ROAD[e.k].back)ROAD[e.k].back(e,w,{s,y,cx,dx:(e.x-w.x)*s})},roadFront=(w,s,y,cx)=>{const e=w.ev;if(e&&ROAD[e.k].front)ROAD[e.k].front(e,w,{s,y,cx,dx:(e.x-w.x)*s})};
const line2=(P,c,w)=>{ln(P,INK,w+5);ln(P,c,w)};

/* ---------- 下雨撐傘：點一下打開，再移到推車上面 ---------- */
function umbB(x,y,s,u,c='#ff8fa8',r=0){at(x,y,s,()=>{line2([[0,-96*u],[0,mix(150,168,u)]],'#c98d55',8);pa(0,()=>{g.moveTo(0,mix(150,168,u));g.quadraticCurveTo(0,mix(176,196,u),16,mix(176,196,u));g.quadraticCurveTo(30,mix(176,196,u),30,mix(160,180,u))});st(INK,12);pa(0,()=>{g.moveTo(0,mix(150,168,u));g.quadraticCurveTo(0,mix(176,196,u),16,mix(176,196,u));g.quadraticCurveTo(30,mix(176,196,u),30,mix(160,180,u))});st('#c98d55',7);
 if(u<.12){pa(c,()=>{g.moveTo(0,-112);g.quadraticCurveTo(-34,10,-20,96);g.lineTo(20,96);g.quadraticCurveTo(34,10,0,-112)});st(INK,3.4);ln([[-6,-60],[-9,92]],'rgba(255,255,255,.7)',5);ln([[8,-60],[9,92]],'rgba(150,40,70,.35)',4);rr(-23,58,46,13,6,'#fff6e6');st(INK,2.6);return}
 const w=mix(30,212,u),h=mix(170,112,u),n=6,X=i=>-w+i*w*2/n;for(let i=0;i<n;i++)pa(i%2?'#fff6e6':c,()=>{const a=X(i),b=X(i+1);g.moveTo(0,-h);g.quadraticCurveTo(a*.98,-h*.86,a,0);g.quadraticCurveTo((a+b)/2,-22*u,b,0);g.quadraticCurveTo(b*.98,-h*.86,0,-h)});
 for(let i=1;i<n;i++){g.beginPath();g.moveTo(0,-h);g.quadraticCurveTo(X(i)*.98,-h*.86,X(i),0);st('rgba(90,56,37,.45)',2.4)}pa(0,()=>{g.moveTo(0,-h);g.quadraticCurveTo(-w*.98,-h*.86,-w,0);for(let i=0;i<n;i++)g.quadraticCurveTo((X(i)+X(i+1))/2,-22*u,X(i+1),0);g.quadraticCurveTo(w*.98,-h*.86,0,-h)});st(INK,3.6);ln([[0,-h],[0,-h-16]],INK,8);el(0,-h-18,7,7,'#ffd34d');st(INK,2.6);pa(0,()=>{g.moveTo(-w*.62,-h*.52);g.quadraticCurveTo(-w*.4,-h*.8,-w*.16,-h*.88)});st('rgba(255,255,255,.7)',8)},r)}
ROAD.rain={say:e=>e.ice?'下雪了，快撐傘！':'下雨了，快撐傘！',
 to:G=>[G.cx-68*G.s,G.y-(port?312:300)*G.s],from:G=>port?[W*.83,G.y-330*G.s]:[W*.8,G.y-160*G.s],
 init(e,w,G){const p=ROAD.rain.from(G);Object.assign(e,{q:0,u:0,x1:p[0],y1:p[1],tx:p[0],ty:p[1],h:0,ws:0})},
 down(e,w,G,self){const E=ROAD.rain;if(e.q===0){e.q=1;S.pop();nen('umb');puff(e.x1,e.y1,14,['#ff8fa8','#fff'],{v:260,s:7});return}if(e.q===1){const t=E.to(G);e.tx=mix(e.x1,t[0],.62);e.ty=mix(e.y1,t[1],.62);S.plop();if(Math.hypot(ptr.x-t[0],ptr.y-t[1])<190*G.s){e.tx=t[0];e.ty=t[1]}return}S.glug();puff(ptr.x,ptr.y,9,'#bfe4f7',{v:220,g:500,l:.7,a:-PI/2,sp:1.8})},
 move(e){if(e.q===1&&ptr.mv>14){e.tx=ptr.x;e.ty=ptr.y-60*wS();e.dr=1}},up(e){e.dr=0},
 upd(dt,e,w,G){const s=G.s,t=ROAD.rain.to(G);if(e.q)e.u=min(1,e.u+dt*3.4);e.ws=mix(e.ws,e.q>1&&e.h>1.5?0:1,1-Math.exp(-(e.q>1?3:2)*dt));if(e.ws>.2&&rnd()<dt*16)hiss(.1,e.ice?7000:5200,.022);
  if(e.q>1){e.tx=t[0];e.ty=t[1];if(!e.fin)e.h+=dt;if(e.ws>.3&&rnd()<dt*34){const a=(rnd()-.5)*2;puff(e.x1+a*200*s,e.y1-(1-a*a)*104*s,1,e.ice?'#fff':'#a9d8f2',{v:120,g:500,l:.45,s:5*s,a:-PI/2,sp:2})}}
  const f=1-Math.exp(-(e.dr?15:6)*dt);e.x1=mix(e.x1,e.tx,f);e.y1=mix(e.y1,e.ty,f);if(e.q===1&&Math.hypot(e.x1-t[0],e.y1-t[1])<120*s){e.q=2;S.bell();tone(660,.3,.16,'triangle',990);puff(t[0],t[1]-60*s,14,['#ffd34d','#fff'],{v:300,k:'star',s:8})}
  if(e.q>1&&e.h>2.4)roadFin(e,G.cx,G.y-330*s,'rainbowsky',e.ice?'雪停了，有彩虹耶！':'雨停了，有彩虹耶！')},
 hint(P,e,w,G){const t=ROAD.rain.to(G);if(e.q===0)return P(e.x1+16*G.s,e.y1+20*G.s);if(e.q===1)return P(e.x1,e.y1+60*G.s,q=>[mix(e.x1,t[0],ez(q)),mix(e.y1+60*G.s,t[1]+50*G.s,ez(q))]);return P(W/2,H*.3)},
 back(e,w,G){if(!e.on&&w.x<e.x-200)return;const k=(e.on?e.ws:0)*(e.done?0:1);if(k>.01){g.fillStyle=e.ice?'rgba(170,190,215,'+.22*k+')':'rgba(70,90,130,'+.24*k+')';g.fillRect(0,0,W,H)}if(e.fin){const a=e.done?1-(w.x-e.x)/260:ez(e.fin*1.6);if(a<=0)return;g.globalAlpha=.75*cl(a);['#f0605a','#ff9f45','#ffd34d','#74c47a','#5a9be8','#a583d6'].forEach((c,i)=>{g.beginPath();g.arc(W*.52,G.y+30*G.s,(port?W*.62:H*.66)-i*15*G.s,PI,0);st(c,15.6*G.s)});g.globalAlpha=1}},
 front(e,w,G){if(!e.on||e.done)return;const s=G.s,k=e.ws;if(k>.03)for(let i=0;i<80;i++){if(i/80>k)break;const z=((e.ice?.34:1.25)*(T*(.8+sr(i+9)*.45))+sr(i+50))%1,x=((sr(i)*1.25-.1)*W-(e.ice?sin(T+i)*20:z*50*s)),y=z*H*1.05;if(e.q&&abs(x-e.x1)<205*s*e.u&&y>e.y1-60*s&&y<G.y+30*s)continue;if(e.ice)el(x,y,(3+sr(i+4)*4)*s,(3+sr(i+4)*4)*s,'rgba(255,255,255,.95)');else ln([[x,y],[x-6*s,y+24*s]],'rgba(205,234,250,.9)',3.4*s)}
  const u=back(cl(e.t*2.2));if(e.q===0)el(e.x1,e.y1+10*s,(138+sin(T*5)*8)*s*u,(150+sin(T*5)*8)*s*u,'rgba(255,246,190,.6)');if(e.q===1&&!e.fin){const t=ROAD.rain.to(G);g.setLineDash([12*s,12*s]);pa(0,()=>{g.moveTo(t[0]-206*s,t[1]);g.quadraticCurveTo(t[0]-200*s,t[1]-104*s,t[0],t[1]-112*s);g.quadraticCurveTo(t[0]+200*s,t[1]-104*s,t[0]+206*s,t[1])});st('rgba(255,255,255,'+(.55+.35*sin(T*6))+')',6*s);g.setLineDash([])}
  if(!e.done)umbB(e.x1,e.y1-(e.fin?abs(sin(e.fin*8))*12*s:0),s*u*(e.q?1:1.08)*(1-ez((e.fin-1)*3)),e.u,'#ff8fa8',e.q===0?sin(T*5)*.07:e.q===1?.06*sin(T*3):0);
  /* 跟在後面的朋友也有小傘 */if(e.q>1&&!e.done)roadFr(w,fellow(w.lv)).forEach((f,i)=>{const q=back(cl(e.h*3-i*.3)),x=port?G.cx+felX(w,i)*s:G.cx-(320+i*92)*s,y=port?G.y+(138+(i%2)*26)*s:G.y+(i%2?16:2)*s;if(q>0)umbB(x+30*s,y-176*s*(port?.76:.72),s*.3*q,1,['#8fd3ee','#ffd34d','#a5d6a0','#c89af0'][i%4])})}};

/* ---------- 帶小鴨過馬路：手指往右帶，小鴨一隻一隻跟著走到媽媽那邊 ---------- */
function duckS(x,y,s,ph,ice,mom,hp){at(x,y-(hp||0)-abs(sin(ph))*5*s,s,()=>{g.fillStyle='rgba(80,45,30,.16)';el(0,3+abs(sin(ph))*5,26,5);g.fill();const o={happy:hp>0};
 if(ice){for(const k of[-1,1])el(k*9,-1,9,5,'#f0a03c'),st(INK,2.4);el(0,-28,22,28,mom?'#39415c':'#9aa6ba');st(INK,3);el(3,-24,14,22,'#fff');el(2,-58,17,16,mom?'#39415c':'#7d8aa2');st(INK,3);el(6,-56,11,11,'#fff');el(9,-58,3,3.8,INK);pa('#f0a03c',()=>{g.moveTo(15,-59);g.lineTo(27,-53);g.lineTo(14,-50);g.closePath()});st(INK,2);el(-12,-30,7,17,mom?'#39415c':'#8592a9',.35);st(INK,2.4);if(mom)el(4,-42,9,5,'#ffc94a');return}
 for(const k of[-1,1])ln([[k*7,-8],[k*7+sin(ph+k)*3,0],[k*7+8,0]],'#f0903c',5);pa(mom?'#fffaf0':'#ffe07a',()=>{g.moveTo(-34,-34);g.quadraticCurveTo(-20,-22,-8,-34);g.lineTo(10,-34);g.quadraticCurveTo(30,-28,24,-14);g.quadraticCurveTo(8,-2,-14,-7);g.quadraticCurveTo(-32,-14,-34,-34)});st(INK,3);el(17,-46,17,16,mom?'#fffaf0':'#ffe07a');st(INK,3);el(15,-36,10,6,mom?'#fffaf0':'#ffe07a');pa('#f59a3c',()=>{g.moveTo(31,-49);g.quadraticCurveTo(46,-46,44,-41);g.quadraticCurveTo(36,-37,29,-41);g.closePath()});st(INK,2.2);if(o.happy){g.beginPath();g.arc(21,-47,4,PI*1.1,PI*1.9);st(INK,2.6)}else el(21,-50,3.2,4,INK);el(14,-42,4,2.6,'rgba(255,130,120,.5)');pa(mom?'#efe3cc':'#ffcf4a',()=>{g.moveTo(-16,-26);g.quadraticCurveTo(0,-32,8,-22);g.quadraticCurveTo(-2,-10,-16,-26)});st(INK,2.4);if(mom)at(8,-60,.7,()=>heart(9,'#ff8fa8'),-.4)},sin(ph)*.09)}
const quack=(h=1)=>{tone(620*h,.12,.12,'sawtooth',430*h);tone(700*h,.1,.09,'sawtooth',470*h,ac&&ac.currentTime+.15)};
ROAD.ducks={say:e=>e.ice?'帶小企鵝過馬路喔！':'帶小鴨過馬路喔！',X:q=>mix(W*.07,W*(port?.76:.78),q),Y:(q,G)=>H*(port?.955:.965)-sin(q*PI*2)*7*G.s,z:G=>G.s*(port?1.02:1.16),
 init(e){Object.assign(e,{q:.2,to:.24});quack(1.5)},
 down(e){e.to=min(1,max(e.to,e.q)+.24);quack(1.2+rnd()*.5);nen('duck');S.tick()},
 move(e){if(ptr.mv>26){const q=(ptr.x-W*.07)/(W*.7);if(q>e.to)e.to=min(1,q);if(rnd()<.06)quack(1.3+rnd()*.4)}},
 upd(dt,e,w,G){e.to=min(1,e.to+dt*.012);const v=min(.5,max(0,(e.to-e.q)*3.2));e.v=v;if(!e.fin)e.q=min(1,e.q+v*dt);e.ph=(e.ph||0)+v*dt*34;if(e.q>.985&&!e.fin){e.q=1;quack(.8);roadFin(e,W*(port?.78:.8),H*.88,e.ice?'peng100':'duck',e.ice?'小企鵝找到媽媽了！':'小鴨找到媽媽了！')}},
 hint(P,e,w,G){const E=ROAD.ducks,x=E.X(e.q);return P(x+20*G.s,E.Y(e.q,G)-30*G.s,q=>[mix(x,E.X(1),ez(q)),E.Y(0,G)-30*G.s-sin(q*PI)*30*G.s])},
 front(e,w,G){const E=ROAD.ducks,s=G.s,z=E.z(G),d=e.on?0:G.dx,o=e.done?G.dx:0,D0=d+o,mx=W*(port?.81:.855)+D0,my=E.Y(1,G);if(D0>W||D0<-W)return;if(!e.on&&G.dx>W*.6)return;
  /* 斑馬線和媽媽的小池塘 */g.save();for(let i=0;i<13;i++){const x=W*.02+i*W*.066+D0;rr(x,H*(port?.932:.944),W*.034,H*(port?.05:.05),4,e.night?'rgba(255,255,255,.35)':'rgba(255,255,255,.72)')}g.restore();el(mx+8*s,my+4*s,104*s,28*s,e.ice?'#a9d8ee':'#7cc7e8');st('rgba(255,255,255,.8)',4*s);el(mx-20*s,my,30*s,5*s,'rgba(255,255,255,.55)');
  duckS(mx,my,z*1.35,e.v?T*6:0,e.ice,1,e.fin?abs(sin(e.fin*9))*16*s:0);
  const q0=e.on?e.q:.2;for(let i=2;i>=0;i--){const q=q0-i*(port?.165:.105),a=e.fin?ez(e.fin*2):0,x=mix(E.X(q)+D0,mx+[-78,-122,66][i]*s*(port?.86:1),a),y=mix(E.Y(q,G),my+[6,10,14][i]*s,a);duckS(x,y,z,(e.ph||0)-i*.9,e.ice,0,e.fin?abs(sin(e.fin*9+i))*14*s:0)}
  if(e.on&&!e.fin){const x=E.X(min(1,e.q+.2))+D0,y=E.Y(e.q,G)-20*s;for(let k=0;k<3;k++){const z2=(T*1.3+k*.3)%1;at(x+(k*26+z2*20)*s,y,s,()=>{pa(0,()=>{g.moveTo(-8,-14);g.lineTo(7,0);g.lineTo(-8,14)});st('rgba(255,255,255,'+(1-z2)*.9+')',8)})}}}};

/* ---------- 推車過小橋：慢慢推，橋會咿呀響 ---------- */
const BRL=600,brH=X=>{const u=X/BRL;return u<=0||u>=1?0:sin(u*PI)*54};
/* 走在橋上時每個角色要抬高多少（dX＝離推車中心多遠） */
const roadLift=(w,dX)=>w.ev&&w.ev.k==='bridge'?brH(w.x+dX-(w.ev.x+150)):0;
function roadRig(w,s,y,cx,fn){if(!w.ev||w.ev.k!=='bridge')return fn();const a=roadLift(w,62),b=roadLift(w,-226),r=Math.atan2(b-a,288);if(!a&&!b)return fn();g.save();g.translate(cx-82*s,y-(a+b)/2*s+4*s);g.rotate(r);g.translate(-(cx-82*s),-y);fn();g.restore()}
ROAD.bridge={free:1,say:'推車過小橋，慢慢來！',init(e,w){e.v=w.v},
 down(e,w){nen('bridgew',null,3);e.v=min(235,e.v+125);hiss(.12,420,.2);tone(190+rnd()*60,.12,.09,'triangle',150)},
 move(e,w,G,dx){if(dx>0){e.v=min(235,e.v+dx*1.7);if(rnd()<.1)tone(180+rnd()*70,.1,.07,'triangle',150)}},
 upd(dt,e,w,G){const end=e.x+150+BRL+262;e.v=max(e.fin?0:26,e.v*Math.exp(-1.15*dt));if(e.fin)e.v*=.9;w.x=min(end,w.x+e.v*dt);w.v=e.v;const u=(w.x-e.x-150)/BRL;if(u>.42&&!e.fi){e.fi=1;S.plop();e.jump=.001;nen('splash')}if(e.jump)e.jump+=dt*.75;if(w.x>=end-1&&!e.fin){nen('good');roadFin(e,G.cx,G.y-250*G.s,null,'過橋了，好棒喔！')}},
 hint(P,e,w,G){const x=G.cx+30*G.s,y=G.y-90*G.s;return P(x,y,q=>[x+mix(-70,170,ez(q))*G.s,y])},
 back(e,w,G){const s=G.s,X=v=>G.cx+(e.x+150+v-w.x)*s,Y=v=>G.y-brH(v)*s;if(X(0)>W+60||X(BRL)<-60)return;const wc=e.ice?['#b9e2f2','#8fcbe4']:e.night?['#4f7fb8','#3b629a']:['#8fd3ee','#5fb3d9'];
  pa(lg(G.y-8*s,H,...wc),()=>{g.moveTo(X(120),G.y-6*s);g.lineTo(X(BRL-120),G.y-6*s);g.quadraticCurveTo(X(BRL-70),G.y+80*s,X(BRL-20),H+4);g.lineTo(X(20),H+4);g.quadraticCurveTo(X(70),G.y+80*s,X(120),G.y-6*s)});st('rgba(255,250,230,.75)',6*s);
  for(let i=0;i<10;i++){const y=G.y+14*s+i*(H-G.y)/9.4,x=X(150+sr(i)*280)+sin(T*1.4+i)*10*s;g.beginPath();g.moveTo(x-20*s,y);g.quadraticCurveTo(x-10*s,y-8*s,x,y);g.quadraticCurveTo(x+10*s,y-8*s,x+20*s,y);st('rgba(255,255,255,.75)',3.2*s)}
  if(e.jump&&e.jump<1){const z=e.jump;at(X(BRL*.5)+(z-.5)*150*s,G.y+(port?230:92)*s-sin(z*PI)*(port?120:84)*s,s*.9,()=>{pa('#ff9f45',()=>{g.moveTo(-26,0);g.quadraticCurveTo(0,-24,26,0);g.quadraticCurveTo(0,24,-26,0)});st(INK,3);pa('#ffbf6a',()=>{g.moveTo(-24,0);g.lineTo(-44,-15);g.lineTo(-40,14);g.closePath()});st(INK,3);el(13,-3,3.4,4,INK)},(z-.5)*2.4)}
  const N=30,dp=port&&fellow(w.lv).length?192:36,far=i=>[X(i/N*BRL),Y(i/N*BRL)-14*s],near=i=>[X(i/N*BRL),Y(i/N*BRL)+dp*s];
  for(const v of[.27,.73]){const x=X(BRL*v),y=Y(BRL*v)+dp*s;rr(x-11*s,y,22*s,(H-y)*.6,6*s,'#a5703f');st(INK,3)}
  for(const v of[0,.2,.4,.6,.8,1])line2([[X(BRL*v),Y(BRL*v)-10*s],[X(BRL*v),Y(BRL*v)-66*s]],'#c98d55',9*s);g.beginPath();for(let i=0;i<=N;i++){const p=far(i);g.lineTo(p[0],p[1]-48*s)}st(INK,15*s);g.beginPath();for(let i=0;i<=N;i++){const p=far(i);g.lineTo(p[0],p[1]-48*s)}st('#e0a568',9*s);
  pa('#e8bf85',()=>{for(let i=0;i<=N;i++)g.lineTo(...far(i));for(let i=N;i>=0;i--)g.lineTo(...near(i));g.closePath()});st(INK,3.4);for(let i=1;i<N;i++)ln([far(i),near(i)],'rgba(150,95,45,.5)',2.6);
  pa('#c98d55',()=>{for(let i=0;i<=N;i++)g.lineTo(...near(i));for(let i=N;i>=0;i--){const p=near(i);g.lineTo(p[0],p[1]+15*s)}g.closePath()});st(INK,3.2)},
 front(e,w,G){const s=G.s,dp=port&&fellow(w.lv).length?192:36;for(const v of[0,BRL]){const x=G.cx+(e.x+150+v-w.x)*s,y=G.y+dp*s;if(x<-60||x>W+60)continue;line2([[x,y+8*s],[x,y-44*s]],'#c98d55',13*s);el(x,y-52*s,13*s,13*s,'#ffd34d');st(INK,3)}}};

/* ---------- 躲貓貓：草叢在動，誰躲在裡面？找到一次會再躲一次 ---------- */
const PEEKX=()=>port?[.19,.5,.81]:[.665,.8,.935];
/* 躲起來的是跟在後面的朋友；還沒有朋友時是上一關的動物 */
const peekWho=w=>{const f=fellow(w.lv).filter(i=>!(w.gs||[]).includes(i));return f.length?f[f.length-1]:w.lv?w.lv-1:LEVELS.length-1};
/* 走路時跟在後面的朋友：躲起來的、已經站在前面等的，不要畫兩次 */
const roadFr=(w,f)=>f.filter(i=>!(w.gs||[]).includes(i)&&!(w.ev&&w.ev.k==='peek'&&!w.ev.done&&i===w.ev.who));
function bushS(x,y,s,e,op,i){const c=e.ice?['#f7fbff','#cfdfee']:SEAB.has(e.bg)?['#f6dda6','#dcb872']:e.night?['#5f9a72','#457a5a']:['#74c265','#4a9447'];at(x,y,s,()=>{g.fillStyle='rgba(80,45,30,.18)';el(0,4,84,11);g.fill();const Q=[[-46-op*20,-30,36,34],[46+op*20,-30,36,34],[-16-op*26,-58+op*16,38,36],[20+op*26,-60+op*16,36,34],[0,-26+op*8,50,32]];for(const[a,b,p,q]of Q){el(a,b,p+1.8,q+1.8,c[1])}for(const[a,b,p,q]of Q)el(a,b,p,q,c[0]);for(const[a,b]of[[-52,-24],[-14,-46],[28,-54],[50,-20],[4,-18]]){pa(0,()=>{g.moveTo(a-9,b);g.quadraticCurveTo(a,b+9,a+9,b)});st(c[1],4)}if(e.ice)for(let k=0;k<5;k++)el(-44+k*22,-34-sr(k+i)*26,3,3,'#dfeaf5');else if(!SEAB.has(e.bg))for(let k=0;k<4;k++){const X=-42+k*28,Y=-28-sr(k+i*3)*30;for(let q=0;q<5;q++)el(X+cos(q*PI*.4)*5,Y+sin(q*PI*.4)*5,3.8,3.8,['#ffb3c8','#fff3b0','#ffd0e0'][(i+k)%3]);el(X,Y,3,3,'#ffd34d')}else at(-30,-24,.62,()=>shellS(0))})}
ROAD.peek={say:'躲貓貓！誰躲起來了？',init(e,w){Object.assign(e,{h:Math.floor(e.r*2.999),o:[0,0,0],op:[0,0,0],n:0,w:[0,0,0],pop:0,got:0});giggle()},
 near:G=>{const X=PEEKX();let b=0,bd=1e9;X.forEach((x,i)=>{const d=abs(ptr.x-x*W);if(d<bd){bd=d;b=i}});return b},
 down(e,w,G,self){const E=ROAD.peek;if(!self&&ptr.y<G.y-330*G.s)return;E.open(e,w,G,E.near(G))},
 move(e,w,G,dx){const b=ROAD.peek.near(G);if(ptr.y<G.y-300*G.s)return;if(e.lb!==b){e.lb=b;e.sw=0}e.sw=(e.sw||0)+abs(dx);if(!e.op[b])e.w[b]=.4;if(e.sw>70*G.s)ROAD.peek.open(e,w,G,b)},
 open(e,w,G,i){if(e.op[i]||e.pop>0)return;const x=PEEKX()[i]*W,y=ROAD.peek.Y(G);e.op[i]=1;S.pop();hiss(.2,2600,.2);puff(x,y-60*G.s,16,e.ice?['#fff','#dfeaf5']:['#8cc97a','#63a356','#ffb3c8'],{v:280,k:e.ice?'snow':'leaf',s:11});
  if(i===e.h&&!e.got){e.got=1;e.pop=1.5;nen('peekw');giggle();party(x,y-150*G.s,8);idle=0}
  else if(i===e.h){nen('peekw');roadFin(e,x,y-150*G.s,null,'找到了！');later(.9,()=>en(LEVELS[e.who].a));S.wob()}
  else{e.n++;idle=0;const c=['#f7a0b2','#ffd166','#8fc4ea'];nen('butterfly');for(let k=0;k<6;k++)ps.push({x,y:y-70*G.s,vx:(rnd()-.5)*220,vy:-90-rnd()*110,g:-10,l:2.4,m:2.4,s:12*G.s,c:c[k%3],k:'fly',r:rnd()*7})}},
 Y:G=>port?H*.965:G.y+30*G.s,z:G=>G.s*(port?1.24:min(.86,W*.135/(172*G.s))),
 upd(dt,e){if(e.pop>0&&(e.pop-=dt)<=0){/* 又躲到別的草叢去了 */e.pop=0;e.h=(e.h+1+Math.floor(e.r*20)%2)%3;e.op=[0,0,0];e.n=0;e.w[e.h]=.7;idle=0;S.plop();giggle()}for(let i=0;i<3;i++){e.o[i]=mix(e.o[i],e.op[i],1-Math.exp(-9*dt));e.w[i]=max(0,e.w[i]-dt);if(i===e.h&&!e.op[i]&&(T%(e.n?.9:1.7))<dt){e.w[i]=.55;hiss(.12,2400,.07)}}},
 hint(P,e,w,G){return P(PEEKX()[e.h]*W+10*G.s,ROAD.peek.Y(G)-46*G.s)},
 front(e,w,G){const E=ROAD.peek,s=E.z(G),d=e.on&&!e.done?0:G.dx;if(!e.on&&G.dx>W)return;const X=PEEKX(),y=E.Y(G),h=e.h===undefined?Math.floor(e.r*2.999):e.h;X.forEach((x,i)=>{const px=x*W+d,op=e.o?e.o[i]:0,wg=e.w&&e.w[i]>0?sin(T*34)*.05:0;if(px<-150*s||px>W+150*s)return;
   if(i===h&&!e.done){const who=e.who,k=LEVELS[who].a,pk=e.fin?0:e.pop>0?mix(120,0,sin(cl((1.5-e.pop)/1.5)*PI)**.5):mix(112,40,.5+.5*sin(T*2.4)),jump=e.fin?abs(sin(min(e.fin,1.1)*PI*1.8))*70:0;g.save();g.beginPath();g.rect(px-140*s,y-420*s,280*s,424*s);g.clip();animal(k,px,y+(pk-jump)*s*.86,s*.86,{happy:!!e.fin||e.pop>0,look:[0,0],...owA(who)});g.restore()}
   bushS(px+wg*60*s,y,s,e,op,i)})}};

/* ---------- 吹走烏雲：滑一滑、點一點都是吹氣 ---------- */
function cloudS(x,y,s,q,e){at(x,y,s,()=>{const c=q<.35?'#8d95ab':q<.7?'#b4bccd':'#eef3f9',d=q<.35?'#6f7790':q<.7?'#97a1b6':'#cfdbe8',Q=[[-74,8,52,42],[74,8,52,42],[-34,-28,56,50],[34,-34,58,52],[0,14,86,42]];for(const[a,b,p,r]of Q)el(a,b,p+2,r+2,'rgba(70,70,110,.30)');for(const[a,b,p,r]of Q)el(a,b,p,r,d);for(const[a,b,p,r]of Q)el(a-3,b-6,p-5,r-5,c);const u=q>.7;for(const k of[-1,1]){if(u){g.beginPath();g.arc(k*24,-2,7,PI*1.1,PI*1.9);st(INK,3.4)}else{el(k*24,-2,5.4,7,INK);el(k*24-2,-5,2,2.4,'#fff')}el(k*42,12,9,6,'rgba(255,130,140,.45)')}if(u){g.beginPath();g.arc(0,8,9,.2,PI-.2);st(INK,3.2)}else el(0,16,e.pf>0?9:5,e.pf>0?10:4,'#5a4050')})}
ROAD.cloud={say:'吹一吹，把烏雲吹走！',init(e){Object.assign(e,{q:0,to:0,pf:0,n:0,wd:[]})},
 P:(e,G)=>{const q=ez(e.q||0),k=e.on?1:ez((e.cam||0)*1.1);return[mix(W*(port?.5:.63),W*1.25,q*q)+(1-k)*W*.7+sin(T*1.1)*8,H*(port?.27:.26)-q*H*.1]},
 blow(e,v,G){e.to=min(1.02,e.to+v);e.pf=.5;for(let i=0;i<3;i++)e.wd.push({x:G.cx-190*G.s,y:G.y-(210+rnd()*40)*G.s,t:-i*.09,dy:(rnd()-.5)*150*G.s})},
 down(e,w,G){ROAD.cloud.blow(e,.3,G);hiss(.32,900,.26);nen(e.n++?'whoosh':'puffw')},
 move(e,w,G,dx,dy){const d=Math.hypot(dx,dy);e.mv=(e.mv||0)+d;e.to=min(1.02,e.to+d/(min(W,900)*1.5));if(e.mv>70){e.mv=0;ROAD.cloud.blow(e,.02,G);hiss(.2,1000,.16)}},
 upd(dt,e,w,G){e.pf=max(0,e.pf-dt);e.q=min(1,e.q+max(0,e.to-e.q)*(1-Math.exp(-4*dt)));for(const q of e.wd)q.t+=dt*1.7;e.wd=e.wd.filter(q=>q.t<1);if(e.to>=1&&e.q>.9&&!e.fin)roadFin(e,W*.6,H*.26,e.night?'starw':'sunny',e.night?'星星出來了！':'太陽公公出來了！')},
 hint(P,e,w,G){const c=ROAD.cloud.P(e,G);return P(c[0]-60*G.s,c[1]+20*G.s,q=>[c[0]+mix(-150,150,ez(q))*G.s,c[1]+20*G.s])},
 back(e,w,G){if(e.done||!e.on&&e.cam<.02)return;const q=e.q||0,k=(1-q)*ez(e.cam*1.2);g.fillStyle='rgba(50,60,100,'+.26*k+')';g.fillRect(0,0,W,H);if(e.fin){const x=W*(port?.55:.6),y=H*(port?.25:.27),a=ez(e.fin*2)*ez((1.5-e.fin)*3);at(x,y,G.s*(1+a*.1),()=>{g.globalAlpha=a;if(e.night)for(let i=0;i<9;i++)at(cos(i*2.4)*(40+i*16),sin(i*2.4)*(30+i*10),1,()=>{star(13+sr(i)*12,'#ffe487');st('#e0a030',2)},sin(T*3+i)*.3);else{for(let i=0;i<12;i++){const b=i*PI/6+T*.5;ln([[cos(b)*78,sin(b)*78],[cos(b)*(108+sin(T*6+i)*8),sin(b)*(108+sin(T*6+i)*8)]],'#ffd34d',11)}el(0,0,64,64,'#ffd95e');st('#e8a030',4);for(const k of[-1,1]){g.beginPath();g.arc(k*22,-6,8,PI*1.1,PI*1.9);st(INK,4);el(k*36,8,9,6,'rgba(255,120,110,.5)')}g.beginPath();g.arc(0,6,16,.25,PI-.25);st(INK,4)}g.globalAlpha=1})}},
 front(e,w,G){if(e.done||!e.on&&e.cam<.02)return;const[x,y]=ROAD.cloud.P(e,G),q=e.q||0,s=G.s*(port?1.35:1.45)*(1-q*.35);cloudS(x+(e.pf>0?sin(T*50)*3:0),y,s,q,e);if(e.wd)for(const p of e.wd){if(p.t<0)continue;const z=ez(p.t),X=mix(p.x,x-40*s,z),Y=mix(p.y,y,z)+p.dy*z;at(X,Y,G.s,()=>{g.globalAlpha=sin(p.t*PI);pa(0,()=>{g.moveTo(-60,8);g.quadraticCurveTo(-10,-14,34,0);g.bezierCurveTo(62,10,52,34,34,26)});st('#fff',9);g.globalAlpha=1})}}};

/* ---------- 撿三個：海邊貝殼、森林橡實、雪地雪花、晚上星星、其他小花 ---------- */
const SHC=['#ffb3c0','#ffd98a','#c9b5f0'];
const shellS=i=>{pa(SHC[i%3],()=>{g.moveTo(-10,30);g.lineTo(10,30);g.quadraticCurveTo(44,14,40,-12);for(let k=0;k<5;k++){const a=40-k*16;g.quadraticCurveTo(a-2,-30-sin((k+.5)/5*PI)*12,a-16,-14-sin((k+1)/5*PI)*12)}g.quadraticCurveTo(-44,14,-10,30)});st(INK,3.2);for(let k=-2;k<3;k++)ln([[k*3,26],[k*14,-10-(2-abs(k))*6]],'rgba(255,255,255,.75)',3.4)};
const THING={shell:{en:'shellw',draw:shellS},nut:{en:'acornw',draw(){el(0,8,22,25,'#d99a55');st(INK,3.2);el(-7,8,5,12,'rgba(255,255,255,.4)');pa('#8a5a34',()=>{g.moveTo(-28,-4);g.quadraticCurveTo(-24,-30,0,-30);g.quadraticCurveTo(24,-30,28,-4);g.quadraticCurveTo(0,8,-28,-4)});st(INK,3.2);line2([[0,-30],[5,-42]],'#8a5a34',5)}},snow:{en:'snow',draw(){el(0,0,34,33,'#dff1fb');st(INK,3.2);el(-5,-5,27,25,'#fff');for(let i=0;i<3;i++)at(0,0,1,()=>ln([[-17,0],[17,0]],'#8fc6e4',4.4),i*PI/3)}},star:{en:'starw',draw(i){star(38,['#ffd34d','#ffb3c8','#8fd8ff'][i%3]);st(INK,3.2);el(-8,-2,3.2,4.2,INK);el(8,-2,3.2,4.2,INK);g.beginPath();g.arc(0,5,5,.2,PI-.2);st(INK,2.6)}},flower:{en:'flowersw',draw(i){ln([[0,8],[3,40]],'#5f9a48',6);el(12,28,11,5.5,'#7cc46c',-.5);for(let k=0;k<6;k++){const a=k*PI/3;el(cos(a)*18,sin(a)*18-4,13,13,['#ff9fbc','#fff','#ffd98a'][i%3]);st(INK,2.6)}for(let k=0;k<6;k++){const a=k*PI/3;el(cos(a)*16,sin(a)*16-4,11,11,['#ff9fbc','#fff','#ffd98a'][i%3])}el(0,-4,11,11,'#ffc531');st(INK,2.6)}}};
const thingOf=e=>SEAB.has(e.bg)?'shell':e.ice?'snow':e.night?'star':WOODB.has(e.bg)?'nut':'flower';
ROAD.pick3={say:'撿一撿，一、二、三！',pos:G=>port?[[W*.2,H*.93],[W*.5,H*.955],[W*.8,H*.93]]:[[W*.65,G.y+26*G.s],[W*.785,G.y+46*G.s],[W*.92,G.y+26*G.s]],
 init(e){Object.assign(e,{n:0,sel:-1,it:[0,1,2].map(()=>({st:0,u:0,x:0,y:0}))})},
 down(e,w,G,self){let b=-1,bd=1e9;ROAD.pick3.pos(G).forEach((p,i)=>{if(e.it[i].st)return;const d=Math.hypot(ptr.x-p[0],ptr.y-p[1]);if(d<bd){bd=d;b=i}});if(b<0||bd>max(W*.24,170))return;e.sel=b;const q=e.it[b];q.x=ptr.x;q.y=ptr.y;S.plop();if(self)ROAD.pick3.up(e,w,G,1)},
 up(e,w,G,self){if(e.sel<0)return;const i=e.sel,q=e.it[i],p=ROAD.pick3.pos(G)[i];e.sel=-1;if(!self&&palmOn())return;q.st=1;q.u=0;q.n=e.n++;q.x0=ptr.mv>20&&!self?ptr.x:p[0];q.y0=ptr.mv>20&&!self?ptr.y:p[1];en('n'+e.n,0);S.note(e.n*2-1);idle=0;puff(p[0],p[1],10,['#fff','#ffe39a'],{v:200,s:6})},
 bk:(G,n)=>[G.cx+(-44+n*44)*G.s,G.y-292*G.s],
 upd(dt,e,w,G){if(e.sel>=0&&!ptr.down)ROAD.pick3.up(e,w,G);for(const q of e.it)if(q.st===1){q.u=min(1,q.u+dt*1.7);if(q.u>=1){q.st=2;S.bell();const b=ROAD.pick3.bk(G,q.n);puff(b[0],b[1],8,['#ffd34d','#fff'],{v:170,k:'star',s:6})}}if(e.it.every(q=>q.st===2)&&!e.fin){const k=THING[thingOf(e)].en;roadFin(e,G.cx,G.y-320*G.s,null);nen(k,'good')}},
 hint(P,e,w,G){const i=e.it.findIndex(q=>!q.st);if(i<0)return P(W/2,H*.3);const p=ROAD.pick3.pos(G)[i];return P(p[0]+8*G.s,p[1]+8*G.s)},
 front(e,w,G){const E=ROAD.pick3,s=G.s,o=THING[thingOf(e)],d=e.on?0:G.dx,Q=E.pos(G);if(!e.on&&G.dx>W)return;const nx=e.it?e.it.findIndex(q=>!q.st):-1;Q.forEach((p,i)=>{const q=e.it?e.it[i]:{st:0};if(q.st===0){const on=i===nx&&e.on,h=e.sel===i&&ptr.mv>14,x=h?ptr.x:p[0]+d,y=h?ptr.y:p[1];if(x>W+80||x<-80)return;el(p[0]+d,p[1]+34*s,34*s,8*s,'rgba(80,45,30,.18)');if(on)el(x,y,(64+sin(T*5)*5)*s,(64+sin(T*5)*5)*s,'rgba(255,246,190,.72)');at(x,y-(on?abs(sin(T*3.4))*9*s:0),s*(port?1.24:1.1),()=>o.draw(i),sin(T*2+i)*.08)}});
  /* 飛到推車頂上排好，一路帶著走 */if(e.it)e.it.forEach((q,i)=>{if(!q.st)return;const b=E.bk(G,q.n),z=ez(q.u);at(mix(q.x0,b[0],z),mix(q.y0,b[1],z)-sin(q.u*PI)*110*s,s*mix(1.1,.62,z),()=>o.draw(i),q.st===1?q.u*6:sin(T*4+i)*.1)})}};

/* ---------- 追氣球：點牠一下就靠近一點，抓住線線綁在推車上 ---------- */
ROAD.balloon={say:'抓住氣球的線線喔！',st0:G=>port?[W*.8,H*.16]:[W*.8,H*.25],tie:G=>[G.cx+112*G.s,G.y-272*G.s],
 init(e,w,G){const p=ROAD.balloon.st0(G);Object.assign(e,{x1:p[0],y1:p[1],q:0,c:Math.floor(e.r*6.99),b:0})},
 goal:G=>{const t=ROAD.balloon.tie(G);return[t[0]+(port?26:34)*G.s,t[1]-(port?128:118)*G.s]},
 down(e,w,G){if(e.q>=1)return;e.q=min(1,e.q+.34);e.b=1;S.wob();tone(500+e.q*400,.18,.14,'sine',700+e.q*500);nen('balloon')},
 move(e,w,G){if(ptr.mv>16&&e.q<1){e.dr=1;const t=ROAD.balloon.tie(G);if(Math.hypot(ptr.x-t[0],ptr.y-t[1])<140*G.s)e.q=1}},up(e){e.dr=0},
 upd(dt,e,w,G){const E=ROAD.balloon,a=E.st0(G),b=E.goal(G);e.b=max(0,e.b-dt*1.8);let x=mix(a[0],b[0],ez(e.q)),y=mix(a[1],b[1],ez(e.q));if(e.dr&&e.q<1){x=ptr.x;y=ptr.y-120*G.s}else if(e.q<1){x+=sin(T*1.5)*24*G.s;y+=sin(T*2.1)*14*G.s}const f=1-Math.exp(-(e.dr?14:5)*dt);e.x1=mix(e.x1,x,f);e.y1=mix(e.y1,y,f);if(e.q>=1&&Math.hypot(e.x1-b[0],e.y1-b[1])<26*G.s&&!e.fin){nen(BC[e.c][0]);roadFin(e,e.x1,e.y1,null,'抓到了！')}},
 hint(P,e,w,G){const t=ROAD.balloon.tie(G);return P(e.x1+6*G.s,e.y1+96*G.s,q=>[mix(e.x1+6*G.s,t[0],ez(q)),mix(e.y1+96*G.s,t[1],ez(q))])},
 front(e,w,G){const E=ROAD.balloon,s=G.s;let x,y,end;if(!e.on){if(G.dx>W)return;const p=E.st0(G);x=p[0]+G.dx;y=p[1];end=[x+6*s,y+150*s]}else if(e.fin||e.done){const b=E.goal(G);x=b[0]+sin(T*1.7)*7*s-cl(w.v/200)*16*s;y=b[1]+sin(T*2.3)*4*s;end=E.tie(G)}else{x=e.x1;y=e.y1;end=e.dr?[ptr.x,ptr.y]:[x+sin(T*2)*8*s,y+146*s]}
  const z=s*(port?1.2:1.3)*(1+(e.b||0)*.08);if(!e.fin&&!e.done&&e.on)el(end[0],end[1]-10*s,(44+sin(T*5)*4)*s,(44+sin(T*5)*4)*s,'rgba(255,246,190,.7)');g.beginPath();g.moveTo(x,y+18*z);g.quadraticCurveTo(x+sin(T*2)*10*s,y+96*z,end[0],end[1]);st('#a87a56',3.6*s);if(!e.fin&&!e.done){el(end[0],end[1],11*s,11*s,0);st(INK,8*s);el(end[0],end[1],11*s,11*s,0);st('#ffd34d',4*s)}
  g.save();g.beginPath();g.rect(x-200*s,y-200*s,400*s,200*s+58*z);g.clip();balloon(x,y,z,(e.c===undefined?Math.floor(e.r*6.99):e.c));g.restore()}};

/* ---------- 搬開石頭：推一推，大石頭滾到旁邊 ---------- */
ROAD.stone={say:'大石頭擋路了，推一推！',init(e){Object.assign(e,{q:0,to:0,j:0})},
 down(e){e.to=min(1,e.to+.27);e.j=1;S.wob();hiss(.16,300,.4);nen('roll')},move(e,w,G,dx,dy){const d=Math.hypot(dx,dy);e.to=min(1,e.to+d/(min(W,900)*1.05));e.mv=(e.mv||0)+d;if(e.mv>80){e.mv=0;hiss(.14,300,.3)}},
 upd(dt,e,w,G){e.j=max(0,e.j-dt*3);e.q=mix(e.q,e.to,1-Math.exp(-5*dt));if(e.to>=1&&e.q>.95&&!e.fin){S.plop();const p=ROAD.stone.P(e,G);roadFin(e,p[0],p[1]-110*G.s,'good','路通了，出發！')}},
 P:(e,G)=>{const q=ez(e.q||0);return port?[mix(G.cx+200*G.s,W*.8,q),G.y+q*(H*.955-G.y),.84+q*.2]:[mix(G.cx+246*G.s,W*.905,q),G.y+6*G.s+q*H*.105,1+q*.08]},
 hint(P,e,w,G){const p=ROAD.stone.P(e,G),t=ROAD.stone.P({q:1},G);return P(p[0],p[1]-60*G.s,q=>[mix(p[0]-30*G.s,t[0]+40*G.s,ez(q)),mix(p[1]-60*G.s,t[1]-60*G.s,ez(q))])},
 front(e,w,G){const s=G.s,p=ROAD.stone.P(e,G),x=p[0]+(e.on&&!e.done?0:G.dx),y=p[1],q=e.q||0,R=76;if(x>W+120*s||x<-120*s)return;at(x,y,s*p[2],()=>{g.fillStyle='rgba(80,45,30,.2)';el(0,4,R*1.05,13);g.fill();at(sin(T*46)*(e.j||0)*4,-R*.86,1,()=>{const b=()=>{g.beginPath();g.moveTo(-R,14);g.bezierCurveTo(-R*1.08,-R*.62,-R*.5,-R*.98,2,-R*.94);g.bezierCurveTo(R*.66,-R*.96,R*1.1,-R*.4,R*.98,18);g.bezierCurveTo(R*.9,R*.72,R*.4,R*.9,-4,R*.88);g.bezierCurveTo(-R*.62,R*.92,-R*.98,R*.6,-R,14);g.closePath()};b();g.fillStyle='#a9a4ad';g.fill();g.save();g.clip();el(-14,-18,R*.92,R*.86,'#c4c0c8');el(-34,-40,24,13,'rgba(255,255,255,.55)',-.5);for(const[a,c,r]of[[40,30,10],[-44,36,8],[26,-46,7],[-10,56,9]])el(a,c,r,r*.8,'#96909c');if(e.ice)el(0,-R*.98,R*.9,30,'#fff');else for(const[a,c,r]of[[-46,-52,20],[-20,-66,18],[8,-70,14]])el(a,c,r,r*.7,'#8fbf72');g.restore();b();st(INK,3.6)},q*PI*2);
   /* 臉不跟著轉，才看得出來在笑 */at(0,-R*.82,1,()=>{for(const k of[-1,1]){if(q>.6){g.beginPath();g.arc(k*20,-2,7,PI*1.1,PI*1.9);st(INK,3.6)}else{ln([[k*20-7,0],[k*20+7,0]],INK,3.6)}el(k*36,14,9,6,'rgba(255,130,140,.45)')}if(q>.6){g.beginPath();g.arc(0,8,9,.2,PI-.2);st(INK,3.2)}else el(0,14,5,3.6,'#7a6470')});if(q>.97&&!e.ice)at(30,-R*1.8,.9,()=>THING.flower.draw(0))})}};
