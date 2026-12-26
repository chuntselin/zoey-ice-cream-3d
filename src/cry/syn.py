"""動物叫聲的工具：剪真的錄音、改大小（變低變慢就是大隻，變高變快就是小隻），還有自己合成的聲帶、哨音、嘶聲、敲擊聲。"""
import numpy as np,librosa,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,lfilter
from scipy.interpolate import PchipInterpolator
SR=44100;_r=np.random.default_rng(5);db=lambda d:10**(d/20)
def seed(n):global _r;_r=np.random.default_rng(n)
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,min(hi,SR*.49)],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def fade(x,a=.006,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)**.7;x[-j:]*=np.cos(np.linspace(0,np.pi/2,j))**1.3;return x
def rec(f,a=0,b=None,k=1.,hpf=70):
    """真的錄音：a–b 秒，k 倍高（同時變短）"""
    y,_=librosa.load(f,sr=SR,mono=True);y=sosfiltfilt(butter(2,hpf,'high',fs=SR,output='sos'),y);y=y[int(a*SR):int(b*SR) if b else None];y=y/(abs(y).max()+1e-9)
    if k!=1:y=librosa.resample(y,orig_sr=SR*k,target_sr=SR,res_type='soxr_hq')
    return fade(y)
def line(pts,d):
    """音高或音量的走法：[(時間比例, 值)…]，平滑連起來"""
    t=np.array([p[0] for p in pts],float);v=np.array([p[1] for p in pts],float);n=int(d*SR);x=np.linspace(0,1,n);return PchipInterpolator(t,v)(x) if len(pts)>2 else np.interp(x,t,v)
def hz(pts,d):return np.exp(line([(a,np.log(b)) for a,b in pts],d))
def slow(n,f,k=1.):      # 慢慢晃的亂數，-1 到 1
    m=int(n*f/SR)+4;return np.interp(np.linspace(0,m-3,n),np.arange(m),_r.standard_normal(m))*k
def vocal(f,tilt=1.1,jit=.012,shim=.08,rough=0.,rf=70.,breath=.05,odd=1.):
    """聲帶：一疊泛音，tilt 越小越亮；rough 是沙啞（rf 每秒幾下）；odd 小於 1 時雙數泛音變弱，比較像管子"""
    n=len(f);f=f*(1+jit*slow(n,28));ph=2*np.pi*np.cumsum(f)/SR;y=np.zeros(n);mx=int(min(60,SR*.45/f.min()))
    for k in range(1,mx+1):
        a=k**-tilt*(odd if k%2==0 else 1);y+=a*np.where(f*k<SR*.45,1,0)*np.sin(k*ph+k*k*.37)
    y*=1+shim*slow(n,40)
    if rough:y*=1-rough*(.5+.5*np.sin(2*np.pi*np.cumsum(rf*(1+.12*slow(n,18)))/SR))**.8
    if breath:y=y/(np.abs(y).max()+1e-9)+breath*_r.standard_normal(n)*(.4+.6*np.clip(np.sin(ph),0,1))
    return y/(np.abs(y).max()+1e-9)
def res(x,f,q):      # 一個共鳴
    w=2*np.pi*f/SR;r=np.exp(-w/(2*q));return lfilter([1-r],[1,-2*r*np.cos(w),r*r],x)
def mouth(x,F,dry=.12):
    """嘴巴：[(頻率, Q, 大小)…]"""
    y=dry*x
    for f,q,a in F:z=res(x,f,q);y=y+a*z/(np.sqrt((z**2).mean())+1e-9)*np.sqrt((x**2).mean())
    return y/(np.abs(y).max()+1e-9)
def morph(x,A,B,w):return mouth(x,A)*(1-w)+mouth(x,B)*w      # 嘴巴從 A 張成 B
def air(d,lo,hi,e):n=int(d*SR);return bp(_r.standard_normal(n),lo,hi)*line(e,d)      # 氣音
def click(f,ms=12,q=1.):
    n=int(.06*SR);t=np.arange(n)/SR;y=sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*1000/ms*k**.5) for k,a in((1,1),(2.3,.5*q),(3.9,.25*q)));y[:20]*=np.linspace(0,1,20);return y
def put(L,d=None):
    """[(幾秒開始, 聲音, 大小)…] 疊在一起"""
    n=int(max(int(t*SR)+len(y) for t,y,*g in L) if d is None else d*SR);o=np.zeros(n)
    for t,y,*g in L:i=int(t*SR);m=min(len(y),n-i);o[i:i+m]+=y[:m]*(g[0] if g else 1)
    return o
def room(x,s=.16,w=-17,size=.25):
    n=int(size*SR);t=np.arange(n)/SR;h=np.random.default_rng(3).standard_normal(n)*np.exp(-t/s*3.2);h=bp(h,250,6500);h/=np.sqrt((h**2).sum());m=len(x)+n;y=np.fft.irfft(np.fft.rfft(x,2*m)*np.fft.rfft(h,2*m))[:m];return np.r_[x,np.zeros(n)]+y*db(w)*1.
def done(x,rms=-14.5,top=1.6,wet=-19,size=.22):
    """收尾：剪掉空白、一點點房間感、一樣大聲"""
    e=np.convolve(np.abs(x),np.ones(441)/441,'same');i=np.where(e>e.max()*.02)[0];x=x[max(0,i[0]-60):i[-1]+400];x=fade(x[:int(top*SR)],.003,.05 if len(x)<top*SR else .25);x=room(x,w=wet,size=size) if wet else x
    h=sosfilt(butter(2,280,'high',fs=SR,output='sos'),x);n=int(.3*SR);p=np.convolve(np.r_[h,np.zeros(n)]**2,np.ones(n)/n)[:len(h)+n].max();x=x/np.sqrt(p)*db(rms)      # 小喇叭放不出低音，所以照 280 Hz 以上最大聲的 0.3 秒來對齊
    t=db(-5);u=np.abs(x);return np.where(u>t,np.sign(x)*(t+(db(-1.2)-t)*np.tanh((u-t)/(db(-1.2)-t))),x)
