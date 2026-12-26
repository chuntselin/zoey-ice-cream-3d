# every animal the way the game shows it, idle and happy: lookan2.py out.jpg from to [state]
from th import *
import base64
out=sys.argv[1];a,z=int(sys.argv[2]),int(sys.argv[3]);st=sys.argv[4] if len(sys.argv)>4 else '';n=z-a;cw,ch=230,290;cols=10
with sync_playwright() as p:
    t=T(p);t.g.mouse.click(4,740);t.ev("LSYNC=1")
    S=['{look:[0,0]}','{look:[0,0],happy:1}'] if not st else [st];rows=-(-n*len(S)//cols)
    t.ev("(()=>{const c=window.__sh=document.createElement('canvas');c.width=%d;c.height=%d;const x=c.getContext('2d');x.fillStyle='#f3e6d6';x.fillRect(0,0,c.width,c.height);return 0})()"%(cols*cw,rows*ch));i=0
    for lv in range(a,z):
        for s in S:
            try:t.ev("(()=>{const o=g,c=__sh.getContext('2d');g=c;T=1;c.setTransform(1,0,0,1,%d,%d);c.fillStyle='rgba(80,45,30,.15)';c.beginPath();c.ellipse(0,3,50,9,0,0,7);c.fill();try{anD(LEVELS[%d].a,%s)}finally{g=o}c.setTransform(1,0,0,1,0,0);c.fillStyle='#5a3a2c';c.font='15px sans-serif';c.textAlign='left';c.fillText('%d '+LEVELS[%d].a,%d,%d);return 0})()"%(i%cols*cw+cw//2,i//cols*ch+ch-16,lv,s,lv,lv,i%cols*cw+4,i//cols*ch+16))
            except Exception as e:print(lv,str(e)[:300])
            i+=1
    open(out,'wb').write(base64.b64decode(t.ev("__sh.toDataURL('image/jpeg',.9)").split(',')[1]));print(t.e[:3]);t.b.close()
