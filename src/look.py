# look.py out.jpg [L|P] name,name...: jumps to a scene and takes its picture; for judging the drawing, not for testing the play
import sys,os,time,socket,subprocess,io
from playwright.sync_api import sync_playwright
from PIL import Image
PORT=int(os.environ.get('PORT','8141'));out=sys.argv[1];w,h=(1133,744) if sys.argv[2]=='L' else (744,1133);W=sys.argv[3].split(',')
s=open('game/index.html').read();k="const hot=window.claude";assert k in s;open('game/_look.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):srv=subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SET="(()=>{localStorage.removeItem('zoeyq.save');SV.cur=null;tr=null;speakQ=[];done=%d;PX=okPx({v:2,t:2,own:{0:[0,1]},o:%s,md:[0,1,2],h:[]});return 0})()"
im=[];er=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);g=b.new_page(viewport=dict(width=w,height=h));g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto(f'http://localhost:{PORT}/_look.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);g.mouse.click(3,h-3);ev=lambda q:g.evaluate("q=>window.__ev(q)",q)
    if os.environ.get('JS0'):ev(os.environ['JS0'])
    for n in W:
        a=n.split(':');sc=a[0];lv=int(a[1]) if len(a)>1 and a[1] else None;t=float(a[2]) if len(a)>2 and a[2] else 1.6;gown=a[3] if len(a)>3 and a[3] else '';js=a[4] if len(a)>4 else ''
        ev(SET%(100 if lv is None else lv+1,'{...setsOf(%s)[%s]}'%tuple(gown.split('.')) if gown else 'null'));ev("enter('%s'%s)"%(sc,'' if lv is None else ','+str(lv)));g.wait_for_timeout(300)
        if js:ev(js)
        t0=ev('T');g.wait_for_function("t=>window.__ev('T')>t",arg=t0+t,timeout=60000);i=Image.open(io.BytesIO(g.screenshot())).convert('RGB');im.append(i)
    b.close()
c=int(os.environ.get('COLS','3'));k=float(os.environ.get('K','.5'));ww,hh=int(w*k),int(h*k);S=Image.new('RGB',(ww*min(c,len(im)),hh*(-(-len(im)//c))))
for i,x in enumerate(im):S.paste(x.resize((ww,hh),Image.LANCZOS),(i%c*ww,i//c*hh))
S.save(out,quality=90);print(S.size,'errors',er[:4])
