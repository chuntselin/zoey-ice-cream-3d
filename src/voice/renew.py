"""讀音改過的句子整句重錄。先改 ../twg2p.py，再跑這個。

python3 renew.py 句子.json 次數 [第幾份/共幾份] [--keep] [--focus 切覺]
    句子是遊戲裡寫的原句。平常舊的錄音念錯了，不拿來比也不留；--keep 是現在這一份念對了，只是想再錄好一點，跟新的一起比。
    --focus 這幾個字的聲調特別看：第一聲要平、第二聲要往上、第四聲要往下。每一句要看的字不一樣時，句子.json 寫成 [[原句, 字], …]
python3 renew.py 句子.json --drop     # 把這些句子從 data/voice-zh.js 拿掉，rec_tw.py pack 才會換成新的
分數跟 retake.py 一樣，另外看第一聲有沒有往下掉（「切」往下掉就會變成「竊」）。
"""
import os,sys,json,hashlib,shutil,subprocess,time
H=os.path.dirname(os.path.abspath(__file__));V=sys.argv[1:];KEEP='--keep' in V;FOC=V[V.index('--focus')+1] if '--focus' in V else '';a=[x for i,x in enumerate(V) if not x.startswith('--') and not(i and V[i-1]=='--focus')];W=[x if isinstance(x,list) else [x,FOC] for x in json.load(open(a[0]))]
if '--drop' in V:
    p=H+'/../data/voice-zh.js';s=open(p,encoding='utf-8').read();h,b=s.split('window.VZH=');Q=json.loads(b.rstrip().rstrip(';'));n=len(Q);[Q.pop(t,None) for t,_ in W];open(p,'w',encoding='utf-8').write(h+'window.VZH='+json.dumps(Q,indent=0,ensure_ascii=False)+';\n');print('dropped',n-len(Q));sys.exit()
N=int(a[1]);i,m=map(int,(a[2] if len(a)>2 else '0/1').split('/'));W=W[i::m];sys.path.insert(0,H)
import numpy as np,soundfile as sf,ear;os.chdir(ear.SRC);sys.argv=['x']
from zv import *;from spk import spk;from asrm import hear,score
M=subprocess.Popen([os.environ.get('MOS_PYTHON','python3'),H+'/mos.py'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True);M.stdout.readline()
def mos(p):M.stdin.write(p+'\n');M.stdin.flush();return float(M.stdout.readline())
def tones(S1):
    B=[]
    for r in S1:
        x=r['x'];fall=max(x[:2])-x[2];rise=x[2]-min(x[:2]);t=r['t'];z=0
        if r['c'] in FOC and r['c'] not in '一不':z={1:max(0,fall-2.5)/2+max(0,rise-2.5)/2+max(0,-1.5-min(x))/2,2:max(0,1-rise)/1.5,3:max(0,rise-1.5)/2,4:max(0,1.8-fall)/1.5}.get(t,0)
        elif t==1 and r['nx'] and 3.5<fall<=6:z=(fall-3.5)/2
        if z>.05:B.append((r['c'],'tone %.1f'%z,z))
    return B
REF,RO=sf.read('tts/ref_tw.wav');RT='哇！好漂亮喔！我們一起來玩吧！';D='tts/zv/m/sherpa-onnx-zipvoice-distill-fp32-zh-en-emilia'
Z_=Z([spk(t) for t,_ in W]+[RT],D,'encoder.onnx','decoder.onnx',guid=1.);os.makedirs('tts/tw_old',exist_ok=True);t0=time.time()
for n,(t,FOC) in enumerate(W):
    s=spk(t);R=[];k=None;f=ear.fn(t)
    def judge(p,y,o,kk):
        B=[(c[0],c[2],c[3]) for c in ear.faults(kk)]+tones(ear.syl(kk));q=score(s,hear(y,o));m_=mos(p);R.append((min(q,.95)*4+m_*.9-1.1*min(3,sum(b[2] for b in B)),p,round(q,2),round(m_,2),[b[0]+' '+b[1] for b in B]))
    if os.path.exists(f):
        old='tts/tw_old/%s_%d.wav'%(os.path.basename(f)[:-4],time.time());shutil.copy(f,old)
        if KEEP:k=ear.get(t);y,o=sf.read(f);judge(os.path.abspath(old),y,o,k)
    for j in range(N):
        y,o=Z_.say(s,RT,REF,RO,(.92,.88,.95,.90,.96,.93,.97,.86)[j%8],6);p=os.path.abspath('tts/work/new_%s_%d.wav'%(hashlib.md5(s.encode()).hexdigest()[:10],j));sf.write(p,y,o,subtype='FLOAT')
        if k is None:shutil.copy(p,f);k=ear.get(t);kk=k                       # the first take shows where each syllable is
        else:kk=ear.place(k,y,o)
        judge(p,y,o,kk);b=max(R)
        if j>=3 and b[2]>=.93 and not b[4] and b[3]>=3.2:break
    b=max(R);kept=KEEP and b is R[0]
    if not kept:shutil.copy(b[1],f)
    for r in R:
        if '/tts/work/' in r[1]:os.remove(r[1])
    print(n+1,'/',len(W),'%.0fs'%(time.time()-t0),s,'|',len(R),'takes',('舊 %.2f %s '%(R[0][3],R[0][4]) if KEEP else '')+('留舊的' if kept else '| 新'),b[3],'辨識',b[2],b[4],flush=True)
M.stdin.close()
