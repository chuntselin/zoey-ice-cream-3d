# from every scene the house button leads home, and nothing goes wrong on the way
import sys,time
ALL=[]
from playwright.sync_api import sync_playwright
S=[("map","0"),("walk","2"),("make","2"),("clear","{lv:2}"),("free","0"),("park","0"),("ball","undefined"),("bub","undefined"),("corn","undefined"),("rain","undefined"),("mole","undefined"),("track","undefined"),("worm","undefined"),("toss","undefined"),("toss","22"),("juice","undefined"),("juice","22"),("paint","undefined"),("block","undefined"),("tune","undefined"),("race","undefined"),("race","{car:'berry',is:[2,3,4]}"),("rain","12"),("mole","12"),("track","17"),("worm","17"),("bub","2"),("corn","4"),("party","{isl:1}"),("gala","{isl:0}"),("gem","1"),("bridge","0"),("bridge","1"),("bridge","2"),("slide","undefined"),("slide","2"),("caro","undefined"),("caro","4"),("sleep","undefined"),("gather","10"),("tale","0"),("dress","0"),("closet","0"),("card","0")]
with sync_playwright() as p:
    b=p.chromium.launch();e=[];files=[]
    for n,w,h in(("L",1133,744),("P",744,1133)):
        g=b.new_page(viewport={"width":w,"height":h});g.on("pageerror",lambda x:e.append(str(x)+str(x.stack)[:200]));g.goto("http://localhost:"+__import__('os').environ.get('PORT','8123')+"/index.html");time.sleep(2);G=lambda q:g.evaluate("window.__g."+q);bad=[]
        for i,(s,a) in enumerate(S):
            G(f"enter('{s}',{a})");time.sleep(.7)
            if n=='L':g.screenshot(path=f"shots/h{i}.png");files.append(f"shots/h{i}.png")
            t=time.time();B=[]
            while not B and time.time()-t<12:B=[b for b in G('btns()') if b[0]=='home'];B or time.sleep(.2)
            if not B:bad.append((s,a,'no button'));continue
            x,y=B[0][1:3];g.mouse.click(x,y);t=time.time()
            while G("s.scene")!='home' and time.time()-t<12:time.sleep(.2)      # the curtain waits for the pictures
            if G("s.scene")!='home':bad.append((s,a,G("s.scene")))
            time.sleep(1)
        print(n,'home button failed in:',bad);ALL+=bad
    print(e[:2]);open('files.txt','w').write(' '.join(files))
print('PASS' if not ALL and not e else 'FAIL');sys.exit(1 if ALL or e else 0)
