/* ========== 真樂器的音樂：首頁是主題曲，城堡、診所、舞會、夜晚、旋轉木馬、晚安模式各一首；路上是每座島自己的配樂；做冰品、地圖、遊樂園是同一個小樂隊演奏的英文兒歌 ==========
 檔案在 sound/，用到才下載。循環的長度見 music/README.md；下載不到就放原本的兒歌 */
const MUS={theme:2217600,song:2217600,songend:609210,home:882000,clinic:835579,ball:846720,night:858227,caro:1607696,lull:2688000},JG={clear_a:2.9,island:5.9,dress:2.7,healed:2.2,friend:1.6},MBUF={},MERR={},SL={lou:1568000,row:1764000,old:1587600,farm:1764000,mary:1628308,twinkle:1924364,john:1628308,weasel:1587600,bridge:1568000,lav:1764000,bun:1512000};for(const k in SL)MUS['s:'+k]=SL[k];/* 每座島路上的配樂：同一首主題曲，當地的樂器（music/isles.py） */[1660235,1435119,1512000,1801532,1435119,1881600,1476837,1693440,1568000,1801532,1512000,1597585,1411200,1628308,1728000,1512000,1728000,1568000,1485474,1728000].forEach((n,i)=>MUS['i:'+(i>9?i:'0'+i)]=n);const islS=()=>{const i=D?Math.floor(D.lv/5):-1,k='i:'+(i>9?i:'0'+i);return MUS[k]&&!(MERR[k]>performance.now())?k:''};let bandS=null,bandN='',bandT=0;
/* 主題曲：打開遊戲後首頁先唱一遍（song），唱完接純音樂（theme）。瀏覽器要等第一下碰螢幕才准出聲音，那一下常常就點了出發，所以走到地圖還會繼續唱；
 沒唱完就去玩，下次回首頁從頭唱。點標題會再唱一次。
 玩完一座島走彩虹橋回家時，唱最後兩句和口號（songend）。songT() 是現在唱到第幾秒，沒在唱就是 -1 */
