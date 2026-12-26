"""一百隻動物的叫聲。每隻一行：真的錄音（R）或合成的。大老虎、大熊故意做得小隻一點，兩歲小孩聽了不會怕。"""
import glob,os
from syn import *
HERE=os.path.dirname(os.path.abspath(__file__))
def R(n,a=0,b=None,k=1.,hpf=70):return rec(glob.glob(f'{HERE}/raw/{glob.escape(n)}*')[0],a,b,k,hpf)
rep=lambda f,ts:put([(t,f(i)) for i,t in enumerate(ts)])
A_=[(850,5,1.),(1300,6,.8),(2900,8,.35)];O_=[(420,5,1.),(800,6,.7),(2600,8,.15)];U_=[(340,5,1.),(760,7,.35),(2300,8,.08)];E_=[(620,6,1.),(1900,7,.7),(2700,8,.4)];I_=[(360,6,.8),(2400,8,.7),(3200,8,.4)];N_=[(280,4,1.),(1100,6,.15),(2300,8,.06)]
sz=lambda F,k:[(f*k,q,a) for f,q,a in F]
def V(f,F,d,e,G=None,w=None,**k):      # 一聲：音高、嘴巴、多長、大小；G、w 是嘴巴張開的樣子
    x=vocal(hz(f,d),**k);y=morph(x,F,G,line(w,d)) if G else mouth(x,F);return y*line(e,d)
B=[(0,0),(.08,1),(.7,.9),(1,0)]      # 一般的一聲
def whis(f,d,e=B,h=.12,am=0,ad=.5):      # 哨音
    p=2*np.pi*np.cumsum(hz(f,d))/SR;y=np.sin(p)+h*np.sin(2*p)+h*.4*np.sin(3*p)
    if am:y*=1-ad*(.5+.5*np.sin(2*np.pi*am*np.arange(len(y))/SR))
    return y*line(e,d)
huff=lambda d=.16,k=1.:air(d,500*k,3200*k,[(0,0),(.25,1),(1,0)])
def hoot(f,d,e=B):return mouth(vocal(hz(f,d),tilt=2.1,jit=.004,shim=.04,breath=.05),U_,.3)*line(e,d)
glock=lambda f,d=.7:sum(a*np.sin(2*np.pi*f*k*np.arange(int(d*SR))/SR)*np.exp(-np.arange(int(d*SR))/SR*(5+3*k)) for k,a in((1,1),(2.76,.35),(5.4,.12)))
def trump(k=1.,d=1.05):      # 大象：鼻子吹喇叭
    f=[(0,330*k),(.16,560*k),(.5,640*k),(.8,600*k),(1,430*k)];x=vocal(hz(f,d),tilt=.72,jit=.02,shim=.16,rough=.35,rf=46,breath=.10);return mouth(x,[(900*k,3,1.),(1700*k,4,.9),(3100*k,5,.5)],.5)*line([(0,0),(.07,.8),(.5,1),(.85,.8),(1,0)],d)
def heehaw(k=1.):      # 驢子：吸氣尖尖的，吐氣低低的
    hi=lambda:V([(0,620*k),(.4,860*k),(1,780*k)],sz(I_,.9),.26,[(0,0),(.3,.7),(.8,.7),(1,0)],tilt=1.0,breath=.35,jit=.02);lo=lambda:V([(0,330*k),(.3,300*k),(1,215*k)],A_,.36,[(0,0),(.12,1),(.7,.9),(1,0)],tilt=.75,rough=.45,rf=38)
    return put([(0,hi(),.6),(.27,lo()),(.68,hi(),.6),(.95,lo(),.9)])
