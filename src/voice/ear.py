"""量一句錄音：每個音在哪裡、聲調怎麼走、哪裡不對。

做法：用聲庫「绮萱」的模型照同樣的文字算出一張聲音圖（只拿來比對，不會播出來），跟錄音對齊，就知道每個聲母、韻母的位置；
再看每個字的音高。faults() 會抓：句子中間的第三聲往上揚（「好好吃」聽起來斷成兩截就是這樣）、第四聲往上、第一聲掉下去、一個字拖太長。
要先設 QIXUAN、VOCODER（見 ../music/README.md）。
"""
import sys,os,re,hashlib,pickle,numpy as np,soundfile as sf
HERE=os.path.dirname(os.path.abspath(__file__));SRC=os.path.dirname(HERE);sys.path[:0]=[SRC,SRC+'/music/sing',SRC+'/music']
import ds;from ds import S,Q,ids,SR,HOP,FR
_c=os.getcwd();os.chdir(SRC)
from spk import spk;from twg2p import g2p
os.chdir(_c)
import pyworld as pw,librosa;from numba import njit;from scipy.signal import resample_poly,medfilt;from scipy.fft import dct;from scipy.ndimage import gaussian_filter1d as gf
fn=lambda t:SRC+'/tts/tw/'+hashlib.md5(spk(t).encode()).hexdigest()[:16]+'.wav'
_t=open(Q+'dsdur/dsdict-zh.yaml',encoding='utf-8').read().split('- grapheme: ');PD={}
for b in _t[1:]:
    g=b.split('\n',1)[0].strip().strip("'\"");PD.setdefault(g,re.findall(r'^\s+- (\S+)\s*$',b.split('symbols:')[0],re.M))
MB=librosa.filters.mel(sr=SR,n_fft=2048,n_mels=128,fmin=40,fmax=16000)
def mel(y):
    p=(2048-HOP)//2;y=np.pad(y,(p,p+HOP),mode='reflect');X=np.abs(librosa.stft(y.astype('f4'),n_fft=2048,hop_length=HOP,win_length=2048,center=False));return np.log(np.maximum(MB@X,1e-5)).T
def feat(M):
    m=np.maximum(M[:,2:104],M.max()-9);c=dct(m,axis=1,norm='ortho')[:,:18];e=c[:,:1]*.6;c=np.c_[e,c[:,1:]];c=(c-c.mean(0))/(c.std(0)+1e-3);w=np.r_[1.4,np.ones(7),np.full(10,.6)];d=np.gradient(gf(c,1,axis=0),axis=0)*2;return np.c_[c*w,d*w*.8].astype('f4')
@njit(cache=True)
def dtw(A,B,band):
    n,m=len(A),len(B);D=np.full((n+1,m+1),1e18);D[0,0]=0;P=np.zeros((n+1,m+1),np.int8)
    for i in range(1,n+1):
        c=int(i*m/n)
        for j in range(max(1,c-band),min(m,c+band)+1):
            d=0.
            for k in range(A.shape[1]):d+=(A[i-1,k]-B[j-1,k])**2
            d=d**.5;a,b,e=D[i-1,j-1]+d,D[i-1,j]+d*1.02,D[i,j-1]+d*1.02
            if a<=b and a<=e:D[i,j]=a;P[i,j]=0
            elif b<=e:D[i,j]=b;P[i,j]=1
            else:D[i,j]=e;P[i,j]=2
    i,j=n,m;L=[]
    while i>0 and j>0:
        L.append((i-1,j-1));q=P[i,j]
        if q==0:i-=1;j-=1
        elif q==1:i-=1
        else:j-=1
    return L[::-1],D[n,m]/(n+m)
