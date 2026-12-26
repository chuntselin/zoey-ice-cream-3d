"""環境聲：海浪、鳥叫、夜裡的蟲、叢林、流水、水底、山洞滴水、下雨。很小聲墊在路上的音樂下面。

鳥和蟲是把一聲一聲的錄音撒在安靜裡（循環的，頭尾相接），所以沒有沙沙的底噪；海浪、流水、雨是錄音接成的循環。
python3 amb.py 輸出資料夾 → a_sea.mp3 …，印出每一段的長度（寫進 amb.js 的 AML）
"""
import sys,subprocess
from calls import *
def loop(parts,x=1.3):
    """幾段錄音用交叉淡化接成一圈"""
    n=int(x*SR);w=np.sin(np.linspace(0,np.pi/2,n));o=parts[0].copy()
    for p in parts[1:]:o[-n:]=o[-n:]*w[::-1]+p[:n]*w;o=np.r_[o,p[n:]]
    o[:n]=o[:n]*w+o[-n:]*w[::-1];return o[:-n]
def rawf(n,a=0,b=None,hpf=120):      # 不淡入淡出的錄音
    y,_=librosa.load(glob.glob(f'{HERE}/raw/{glob.escape(n)}*')[0],sr=SR,mono=True,offset=a,duration=None if b is None else b-a);y=sosfiltfilt(butter(2,hpf,'high',fs=SR,output='sos'),y);return y/np.sqrt((y**2).mean())*.1
def scape(d,E,seed_=1,far=-10,size=.5):
    """把一聲一聲的叫聲撒進 d 秒：E=[(做聲音的函式, 幾次, 大小 dB, 最近隔幾秒)…]；有遠有近（遠的比較小聲、比較悶、殘響多）"""
    g=np.random.default_rng(seed_);n=int(d*SR);dry=np.zeros(n);wet_=np.zeros(n);T=[]
    for f,m,v,gap in E:
        for i in range(m):
            for _ in range(200):
                t=g.uniform(0,d)
                if all(min(abs(t-q),d-abs(t-q))>gap for q in T):break
            T.append(t);k=g.uniform(0,1);y=f(i)*db(v-7*k);y=lp(y,7500-3500*k,1);ix=(int(t*SR)+np.arange(len(y)))%n;np.add.at(dry,ix,y*(1-.35*k));np.add.at(wet_,ix,y*(.35+.5*k))
    m=int(size*SR);tt=np.arange(m)/SR;h=np.random.default_rng(9).standard_normal(m)*np.exp(-tt/size*6);h=bp(h,300,5000);h/=np.sqrt((h**2).sum());return dry+np.fft.irfft(np.fft.rfft(wet_)*np.fft.rfft(np.r_[h,np.zeros(n-m)]),n)*db(far+10)*.6
def nrm(y,l=-20.):
    e=np.sqrt(np.convolve(np.r_[y,y[:SR]]**2,np.ones(SR//2)/(SR//2),'valid'));return y/np.percentile(e,90)*db(l)
P=lambda n,a,b,k=1.:(lambda i:R(n,a,b,k*(1+.03*((i*7)%5-2)))*.5)      # 一聲錄音，每次高低差一點點
pick=lambda *F:(lambda i:F[i%len(F)](i))
birdz=pick(P('s_bird_01',0,1.45),P('s_bird_02',.8,2.15),P('s_canary_02',0,.71,.9),P('s_bird_03',.55,2.0),P('s_canary_03',.29,1.2,.92))
crick=lambda:rawf('s_cricket')
def bed(y,n):      # 錄音重複到夠長，接縫交叉淡化
    L=[y];
    while sum(map(len,L))-1.3*SR*len(L)<n:L.append(y)
    o=loop(L);return o[:n] if len(o)==n else np.interp(np.linspace(0,len(o)-1,n),np.arange(len(o)),o)
A={
'sea':lambda:lp(loop([rawf(x) for x in('4-182613-A-11','5-208810-A-11','4-204618-A-11','2-133863-A-11','4-182613-A-11')],1.6),5200,1),
'birds':lambda:scape(24,[(birdz,11,0,.9),(P('s_pigeon',0,1.02,.95),2,-7,2.)],3),
'night':lambda:scape(24,[(P('s_owl_hoot',0,1.75,.9),2,-6,5.),(P('s_frog',0,.97,.85),3,-10,2.)],5)+bed(rawf('3-134802-A-13',hpf=1500),24*SR)*db(-13),
'jungle':lambda:scape(24,[(P('s_toucan_01',4.56,5.3,1.),3,-4,2.),(P('s_parrot_chirp',.5,.96),2,-5,2.),(P('s_frog',0,.97,1.1),3,-7,1.5),(birdz,5,-3,1.),(P('s_quail',0,.9,.7),2,-6,2.)],8)+bed(rawf('3-134802-A-13',hpf=1800),24*SR)*db(-19),
'water':lambda:lp(bed(rawf('loop_river-01',2,24),20*SR),6000,1),
'under':lambda:scape(18,[(lambda i:put([(j*.09,whis([(0,300+60*((i+j)%4)),(1,760+90*((i*3+j)%4))],.08,[(0,0),(.3,1),(1,0)],h=.15),.5-.07*j) for j in range(3+i%3)]),12,-3,.9)],4,size=.9)+lp(bed(rawf('loop_river-01',2,24),18*SR),420)*db(-8),
'cave':lambda:scape(18,[(pick(P('3-156907-A-15',0,.5),P('1-50623-A-15',0,.6),P('3-164592-A-15',0,.7)),10,0,1.2)],6,far=-1,size=1.6),
'rain':lambda:lp(bed(rawf('1-21189-A-10'),12*SR),6500,1)}
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    for k in sys.argv[2:] or A:
        y=nrm(A[k]());y=np.tanh(y/.7)*.7;n=len(y);z=np.r_[y,y[:2205]]      # 後面多接一點開頭，解碼多出來的空白就不會被聽到
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','1','-i','-','-b:a','56k','-compression_level','0','-map_metadata','-1','-id3v2_version','0',f'{out}/a_{k}.mp3'],input=z.astype('<f4').tobytes(),check=True)
        sf.write(f'{out}/a_{k}.wav',y,SR);print(k,n,'%.1fs'%(n/SR),os.path.getsize(f'{out}/a_{k}.mp3')//1000,'KB',flush=True)