def quack(i=0,k=1.):return V([(0,310*k),(.2,350*k),(1,240*k)],[(1050*k**.4,5,1.),(1750*k**.4,6,.9),(2900,7,.4)],.17,[(0,0),(.06,1),(.5,.8),(1,0)],tilt=.55,rough=.4,rf=95,breath=.08)
def honk(f=420,d=.24,k=1.):return V([(0,f*.9),(.2,f*1.12),(.7,f*1.05),(1,f*.86)],sz([(700,4,1.),(1500,5,.8),(2700,6,.4)],k),d,[(0,0),(.08,1),(.75,.85),(1,0)],tilt=.7,rough=.2,rf=60)
def monk(f=430,k=1.):      # 猴子：嗚嗚啊啊
    oo=lambda i:V([(0,f*.85),(.5,f*1.15),(1,f*.95)],sz(U_,1.15*k),.17,B,tilt=1.5,breath=.06);aa=lambda i:V([(0,f*1.5),(.4,f*2.0),(1,f*1.35)],sz(A_,1.2*k),.2,B,tilt=.9,rough=.2,rf=70);return put([(0,oo(0),.8),(.21,oo(1),.85),(.46,aa(0)),(.7,aa(1))])
def seal(f=300,n=3):return rep(lambda i:V([(0,f*1.1),(.25,f*1.25),(1,f*.8)],sz([(560,4,1.),(1250,5,.8),(2500,6,.35)],1.),.2,[(0,0),(.05,1),(.6,.8),(1,0)],tilt=.6,rough=.5,rf=85,breath=.1),[i*.3 for i in range(n)])
def ribbit(f=520):return rep(lambda i:V([(0,f*.8),(.6,f*1.25),(1,f*1.1)],[(900,6,1.),(1900,7,.8),(3000,8,.3)],.2+.04*i,[(0,0),(.15,1),(.8,.9),(1,0)],tilt=.7,rough=.95,rf=48),[0,.25,.75,1.0][:4])
def chit(f=1100,n=9,r=17,k=1.):return rep(lambda i:V([(0,f*(1+.05*i%.2)),(.5,f*1.25),(1,f*.8)],sz(E_,1.3*k),.045,B,tilt=1.2,breath=.12),[i/r for i in range(n)])*1.
def bray(f=300,d=1.1,am=14):      # 企鵝：抖抖的喇叭
    x=vocal(hz([(0,f*.8),(.2,f*1.1),(.8,f*1.15),(1,f*.9)],d),tilt=.75,rough=.75,rf=am,breath=.05)+.7*vocal(hz([(0,f*.86),(.2,f*1.18),(.8,f*1.22),(1,f*.95)],d),tilt=.8,breath=0);return mouth(x,[(750,4,1.),(1600,5,.8),(2800,6,.35)])*line([(0,0),(.08,1),(.85,.9),(1,0)],d)
def meh(f=380,d=.75,vb=9,k=1.):      # 羊
    n=int(d*SR);t=np.arange(n)/SR;ff=hz([(0,f*.95),(.2,f*1.1),(1,f*.88)],d)*(1+.045*np.sin(2*np.pi*vb*t));x=vocal(ff,tilt=.8,breath=.07,shim=.05);return mouth(x,sz(E_,k))*(1-.45*(.5+.5*np.sin(2*np.pi*vb*t+1)))*line(B,d)
def growl(f=120,d=.9,k=1.):return V([(0,f*.8),(.3,f*1.3),(1,f*.8)],sz(A_,.75*k),d,[(0,0),(.2,1),(.6,.9),(1,0)],G=sz(O_,.8*k),w=[(0,1),(.3,0),(.7,.1),(1,1)],tilt=.55,rough=.6,rf=34,breath=.22,jit=.03)
def Q(n,L,k=1.,gap=.06,g=None,hpf=70):      # 剪幾段真的錄音接起來，中間隔 gap 秒
    t=0;o=[]
    for i,(a,b) in enumerate(L):x=R(n,a,b,k[i] if isinstance(k,(list,tuple)) else k,hpf);o.append((t,x,g[i] if g else 1));t+=len(x)/SR+gap
    return put(o)