def phones(t):
    """phonemes with the syllable they belong to; SP at the marks that may be a pause"""
    ph=['SP'];sy=[-1];chars=[]
    for c,s in g2p(spk(t)):
        if s is None:
            if ph[-1]!='SP' and c in '，。！？、；：…':ph.append('SP');sy.append(-1)
            continue
        k=re.sub(r'\d','',s).replace('ü','v').replace('u:','v');P=PD.get(k)
        if P is None:raise KeyError(k)
        for p in P:ph.append(p);sy.append(len(chars))
        chars.append((c,s))
    if ph[-1]!='SP':ph.append('SP');sy.append(-1)
    return ph,sy,chars
isv=lambda p:p!='SP' and p.split('/')[1] not in('b','c','ch','d','f','g','h','j','k','l','m','n','p','q','r','s','sh','t','w','x','y','y0','z','zh')
def picture(ph,pd,f0,steps=2):
    T=int(pd.sum());D=pd[None].astype('i8');st=np.array(steps,'i8');pit=(69+12*np.log2(f0/440))[None].astype('f4')
    tk,lg=ids('var',ph);enc,_=S(Q+'dsvariance/0102_qixuan_muon1_multivar.qixuan.linguistic.onnx').run(None,dict(tokens=tk,languages=lg,ph_dur=D))
    br,vo=S(Q+'dsvariance/0102_qixuan_muon1_multivar.qixuan.variance.onnx').run(None,dict(encoder_out=enc,ph_dur=D,pitch=pit,breathiness=np.zeros((1,T),'f4'),voicing=np.zeros((1,T),'f4'),retake=np.ones((1,T,2),bool),steps=st))
    tk,lg=ids('ac',ph);F=f0[None].astype('f4');M=S(Q+'0101_qixuan_muon1_acoustic.qixuan.onnx').run(None,dict(tokens=tk,languages=lg,durations=D,f0=F,breathiness=br,voicing=vo,gender=np.zeros((1,T),'f4'),velocity=np.ones((1,T),'f4'),depth=np.array(.6,'f4'),steps=st))[0]
    return M[0]
def pitch(y,T):
    """melody of the recording, one value per frame, bridged where there is no voice"""
    f,t=pw.harvest(y.astype(float),SR,f0_floor=120,f0_ceil=750,frame_period=HOP/SR*1000);f=pw.stonemask(y.astype(float),f,t,SR);f=np.r_[f,np.zeros(max(0,T-len(f)))][:T]
    q=np.where(f>0,12*np.log2(np.maximum(f,1)/440)+69,np.nan);e=10*np.log10((np.pad(y,(0,max(0,T*HOP-len(y))))[:T*HOP].reshape(T,HOP)**2).mean(1)+1e-9);q[e<e.max()-34]=np.nan;md=np.nanmedian(q);q[abs(q-md)>13]=np.nan
    # single wild values: compare with the neighbourhood
    for _ in range(2):
        for i in range(T):
            w=q[max(0,i-3):i+4];w=w[~np.isnan(w)]
            if not np.isnan(q[i]) and (len(w)<4 or abs(q[i]-np.median(w))>2.2):q[i]=np.nan
    ok=~np.isnan(q);i=np.arange(T);return np.interp(i,i[ok],q[ok]),ok,md
