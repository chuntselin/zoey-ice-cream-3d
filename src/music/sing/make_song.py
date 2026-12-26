"""主題曲有人唱的版本：python3 make_song.py 輸出資料夾 → m_song.mp3（整首，跟 m_theme 一樣長）、m_songend.mp3（最後兩句加口號，玩完一座島用）。

先要有 ../out/theme.wav、theme_karaoke.wav（python3 ../make.py 會做）。約 8 分鐘，中間的人聲存在 ../out/sing/，刪掉才會重唱。
一個小朋友主唱，第 2、4、6、7、8 句和口號大家一起；大姐姐的聲音墊在下面。歌聲每次都有一點不同（模型自己會抽亂數）。
"""
import os,sys;from pathlib import Path
import numpy as np,soundfile as sf
HERE=Path(__file__).resolve().parent;sys.path[:0]=[str(HERE),str(HERE.parent)]
from mix import SR,OUT,eq,limit,lufs,room,save,true_peak,wet
import ds,chant
from chant import EV,sec
from scipy.signal import butter,sosfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
db=lambda d:10**(d/20);S=OUT/'sing';S.mkdir(parents=True,exist_ok=True)
K=sf.read(OUT/'theme_karaoke.wav')[0];T=sf.read(OUT/'theme.wav')[0];n=len(K);N,_=ds.notes(range(1,9));at=lambda b:int(sec(b)*SR)
def stem(name,fn):
    p=S/(name+'.wav')
    if not p.exists():sf.write(p,fn(),SR,subtype='FLOAT');print(name,flush=True)
    y=sf.read(p)[0];return np.r_[y,np.zeros(max(0,n-len(y)))][:n]
sing=lambda L,**k:(lambda:ds.sing(L,**k)[0]);TU=(2,4,6,7,8);ALL=range(1,9)
SONG={'lead':sing(ALL,gender=.15,seed=3,steps=40,vib=14),'child':sing(ALL,gender=.75,seed=7,steps=30,vib=0,wander=3),
 'k1':sing(TU,gender=.6,seed=11,steps=20,vib=0,cents=6,wander=8,late=.008),'k2':sing(TU,gender=.85,seed=12,steps=20,vib=0,cents=-8,wander=10,late=.018),
 'k3':sing(TU,gender=1.,seed=13,steps=20,vib=0,cents=10,wander=10,late=-.006),'k4':sing(TU,gender=.7,seed=14,steps=20,vib=0,cents=-12,wander=12,late=.022)}
CALL={'c':(lambda:chant.caller('af_nova',1.2,5,p='low',jit=0.)),'c0':(lambda:chant.caller('af_heart',1.22,12,late=.006,cents=-12,p='oct')),'c1':(lambda:chant.caller('af_jessica',1.17,15,late=.010,cents=9,p='low')),
 'c2':(lambda:chant.caller('af_sarah',1.27,13,late=-.005,cents=14,p='low')),'c3':(lambda:chant.caller('af_nicole',1.30,14,late=.012,cents=-4,p='oct')),
 's0':(lambda:chant.singer(.7,1,late=.004,cents=5)),'s1':(lambda:chant.singer(.95,2,late=.016,cents=-9)),'s2':(lambda:chant.singer(.8,3,late=-.006,cents=11))}
def comp(x,thr,ratio,att=.006,rel=.09):
    e=maximum_filter1d(abs(x),int(att*SR)*2+1);s=sosfilt(butter(1,1/rel,fs=SR,output='sos'),e);return x*uniform_filter1d(np.minimum(1,(np.maximum(s,1e-6)/thr)**(1/ratio-1)),int(att*SR))
norm=lambda x:x/np.sqrt((x[abs(x)>.02]**2).mean())*.1
def voice(x,hp=150):      # 唱歌的：低頻收掉、清楚一點、ㄙㄒ不刺耳
    x=eq(norm(x)[:,None],[('hp',hp),('pk',380,-1.8,1.0),('pk',3200,1.8,.8),('hs',10000,2.0)],False)[:,0];s=sosfilt(butter(2,[5200,10500],'band',fs=SR,output='sos'),x);return comp(x-s+comp(s,.03,3.,.002,.03),.11,2.4)