let songW=1;
const bandVol={song:.52,songend:.60},bsec=b=>{const i=Math.floor(b),f=b-i;return(i+(f<.5?f*1.16:.58+(f-.5)*.84))*60/105},songT=()=>bandS&&(bandN==='song'||bandN==='songend')&&ac?ac.currentTime-bandS.t0:-1;
const songAgain=()=>{songW=1;delete MERR.song;if(bandN==='song'){bandStop();bandN=''}};
/* 喊英文口號的拍子（song 和 songend 各一份）：喊的時候畫面會冒愛心和星星 */
const SHB=[14,15,22,22.5,23,30,31,38,38.5,39,43,47,53,54,55,62,63,69,70,71,72,73,74,75,76,77,78,80,81,82,83,84,85,86],SHT={song:SHB.map(bsec),songend:SHB.filter(b=>b>56&&b<72||b>=80).map(b=>bsec(b<80?b-56:b-64))};
/* 這一格剛好喊了嗎？喊了就回傳是第幾聲，不然 -1 */
let shoutI=-1;const shout=()=>{const t=songT(),A=SHT[bandN];if(t<0||!A){shoutI=-1;return -1}let i=-1;while(i+1<A.length&&A[i+1]<=t)i++;const n=i>shoutI&&t-A[i]<.3?i:-1;shoutI=i;return n};
const bandOf=()=>scene==='tune'?'':scene==='bridge'&&D&&D.home?'songend':(scene==='home'||scene==='map')&&songW&&!MERR.song?'song':({home:'theme',castle:'home',closet:'home',dress:'home',tale:'home',garden:'home',clinic:'clinic',gala:'ball',party:'night',caro:'caro',sleep:'lull',walk:islS(),gather:islS(),race:scene==='race'&&D&&D.it&&!(MERR[rcSong(D.is[D.ci])]>performance.now())?rcSong(D.is[D.ci]):''})[scene]||(SL[songOf()]?'s:'+songOf():'');
const mFile=n=>(n[1]===':'?n[0]+'_'+n.slice(2):'m_'+n)+'.mp3';
const mLoad=n=>{const b=MBUF[n];if(b)return b.length?b:null;const t=performance.now();if(!ac||(MERR[n]||0)>t)return null;MBUF[n]={};fetch(U(mFile(n))).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(a=>new Promise((y,n)=>{const p=ac.decodeAudioData(a,y,n);p&&p.catch&&p.catch(n)})).then(b=>{MBUF[n]=b}).catch(()=>{delete MBUF[n];MERR[n]=performance.now()+2e4});return null};
function bandStop(){if(!bandS)return;const B=bandS,t=ac.currentTime;bandS=null;for(const[s,q]of[[B.s,B.q],B.nx||[]])if(s){q.gain.cancelScheduledValues(t);q.gain.setTargetAtTime(0,t,.18);try{s.stop(t+1)}catch(e){}}}
/* 放一段：loop 循環，不然放完一次就停 */
function bandSrc(n,b,t,loop,fade){const s=ac.createBufferSource(),q=ac.createGain(),L=MUS[n]/44100,v=bandVol[n]||.30;s.buffer=b;let a=0;if(b.duration>L+.004)a=min(1105/44100,b.duration-L);if(loop){s.loop=true;if(a){s.loopStart=a;s.loopEnd=a+L}}q.gain.setValueAtTime(fade?0:v,t);if(fade)q.gain.linearRampToValueAtTime(v,t+fade);s.connect(q).connect(mus);s.start(t,a);if(!loop)s.stop(t+L);return{s,q,t0:t,L}}
/* 每 0.12 秒看一次該放哪一首；回傳真表示這裡有樂隊，不要放兒歌 */
function bandUpd(){ambUpd();const n=bandOf(),now=performance.now();if(n!==bandN){bandStop();bandN=n;bandT=now;for(const k in MUS)if(k!==n&&k!=='theme'&&!(k==='song'&&(scene==='home'||scene==='map')))delete MBUF[k]}if(scene==='clear'&&D&&D.lv%5===4&&runOf(D.lv))mLoad('songend');if(T>1&&!bandUpd.j){bandUpd.j=1;XL();Object.keys(JG).forEach(mLoad)}if(!n)return scene==='tune';/* 樂器遊戲裡不放音樂，只聽她敲的 */
 const b=mLoad(n);if(!b)return now-bandT<4000||n==='songend';if(!bandS){if(n==='songend'&&D.sg)return true;bandS=n==='song'||n==='songend'?bandSrc(n,b,ac.currentTime+.06,false,0):bandSrc(n,b,ac.currentTime,true,.9)}
 /* 唱完的那一刻，純音樂從頭接上，中間沒有空隙 */
 if(n==='song'){const B=bandS,e=B.t0+B.L,left=e-ac.currentTime,h=mLoad('theme');if(!B.nx&&left<5&&left>.15&&h){const m=bandSrc('theme',h,e,true,0);B.nx=[m.s,m.q]}if(left<.02){songW=0;if(B.nx){bandS={s:B.nx[0],q:B.nx[1],t0:e};bandN='theme'}}}return true}
/* 短曲：過關、換裝、治好、舞會結束。放得出來就回傳長度，不然回傳 0（呼叫的地方改放原本的音效） */
function jing(n,v=.8){if(!ac||mute)return 0;const b=mLoad(n);if(!b)return 0;const s=ac.createBufferSource(),q=ac.createGain();s.buffer=b;q.gain.value=v;s.connect(q).connect(mg);s.start();duck(JG[n]*.8);return JG[n]}