UNV={'zh/'+c for c in 'b p d t g k f h j q x zh ch sh z c s'.split()}
def align(t,file=None):
    """兩輪就夠準：跟慢慢做三輪平均差不到 12 毫秒"""
    y,o=sf.read(file or fn(t));y=resample_poly(y,147,80) if o==24000 else resample_poly(y,SR,o);y=np.r_[np.zeros(int(.12*SR)),y,np.zeros(int(.2*SR))];y=y/abs(y).max()*.7;T=int(np.ceil(len(y)/HOP));y=np.pad(y,(0,T*HOP-len(y)));B=mel(y)[:T];ph,sy,ch=phones(t);z,ok,md=pitch(y,T)
    # loud frames of the recording; the syllables share them equally at first
    e=B[:,4:90].max(1);act=e>e.max()-5.2;a0,a1=np.argmax(act),T-np.argmax(act[::-1]);n=len(ch);inner=ph[1:-1].count('SP');pau=min(16,int((a1-a0)*.25/max(1,inner))) if inner else 0;per=(a1-a0-pau*inner)/n;pd=[]
    for i,p in enumerate(ph):
        if p=='SP':pd.append(a0 if i==0 else T-a1 if i==len(ph)-1 else pau)
        else:k=sy.count(sy[i]);pd.append(per if k==1 else per*.34 if not isv(p) else per*.66/(k-1 if k>2 else 1))
    pd=np.array(pd,float);C=None
    for it in range(2):
        b=np.round(np.cumsum(pd)).astype(int);b[-1]=T;q=np.maximum(np.diff(np.r_[0,b]),1);q[-1]+=T-q.sum();q[-1]=max(q[-1],1);q=q.astype(int);TT=q.sum()
        x=np.interp(np.arange(TT)*T/TT,np.arange(T),z) if it==0 else np.r_[z,np.full(max(0,TT-T),z[-1])][:TT]
        A=picture(ph,q,440*2**((x-69)/12));L,C=dtw(feat(A),feat(B),90 if it==0 else 30);L=np.array(L);jm=np.zeros(TT);cn=np.zeros(TT);np.add.at(jm,L[:,0],L[:,1]);np.add.at(cn,L[:,0],1);jm/=cn
        e0=np.r_[0,np.cumsum(q)];nb=np.interp(e0[1:-1]-.5,np.arange(TT),jm+0.)+.5;nb=np.maximum.accumulate(np.r_[0,nb,T]);pd=np.diff(nb)
        mn=np.array([1 if p=='SP' else 5 if isv(p) else 3 for p in ph],float)                    # nothing shorter than the mouth can do it
        for i in range(len(pd)):
            if pd[i]<mn[i]:
                d=mn[i]-pd[i];j=i+1 if i+1<len(pd) and (i==0 or pd[i+1]-mn[i+1]>=pd[i-1]-mn[i-1]) else i-1;pd[j]-=d;pd[i]=mn[i]
        pd=np.maximum(pd,1)
    # a mark where she did not stop is no pause
    keep=[i for i,p in enumerate(ph) if not(p=='SP' and 0<i<len(ph)-1 and pd[i]<5)]
    for i,p in enumerate(ph):
        if i not in keep:pd[i-1]+=pd[i]
    ph=[ph[i] for i in keep];pd=pd[keep];sy=[sy[i] for i in keep];b=np.round(np.cumsum(pd)).astype(int);b[-1]=T;q=np.diff(np.r_[0,b]);q=np.maximum(q,1);q[-1]+=T-q.sum()
    return dict(ph=ph,q=q,z=z,ok=ok,md=md,y=y,T=T,B=B,ch=ch,sy=sy,cost=C)
def get(t,file=None):
    """量過的存在 tts/tone/，同一個檔案不重量"""
    f=file or fn(t);k=SRC+'/tts/tone/'+hashlib.md5((spk(t)+f+str(os.path.getmtime(f))).encode()).hexdigest()[:16]+'.pkl';os.makedirs(os.path.dirname(k),exist_ok=True)
    if not os.path.exists(k):pickle.dump(align(t,f),open(k,'wb'))
    return pickle.load(open(k,'rb'))
def place(k,y,o):
    """同一句的另一次錄音：跟量過的那次比對就好，很快"""
    y=resample_poly(y,147,80) if o==24000 else y;y=np.r_[np.zeros(int(.12*44100)),y,np.zeros(int(.2*44100))];y=y/abs(y).max()*.7;T=int(np.ceil(len(y)/512));y=np.pad(y,(0,T*512-len(y)));B=mel(y)[:T];A=k['B'][:k['T']]
    L,c=dtw(feat(A),feat(B),70);L=np.array(L);jm=np.zeros(len(A));cn=np.zeros(len(A));np.add.at(jm,L[:,0],L[:,1]);np.add.at(cn,L[:,0],1);jm/=np.maximum(cn,1);e=np.r_[0,np.cumsum(k['q'])];nb=np.interp(e[1:-1]-.5,np.arange(len(A)),jm)+.5;b=np.round(np.maximum.accumulate(np.r_[0,nb,T])).astype(int);z_,ok,md=pitch(y,T);return dict(ph=k['ph'],sy=k['sy'],ch=k['ch'],q=np.diff(b),z=z_,ok=ok,md=md)
