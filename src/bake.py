# light pictures for the drawn figures: every animal in four poses (pics/a_<name>.webp) and all small things together (pics/a__.webp), with a table (pics/lits.json).
# python3 bake.py [name,name]  after build.py; needs playwright and pillow
import sys,os,io,json,base64,time,socket,subprocess
from playwright.sync_api import sync_playwright
from PIL import Image
PORT=8143;only=sys.argv[1].split(',') if len(sys.argv)>1 else None;s=open('game/index.html').read();k="const hot=window.claude";open('game/_bake.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1));srv=subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
F='pics/lits.json';J=json.load(open(F)) if os.path.exists(F) else dict(a={},m={})
def pic(u):return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
try:
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport=dict(width=1133,height=744));er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]));g.goto(f'http://localhost:{PORT}/_bake.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q)
        ev("(()=>{for(const k in LPK.a)delete LPK.a[k];for(const k in LPK.m)delete LPK.m[k];for(const k in LM)delete LM[k];LC.clear();LSYNC=1;window.__cap=(k)=>{const m=LM[k];return m&&!m.none?[m.box,m.w,m.h,m.c.toDataURL('image/png')]:null};return 0})()")
        A=ev("Object.keys(AN0)")
        for a in A if only is None else [q for q in only if q in A]:
            ev("(()=>{const o=g,c=mkc(8,8),T0=T;g=c.getContext('2d');for(const[q,t]of[[{},.35],[{ask:1},.35],[{happy:1},.05],[{happy:1},.2]]){T=t;AN[%r](q)}T=T0;g=o;return 0})()"%a)
            R=[ev(f"__cap('an:{a}:{q}')") for q in('i','a','h0','h1')]
            if any(r is None for r in R):print('no light',a);continue
            H=max(r[2] for r in R);W=sum(r[0][2]*2 for r in R);O=Image.new('RGB',(W,H*2),'white');O.paste('black',(0,H,W,H*2));x=0
            for bx,w,h,u in R:
                i=pic(u);L=i.crop((0,0,w,h));G=i.crop((0,h,w,h*2));O.paste(L,(x,0));O.paste(G,(x,H));x+=bx[2]*2
            O.save(f'pics/a_{a}.webp',quality=80,method=6);J['a'][a]=[r[0] for r in R];ev(f"(()=>{{for(const p of['i','a','h0','h1'])delete LM['an:{a}:'+p];LC.clear();return 0}})()")
        if only is None or '*' in only:
            ev(r"""(()=>{const o=g,c=mkc(8,8);g=c.getContext('2d');const go=f=>{try{f()}catch(e){}};
             for(const f of Object.keys(FL)){go(()=>jug(f));go(()=>sauceB(f));go(()=>tub(f));go(()=>ball(f))}for(const k in TOP)go(()=>shaker(k));for(const k of[...new Set([...Object.keys(EXF),'berry','mango','blue','honey','milk','sesame','caramel','cheese','grape','peach','kiwi','coco','nut','pist','lemon','choco','matcha'])])go(()=>fruit(k));
             for(let i=0;i<35;i++){go(()=>balloon(0,0,1,i,true));go(()=>balloon(0,0,1,i,false))}for(let i=0;i<5;i++)go(()=>lit('hrt'+i,()=>heart(8,['#ff7f86','#fff6e6','#ff7fa8','#7f97ea','#ffc94a'][i])));for(let i=0;i<3;i++)go(()=>lit('bh'+i,()=>heart(13,PLC2[i])));
             for(const k of['plain','caramel','berry'])go(()=>cornBox(0,0,1,k));g=o;return 0})()""")
            for sc,lv in(('home',''),('walk',0),('make',0),('make',5),('corn',''),('map',''),('gala',0),('clinic',''),('garden',''),('closet',''),('party',99),('free',''),('park','')):
                ev("(()=>{done=100;PX=okPx({v:2,t:2,own:{0:[0,1]},md:[0,1,2],h:LEVELS.map((l,i)=>i)});enter('%s'%s);return 0})()"%(sc,'' if lv=='' else ','+str(lv)));g.wait_for_timeout(2600)
            for w,h in((744,1133),(1366,1024),(844,390),(390,844)):
                g.set_viewport_size(dict(width=w,height=h));g.wait_for_timeout(300);ev("(()=>{enter('make',0);return 0})()");g.wait_for_timeout(1500);ev("(()=>{enter('home');return 0})()");g.wait_for_timeout(900)
            K=[k for k in ev("Object.keys(LM)") if k[:3] not in('an:','de:')];P=[]
            for k in K:
                r=ev("__cap(%s)"%json.dumps(k))
                if r:P.append((k,r))
            P.sort(key=lambda q:-q[1][2]);W=2048;x=y=h=0;POS={}
            for k,(bx,w,hh,u) in P:
                if x+w>W:x=0;y+=h;h=0
                POS[k]=(x,y);x+=w;h=max(h,hh)
            H=y+h;O=Image.new('RGB',(W,H*2),'white');O.paste('black',(0,H,W,H*2));J['m']={}
            for k,(bx,w,hh,u) in P:
                i=pic(u);X,Y=POS[k];O.paste(i.crop((0,0,w,hh)),(X,Y));O.paste(i.crop((0,hh,w,hh*2)),(X,Y+H));J['m'][k]=[X,Y,w,hh,*bx]
            J['H']=H;O.save('pics/a__.webp',quality=82,method=6);print('small things',len(P),O.size,os.path.getsize('pics/a__.webp')//1024,'KB')
        b.close();print('errors',er[:3])
finally:srv.kill();os.path.exists('game/_bake.html') and os.remove('game/_bake.html')
json.dump(J,open(F,'w'),separators=(',',':'));import glob;print(len(J['a']),'animals',round(sum(os.path.getsize(f) for f in glob.glob('pics/a_*.webp'))/1e6,2),'MB')
