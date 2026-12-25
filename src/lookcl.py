# lookcl.py out.jpg [L|P] "13:cough,17:tooth,..." [k]: plays a clinic visit by itself and keeps one picture of every step
import sys,os,time,socket,subprocess,io
from playwright.sync_api import sync_playwright
from PIL import Image
PORT=int(os.environ.get('PORT','8141'));w,h=(1133,744) if sys.argv[2]=='L' else (744,1133);V=[a.split(':') for a in sys.argv[3].split(',')];k_=float(sys.argv[4]) if len(sys.argv)>4 else .3
s=open('game/index.html').read();k="const hot=window.claude";open('game/_look.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
CK=('chart','echo','hw','bp','bell','temp','doll','plush','shot');P=[];
plan='['+','.join(f"planOf({a},'{b}')" if b not in CK else "{lv:%s,k:LEVELS[%s].a,z:[%s,'hug']}"%(a,a,','.join(repr(x) for x in b.split('+'))) for a,b in V)+']' if not any('+' in b for _,b in V) else '['+','.join("{lv:%s,k:LEVELS[%s].a,z:[%s,'hug']}"%(a,a,','.join(repr(x) for x in b.split('+'))) for a,b in V)+']'
im=[];er=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);g=b.new_page(viewport=dict(width=w,height=h));g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto(f'http://localhost:{PORT}/_look.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);g.mouse.click(3,h-3);ev=lambda q:g.evaluate("q=>window.__ev(q)",q)
    ev("(()=>{localStorage.removeItem('zoeyq.save');SV.cur=null;tr=null;speakQ=[];done=100;PX=okPx({v:2,t:2,own:{0:[0,1]},md:[0,1,2],h:[]});SPD=2;enter('clinic',{plan:%s,nurse:-1});return 0})()"%plan)
    last='';t0=time.time();n=0
    while time.time()-t0<float(os.environ.get('MAX','150')) and ev("scene")=='clinic':
        q=ev("JSON.stringify([D.st,D.i,D.s!==undefined&&D.q?D.q:0,(D.z&&D.z.k)||'',D.k2||''])") if 0 else ev("(()=>{const w=D,a=w.plan&&w.plan[w.i],z=a&&a.z&&a.z[w.zi!==undefined?w.zi:w.j||0];return [w.st,w.i,typeof z==='string'?z:'',w.zi,w.j].join('/')})()")
        if q!=last:last=q;g.wait_for_timeout(650);im.append((q,Image.open(io.BytesIO(g.screenshot())).convert('RGB')))
        ev("(()=>{const h=hint();if(h){down(h.x,h.y,-1);if(h.path)for(let i=0;i<=8;i++){const q=h.path(i/8);move(q[0],q[1])}setTimeout(up,60)}return 0})()");g.wait_for_timeout(260)
    b.close()
c=int(os.environ.get('COLS','6'));ww,hh=int(w*k_),int(h*k_);S=Image.new('RGB',(ww*min(c,max(1,len(im))),hh*max(1,-(-len(im)//c))))
for i,(q,x) in enumerate(im):S.paste(x.resize((ww,hh),Image.LANCZOS),(i%c*ww,i//c*hh))
S.save(sys.argv[1],quality=88);print(S.size,len(im),[q for q,_ in im][:60],'errors',er[:3])
