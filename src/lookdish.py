# lookdish.py out.jpg [from to]: a sheet of the finished desserts
import sys,os,time,socket,subprocess,base64
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get('PORT','8142'));a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,100)
s=open('game/index.html').read();k="const hot=window.claude";open('game/_look.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    B=p.chromium.launch();g=B.new_page(viewport=dict(width=900,height=600));g.goto(f'http://localhost:{PORT}/_look.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q)
    ev("Object.keys(PICL.p).filter(k=>/^(fr_|wf_|scp|dsh_)/.test(k)).forEach(picOn);0");g.wait_for_timeout(3000)      # the pictures first
    n=b-a;c=int(os.environ.get('COLS','10'));w=int(os.environ.get('CW','136'));h=int(w*1.35);R=-(-n//c)
    d=ev("(()=>{const c=document.createElement('canvas');c.width=%d;c.height=%d;const o=g;g=c.getContext('2d');g.fillStyle='#d5e8ec';g.fillRect(0,0,c.width,c.height);for(let i=%d;i<%d;i++){const j=i-%d,x=(j%%%d+.5)*%d,y=(Math.floor(j/%d)+.47)*%d;drawPop(goal(i),x,y,%f,0);g.setTransform(1,0,0,1,0,0);g.fillStyle='#555';g.font='11px sans-serif';g.textAlign='center';g.fillText(i,x-%d*.42,y-%d*.42)}g=o;return c.toDataURL('image/jpeg',.92)})()"%(w*c,h*R,a,b,a,c,w,c,h,w/310,w,h));open(sys.argv[1],'wb').write(base64.b64decode(d.split(',')[1]));B.close()