def shout(x):return comp(eq(norm(x)[:,None],[('hp',210),('pk',420,-1.5,1.0),('pk',2600,2.2,.8),('hs',6500,2.5)],False)[:,0],.12,2.2)
pan=lambda x,p:np.stack([x*np.cos(p*np.pi/2),x*np.sin(p*np.pi/2)],1)
if __name__=='__main__':
    dest=sys.argv[1]
    # 歌
    tt=np.zeros(n)
    for q in N:
        if q['ln'] in TU:tt[int((q['t']-.3)*SR):int((q['e']+.3)*SR)]=1
    tt=uniform_filter1d(tt,int(.2*SR));V=pan(voice(stem('child',SONG['child']),190),.5)*(1-.25*tt)[:,None]+pan(voice(stem('lead',SONG['lead']))*tt,.5)*db(-9)
    for f,p in(('k1',.2),('k2',.8),('k3',.35),('k4',.66)):V+=pan(voice(stem(f,SONG[f]),190),p)*db(-6.5)
    # 喊口號的地方，歌聲讓開：「手」在拍手前結束，拉長的「高、島」小聲一點
    env=np.ones(n)
    for a,b,g in((69,71.5,0.),(53,56,.5),(43,44,.62),(47,48,.62)):i,j=at(a)-int(.03*SR),at(b);env[i:j]=np.minimum(env[i:j],g)
    V*=uniform_filter1d(env,int(.09*SR))[:,None]
    # 口號。唱歌的小朋友把 yum 唱得像 jump，所以那幾個字退到後面；up 只留領頭的和唱歌的
    long=lambda b,l:int((sec(b+1)-sec(b))*l*SR);on2=np.zeros(n);C=np.zeros((n,2))
    for b,w,q,l in EV:on2[at(b):at(b)+long(b,l)]=1
    for f,(p,d) in {'c':(.5,0.),'s0':(.28,-8.),'s1':(.74,-10.),'s2':(.42,-8.),'c0':(.64,-4.5),'c1':(.84,-11.),'c2':(.20,-5.),'c3':(.36,-6.5)}.items():
        y=shout(stem(f,CALL[f]));g=np.ones(n)
        if f!='c':
            for b,w,q,l in EV:g[at(b)-int(.16*SR):at(b)+long(b,l+.1)]=db({'yum':-9.,'clap':-8.,'up':2.}.get(w,0.) if f[0]=='s' else -14. if w=='up' else 0.)
            y=y*uniform_filter1d(g,int(.02*SR))
        C+=pan(y,p)*db(d)
    lv=[10*np.log10((C[at(b):at(b)+long(b,l)]**2).mean()+1e-9) for b,w,q,l in EV];m=np.median(lv);g=np.ones(n)      # 每個字一樣大聲
    for (b,w,q,l),x in zip(EV,lv):g[at(b)-int(.10*SR):at(b)+long(b,l+.12)]=db(np.clip((m-x)*.8,-6,6))
    C*=uniform_filter1d(g,int(.03*SR))[:,None];act=np.zeros(n)
    for q in N:act[int(q['t']*SR):int(q['e']*SR)]=1
    on=act>0;C*=db(lufs(V[on])-lufs(C[on2>0])+3.5);V=V+wet(V,room(),False)*db(-16)+C+wet(C,room(),False)*db(-14)
    # 樂隊：主旋律只留一點點，唱歌和喊口號時小聲
    sh=uniform_filter1d(np.maximum(np.roll(on2,int(-.08*SR)),on2),int(.10*SR));act=uniform_filter1d(act,int(.3*SR));B=K*.86+T*.14;V*=db(lufs(B[on])-lufs(V[on])+3.)
    X=B*db(-np.maximum(2.6*act,4.6*sh))[:,None]+V;X*=db(-16.8-lufs(X));X,gr=limit(X,-1.5,False);save('m_song',X,dest,128)
    # 結尾：最後兩句（56–72 拍），接第二次口號（80–88 拍）。72 拍前樂隊是停的，接縫聽不到
    a,b,c,e=(int(round(sec(q)*SR)) for q in(56,72,80,88));p=int(.055*SR);f=int(.030*SR);b-=p;c-=p;w=(np.sin(np.linspace(0,np.pi/2,f))**2)[:,None]
    y=np.concatenate([X[a:b-f],X[b-f:b]*(1-w)+X[c-f:c]*w,X[c:e]]);y[:200]*=np.linspace(0,1,200)[:,None];t=int(1.1*SR);y[-t:]*=(np.cos(np.linspace(0,np.pi/2,t))**1.3)[:,None];y=np.concatenate([y,np.zeros((int(.1*SR),2))]);save('m_songend',y,dest,128)
    print('m_song',round(lufs(X),1),'LUFS',round(true_peak(X),1),'dB; m_songend',len(y),'samples')
