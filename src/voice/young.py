"""把旁白調得年輕一點（使用者選的 3 號）：嘴巴小 6%、高 0.8 個半音，用歌手的聲碼器重新發聲。還是原本那個人在講話，沒有用到歌手的聲音。

要先設 VOCODER（見 ../music/README.md）。young(y, 取樣率) 回傳 44.1 kHz。
"""
import os,sys,numpy as np,librosa,onnxruntime as ort;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ear import SR,HOP,gf,pitch,mel
from scipy.signal import resample_poly
_o=ort.SessionOptions();_o.intra_op_num_threads=2;VO=ort.InferenceSession(os.environ['VOCODER'],_o,providers=['CPUExecutionProvider'])
FC=librosa.mel_frequencies(n_mels=130,fmin=40,fmax=16000)[1:-1]
def warp(M,k):
    src=np.interp(FC/k,FC,np.arange(128));j=np.clip(src.astype(int),0,126);r=(src-j)[None];return M[:,j]*(1-r)+M[:,j+1]*r
def air(N):
    """錄音在 11 kHz 以上是空的：韻母補一點氣聲，ㄙㄒㄘ的嘶聲接上去"""
    r=N[:,99:107].mean(1,keepdims=True);low=N[:,10:60].max(1,keepdims=True);h=np.clip((r-low+3.4)/2.2,0,1);rh=N[:,86:98].mean(1,keepdims=True)-1.1;t=(low-5.9)*(1-h)+rh*h;w=np.clip((np.arange(128)-103)/7,0,1)[None];return N*(1-w)+np.maximum(N*0+t,np.log(1e-5))*w
def pace(y,o,n):
    """一秒幾個字（不算停頓）"""
    k=int(.02*o);e=np.sqrt(np.convolve(np.asarray(y,float)**2,np.ones(k)/k,'same'));on=np.where(e>e.max()*.05)[0];g=np.diff(on);return n*o/max(1,on[-1]-on[0]-sum(x for x in g if x>.12*o))
def young(y,o,n=0,mouth=1.06,key=.8):
    """n 是字數：講太快的（一秒超過 4.8 個字）放慢一點，兩歲小孩才跟得上，最多慢 25%"""
    slow=min(1.25,max(1.,pace(y,o,n)/4.8)) if n else 1.
    y=resample_poly(np.asarray(y,float),147,80) if o==24000 else resample_poly(np.asarray(y,float),SR,o);y=np.r_[np.zeros(int(.12*SR)),y,np.zeros(int(.2*SR))];y=y/abs(y).max()*.7;T=int(np.ceil(len(y)/HOP));y=np.pad(y,(0,T*HOP-len(y)));z,ok,md=pitch(y,T);N=air(warp(mel(y)[:T].astype(float),mouth))
    if slow>1.02:i=np.linspace(0,T-1,int(T*slow));j=np.minimum(i.astype(int),T-2);q=(i-j)[:,None];N=N[j]*(1-q)+N[j+1]*q;z=np.interp(i,np.arange(T),z)
    f0=(440*2**((gf(z,.6)+key-69)/12)).astype('f4');return VO.run(None,dict(mel=np.maximum(N,np.log(1e-5))[None].astype('f4'),f0=f0[None]))[0][0]
