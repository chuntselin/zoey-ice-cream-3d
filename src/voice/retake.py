"""把聲調怪、或聽起來不自然的句子重錄，留下最好的一次，直接換掉 ../tts/tw/ 裡的錄音（舊的搬到 ../tts/tw_old/）。

python3 retake.py                 # 自動找：聲調不對，或分數低於 2.25
python3 retake.py 句子.json 次數   # 只錄這些（遊戲裡寫的原句，不是 spk.py 改過的）
分數 = 辨識對不對 ×4 + 自然度 ×0.9 − 聲調的錯 ×1.1。「好好吃」另外看：第一個好不拖長、第二個好壓低、直接接吃。
"""
import os,sys,json,hashlib,shutil,subprocess,time;A=[os.path.abspath(sys.argv[1]),sys.argv[2]] if len(sys.argv)>2 else None;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import numpy as np,soundfile as sf,ear;os.chdir(ear.SRC);sys.argv=['x']
from zv import *;from spk import spk;from asrm import hear,score
M=subprocess.Popen([os.environ.get('MOS_PYTHON','python3'),H+'/mos.py'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True);M.stdout.readline()
def mos(p):M.stdin.write(p+'\n');M.stdin.flush();return float(M.stdout.readline())
def haohao(R):      # 好好吃、好好喝：第一個好往上或平、不拖長，第二個好壓低，直接接吃
    z=0
    for i in range(len(R)-2):
        a,b,e=R[i:i+3]
        if a['c']==b['c']=='好' and e['c'] in '吃喝':z+=max(0,a['ms']-300)/90+max(0,110-a['ms'])/25+max(0,b['ms']-260)/80+ear.lowhigh(R,i)*.8+(b['pau']+e['pau'])/25
    return z
if A:W,N=json.load(open(A[0])),int(A[1])
else:
    W=[t for t in json.load(open('lines.json')) if os.path.exists(ear.fn(t)) and (sum(f[3] for f in ear.faults(ear.get(t)))>.5 or haohao(ear.syl(ear.get(t)))>.8 or mos(ear.fn(t))<2.25)];N=7
print('重錄',len(W),'句',flush=True)
REF,RO=sf.read('tts/ref_tw.wav');RT='哇！好漂亮喔！我們一起來玩吧！';D='tts/zv/m/sherpa-onnx-zipvoice-distill-fp32-zh-en-emilia'
Z_=Z([spk(t) for t in W]+[RT],D,'encoder.onnx','decoder.onnx',guid=1.);os.makedirs('tts/work',exist_ok=True);os.makedirs('tts/tw_old',exist_ok=True);t0=time.time()
for n,t in enumerate(W):
    s=spk(t);k=ear.get(t);R=[]
    def judge(p):
        y,o=sf.read(p);kk=ear.place(k,y,o);F=ear.faults(kk);h=haohao(ear.syl(kk));F=[f for f in F if not('好好' in s and f[0] in('好','好好'))];q=score(s,hear(y,o));m=mos(p);R.append((min(q,.95)*4+m*.9-1.1*min(3,sum(f[3] for f in F))-h,p,round(q,2),round(m,2),[f[0]+' '+f[2] for f in F]+(['好好 %.1f'%h] if h>.6 else [])));return R[-1]
    old=judge(ear.fn(t))
    for i in range(N):
        y,o=Z_.say(s,RT,REF,RO,(.92,.88,.95,.90,.96,.93,.97,.86)[i%8],6);p=os.path.abspath('tts/work/take_%s_%d.wav'%(hashlib.md5(s.encode()).hexdigest()[:10],i));sf.write(p,y,o,subtype='FLOAT');judge(p);b=max(R)
        if i>=2 and b[2]>=.93 and not b[4] and b[3]>=max(2.9,old[3]):break
    b=max(R)
    if b is not old:f=ear.fn(t);shutil.move(f,'tts/tw_old/%s_%d.wav'%(os.path.basename(f)[:-4],time.time()));shutil.copy(b[1],f)
    for r in R[1:]:os.remove(r[1])
    print(n+1,'/',len(W),'%.0fs'%(time.time()-t0),s,'| 舊',old[3],old[4],'| 新' if b is not old else '| 留舊的',b[3],b[2],b[4],flush=True)
M.stdin.close()