def syl(k):
    """每個字：第幾聲、韻母 15%、50%、85% 處的音高（半音，跟整句中間比）、長度、前面停多久（毫秒）"""
    b=np.r_[0,np.cumsum(k['q'])];R=[];md=np.median(k['z'][k['ok']]) if k['ok'].any() else 0
    for i,(c,s) in enumerate(k['ch']):
        ix=[j for j,x in enumerate(k['sy']) if x==i];v=[j for j in ix if isv(k['ph'][j])] or ix[-1:];a,e=b[v[0]],b[v[-1]+1];z=k['z'][a:e];o=k['ok'][a:e]
        z=z[o] if o.sum()>=4 else z;f=lambda p:float(np.median(z[max(0,int(p*len(z))-1):int(p*len(z))+2]))-md if len(z) else 0.
        pau=k['q'][ix[0]-1]/FR*1000 if k['ph'][ix[0]-1]=='SP' and i else 0;nx=i+1<len(k['ch']) and k['ph'][ix[-1]+1]!='SP'
        R.append(dict(c=c,t=int(s[-1]),x=(f(.15),f(.5),f(.85)),ms=(b[ix[-1]+1]-b[ix[0]])/FR*1000,pau=pau,nx=nx))
    return R
def lowhigh(R,i):
    """第 i、i+1 個字是「第二聲或變調的第三聲」接第三聲：前一個往上或平，後一個要低，後面的字再高起來。
    反過來念成前低後高就不對，例如「好好吃」念成「好好睡覺」的「好好」。0 是對的，超過 2 聽得出來"""
    a,b=R[i]['x'],R[i+1]['x'];lo=(b[1]+b[2])/2;z=max(0,lo-a[2]-1)*.5+max(0,b[2]-min(b[:2])-1.5)*.6
    if i+2<len(R) and R[i+1]['nx'] and R[i+2]['t'] in(1,4):z+=max(0,3-(R[i+2]['x'][1]-lo))*.5
    return z
def faults(k):
    """哪裡不對：[(字, 第幾個, 怎麼了, 多嚴重)]"""
    R=syl(k);F=[];ms=np.median([r['ms'] for r in R])
    for i,r in enumerate(R):
        a,m,e=r['x'];up=e-min(a,m)
        if r['t'] in(2,3) and r['nx'] and i+1<len(R) and R[i+1]['t']==3 and lowhigh(R,i)>2:F.append((r['c']+R[i+1]['c'],i,'low-high %.1f'%lowhigh(R,i),lowhigh(R,i)-1))
        if r['t']==3 and r['nx'] and up>2.5:F.append((r['c'],i,'up %.1f'%up,up-2.5))
        if r['t']==4 and e-max(a,m)>1.5:F.append((r['c'],i,'rise %.1f'%(e-max(a,m)),e-max(a,m)-1))
        if r['t']==1 and r['nx'] and max(a,m)-e>6:F.append((r['c'],i,'fall %.1f'%(max(a,m)-e),max(a,m)-e-6))
        if r['ms']>max(430,2.1*ms) and r['nx']:F.append((r['c'],i,'long %d'%r['ms'],(r['ms']-430)/80))
    return F
if __name__=='__main__':      # 全部檢查一次：python3 ear.py
    import json
    L=json.load(open(SRC+'/lines.json'));B=[]
    for t in L:
        if not os.path.exists(fn(t)):print('沒有錄音',t);continue
        F=faults(get(t))
        if sum(f[3] for f in F)>.5:B.append((sum(f[3] for f in F),spk(t),[f[0]+' '+f[2] for f in F]))
    print(len(L),'句，聲調怪的',len(B));[print('%.1f'%b[0],b[1],b[2]) for b in sorted(B,reverse=True)]
