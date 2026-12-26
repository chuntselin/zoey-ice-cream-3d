/* ========== 真樂器的音樂：首頁是主題曲，城堡、診所、舞會、夜晚各一首；路上、做冰品、地圖、遊樂園是同一個小樂隊演奏的英文兒歌 ==========
 檔案在 sound/，用到才下載。循環的長度見 music/README.md；下載不到就放原本的兒歌 */
const MUS={theme:2217600,home:882000,clinic:835579,ball:846720,night:858227},JG={clear_a:2.9,island:5.9,dress:2.7,healed:2.2,friend:1.6},MBUF={},MERR={},SL={lou:1568000,row:1764000,old:1587600,farm:1764000,mary:1628308,twinkle:1924364,john:1628308,weasel:1587600,bridge:1568000,lav:1764000,bun:1512000};for(const k in SL)MUS['s:'+k]=SL[k];let bandS=null,bandN='',bandT=0;
const bandOf=()=>({home:'theme',castle:'home',closet:'home',dress:'home',tale:'home',garden:'home',clinic:'clinic',gala:'ball',party:'night'})[scene]||(SL[songOf()]?'s:'+songOf():'');
const mFile=n=>(n[1]===':'?n[0]+'_'+n.slice(2):'m_'+n)+'.mp3';
const mLoad=n=>{const b=MBUF[n];if(b)return b.length?b:null;const t=performance.now();if(!ac||(MERR[n]||0)>t)return null;MBUF[n]={};fetch(U(mFile(n))).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(a=>new Promise((y,n)=>{const p=ac.decodeAudioData(a,y,n);p&&p.catch&&p.catch(n)})).then(b=>{MBUF[n]=b}).catch(()=>{delete MBUF[n];MERR[n]=performance.now()+2e4});return null};
function bandStop(){if(!bandS)return;const{s,q}=bandS,t=ac.currentTime;bandS=null;q.gain.cancelScheduledValues(t);q.gain.setTargetAtTime(0,t,.18);try{s.stop(t+1)}catch(e){}}
/* 每 0.12 秒看一次該放哪一首；回傳真表示這裡有樂隊，不要放兒歌 */
function bandUpd(){const n=bandOf(),now=performance.now();if(n!==bandN){bandStop();bandN=n;bandT=now;for(const k in MUS)if(k!==n&&k!=='theme')delete MBUF[k]}if(T>1&&!bandUpd.j){bandUpd.j=1;XL();Object.keys(JG).forEach(mLoad)}if(!n)return false;
 const b=mLoad(n);if(!b)return now-bandT<4000;if(!bandS){const s=ac.createBufferSource(),q=ac.createGain(),t=ac.currentTime,L=MUS[n]/44100;s.buffer=b;s.loop=true;let a=0;if(b.duration>L+.004){a=min(1105/44100,b.duration-L);s.loopStart=a;s.loopEnd=a+L}q.gain.setValueAtTime(0,t);q.gain.linearRampToValueAtTime(.30,t+.9);s.connect(q).connect(mus);s.start(t,a);bandS={s,q}}return true}
/* 短曲：過關、換裝、治好、舞會結束。放得出來就回傳長度，不然回傳 0（呼叫的地方改放原本的音效） */
function jing(n,v=.8){if(!ac||mute)return 0;const b=mLoad(n);if(!b)return 0;const s=ac.createBufferSource(),q=ac.createGain();s.buffer=b;q.gain.value=v;s.connect(q).connect(mg);s.start();duck(JG[n]*.8);return JG[n]}

/* ---- 操作的聲音：鈴鐺、軟木塞、泡泡、拇指琴，都是真的錄音（檔案 x_*）。還沒載到就用原本的電子音 ---- */
const XN={bell:1,pop:1,plop:1,glug:4,ice:3,tick:3,bite:2,yay:1,wob:1,note:6,swish:1,sparkle:1,click:1},XG={tick:.07,note:.03,pop:.05,glug:.11},XLT={},XL=()=>{for(const k in XN)for(let i=1;i<=XN[k];i++)mLoad('x:'+k+(XN[k]>1?i:''))};
/* 名字、音量、快慢（音高）。同一種聲音靠太近就不重複放，疊起來會糊掉 */
function smp(k,v=1,r=1,i=0){if(!ac||mute)return true;const n=XN[k],b=MBUF['x:'+k+(n>1?i||1+Math.floor(rnd()*n):'')];if(!b||!b.length)return false;const t=ac.currentTime;if(t-(XLT[k]||-9)<(XG[k]||.1))return true;XLT[k]=t;const s=ac.createBufferSource(),q=ac.createGain();s.buffer=b;s.playbackRate.value=r;q.gain.value=v;s.connect(q).connect(mg);s.start();return true}
{const o={...S},V={bell:1.3,pop:1.7,plop:1.4,glug:.75,ice:.45,tick:.32,bite:1.7,yay:1.35,wob:1.1};for(const k in V)S[k]=(...a)=>{if(!smp(k,V[k],k==='ice'||k==='tick'?.94+rnd()*.12:1))o[k](...a)};S.note=i=>{if(!smp('note',.95,1,1+m4(i,6)))o.note(i)};S.spark=()=>smp('sparkle',.9);
 /* 其他地方直接叫的單音：沒有滑音的，用拇指琴的音變快變慢來彈 */
 const t0=tone,NF=[523.25,587.33,659.26,783.99,880,1046.5];tone=function(f,d=.2,v=.2,ty='sine',to=0,w=0,bus=0){if(!to&&!bus&&!w&&d<1.2&&f>190&&f<3200&&ty!=='sawtooth'&&ty!=='square'){let b=0,e=9;NF.forEach((q,i)=>{const k=abs(Math.log2(f/q));if(k<e){e=k;b=i}});if(smp('note',min(1.3,v*5.2),f/NF[b],b+1))return}t0(f,d,v,ty,to,w,bus)}}
