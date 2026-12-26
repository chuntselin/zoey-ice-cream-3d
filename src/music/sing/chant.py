"""英文口號：一群小朋友在每句後面喊。

兩種聲音疊在一起：遊戲的英文女聲（Kokoro）變成小朋友（發音標準，領頭的那個最清楚），和唱歌的小朋友（音準跟著樂隊）。
EV 是（拍, 字, 音高, 幾拍長）；caller() 是前一種，singer() 是後一種。
"""
import sys,os,numpy as np,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import ds;from ds import S,Q,VO,ids,SR,HOP,FR;from mix import Song;import score,pyworld as pw
from scipy.ndimage import gaussian_filter1d as gf;from scipy.signal import resample_poly
SG=Song(score.BPM,score.BEATS,swing=score.SWING);sec=SG.sec
# (beat, word, note, beats long)
EV=[]
def ice(b,a=72,c=69,l=.85):EV.append((b,'ice',a,.8));EV.append((b+1,'cream',c,l))
def three(b,w,n=(69,69,72),q=(0,.5,1),l=(.42,.42,.85)):
    for i in range(3):EV.append((b+q[i],w,n[i],l[i]))
ice(14);three(22,'go');ice(30);three(38,'yum',l=(.47,.47,.95));EV.append((43,'one',70,.8));EV.append((47,'two',72,.8));three(53,'up',(67,70,72),(0,1,2),(.62,.62,.8));ice(62);three(69,'clap',(69,69,72),(0,1,2),(.7,.7,.9))
SLO=len(EV);ice(72,74,70,.8);ice(74,76,72,.8);three(76,'yum',(72,72,74),(0,1,2),(.75,.75,1.2));ice(80,74,70,.8);ice(82,76,72,.8);three(84,'yum',(72,72,77),(0,1,2),(.75,.75,1.5))
PH=dict(ice=('','ay s'),cream=('k r','iy m'),go=('g','ow'),yum=('y','ah m'),one=('w','ah n'),two=('t','uw'),up=('','ah p'),clap=('k l','ae p'))
CD={'k':.075,'r':.05,'g':.05,'y':.042,'w':.06,'t':.07,'l':.045,'s':.15,'m':.10,'n':.09,'p':.10}
TXT=dict(ice='Ice!',cream='Cream!',go='Go!',yum='Yum!',one='One!',two='Two!',up='up',clap='Clap!')
def groups():
    g=[[]]
    for e in EV:
        if g[-1] and (e[0]-g[-1][-1][0]>1.6 or len(g[-1])>=7):g.append([])
        g[-1].append(e)
    return g
LOW={72:69,69:65,70:67,74:70,76:72,77:72,67:64}
def part(p,w,n):return n if p=='top' else n-12 if p=='oct' or w=='up' else LOW[n]
def curve(t,ev,rg,style=1.):
    """how a child calls: the note is reached quickly from below and let go at the end"""
    f=np.full(len(t),np.nan)
    for b,w,n,l in ev:
        a=sec(b);e=a+(sec(b+1)-sec(b))*l;m=(t>=a-.12)&(t<e+.10);u=t[m]-a;L=e-a;f[m]=n+style*(-1.6*np.exp(-np.maximum(u,0)/.035)-2.6*np.clip((u-L*.55)/(L*.6),0,1.2)**1.6)+rg.normal()*.12
    i=np.arange(len(t));ok=~np.isnan(f);return gf(np.interp(i,i[ok],f[ok]),1.2)
def singer(gender,seed,steps=20,late=0.,cents=0.,octv=0):
    """the children of the song say the English words"""
    rg=np.random.default_rng(seed);out=np.zeros(int((sec(88)+1.5)*SR))
    for g in groups():
        t0=sec(g[0][0])-.6;ph=['SP'];st=[t0]
        for j,(b,w,n,l) in enumerate(g):
            a=sec(b);e=a+(sec(b+1)-sec(b))*l;c,v=PH[w];c=['en/'+x for x in c.split()];v=['en/'+x for x in v.split()];x=a-sum(CD[q[3:]] for q in c);nx=sec(g[j+1][0])-sum(CD[q] for q in PH[g[j+1][1]][0].split()) if j+1<len(g) else 1e9
            e=min(e,nx-.012)
            for q in c:ph.append(q);st.append(x);x+=CD[q[3:]]
            ph.append(v[0]);st.append(a);tl=[CD[q[3:]]*(1 if e-a>.3 else .75) for q in v[1:]];x=e-sum(tl)
            for q,d in zip(v[1:],tl):ph.append(q);st.append(x);x+=d
            if nx-e>.06 or j+1==len(g):ph.append('SP');st.append(e)
        T=int(round((st[-1]+.45-t0)*FR));k=np.round((np.array(st+[t0+T/FR])-t0)*FR).astype(int);q=np.maximum(np.diff(k),1);q[-1]+=T-q.sum();D=q[None].astype('i8');t=t0+(np.arange(T)+.5)/FR
        pit=(curve(t,g,rg)+cents/100+octv)[None].astype('f4');sp=np.array(steps,'i8')
        tk,_=ids('var',ph);lg=np.array([[1 if '/' in p else 0 for p in ph]],'i8');enc,_=S(Q+'dsvariance/0102_qixuan_muon1_multivar.qixuan.linguistic.onnx').run(None,dict(tokens=tk,languages=lg,ph_dur=D))
        br,vo=S(Q+'dsvariance/0102_qixuan_muon1_multivar.qixuan.variance.onnx').run(None,dict(encoder_out=enc,ph_dur=D,pitch=pit,breathiness=np.zeros((1,T),'f4'),voicing=np.zeros((1,T),'f4'),retake=np.ones((1,T,2),bool),steps=sp))
        tk,_=ids('ac',ph);F=(440*2**((pit-69)/12)).astype('f4');M=S(Q+'0101_qixuan_muon1_acoustic.qixuan.onnx').run(None,dict(tokens=tk,languages=lg,durations=D,f0=F,breathiness=br,voicing=vo,gender=np.full((1,T),gender,'f4'),velocity=np.ones((1,T),'f4'),depth=np.array(.6,'f4'),steps=sp))[0]
        y=S(VO).run(None,dict(mel=M,f0=F))[0][0];a=int(round((t0+late)*SR));out[a:a+len(y)]+=y
    return out
