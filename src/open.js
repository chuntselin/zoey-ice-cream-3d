/* ========== 開場：舞台的布幕關著，點一下就拉開 ==========
 iPad 規定手指「放開」（pointerup、touchend）才准開始出聲音，按下去的那一刻不算，打開遊戲就自動放音樂也不准（WebKit bug 149367）。
 以前在按下的時候開聲音，第一下開不成；而且第一下通常就點進別的地方，首頁的主題曲要玩一輪回來才聽得到。
 現在第一下留給布幕：手指放開 → 聲音打開 → 布幕拉開、主題曲從頭唱、小羽跳到推車旁邊，人還在首頁。歌先下載、先解好，一放開就有聲音。
 沒開成聲音就再等一下，最多點兩下一定會開。從別的 App 回來，聲音沒有自己恢復的話，首頁會再拉一次布幕。
 任何 enter() 都會取消開場，所以測試照舊從 enter() 開始；開場自己用 topen.py 測。圖在 art3d/sets/dio_e1open.py */
let OPN=null;const OPP=['crtn','crtv','crtf'];
for(const n of['pointerup','touchend','click','keydown'])addEventListener(n,()=>audio(),{capture:true,passive:true});
const opn=()=>{OPN={t:0,st:'wait',u:0,try:0,tt:0,p:0,wm:0};songW=1;ptr.down=false;OPP.forEach(picOn)};
{const e0=enter;enter=function(s,a){OPN=null;e0(s,a)};const s0=start;start=function(d){s0(d);songPre();if(scene==='home')opn()};
 const d0=down,m0=move,u0=up,h0=hand,k0=hint,b0=homeDraw;
 down=function(x,y,id){if(!OPN)return d0(x,y,id);Object.assign(ptr,{x,y,down:true,id,t:0,mv:0,sp:0,sx:x,sy:y,lm:T,sc:'open'});if(OPN.st==='wait'){OPN.p=1;puff(x,y,5,['#fff','#ffe39a'],{v:110,g:0,l:.5,s:5})}};
 move=function(x,y){if(!OPN)return m0(x,y);ptr.x=x;ptr.y=y};
 up=function(){if(!OPN)return u0();if(!ptr.down)return;ptr.down=false;const w=OPN;if(w.st==='wait'){w.p=0;w.try++;w.tt=w.t;audio()}};
 hint=function(){return OPN?null:k0()};
 hand=function(dt){if(OPN)opnDraw(dt);else h0(dt)};
 /* 布幕關著的時候，後面的首頁先畫好幾格（圖、動物都準備好），之後就不用一直畫 */
 homeDraw=function(dt){const w=OPN;if(w&&w.st==='wait'&&w.wm>20){g.fillStyle='#e8708e';g.fillRect(0,0,W,H);return}if(w&&w.t>.4&&allPic(OPP)&&worldReady('home'))w.wm++;b0(dt)}}