jing=lambda n=5,g=.16:[(.05+.16*i,glock(3300+380*(i%3),.35),g) for i in range(n)]
am=lambda x,r,d:x*(1-d*(.5+.5*np.sin(2*np.pi*r*np.arange(len(x))/SR)))
C={
# 0 台灣
'bear':lambda:R('s_bear_01',k=1.18),'cat':lambda:R('4-133047-A-5',2.54,3.51),'deer':lambda:R('lamb-01',0,1.3,1.42),
'bird':lambda:Q('4-188287-A-9',[(.03,.34)]*3,1.35,.03),'pang':lambda:Q('s_gorilla_grunt',[(1.06,1.28),(1.35,1.59),(2.34,2.53)],1.4,.05,[.8,.9,.8]),
# 1 義大利
'hog':lambda:put([(0,Q('s_pig_snort',[(0,.19)]*3,1.9,.05),.8),(.5,R('s_mouse',.0,.29,1.1),.7)]),'wolf':lambda:R('s_wolf_howl',.3,3.0,1.45),'fox':lambda:R('s_coyote_howl',.03,1.25,1.3),
'hare':lambda:Q('rubber_toy-01',[(0,.3),(0,.34)],[1.5,1.35],.05),'boar':lambda:R('3-257858-A-2',2.76,3.8,.86),
# 2 肯亞
'gir':lambda:R('s_giraffe_hum',.5,2.3,1.7,55),'zeb':lambda:R('s_zebra',.0,1.42),'lion':lambda:R('s_lion_bellow',.03,1.3,1.12),'ele':lambda:R('s_elephant_trumpet',.03,1.5),'hip':lambda:Q('3-257858-A-2',[(2.76,3.11)]*3,[.6,.56,.52],.07),
# 3 日本
'monkey':lambda:R('s_monkey_03',.05,1.2),'dog':lambda:R('s_dog_bark'),'owl':lambda:Q('s_owl_hoot',[(0,.27),(.28,.85),(1.24,1.72)],1.05,.07),'crane':lambda:am(Q('s_seagull_01',[(3.27,3.81),(3.86,4.42)],.8,.06),27,.75),'turtle':lambda:put([(0,R('s_horse_snort_02',k=1.25),.7),(.5,R('s_yak',k=1.35),.5)]),
# 4 巴西
'sloth':lambda:R('kitten-mew-1',k=.95),'toucan':lambda:Q('s_toucan_01',[(4.56,4.79),(5.09,5.30),(6.09,6.40)],1.,.1),'capy':lambda:Q('s_quail',[(0,.27),(.6,.91)],.8,.08),'jaguar':lambda:Q('s_jaguar_saw',[(.03,.4),(.65,1.2)],1.1,.05),'parrot':lambda:put([(0,R('s_parrot_01')),(.62,R('s_parrot_chirp',.54,.96),.8)]),
# 5 冰島
'polar':lambda:R('s_bear_02'),'puffin':lambda:am(lp(R('s_cow_moo_02',.1,1.7,1.55),2200),21,.55),'seal':lambda:Q('s_sea_lion_01',[(.02,.7),(.02,.6)],[1.15,1.22],.04),'rein':lambda:put([(0,Q('s_pig_snort',[(0,.19)]*2,.72,.1)),*jing()]),'whale':lambda:R('s_whale',.05,2.84,1.12),
# 6 墨西哥
'donkey':lambda:put([(0,R('pig-squeal-01',.35,.62,1.05),.55),(.26,R('s_sea_lion_03',.05,.6,1.25)),(.74,R('pig-squeal-01',.35,.62,1.1),.55),(1.0,R('s_sea_lion_03',.05,.7,1.15))]),
'arma':lambda:Q('s_pig_snort',[(0,.19)]*4,[1.6,1.5,1.7,1.45],.05),'cham':lambda:put([(0,air(.28,2200,7000,[(0,0),(.3,1),(1,0)]),.4),(.36,whis([(0,500),(.5,1500),(1,2400)],.09),.8),(.45,click(900,14))]),'snake':lambda:R('s_snake_rattle',.3,1.5),'bat':lambda:R('s_bat_01',0,1.3),
# 7 土耳其
'camel':lambda:R('s_camel_01',1.0,2.4,1.12),'goat':lambda:put([(0,R('s_goat_bleat_01')),(.6,R('s_goat_bleat_01',k=.93),.95)]),'hed':lambda:R('s_peacock_01',1.53,2.8),'stork':lambda:R('bird-woodpecker-01',0,1.4,.9),'mole':lambda:Q('s_mouse',[(.0,.29),(.28,.6)],.95,.05),
# 8 澳洲
'roo':lambda:put([(0,R('s_boing',0,.9,1.1)),(.55,R('s_boing',0,.9,1.25),.7)]),'koala':lambda:Q('s_gorilla_snarl_02',[(0,.7),(.7,1.4)],1.05,.04),'platy':lambda:Q('s_duck_quack_03',[(.04,.32)]*2,[.74,.7],.08),'emu':lambda:Q('s_owl_hoot',[(0,.27)]*3,.5,.1),
'dolph':lambda:put([(0,R('s_dolphin_chirp',.3,1.15),.9),(.86,R('s_dolphin_click',2.57,3.0),.7)]),
# 9 埃及
'croc':lambda:put([(0,R('alligator-1',.0,1.2,1.35)),(.93,click(520,16,1.6),1.1)]),'scarab':lambda:R('1-46938-A-7',1.6,2.31,.85),'ibis':lambda:Q('s_seagull_01',[(3.27,3.53),(3.56,3.82),(3.86,4.12)],.72,.05),
'mummy':lambda:put([(0,R('2-110011-A-5',0,1.09)),(.42,R('2-110011-A-5',0,1.09),.22),(.8,R('2-110011-A-5',0,1.09),.07)]),'cobra':lambda:Q('s_coyote_howl',[(.03,.55),(.03,.45)],[1.9,2.0],.06),
# 10 法國
'poodle':lambda:Q('dog-small-bark-1',[(0,.32),(0,.32)],[1.02,1.1],.05),'rooster':lambda:R('1-44831-A-1',.02,1.93),'duck':lambda:Q('s_duck_quack_03',[(.04,.32)]*3,[1.,1.05,.97],.03),'mouse':lambda:Q('rat-squeak-02',[(.2,.45),(.5,.71),(1.03,1.21)],1.1,.05),'swan':lambda:Q('s_penguin_02',[(0,.47)]*2,[1.08,1.0],.06),
# 11 泰國
'tiger':lambda:R('s_tiger_snarl_02',.12,1.5,1.03),'gecko':lambda:Q('s_frog',[(0,.2),(.63,.97)]*2,[1.6,1.05]*2,.03),'gibbon':lambda:Q('s_quail',[(0,.27),(0,.27),(0,.27),(.6,.91)],[.42,.47,.53,.5],.02),'otter':lambda:Q('rat-squeak-02',[(0,.2),(.79,.95),(1.56,1.72),(2.11,2.27)],1.0,.04),'panthai':lambda:R('s_elephant_trumpet',.03,1.5,1.55),
# 12 美國
'buffalo':lambda:R('s_cow_moo_01',.05,1.1,.74),'racoon':lambda:R('s_raccoon_chatter'),'eagle':lambda:Q('s_seagull_01',[(3.27,3.53),(3.56,3.8),(3.86,4.1),(4.17,4.4),(4.47,4.7)],1.45,.02),
'beaver':lambda:put([(0,R('s_gorilla_grunt',1.81,2.07,1.6),.8),(.24,R('s_gorilla_grunt',2.34,2.53,1.6),.8),(.5,R('water-slosh-01',0,.7,1.2))]),'horse':lambda:R('horse-whinny-01',.05,1.75),
# 13 摩洛哥
'macaque':lambda:R('s_monkey_02',.02,.9,1.2),'meer':lambda:Q('s_puppy_bark',[(.1,.29),(.6,.79),(1.06,1.26),(.6,.79)],1.45,.05),'tort':lambda:R('s_yak',k=1.05),'raven':lambda:Q('s_owl_hoot',[(.0,.2)]*3,1.5,.05),'lizard':lambda:Q('s_hyena_02',[(.13,.3),(.26,.69),(.68,.97)],1.55,.0),
# 14 紐西蘭
'sheep':lambda:R('1-121951-A-8',.75,1.77),'kiwib':lambda:Q('s_parrot_whistle',[(0,.47)]*2,[1.,1.06],.05),'kea':lambda:Q('penguin-2',[(0,.5),(.76,1.22)],1.3,.05),'cow':lambda:R('3-163727-A-3',0,1.75),'bee':lambda:R('s_bees',2.2,3.4),
# 15 英國
'corgi':lambda:R('2-118964-A-0',.14,1.02),'squi':lambda:Q('s_squirrel_02',[(0,.22),(.37,.61),(.67,.87),(1.07,1.32)],1.1,.05),'badger':lambda:R('s_gorilla_snarl_01',0,1.09,1.35),'swallow':lambda:Q('s_canary_03',[(.29,.7),(.75,1.21),(1.5,1.88)],1.,.03),
'unicorn':lambda:put([(0,R('s_horse_neigh_01',0,1.29,1.12),.9)]+[(.12+.09*i,glock(f,.6),.16) for i,f in enumerate((1568,1976,2349,3136,3951))]),
# 16 印度
'bengal':lambda:R('s_lion_bellow',.03,1.3,1.95),'mongoose':lambda:R('s_raccoon_chatter_baby_02',0,.95,1.35),'rhino':lambda:put([(0,R('s_horse_snort_01',.1,1.0,.95)),(.8,R('pig-squeal-01',.35,.75,.8),.45)]),'cobra2':lambda:R('snake-cobra-1',.2,1.5),'elep2':lambda:R('elephant-2',k=1.12),
# 17 秘魯
'llama':lambda:lp(R('s_cow_moo_02',.1,1.7,1.75),1100),'guinea':lambda:Q('s_peacock_02',[(0,.38),(.48,.79),(1.23,1.55)],1.,.03),'condor':lambda:Q('s_vulture',[(0,.4),(.79,1.14)],.78,.06),'spect':lambda:R('s_bear_01',.05,1.05,1.5),'frog':lambda:Q('s_frog',[(0,.33),(.63,.97),(0,.33)],1.05,.09),
# 18 馬達加斯加
'lemur':lambda:R('s_monkey_01'),'fossa':lambda:put([(0,R('cat-purr-1',.3,1.2)),(.85,R('kitten-meow-1',k=.95),.9)]),'tenrec':lambda:Q('s_squirrel_01',[(0,.22),(.28,.49),(0,.22)],1.45,.05),
'butter':lambda:put([(i*.085,air(.06,700,3500,B),.35) for i in range(9)]+[(.1+.17*i,glock(f,.6),.4) for i,f in enumerate((1319,1568,2093,2637))]),'crab':lambda:put([(t,click(1900 if i%2 else 1450,8,1.4)) for i,t in enumerate((0,.11,.3,.41,.6,.71))]),
# 19 南極
'empe':lambda:am(Q('penguin-2',[(0,.5),(.76,1.22),(0,.5)],[.82,.8,.76],.0),15,.6),'orca':lambda:Q('s_whale',[(3.3,3.82),(.05,.55),(3.3,3.82)],[1.7,1.55,1.9],.05),'walrus':lambda:put([(0,R('s_sea_lion_03',.03,1.2,.88)),(1.0,whis([(0,900),(.5,1250),(1,1150)],.28,h=.2),.25)]),
'squid':lambda:put([(t,whis([(0,f),(1,f*2.1)],.07,[(0,0),(.3,1),(1,0)],h=.2)) for t,f in((0,380),(.1,520),(.26,430),(.36,640),(.46,560),(.64,480))]),'peng100':lambda:Q('chicken-chick-1',[(0,.59)]*2,[1.,1.08],.04),
# 採食材的母雞（不是客人）
'henw':lambda:R('4-232495-A-6',.27,1.5)}
TOP={'tiger':1.5,'wolf':1.9,'rooster':1.95,'whale':2.2,'donkey':1.5,'horse':1.6,'cow':1.5,'swallow':1.3}      # 可以比較長的
def make(k):
    seed(sum(map(ord,k)));x=lp(C[k](),8500 if k in('snake','cobra2','cat') else 7000);return done(x,top=TOP.get(k,1.35),wet=-13 if k in('whale','orca','dolph','mummy') else -19,size=.55 if k in('whale','orca','dolph') else .22)

if __name__=='__main__':      # python3 calls.py [名字 名字]：算好存成 mp3/，不寫名字就是全部
    import subprocess;os.makedirs(HERE+'/mp3',exist_ok=True);n=0
    import sys
    for k in sys.argv[1:] or C:
        x=make(k);p=f'{HERE}/mp3/{k}.mp3';subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','1','-i','-','-b:a','64k','-write_xing','0',p],input=x.astype('<f4').tobytes(),check=True);n+=os.path.getsize(p)
    print(len(C),'calls',n//1000,'KB')
