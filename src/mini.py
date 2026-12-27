# the little stands on the map: they show which game comes after a level. each one is a stand of the park menu with its animals, drawn by the game itself and made small. run it after build.py when a
# stand or its animals change, then build again.   python3 mini.py   ->  pics/p_ms_*.webp and their sizes in pics/pics.json
import base64,io,json,os,socket,subprocess,sys,time
from PIL import Image
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get('PORT','8123'));s=open('game/index.html',encoding='utf-8').read();k="const hot=window.claude";assert k in s;open('game/_ms.html','w',encoding='utf-8').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
W_,UP,DN,PX_=3.0,3.0,.30,70;T=json.load(open('pics/pics.json'))
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);g=b.new_page(viewport=dict(width=1133,height=744),device_scale_factor=2);E=[];g.on('pageerror',lambda x:E.append(str(x)[:300]));g.goto(f'http://localhost:{PORT}/_ms.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);g.mouse.click(3,740);ev=lambda q:g.evaluate("q=>window.__ev(q)",q)
    ev("""(()=>{done=100;window.CAP={};const s0=stands;stands=function(q,sel,dt,P,C,inner,order){window.CAP[P.includes('st_toss')?1:0]={P,inner,R:q[0][2]};return s0(q,sel,dt,P,C,inner,order)};enter('park');return 0})()""")
    for _ in range(150):
        if ev("allPic(needOf('park').p)"):break
        g.wait_for_timeout(100)
    g.wait_for_timeout(1500);ev("(()=>{D.wp=1;return 0})()");g.wait_for_timeout(1500)
    for page,i,n in((0,1,'corn'),(0,2,'bub'),(0,4,'slide'),(0,5,'caro'),(1,0,'rain'),(1,1,'mole'),(1,2,'toss'),(1,3,'track'),(1,4,'worm'),(1,5,'juice')):
        # several moments, so that the mole is up and nobody blinks; the best one is where most of the picture is filled
        best=None
        for t in(20.98,21.4,22.2,23.0):
            u=ev("""(()=>{const c=window.CAP[%d],R=100,k=92,z=4,cv=document.createElement('canvas');cv.width=%f*k*z;cv.height=%f*k*z;const g0=g,T0=T;g=cv.getContext('2d');T=%f;g.setTransform(z,0,0,z,cv.width/2,%f*k*z);g.imageSmoothingQuality='high';try{pic3(c.P[%d],0,0,k);c.inner(%d,R,R/100,-.415*k)}finally{g=g0;T=T0}return cv.toDataURL('image/png')})()"""%(page,W_,UP+DN,t,UP,i,i))
            m=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA');a=sum(m.getchannel('A').resize((60,60)).tobytes())
            if best is None or a>best[0]:best=(a,m)
        m=best[1].resize((round(W_*PX_),round((UP+DN)*PX_)),Image.LANCZOS);m.save(f'pics/p_ms_{n}.webp',quality=86,alpha_quality=92,method=6);T['p']['ms_'+n]=[W_,UP,DN];print(n,m.size,os.path.getsize(f'pics/p_ms_{n}.webp'),E[:1])
    b.close()
json.dump(T,open('pics/pics.json','w'));os.remove('game/_ms.html')