/* 主題曲先下載、先解開：不用等手指 */
function songPre(){const O=window.OfflineAudioContext||window.webkitOfflineAudioContext,n='song';if(!O||MBUF[n]||!window.fetch)return;const e=MBUF[n]={},mine=()=>MBUF[n]===e;try{fetch(U(mFile(n))).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(a=>new Promise((y,q)=>{const p=new O(2,1,44100).decodeAudioData(a,y,q);p&&p.catch&&p.catch(q)})).then(b=>{if(mine())MBUF[n]=b}).catch(()=>{if(mine())delete MBUF[n]})}catch(x){delete MBUF[n]}}
/* 首頁推車旁邊的小羽站在哪裡：[x, y, 大小] */
const cartZ=()=>{const[x,Y,R]=homeSpots()[0],c=R/100*.415,fy=-.415*R*.92;return[x+R*.29-222*c,Y+R*.98+fy+R*.05+2*c,c]};
function opnDraw(dt){const w=OPN,s=wS(),ok=allPic(OPP);w.t+=dt;
 /* 手指放開了：聲音開了就拉開；沒開成（手指滑掉之類的）就再等一下，第二下一定拉開。第一次打開、首頁的圖還沒來的話，先唱歌、小羽先跳，圖來了再拉開 */
 if(w.st==='wait'&&w.try&&(worldReady('home')||w.t-w.tt>5)&&(mute||ac&&ac.state==='running'&&(w.t-w.tt>.05)||w.try>1&&w.t-w.tt>.5||!ac&&w.t-w.tt>.5)){w.st='open';w.u=0;S.bell();party(W/2,H*.5,30);later(.4,()=>nen('hellow'));later(2,()=>{if(scene!=='home'||OPN||D.sel!==undefined)return;if(ballOf()>=0)say('城堡亮起來了！來跳舞！');else if(fullWait())say('動物們在等小羽醫生！')})}
 if(w.st==='open')w.u+=dt/1.35;const u=cl(w.u),e=ez(u),kv=max(100*s,W/11.5),fy=H-(port?96:78)*s,y0=fy-30*s;
 /* 兩片布幕：往兩邊收，像真的布一樣越擠越窄 */const sx=mix(1,.13,ez(cl(u*1.12))),off=-ez((u-.62)/.38)*W*.12,cw=W/2+16*s,sw=sin(w.t*1.1)*.006;
 for(const m of[0,1]){g.save();if(m){g.translate(W,0);g.scale(-1,1)}g.translate(off,-6*s);g.scale(cw/6.4*(sx+sw*(m?-1:1)),(fy+20*s)/4.05);if(ok)g.drawImage(PIC.crtn.c,0,0,6.4,4.05);else{g.fillStyle='#ee6f90';g.fillRect(0,0,6.4,4.1);g.fillStyle='rgba(180,40,90,.20)';for(let i=0;i<8;i++)g.fillRect(i*.82+.1,0,.34,4.1)}g.restore()}
 if(u<.2){const q=g.createLinearGradient(W/2-26*s,0,W/2+26*s,0);q.addColorStop(0,'rgba(120,20,60,0)');q.addColorStop(.5,'rgba(120,20,60,'+.34*(1-u*5)+')');q.addColorStop(1,'rgba(120,20,60,0)');g.fillStyle=q;g.fillRect(W/2-26*s,0,52*s,fy)}
 if(ok){pic3('crtf',W/2,fy+e*H*.3,kv);pic3('crtv',W/2,9*s-e*(2.2*kv+20*s),kv)}else{g.fillStyle='#eebd86';g.fillRect(0,fy-60*s+e*H*.3,W,H)}
 titleDraw();
 /* 小羽站在布幕前面揮手；拉開以後跳到推車旁邊 */const tl=titleG().y1,z0=min((y0-tl-22*s)/262,W/(port?235:300)),q=ez((u-.06)/.84),[tx,ty,tz]=cartZ(),hp=w.st==='wait'&&w.try?abs(sin((w.t-w.tt)*7))*30*s:0,Z=mix(z0,tz,q),X=mix(W/2,tx,q),Y=mix(y0,ty,q)-sin(q*PI)*H*.14-hp;
 at(X,Y,1,()=>{const k=w.p?.955:1;g.scale(2-k,k);u>.9?zoey(0,0,Z,{push:true,walk:1,ph:T*7}):zoey(0,0,Z,{cheer:u>0||T%5>3.6,wave:1,happy:true})});
 if(w.st==='wait'&&w.t>.8&&!w.p){const k=min(W,H)/560+.42,x=W/2+44*z0,y=y0-78*z0,q=(T*.75)%1;g.globalAlpha=1-q;el(x,y,(18+q*46)*k,(18+q*46)*k);st('#fff',6);g.globalAlpha=1;g.save();g.translate(x,y-(1-abs(sin(T*2.36)))*18*k);fingPic(0,0,k);g.restore()}
 if(u>=1){OPN=null;idle=0;rimT=performance.now()+60}else if(ok&&!w.rm){w.rm=1;rimT=performance.now()+60}}
/* 從別的 App 回來：聲音自己恢復不了的話，再拉一次布幕（每次回來只檢查一次） */
document.addEventListener('visibilitychange',()=>{if(!document.hidden)setTimeout(()=>{if(!document.hidden&&scene==='home'&&!tr&&!OPN&&D&&D.sel===undefined&&ac&&!mute&&ac.state!=='running')opn()},900)});
