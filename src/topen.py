# the opening: the curtain is closed, the first touch opens it, the song starts and she is still on the home page. the browser here follows the rule of the iPad: sound may only be started while a finger
# is being lifted (pointerup, touchend, click), never while it is pressed and never by itself.   topen.py [L|P|LP]
import json,os,socket,subprocess,sys,time
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get('PORT','8123'));which=sys.argv[1] if len(sys.argv)>1 else 'LP';bad=[];k="const hot=window.claude";s=open('game/index.html').read();assert k in s;open('game/_to.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
with socket.socket() as q:
    if q.connect_ex(('localhost',PORT)):subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
IPAD="""(()=>{const A=window.AudioContext;let ok=0;for(const n of['pointerup','touchend','click','keydown'])addEventListener(n,()=>{ok=1;setTimeout(()=>ok=0,0)},{capture:true});
 window.__tries=[];window.AudioContext=class extends A{constructor(...a){super(...a);this.__ok=ok;if(!ok)super.suspend()}resume(){window.__tries.push(ok);if(!ok&&!this.__ok)return Promise.reject(new DOMException('not in a gesture','NotAllowedError'));this.__ok=1;return super.resume()}}})()"""
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    for o,w,h in(('L',1133,724),('P',744,1113)):
        if o not in which:continue
        def page(init=IPAD,block=None,wait=True):
            c=b.new_context(viewport=dict(width=w,height=h),has_touch=True);g=c.new_page();E=[];g.on('pageerror',lambda x:E.append(str(x)[:240]));g.add_init_script(init)
            if block:g.route(block,lambda r:r.abort())
            g.goto(f'http://localhost:{PORT}/_to.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=90000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q);ev("(()=>{done=60;return 0})()")
            if wait:
                for _ in range(120):
                    if ev("OPN&&OPN.t>1&&allPic(OPP)&&worldReady('home')&&!!(MBUF.song&&MBUF.song.length||%d)"%(1 if block else 0)):break
                    g.wait_for_timeout(100)
            return c,g,ev,E,c.new_cdp_session(g)
        def tp(cd,k,*P):cd.send('Input.dispatchTouchEvent',dict(type=k,touchPoints=[dict(x=x,y=y,id=i+1) for i,(x,y) in enumerate(P)]))
        def ok(n,v,d=''):
            print(' ','ok ' if v else 'NO ',o,n,'' if v else d,flush=True)
            if not v:bad.append(o+' '+n)
        ST="JSON.stringify([scene,!!OPN,ac?ac.state:'none',bandN,+songT().toFixed(2),!!tr])"
        def after(g,ev,ms=2300):g.wait_for_timeout(ms);return json.loads(ev(ST))
        def good(v,lo=1.2,hi=3.2):return v[0]=='home' and not v[1] and v[2]=='running' and v[3]=='song' and lo<v[4]<hi and not v[5]
        # closed at first, silent, and nothing behind it can be pressed
        c,g,ev,E,cd=page();ok('the curtain is closed when the game opens',ev("!!OPN&&OPN.st==='wait'"));x,y=ev("homeSpots()[2].slice(0,2)")
        tp(cd,'touchStart',(x,y));g.wait_for_timeout(500);ok('pressing alone does not start it',ev("OPN.st")=='wait' and ev("!ac||ac.state!=='running'"));tp(cd,'touchEnd');v=after(g,ev);ok('one touch, even right on the park: curtain up, song from its beginning, still at home',good(v),v)
        ok('sound was switched on while the finger was lifted',ev("window.__tries.includes(1)||ac.__ok===1"),ev("JSON.stringify(window.__tries)"));tp(cd,'touchStart',(x,y));time.sleep(.1);tp(cd,'touchEnd');g.wait_for_timeout(2600);ok('the next touch opens the park',ev("scene")=='park',ev(ST));ok('no errors',not E,E[:2]);c.close()
        # how a small child touches
        for n,f in(('a press of two seconds',lambda cd:(tp(cd,'touchStart',(w/2,h*.6)),time.sleep(2.2),tp(cd,'touchEnd'))),
                   ('a wobbling finger',lambda cd:(tp(cd,'touchStart',(w/2,h*.6)),[(tp(cd,'touchMove',(w/2+(-1)**(i//3)*9,h*.6+i%4*4)),time.sleep(.03)) for i in range(16)],tp(cd,'touchEnd'))),
                   ('a finger that slides far',lambda cd:(tp(cd,'touchStart',(w*.3,h*.6)),[(tp(cd,'touchMove',(w*(.3+i*.03),h*.6)),time.sleep(.02)) for i in range(12)],tp(cd,'touchEnd'))),
                   ('five quick taps',lambda cd:[(tp(cd,'touchStart',(w*(.3+i*.1),h*.55)),time.sleep(.04),tp(cd,'touchEnd'),time.sleep(.07)) for i in range(5)]),
                   ('a palm resting on the glass',lambda cd:(tp(cd,'touchStart',(w-20,h-20)),time.sleep(.3),tp(cd,'touchStart',(w-20,h-20),(w*.5,h*.6)),time.sleep(.1),tp(cd,'touchEnd',(w-20,h-20)),time.sleep(.2)))):
            c,g,ev,E,cd=page();f(cd);v=after(g,ev,1900);ok(n,good(v,.9,4),v);c.close()
        # it must never lock her out: no song file, no sound at all, pictures still on their way
        c,g,ev,E,cd=page(block='**/m_song*');tp(cd,'touchStart',(w/2,h*.6));time.sleep(.1);tp(cd,'touchEnd');v=after(g,ev);ok('the song cannot be loaded: it opens anyway',v[0]=='home' and not v[1],v);c.close()
        c,g,ev,E,cd=page("delete window.AudioContext;delete window.webkitAudioContext");tp(cd,'touchStart',(w/2,h*.6));time.sleep(.1);tp(cd,'touchEnd');v=after(g,ev,2600);ok('no sound at all: one touch is enough',v[0]=='home' and not v[1],v);ok('  and no errors',not E,E[:2]);c.close()
        c,g,ev,E,cd=page("(()=>{const A=window.AudioContext;window.AudioContext=class extends A{constructor(...a){super(...a);super.suspend()}resume(){return Promise.reject(new Error('never'))}}})()")
        for i in range(2):tp(cd,'touchStart',(w/2,h*.6));time.sleep(.1);tp(cd,'touchEnd');g.wait_for_timeout(900)
        v=after(g,ev,1500);ok('sound refuses to start: the second touch opens it',v[0]=='home' and not v[1],v);c.close()
        c,g,ev,E,cd=page(block='**/p_crt*',wait=False);g.wait_for_timeout(1200);tp(cd,'touchStart',(w/2,h*.6));time.sleep(.1);tp(cd,'touchEnd');v=after(g,ev,2600);ok('the pictures of the curtain are missing: it opens anyway',v[0]=='home' and not v[1],v);ok('  and no errors',not [e for e in E if 'fetch' not in e.lower()],E[:2]);c.close()
        # back from another app: the sound comes back by itself, or the curtain closes once more
        c,g,ev,E,cd=page();tp(cd,'touchStart',(w/2,h*.6));time.sleep(.1);tp(cd,'touchEnd');after(g,ev,2000)
        HID="(()=>{Object.defineProperty(document,'hidden',{value:%s,configurable:true});document.dispatchEvent(new Event('visibilitychange'));return 0})()"
        ev(HID%'true');g.wait_for_timeout(500);ev(HID%'false');g.wait_for_timeout(1500);v=json.loads(ev(ST));ok('back from another app: the sound goes on, no curtain',not v[1] and v[2]=='running',v)
        ev(HID%'true');g.wait_for_timeout(500);ev("(()=>{const r=ac.resume.bind(ac);ac.resume=()=>window.__let?r():Promise.reject(new Error('interrupted'));return 0})()");ev(HID%'false');g.wait_for_timeout(1500);ok('the sound stays off: the curtain closes again',ev("!!OPN&&OPN.st==='wait'"),ev(ST))
        ev("(()=>{window.__let=1;return 0})()");tp(cd,'touchStart',(w/2,h*.6));time.sleep(.1);tp(cd,'touchEnd');v=after(g,ev,2000);ok('  and one touch opens it with sound',v[0]=='home' and not v[1] and v[2]=='running' and v[3]=='song',v);ok('  no errors',not E,E[:2]);c.close()
    b.close()
os.remove('game/_to.html');print('PASS' if not bad else 'FAIL '+str(bad));sys.exit(1 if bad else 0)
