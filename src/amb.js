/* ========== 動物的叫聲和環境聲（做法和出處在 cry/README.md）==========
 叫聲：點到動物、搖鈴請牠過來時，先叫一聲，再說英文名字。c_名字 跟名字放在同一個 v??.js，名字在就一定有叫聲
 環境聲：海浪、鳥、夜裡的蟲、叢林、流水、水底、滴水、下雨，很小聲墊在音樂下面；接在音樂那條線上，說話時一起變小聲 */
let crySrc=null;const CRYX={};var cryK='',cryT=-9,cryD=0; /* 正在叫的是誰：叫的時候嘴巴會動、輕輕跳（animal() 會看） */
const cryO=o=>({...o,mouth:max(o.mouth||0,.3+.5*abs(sin((T-cryT)*11))),hop:max(o.hop||0,.6)});
function enNow(k){const q='c_'+k,h=VOICE[q]&&!CRYX[q];
 if(!VB[k]||h&&!VB[q]){const t0=T;en.w=k;if(!VOICE[k])return;Promise.all([VB[k]||decE(k),!h||VB[q]||decE(q).catch(()=>{CRYX[q]=1})]).then(()=>{if(en.w===k&&T-t0<.9)en(k,0)}).catch(()=>{});return}
 en.w=0;enL=k;enT=T;for(const s of[enSrc,crySrc])try{s&&s.stop()}catch(e){}crySrc=null;
 const n=ac.currentTime,c=h&&VB[q],d=c?min(c.duration*.93,1.7):0,P=(b,v,t)=>{const o=ac.createBufferSource(),g=ac.createGain();o.buffer=b;g.gain.value=v;o.connect(g).connect(mg);o.start(t);return o};
 if(c){crySrc=P(c,.62,n);cryK=k;cryT=T;cryD=d}duck(d+VB[k].duration);enSrc=P(VB[k],scene==='sleep'?.75:1.35,n+d);en.end=T+d+VB[k].duration}

/* 廚房裡點客人：牠叫一聲、說名字，不會動到正在做的冰 */
function guestTap(m,L){if(m.free||m.sv||m.gs||m.pk||m.ord||ptr.y>L.cy-6||Math.hypot(ptr.x-L.ax,ptr.y-(L.ay-128*L.as))>60*L.as)return false;idle=0;if(T-(m.gt||-9)>2.2){m.gt=T;en(m.L.a);party(ptr.x,ptr.y,7)}return true}
const AML={sea:749700,birds:1058400,night:1058400,jungle:1058400,water:882000,under:793800,cave:793800,rain:529200},AMV={sea:.13,water:.11,rain:.17,under:.16,cave:.2,birds:.15,night:.15,jungle:.14},AMG={};
Object.entries({sea:'sea amalfi beach cliff floe bay beachth',birds:'bamboo tea piazza tuscany savanna sakura gum palace balloons oasis paris village lavender temple prairie meadow hobbit flowerf london park2 garden2 castle taj holi market3 machu fair baobab bluecity garden',
 night:'market night camp hanabi carnival fiesta starry lantern2 forest2 dream',jungle:'jungle ruins fern cloudf',water:'venice river onsen falls creek nile pond river2 marble',under:'reef',cave:'cave tomb glacier'}).forEach(([k,v])=>v.split(' ').forEach(b=>AMG[b]=k));
const AMBF={},AMER={};let ambS=null,ambN='',ambV=0;
/* 現在該放哪一種、多大聲。廚房裡小聲一點 */
function ambOf(){const w=D;if(!w)return['',0];if(scene==='home')return['birds',.55];const l=LEVELS[w.lv];if(!l||!['walk','gather','make'].includes(scene))return['',0];if(w.ev&&w.ev.k==='rain'&&!w.ev.ice&&w.st==='ev')return['rain',1];return[AMG[l.bg]||'',scene==='make'?.55:1]}
function ambLoad(n){const b=AMBF[n];if(b)return b.length?b:null;if((AMER[n]||0)>performance.now())return null;AMBF[n]={};fetch(U('a_'+n+'.mp3')).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(a=>new Promise((y,n)=>{const p=ac.decodeAudioData(a,y,n);p&&p.catch&&p.catch(n)})).then(b=>{AMBF[n]=b}).catch(()=>{delete AMBF[n];AMER[n]=performance.now()+3e4});return null}
function ambUpd(){if(!ac||!mus)return;const[n,v]=ambOf(),t=ac.currentTime;
 if(n!==ambN){if(ambS){ambS.q.gain.setTargetAtTime(0,t,.35);try{ambS.s.stop(t+2)}catch(e){}ambS=null}ambN=n;for(const k in AMBF)if(k!==n&&AMBF[k].length)delete AMBF[k]}
 if(!n)return;const b=ambLoad(n);if(!b)return;if(!ambS){const s=ac.createBufferSource(),q=ac.createGain(),L=AML[n]/44100,a=min(1105/44100,max(0,b.duration-L));s.buffer=b;s.loop=true;s.loopStart=a;s.loopEnd=a+L;q.gain.setValueAtTime(0,t);s.connect(q).connect(mus);s.start(t,a+rnd()*L*.8);ambS={s,q};ambV=0}
 if(v!==ambV){ambV=v;ambS.q.gain.setTargetAtTime(AMV[n]*v,t,.8)}}
