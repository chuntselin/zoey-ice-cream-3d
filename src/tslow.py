# a small child presses long and wobbles a little: every level must still go on. each press lasts .75 s of game time, near the hint, and never travels to the dish.
# usage: tslow.py [L|P] [from] [to]
from th import *
import random
ori=sys.argv[1] if len(sys.argv)>1 else 'L';a=int(sys.argv[2]) if len(sys.argv)>2 else 0;z=int(sys.argv[3]) if len(sys.argv)>3 else 100;w,h=(1133,744) if ori=='L' else (744,1133);SP=3;random.seed(3);bad=[]
with sync_playwright() as p:
    t=T(p,w,h);m=t.g.mouse;m.click(4,h-3);t.ev(f"SPD={SP}");slow={}
    for lv in range(a,z):
        t.ev("(()=>{done=%d;const b=%d;PX=okPx({v:2,t:2,own:{},run:{[b]:{w:%d,f:[0,1,2,3,4].map(i=>i<%d?1:0),c:[0,0,0,0,0]}},lr:b});enter('walk',%d);return 0})()"%(lv,lv//5,lv%3,lv%5,lv));T0=t1=t.ev("T");last=None;R=time.time()
        while not t.e:
            s=t.ev("(()=>{const h=hint(),m=D;return [scene,m.st||'',m.i===undefined?'':m.i,m.L?(cur()||[])[0]:'',!!m.pk,!!m.sv,T,h&&h.x?[h.x,h.y]:null]})()");k=tuple(s[:6])
            if s[0]=='clear':break
            if k!=last:
                if last and last[3]:q=s[6]-t1;slow[last[3]]=max(slow.get(last[3],0),round(q))
                last=k;t1=s[6]
            if s[6]-t1>45 or time.time()-R>120:bad.append((lv,k));print('  STUCK',lv,k,flush=True);t.shot(f'slow{ori}{lv}');break
            x,y=s[7] or (w*random.uniform(.35,.7),h*random.uniform(.4,.7));x+=random.uniform(-14,14);y+=random.uniform(-14,14);m.move(x,y);m.down()
            for j in range(3):time.sleep(.25/SP);m.move(x+random.uniform(-7,7),y+random.uniform(-7,7))
            m.up();time.sleep(.35/SP)
        if t.e:bad.append((lv,t.e[:2]));break
    print('longest time in one step (game seconds):',sorted(((v,k) for k,v in slow.items()),reverse=True)[:12]);print('PASS' if not bad else 'FAIL',ori,f'{a}-{z-1}',bad);t.b.close();sys.exit(bool(bad))
