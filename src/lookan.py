# lookan.py out.jpg [from to] [opts]: a sheet of all animals
import sys,os,time,socket,subprocess
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get('PORT','8141'));a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,100);o=sys.argv[4] if len(sys.argv)>4 else '{}'
s=open('game/index.html').read();k="const hot=window.claude";open('game/_look.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    B=p.chromium.launch();g=B.new_page(viewport=dict(width=900,height=600));g.goto(f'http://localhost:{PORT}/_look.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q)
    n=b-a;c=int(os.environ.get('COLS','10'));z=float(os.environ.get('Z','.72'));w,h=int(190*z),int(280*z);R=-(-n//c)
    d=ev("(()=>{const c=document.createElement('canvas');c.width=%d;c.height=%d;const o=g;g=c.getContext('2d');g.fillStyle='#cfe3ea';g.fillRect(0,0,c.width,c.height);for(let i=%d;i<%d;i++){const j=i-%d,x=(j%%%d+.5)*%d,y=(Math.floor(j/%d)+1)*%d-14;animal(LEVELS[i].a,x,y,%f,{look:[0,0],blink:0,...%s});g.fillStyle='#444';g.font='11px sans-serif';g.textAlign='center';g.fillText(i+' '+LEVELS[i].a,x,y+12)}g=o;return c.toDataURL('image/jpeg',.9)})()"%(w*c,h*R,a,b,a,c,w,c,h,z,o))
    import base64;open(sys.argv[1],'wb').write(base64.b64decode(d.split(',')[1]));B.close()