/* ---- 操作的聲音：鈴鐺、軟木塞、泡泡、拇指琴，都是真的錄音（檔案 x_*）。還沒載到就用原本的電子音 ---- */
const XN={bell:1,pop:1,plop:1,glug:4,ice:3,tick:3,bite:2,yay:1,wob:1,note:6,swish:1,sparkle:1,click:1},XG={tick:.07,note:.03,pop:.05,glug:.11},XLT={},XL=()=>{for(const k in XN)for(let i=1;i<=XN[k];i++)mLoad('x:'+k+(XN[k]>1?i:''))};
/* 名字、音量、快慢（音高）。同一種聲音靠太近就不重複放，疊起來會糊掉 */
function smp(k,v=1,r=1,i=0){if(!ac||mute)return true;const n=XN[k],b=MBUF['x:'+k+(n>1?i||1+Math.floor(rnd()*n):'')];if(!b||!b.length)return false;const t=ac.currentTime;if(t-(XLT[k]||-9)<(XG[k]||.1))return true;XLT[k]=t;const s=ac.createBufferSource(),q=ac.createGain();s.buffer=b;s.playbackRate.value=r;q.gain.value=v;s.connect(q).connect(mg);s.start();return true}
{const o={...S},V={bell:1.3,pop:1.7,plop:1.4,glug:.75,ice:.45,tick:.32,bite:1.7,yay:1.35,wob:1.1};for(const k in V)S[k]=(...a)=>{if(!smp(k,V[k],k==='ice'||k==='tick'?.94+rnd()*.12:1))o[k](...a)};S.note=i=>{if(!smp('note',.95,1,1+m4(i,6)))o.note(i)};S.spark=()=>smp('sparkle',.9);
 /* 其他地方直接叫的單音：沒有滑音的，用拇指琴的音變快變慢來彈 */
 const t0=tone,NF=[523.25,587.33,659.26,783.99,880,1046.5];tone=function(f,d=.2,v=.2,ty='sine',to=0,w=0,bus=0){if(!to&&!bus&&!w&&d<1.2&&f>190&&f<3200&&ty!=='sawtooth'&&ty!=='square'){let b=0,e=9;NF.forEach((q,i)=>{const k=abs(Math.log2(f/q));if(k<e){e=k;b=i}});if(smp('note',min(1.3,v*5.2),f/NF[b],b+1))return}t0(f,d,v,ty,to,w,bus)}}

/* 玩完一座島，大家走彩虹橋回家：唱主題曲最後兩句，喊口號，再說話。歌放不出來就照舊，說完話就回家 */
function bridgeHome(dt){const w=D;if(!w.sg){if(bandN==='songend'&&songT()>=0)w.sg=1;else if(w.t>(ac&&!mute?2.4:.8)){w.sg=2;w.e=w.t}}w.wt=(w.wt||0)+dt*(w.sg===2?1:.62);
 if(w.sg===1){const i=shout(),t=songT();if(i>=0){const c=i<5?[[.5,.17]]:[[.5,.17],[.2,.3],[.8,.28]];for(const[x,y]of c)party(W*(x+(rnd()-.5)*.12),H*y,i<5?12:9)}if(!w.e&&(t<0||t>13.2))w.e=w.t}
 if(w.e&&!w.sd){w.sd=1;say('大家都吃飽了！回家看醫生！')}if(w.e&&w.t-w.e>(w.sg===2?7:3.8)&&!w.out){w.out=1;go('home')}}
/* 首頁：唱到「小羽的冰淇淋車」，標題的七個字一個一個跳；喊口號時冒愛心和星星。點標題，點到的字跳一下，歌從頭唱 */
const HKB=[0,1,1.5,2,3,3.5,4],ltrUp=i=>{let z=0;const t=bandN==='song'?songT():-1;if(t>=0)for(const b of[8,24,56]){const d=t-bsec(b+HKB[i]);if(d>0&&d<.44)z=max(z,sin(d/.44*PI))}if(D.tl&&D.tl.i===i){const d=T-D.tl.t;if(d<.5)z=max(z,sin(d/.5*PI))}return z};
const titleG=()=>{const fs=port?min(W*.185,H*.096):min(W*.092,H*.118,92),y0=H*(port?.075:.088);return{fs,y0,w:fs*(port?2.3:3.8),y1:y0+fs*(port?1.85:.8),L:port?[[0,1,2],[3,4,5,6]]:[[0,1,2,3,4,5,6]]}};
function titleTap(){const G=titleG();if(ptr.y>G.y1||abs(ptr.x-W/2)>G.w)return false;const j=port&&ptr.y>G.y0+G.fs*.55?1:0,A=G.L[j],a=cl(Math.round((ptr.x-W/2)/G.fs+(A.length-1)/2),0,A.length-1);D.tl={i:A[a],t:T};S.note(A[a]);party(ptr.x,ptr.y+G.fs*.3,10);if(!(D.ta>T-1.2)&&!(songT()>=0&&songT()<2.4))songAgain();D.ta=T;return true}
function homeSong(){const i=shout();if(i>=0&&D.sel===undefined){const q=homeSpots()[i%3];if(q)party(q[0]+(rnd()-.5)*60,q[1]-40,8)}}
