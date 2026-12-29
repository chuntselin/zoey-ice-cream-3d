# tcost.py: drawing time of one frame, this version against the frozen v113, scene by scene (software drawing: only the ratio counts)
import sys,os,time,subprocess,json
from playwright.sync_api import sync_playwright
A='game';B='/tmp/old_game'
if not os.path.exists(B+'/index.html'):os.makedirs(B,exist_ok=True);subprocess.run(f"cd /home/claude/zoey-ice-cream && git archive HEAD docs | tar -x -C /tmp && rm -rf {B} && mv /tmp/docs {B}",shell=True,check=True)
k="const hot=window.claude";R={}
for n,d,port in(('new',A,8151),('old',B,8152)):
    s=open(d+'/index.html').read();assert k in s;open(d+'/_c.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1));srv=subprocess.Popen([sys.executable,'-m','http.server',str(port),'-d',d],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);g=b.new_page(viewport=dict(width=1133,height=744),device_scale_factor=2);g.goto(f'http://localhost:{port}/_c.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);g.mouse.click(3,740);ev=lambda q:g.evaluate("q=>window.__ev(q)",q);R[n]={}
        for sc in("enter('home')","enter('walk',1)","enter('walk',0)","enter('make',1)","enter('make',23)","enter('gala',0)","enter('party',99)","enter('map',12)","enter('dress',0)","enter('bridge',2)","enter('race',{car:'mine',is:[0,1,2]})"):
            if n=='old' and 'race' in sc:R[n][sc]=['-','-'];continue      # the first game has no race
            ev("(()=>{SV.cur=null;tr=null;speakQ=[];done=100;%s;return 0})()"%sc);g.wait_for_timeout(1500);R[n][sc]=ev("(()=>{const q=main,rd=()=>q.getImageData(0,0,1,1).data[0];const f=typeof frame1==='function'?frame1:frame;let t=performance.now(),j=0;rd();const t0=performance.now();for(let i=0;i<14;i++){const a=performance.now();f(a);j+=performance.now()-a}rd();const e=(performance.now()-t0)/14;return [+(j/14).toFixed(1),+e.toFixed(1)]})()")
        b.close()
    srv.terminate()
print('scene  js ms new/old   with drawing new/old')
for q in R['new']:print(q.ljust(20),R['new'][q],R['old'].get(q))
