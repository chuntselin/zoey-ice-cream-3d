/* ========== 真樂器的音樂：首頁是主題曲，城堡、診所、舞會、夜晚各一首；路上和做冰品還是英文兒歌 ==========
 檔案在 sound/，用到才下載。循環的長度見 music/README.md；下載不到就放原本的兒歌 */
const MUS={theme:2217600,home:882000,clinic:835579,ball:846720,night:858227},JG={clear_a:2.9,island:5.9,dress:2.7,healed:2.2,friend:1.6},MBUF={},MERR={};let bandS=null,bandN='',bandT=0;
const bandOf=()=>({home:'theme',castle:'home',closet:'home',dress:'home',tale:'home',garden:'home',clinic:'clinic',gala:'ball',party:'night'})[scene]||'';
const mLoad=n=>{const b=MBUF[n];if(b)return b.length?b:null;const t=performance.now();if(!ac||(MERR[n]||0)>t)return null;MBUF[n]={};fetch(U('m_'+n+'.mp3')).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(a=>new Promise((y,n)=>{const p=ac.decodeAudioData(a,y,n);p&&p.catch&&p.catch(n)})).then(b=>{MBUF[n]=b}).catch(()=>{delete MBUF[n];MERR[n]=performance.now()+2e4});return null};
function bandStop(){if(!bandS)return;const{s,q}=bandS,t=ac.currentTime;bandS=null;q.gain.cancelScheduledValues(t);q.gain.setTargetAtTime(0,t,.18);try{s.stop(t+1)}catch(e){}}
/* 每 0.12 秒看一次該放哪一首；回傳真表示這裡有樂隊，不要放兒歌 */
function bandUpd(){const n=bandOf(),now=performance.now();if(n!==bandN){bandStop();bandN=n;bandT=now;for(const k in MUS)if(k!==n&&k!=='theme')delete MBUF[k]}if(T>2&&!bandUpd.j){bandUpd.j=1;Object.keys(JG).forEach(mLoad)}if(!n)return false;
 const b=mLoad(n);if(!b)return now-bandT<4000;if(!bandS){const s=ac.createBufferSource(),q=ac.createGain(),t=ac.currentTime,L=MUS[n]/44100;s.buffer=b;s.loop=true;let a=0;if(b.duration>L+.004){a=min(1105/44100,b.duration-L);s.loopStart=a;s.loopEnd=a+L}q.gain.setValueAtTime(0,t);q.gain.linearRampToValueAtTime(.30,t+.9);s.connect(q).connect(mus);s.start(t,a);bandS={s,q}}return true}
/* 短曲：過關、換裝、治好、舞會結束。放得出來就回傳長度，不然回傳 0（呼叫的地方改放原本的音效） */
function jing(n,v=.8){if(!ac||mute)return 0;const b=mLoad(n);if(!b)return 0;const s=ac.createBufferSource(),q=ac.createGain();s.buffer=b;q.gain.value=v;s.connect(q).connect(mg);s.start();duck(JG[n]*.8);return JG[n]}
