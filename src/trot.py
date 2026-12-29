# the tablet is turned in the middle of a scene: every scene must go on and end, and the finger must point at something on the screen.   trot.py [LP|PL] [gather|play|old|all|name of a scene] ; pictures right after turning -> /tmp/trot_*.jpg
import io,json,os,random,socket,subprocess,sys,time
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
PORT=int(os.environ.get('PORT','8123'));way=sys.argv[1] if len(sys.argv)>1 else 'LP';what=sys.argv[2] if len(sys.argv)>2 else 'all';bad=[];random.seed(4)
s=open('game/index.html').read();k="const hot=window.claude";assert k in s;open('game/_tr.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
Z={'L':(1133,724),'P':(744,1113)};A,B=Z[way[0]],Z[way[1]]
L=[];one='' if what in('gather','play','old','all') else what;what='all' if one else what      # or the name of one scene
if what in('gather','all'):L+=[(f'gather {lv}',f"enter('gather',{lv})","window.GO.length>0",90) for lv in range(0,100,5)]
if what in('play','all'):L+=[('slide',"enter('slide')","D.n>=5",80),('caro',"enter('caro')","D.lap>=2",80),('rain',"enter('rain')","!!D.out||D.rd>=1",150),('mole',"enter('mole')","!!D.out||D.rd>=1",120),('track',"enter('track')","!!D.out||D.rd>=1",150),('worm',"enter('worm')","!!D.out||D.rd>=1",120),('toss',"enter('toss')","!!D.out||D.rd>=1",150),('juice',"enter('juice')","!!D.out||D.rd>=1",150),('block',"enter('block')","D.n>=9",120),('tune',"enter('tune')","D.t>16&&D.all>12",120),('race',"enter('race',{car:'cone',rd:1,is:[4,5,6]})","D.st==='fin'",120),('race pick',"enter('race')","window.GO.length>0",60),*[('paint '+k,"enter('paint','%s')"%k,"D.st==='live'",60) for k in('dress','fly','car','paper')],('boat',"enter('bridge',1)","window.GO.length>0",50),('train',"enter('bridge',2)","window.GO.length>0",50),('rainbow',"enter('bridge',0)","window.GO.length>0",50),('sleep',"enter('sleep')","D.st==='night'",90)]
if what in('old','all'):L+=[(f'walk {lv}',f"enter('walk',{lv})","window.GO.length>0",90) for lv in(1,16,33,57)]+[(f'make {lv}',f"enter('make',{lv})","window.GO.length>0||D.win>0",150) for lv in(1,7,13,22,41,66,88)]+[('corn',"enter('corn')","T-window.T0>16",30),('bub',"enter('bub')","T-window.T0>16",30),('ball',"enter('ball')","T-window.T0>16",30),('gala',"enter('gala',0)","window.GO.length>0",120),('dress',"enter('dress',0)","window.GO.length>0",60),('clinic',"enter('clinic',{plan:[planOf(1,'runny')],nurse:-1})","window.GO.length>0",120),('clinic 2',"enter('clinic',{plan:[planOf(3,'tooth')],nurse:-1})","window.GO.length>0",120)]
if one:L=[x for x in L if one in(x[0],x[0].split()[0])];what=one
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);g=b.new_context(viewport=dict(width=A[0],height=A[1])).new_page();E=[];g.on('pageerror',lambda x:E.append(str(x)[:300]));g.goto(f'http://localhost:{PORT}/_tr.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);g.mouse.click(3,A[1]-3);ev=lambda q:g.evaluate("q=>window.__ev(q)",q);P=[]
    ev("(()=>{done=100;PX.h=[...Array(100).keys()];window.GO=[];const g0=go;go=(s,a)=>{window.GO.push([s,a])};return 0})()")
    def tap(w,h):
        q=json.loads(ev("(()=>{const h=hint();return JSON.stringify(h&&h.x!==undefined?[h.x,h.y]:null)})()"))
        if q and not(-2<=q[0]<=w+2 and -2<=q[1]<=h+2):return q
        x,y=q or (w*random.uniform(.3,.7),h*random.uniform(.4,.7));x=min(w-4,max(4,x+random.uniform(-9,9)));y=min(h-4,max(4,y+random.uniform(-9,9)));g.mouse.move(x,y);g.mouse.down();g.wait_for_timeout(30);g.mouse.up();return None
    for n,start,end,lim in L:
        g.set_viewport_size(dict(width=A[0],height=A[1]));g.wait_for_timeout(200);ev("(()=>{tr=null;speakQ=[];SV.cur=null;window.GO=[];for(const k in taught)delete taught[k];%s;SPD=1;window.T0=T;return 0})()"%start)
        try:g.wait_for_function("window.__ev(\"(()=>{const s=scene;return worldReady(s,%s)})()\")"%(start.split(',',1)[1][:-1].replace('"','') if ',' in start and '{' not in start else 'undefined'),timeout=8000)
        except Exception:pass
        ev("(()=>{SPD=5;return 0})()");t0=ev("T");off=None;half=2.6 if 'gather' in n else 6 if 'make' not in n and 'gala' not in n and 'clinic' not in n else 14
        while ev("T")-t0<half and not ev(end) and not E:off=off or tap(*A);g.wait_for_timeout(70)
        early=ev(end);ev("(()=>{SPD=1;return 0})()");g.set_viewport_size(dict(width=B[0],height=B[1]));g.wait_for_timeout(420);im=Image.open(io.BytesIO(g.screenshot())).convert('RGB');im.thumbnail((340,340));ImageDraw.Draw(im).text((6,4),n,fill='red');P.append(im)
        ev("(()=>{SPD=5;return 0})()");t1=ev("T");off2=None;c=0
        while ev("T")-t1<lim and not ev(end) and not E:
            q=tap(*B);c=c+1 if q else 0;off2=q if c>12 else off2;g.wait_for_timeout(70)
        t=ev("T")-t1;v=ev(end) and not E and not off2
        if not v:bad.append(n)
        print(' ','ok ' if v else 'NO ',way,n,'done before turning' if early else f'{t:.0f} s after turning','' if not off2 else f'finger off the screen {off2}',E[:1] if E else '',flush=True)
        if E:E.clear()
    b.close()
c=6 if B[0]<B[1] else 5;w=max(i.width for i in P);h=max(i.height for i in P);S=Image.new('RGB',(c*w,-(-len(P)//c)*h),'#888');[S.paste(i,(j%c*w,j//c*h)) for j,i in enumerate(P)];S.save(f'/tmp/trot_{way}_{what}.jpg',quality=85)
os.remove('game/_tr.html');print('PASS' if not bad else 'FAIL '+str(bad));sys.exit(1 if bad else 0)