_k={}
def takes(voice,speed=.85):
    if voice in _k:return _k[voice]
    from kokoro_onnx import Kokoro
    if 'K' not in _k:_k['K']=Kokoro(os.environ['KOKORO']+'/kokoro-v1.0.onnx',os.environ['KOKORO']+'/voices-v1.0.bin')
    R={}
    for w,x in TXT.items():
        y,o=_k['K'].create(x,voice=voice,speed=speed,lang='en-us');y=np.asarray(y,float);f,t=pw.harvest(y,o,f0_floor=90,f0_ceil=600,frame_period=5);f=pw.stonemask(y,f,t,o);sp=pw.cheaptrick(y,f,t,o,fft_size=1024);ap=pw.d4c(y,f,t,o,fft_size=1024)
        e=np.sqrt(np.array([(y[int(max(0,(q-.012)*o)):int((q+.012)*o)]**2).mean()+1e-12 for q in t]));v=(f>0)&(e>e.max()*.08);i=np.where(v)[0];
        # start of the vowel: voiced and nearly as loud as it gets
        on=next(j for j in i if e[j]>e[i].max()*.55);en=i[-1];R[w]=dict(f=f,sp=sp,ap=ap,t=t,on=on,a0=max(0,np.argmax(e>e.max()*.02)),vend=en,end=len(e)-np.argmax(e[::-1]>e.max()*.02),o=o,e=e)
    _k[voice]=R;return R
def caller(voice,fm,seed,late=0.,cents=0.,p='low',speed=1.,jit=.006):
    """the English voice of the game, made as small as a child: new pitch, smaller mouth, stretched to the beat"""
    rg=np.random.default_rng(seed);R=takes(voice,speed);o=24000;out=np.zeros(int((sec(88)+1.5)*o));fp=.005
    for b,w,n,l in EV:
        n=part(p,w,n);r=R[w];a=sec(b)+late+rg.normal()*jit;L=(sec(b+1)-sec(b))*l*rg.uniform(.94,1.06);on,ve,en,a0=r['on'],r['vend'],r['end'],r['a0'];pre=min(on-a0,int((.03 if w in('ice','up') else .17)/fp));tail=min(en-ve,int(.16/fp));V=max(2,ve-on);nv=int(round(L/fp));
        src=np.r_[np.arange(on-pre,on),on+np.linspace(0,1,nv,endpoint=False)*V,np.arange(ve,ve+tail)];src=np.clip(src,0,len(r['f'])-1.001);j=src.astype(int);q=(src-j)[:,None];sp=np.exp(np.log(r['sp'][j]+1e-14)*(1-q)+np.log(r['sp'][np.minimum(j+1,len(r['f'])-1)]+1e-14)*q);ap=r['ap'][j].copy();vo=r['f'][j]>0
        k=np.arange(sp.shape[1]);s2=np.minimum(k/fm,len(k)-1.001);jj=s2.astype(int);rr=s2-jj;lsp=np.log(sp+1e-14);sp=np.exp(lsp[:,jj]*(1-rr)+lsp[:,np.minimum(jj+1,len(k)-1)]*rr)
        tt=a+(np.arange(len(src))-pre)*fp;own=np.where(vo,12*np.log2(np.maximum(r['f'][j],1)/440)+69,np.nan);md=np.nanmedian(own);sh=np.nan_to_num(own-md)*.30;f0=440*2**((curve(tt,[(b,w,n,l)],rg,.8)+sh+cents/100-69)/12);f0=np.where(vo,f0,0.);sp=sp*np.where((np.arange(len(src))>=pre+nv)&~vo,{'ice':5.,'up':6.,'clap':5.}.get(w,1.),1.)[:,None]
        y=pw.synthesize(f0.astype(float),sp.astype(float).copy(order='C'),ap.astype(float).copy(order='C'),o,fp*1000);y*=.12/np.sqrt((y[int(pre*fp*o):int((pre+nv)*fp*o)]**2).mean()+1e-9);y[-240:]*=np.linspace(1,0,240);i0=int((a-pre*fp)*o);out[i0:i0+len(y)]+=y
    return resample_poly(out,147,80)
