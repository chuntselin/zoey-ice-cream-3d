# no scene may make new canvases every frame (an iPad gets warm and slow from it). prints canvases made, canvas switches and drawImage calls per frame.   tcanv.py [L|P]
import json,os,socket,subprocess,sys,time
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get('PORT','8123'));o=sys.argv[1] if len(sys.argv)>1 else 'L';w,h=(1133,744) if o=='L' else (744,1133);bad=[]
s=open('game/index.html').read();k="const hot=window.claude";assert k in s;open('game/_tc.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SC=["enter('home')","enter('map',12)","enter('walk',1)","enter('walk',31)","enter('make',1)","enter('make',23)","enter('make',66)","enter('gather',0)","enter('gather',50)","enter('park')","enter('corn')","enter('bub')","enter('ball')","enter('slide')","enter('rain')","enter('mole')","enter('track')","enter('worm')","enter('toss')","(()=>{enter('toss');SCN.toss.start(1);return 0})()","(()=>{enter('toss');SCN.toss.start(2);return 0})()","enter('juice')","(()=>{enter('juice');const w=D;w.q=[];w.big=1;for(let i=0;i<16;i++)w.jar.push({n:'j_'+['berryl','piner','banal','j'][i%3],x:JSL[i][0],z:JSL[i][1],r:i,q:.46,p:i*2.4});w.st='mix';w.s0=0;w.lid=1;w.lk=1;w.z=w.zt=1;w.auto=1;return 0})()","(()=>{enter('juice');const w=D;w.q=[];w.big=1;w.m=1;w.lid=1;w.lk=1;w.z=w.zt=1;w.st='done';w.s0=w.t-3.5;return 0})()","enter('caro')","enter('bridge',0)","enter('bridge',1)","enter('bridge',2)","enter('sleep')","enter('castle')","enter('garden')","enter('closet')","enter('dress',0)","enter('gala',0)","enter('party',99)","enter('clinic',{plan:[planOf(1,'runny')],nurse:-1})","enter('clinic',{})"]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);g=b.new_page(viewport=dict(width=w,height=h),device_scale_factor=2);E=[];g.on('pageerror',lambda x:E.append(str(x)[:200]));g.goto(f'http://localhost:{PORT}/_tc.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);g.mouse.click(3,h-4);ev=lambda q:g.evaluate("q=>window.__ev(q)",q)
    ev("""(()=>{window.N={};const c0=document.createElement.bind(document);document.createElement=(t,...a)=>{if(t==='canvas')N.mk=(N.mk||0)+1;return c0(t,...a)};const P=CanvasRenderingContext2D.prototype,f=P.drawImage;let last=null;P.drawImage=function(...a){N.di=(N.di||0)+1;if(last!==this.canvas){last=this.canvas;N.sw=(N.sw||0)+1}return f.apply(this,a)};done=100;PX.h=[...Array(100).keys()].filter(i=>i%7);return 0})()""")
    for sc in SC:
        ev("(()=>{SV.cur=null;tr=null;speakQ=[];%s;return 0})()"%sc);g.wait_for_timeout(3000)
        r=json.loads(ev("(()=>{const f=typeof frame1==='function'?frame1:frame,n=40,t=performance.now();window.N={};for(let i=0;i<n;i++)f(t+i*16);return JSON.stringify([N.mk||0,N.sw||0,N.di||0].map(v=>v/n))})()"));v=r[0]<.6 and not E
        if not v:bad.append(sc)
        print(' ','ok ' if v else 'NO ',sc.ljust(58),'new %.1f  switches %.1f  drawImage %.0f'%tuple(r),E[:1] if E else '',flush=True)
    b.close()
os.remove('game/_tc.html');print('PASS' if not bad else 'FAIL '+str(bad));sys.exit(1 if bad else 0)
