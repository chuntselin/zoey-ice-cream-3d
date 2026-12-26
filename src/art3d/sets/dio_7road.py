# things on the road: umbrellas, ducks and penguins, bushes, clouds, things to pick up, the big stone, the little bridge and its river. 1 m = 100 units of the game
def umbr7(cols,open_=True):
    WD=m('#c98d55')
    if not open_:
        tube([(0,0,1.10),(0,0,-1.55)],.045,WD);tube([(0,0,-1.50),(0,0,-1.68),(.05,0,-1.80),(.15,0,-1.84),(.25,0,-1.78),(.28,0,-1.62)],.052,WD);n=8
        for i in range(n):
            a=TAU*i/n;pts=[(R*math.cos(a+t*1.1),R*.8*math.sin(a+t*1.1),1.12-2.06*t) for t,R in((0,.02),(.2,.07),(.45,.125),(.7,.165),(.9,.18),(1,.17))];tube(pts,.082,m(cols[i%2]))
        tube([(.20*math.cos(a),-.0+.17*math.sin(a),-.66) for a in[TAU*j/30 for j in range(30)]],.045,m('#fff6e6'),cyc=True);ball((0,0,1.17),.05,mat('#ffd34d',.3,coat=.5),n=16);return
    n=12;K=9;R0=2.12;H_=1.12
    for i in range(n):
        v=[];f=[];a0,a1=TAU*i/n,TAU*(i+1)/n
        for j in range(K+1):
            t=j/K
            for q in range(7):
                u=q/6;a=a0+(a1-a0)*u;s=math.sin(math.pi*u);r=R0*math.sin(t*math.pi/2)*(1-.035*s*t);z=H_*math.cos(t*math.pi/2)**.92+.05*s*t*(1.2-t)+.12*s*t**5;v.append((r*math.cos(a),r*math.sin(a),z))
        f=[(j*7+q,(j+1)*7+q,(j+1)*7+q+1,j*7+q+1) for j in range(K) for q in range(6)];o=link('u',mesh(v,f),mat(cols[i%2],.62,sheen=.3));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.022
        tube([(R0*math.sin(t*math.pi/2)*math.cos(a0),R0*math.sin(t*math.pi/2)*math.sin(a0),H_*math.cos(t*math.pi/2)**.92+.018) for t in[j/9 for j in range(10)]],.020,m(blend3(cols[0],'#ffffff',.25)));ball((R0*1.005*math.cos(a0),R0*1.005*math.sin(a0),.0),.045,mat('#ffd34d',.3,coat=.5),n=12)
    tube([(0,0,1.0),(0,0,-1.45)],.042,WD);tube([(0,0,-1.40),(0,0,-1.66),(.05,0,-1.78),(.15,0,-1.82),(.25,0,-1.76),(.28,0,-1.60)],.050,WD);ball((0,0,1.20),.075,mat('#ffd34d',.3,coat=.5),n=20);tube([(0,0,1.10),(0,0,1.22)],.035,WD)
def blend3(a,b,t):
    A=[int(a[i:i+2],16) for i in(1,3,5)];B=[int(b[i:i+2],16) for i in(1,3,5)];return '#%02x%02x%02x'%tuple(round(p+(q-p)*t) for p,q in zip(A,B))
@toy('umb0',.86,1.30,1.95,light=SOFTL,pitch=5.,catch=False)
def _():umbr7(('#ff8fa8','#ffb6c6'),False)
@toy('umb1',4.4,1.45,1.95,light=SOFTL,pitch=7.,catch=False)
def _():umbr7(('#ff8fa8','#fff6ea'))
for i_,c_ in enumerate(('#8fd3ee','#ffd34d','#a5d6a0','#c89af0')):
    def f_(c=c_):umbr7((c,'#fffaf0'))
    toy('umf%d'%i_,4.4,1.45,1.95,light=SOFTL,pitch=7.,catch=False)(f_)
def eye3(x,y,z,r=.05):ball((x,y,z),r,mat('#33262a',.18,coat=.7),(1,.6,1.12),n=22);ball((x-r*.28,y-r*.55,z+r*.38),r*.28,mat('#ffffff',.4,emit='#ffffff',power=.6),n=10)
def duckie(mom):
    B=m('#fffaf2' if mom else '#ffe07a');W_=m('#f3e8d4' if mom else '#ffcf4e');O=mat('#ff9f45',.4,coat=.3)
    egg((-.06,0,.235),(.30,.22,.205),B,(0,.12,0),40);egg((-.33,0,.34),(.12,.085,.075),B,(0,.75,0),24)
    egg((.14,-.03,.50),(.225,.205,.205),B,n=40);egg((-.09,-.185,.255),(.165,.06,.105),W_,(0,.22,0),28)
    [tube([(.10+.03*k,0,.685),(.08+.05*k,0,.76),(.04+.07*k,0,.80)],.018,B) for k in(-1,0,1)] if not mom else None
    egg((.385,-.05,.465),(.115,.085,.036),O,(0,.10,0),24);egg((.375,-.05,.440),(.085,.070,.024),m('#ef8a30'),(0,.10,0),20)
    eye3(.235,-.195,.535,.040);egg((.13,-.215,.455),(.045,.02,.030),m('#ffb0a0'),n=14)
    for s in(-1,1):tube([(.02+.13*s,-.03*s,.08),(.03+.13*s,-.03*s,.02)],.022,O);egg((.075+.13*s,-.03*s-.02,.018),(.075,.055,.018),O,n=16)
    if mom:[egg((.03+k*.062,-.10,.715),(.072,.04,.050),mat('#ff8fa8',.45),(0,k*.45,0),20) for k in(-1,1)];ball((.03,-.13,.715),.030,mat('#ff6f8f',.4),n=14)
def pengy(mom):
    D_=m('#454f6e' if mom else '#aeb9cc');W_=m('#ffffff');O=mat('#ff9f45',.4,coat=.3)
    egg((0,0,.30),(.225,.20,.285),D_,n=40);egg((.03,-.075,.275),(.165,.145,.235),W_,n=36);egg((.02,0,.60),(.225,.205,.195),D_,n=40)
    for k in(-1,1):egg((.05+.085*k,-.115,.585),(.105,.10,.115),W_,(0,k*.2,0),26)
    egg((.05,-.10,.53),(.13,.11,.075),W_,n=26);egg((.075,-.235,.555),(.052,.055,.028),O,(0,.1,0),18)
    for k in(-1,1):eye3(.065+.088*k,-.205,.615,.036);egg((.065+.135*k,-.195,.545),(.035,.02,.024),m('#ffb0b8'),n=14)
    for k in(-1,1):egg((k*.235,-.02,.34),(.055,.10,.17),D_,(0,-k*.32,0),24);egg((.02+.10*k,-.09,.018),(.085,.10,.022),O,n=18)
    if mom:[egg((.05+k*.062,-.175,.425),(.068,.04,.046),mat('#ff8fa8',.45),(0,k*.45,0),20) for k in(-1,1)];ball((.05,-.205,.425),.028,mat('#ff6f8f',.4),n=14)
for k_,f_ in(('duk0',lambda:duckie(0)),('duk1',lambda:duckie(1)),('png0',lambda:pengy(0)),('png1',lambda:pengy(1))):toy(k_,1.1,.90,.12,light=SOFTL,pitch=9.)(f_)
def pondy(ice):
    a=lathe((0,0,-.02),[(1.02,0),(1.04,.03),(.99,.05),(0,.05)],mat('#bfe6f5' if ice else '#7fcdea',.10,coat=.8),n=70,sc=(1,.86,1));q=RG(3)
    for i in range(26):
        t=TAU*i/26;r=1.05+.03*sr(i);rock(r*math.cos(t),r*.86*math.sin(t),.085+.03*sr(i+4),'#ffffff' if ice else ['#cfc8c0','#ded7cd','#bdb6b2'][i%3],i)
    if not ice:
        for x,y,k in((-.55,-.28,1),(.62,.30,.8),(-.25,.42,.7)):cyl((x,y,.045),.15*k,.022,m('#7cc46c'),n=26,b=.008);ball((x+.03,y,.085),.045*k,m('#ffb6cc'),n=14)
        for x in(-.92,.98):[tube([(x+.05*j,.35,.0),(x+.06*j,.34,.26+.07*(j%2)),(x+.09*j,.33,.42+.07*(j%2))],.014,m('#7cb86a')) for j in range(3)];[egg((x+.09*j,.33,.46+.07*(j%2)),(.028,.028,.075),m('#a8764a'),n=12) for j in range(3)]
    else:[egg((x,y,.03),(.18*k,.12*k,.05),m('#ffffff'),n=20) for x,y,k in((-.5,-.2,1),(.45,.3,.8))]
toy('dpnd',2.5,.72,.52,light=SOFTL,pitch=19.,catch=False)(lambda:pondy(0))
toy('ipnd',2.5,.72,.52,light=SOFTL,pitch=19.,catch=False)(lambda:pondy(1))
def bushp(part,kind):
    C=dict(g=('#a8e07c','#bdec94','#93d268'),s=('#ffffff','#f3f8fd','#e4eef8'),b=('#f6dda6','#f0cf90','#fbe8bd'))[kind];S_=-1 if part==0 else 1
    L=[(S_*.50,.30,.37,.35),(S_*.18,.60,.37,.35),(S_*.70,.17,.20,.19)] if part<2 else[(0,.24,.44,.29),(-.36,.15,.24,.18),(.36,.15,.24,.18)];Y0=0 if part<2 else -.24
    for i,(x,z,a,b) in enumerate(L):
        egg((x,Y0,z),(a,a*.72,b),m(C[i%2]),n=40)
        if kind=='g':
            for j in range(26):
                u=j*2.4;w=math.acos(1-1.5*(j+.5)/26);X,Z=x+a*math.sin(w)*math.cos(u),z+b*math.sin(w)*math.sin(u);Y=Y0-a*.72*max(0,math.cos(w))
                if Z>.03:egg((X,Y-.01,Z),(.085,.045,.060),m(C[(j+i)%3]),(0,u,0),12)
    if kind=='g':
        for j,(x,z) in enumerate((((S_*.66,.42),(S_*.16,.80),(S_*.36,.24),(S_*.42,.60)) if part<2 else((-.26,.30),(.10,.36),(.36,.22)))):Y=Y0-.33;[egg((x+.075*math.cos(a),Y,z+.075*math.sin(a)),(.060,.026,.060),m(['#ff9fbc','#ffffff','#ffd98a','#d9b8ff'][(j+part)%4]),n=12) for a in[TAU*k/5 for k in range(5)]];ball((x,Y-.025,z),.045,m('#ffd34d'),n=12)
    if kind=='s':[ball((x,Y0-.26,z),.04,m('#eaf3fb'),n=10) for x,z in((S_*.3,.5),(S_*.6,.36))]
    if kind=='b' and part==2:shell3(-.02,-.52,.24,.62,'#ffb3c0')
def shell3(x,y,z,k,c):
    M=mat(c,.45,coat=.3);W_=m('#fffaf4')
    for j in range(7):a=-1.15+2.3*j/6;egg((x+.20*k*math.sin(a),y-.02*(3-abs(j-3))*k,z+(-.20+.25*math.cos(a))*k),(.088*k,.075*k,.28*k),M,(0,a,0),22)
    for s in(-1,1):egg((x+s*.10*k,y-.03,z-.27*k),(.10*k,.05*k,.05*k),M,(0,s*.3,0),16)
    egg((x,y-.05*k,z-.20*k),(.14*k,.07*k,.07*k),W_,n=18)
for kd in 'gsb':
    for pt in range(3):toy(f'bs{kd}{pt}',2.0,1.02,.10,light=SOFTL,pitch=8.,catch=pt==2)(lambda pt=pt,kd=kd:bushp(pt,kd))
def cloudy(c1,c2):
    for i,(x,z,a,b) in enumerate(((-.74,-.08,.50,.40),(.74,-.08,.50,.40),(-.34,.28,.54,.48),(.34,.34,.56,.50),(0,-.12,.84,.40),(-1.10,-.18,.28,.24),(1.10,-.18,.28,.24),(-.42,-.30,.44,.26),(.42,-.30,.44,.26),(0,.10,.60,.44))):egg((x,-.05*(i%3)-(.22 if i in(4,9) else 0),z),(a,a*.62,b),m([c1,c2][i%2],.9),n=44)
toy('gcld',2.9,.98,.70,light=SOFTL,pitch=4.,catch=False)(lambda:cloudy('#8b94b0','#949db8'))
toy('wcld',2.9,.98,.70,light=SOFTL,pitch=4.,catch=False)(lambda:cloudy('#ffffff','#fbfdff'))
@toy('sunf',2.7,1.35,1.35,light=SOFTL,pitch=3.,catch=False)
def _():
    M=mat('#ffd64f',.5,coat=.2,emit='#ffc02e',power=.25);egg((0,0,0),(.68,.46,.68),M,n=56);n=12
    for i in range(n):a=TAU*i/n;egg((.98*math.cos(a),.02,.98*math.sin(a)),(.20,.10,.105),mat(['#ffc23d','#ffb02e'][i%2],.5,coat=.2,emit='#ffa51e',power=.2),(0,-a,0),24)
SHC_=('#ffb3c0','#ffd98a','#c9b5f0');STC_=('#ffd34d','#ffb3c8','#8fd8ff');FLC_=('#ff9fbc','#ffffff','#ffd98a')
def flowr(c):
    tube([(.02,.05,-.02),(.03,.04,-.22),(.05,.02,-.42)],.032,m('#6aae52'));egg((.15,.0,-.30),(.13,.04,.06),m('#7cc46c'),(0,-.55,0),18);egg((-.06,.0,-.36),(.10,.04,.05),m('#7cc46c'),(0,.6,0),18)
    for k in range(6):a=k*TAU/6+.26;egg((.205*math.cos(a),-.02,.04+.205*math.sin(a)),(.145,.07,.115),m(c),(0,-a,0),24)
    ball((0,-.07,.04),.115,m('#ffc531'),(1,.7,1),n=26);[ball((.06*math.cos(a),-.145,.04+.06*math.sin(a)),.018,m('#ffdf7a'),n=8) for a in[TAU*j/6 for j in range(6)]]
def nuty():
    egg((0,0,-.09),(.215,.20,.245),mat('#dfa05c',.35,coat=.5),n=44);cone(0,0,-.35,.05,.06,m('#c98848'));lathe((0,0,.02),[(.255,0),(.27,.05),(.23,.15),(.12,.225),(0,.24)],m('#8f6038'),n=44)
    for r in range(4):
        for j in range(16-r*3):a=TAU*(j+.5*(r%2))/(16-r*3);R=(.268,.250,.195,.12)[r];egg((R*math.cos(a),R*math.sin(a),.05+.055*r),(.045,.035,.03),m(['#a06e42','#8f6038'][(j+r)%2]),(0,0,a),10)
    tube([(0,0,.24),(.03,0,.33),(.07,0,.38)],.026,m('#8f6038'))
def snowy_():
    ball((0,0,0),.33,m('#ffffff'),n=44);W_=mat('#9fd3ee',.4,coat=.4)
    for k in range(3):a=k*math.pi/3;tube([(-.17*math.cos(a),-.33,-.17*math.sin(a)),(.17*math.cos(a),-.33,.17*math.sin(a))],.022,W_)
    for k in range(6):a=k*math.pi/3;[tube([(.11*math.cos(a),-.33,.11*math.sin(a)),(.11*math.cos(a)+.055*math.cos(a+s),-.33,.11*math.sin(a)+.055*math.sin(a+s))],.016,W_) for s in(-.9,.9)]
def stary(c):
    star3(0,0,0,.44,c,.32)
    for s in(-1,1):eye3(s*.085,-.155,.03,.036);egg((s*.17,-.14,-.03),(.045,.02,.03),m('#ff9f8a'),n=12)
    tube([(-.045,-.165,-.045),(-.02,-.17,-.07),(.02,-.17,-.07),(.045,-.165,-.045)],.012,m('#6a4030'))
for i_ in range(3):
    toy(f'shl{i_}',1.0,.46,.46,light=SOFTL,pitch=4.,catch=False)(lambda i_=i_:shell3(0,0,.02,1.05,SHC_[i_]));toy(f'str{i_}',1.0,.46,.46,light=SOFTL,pitch=3.,catch=False)(lambda i_=i_:stary(STC_[i_]));toy(f'flw{i_}',1.0,.46,.50,light=SOFTL,pitch=5.,catch=False)(lambda i_=i_:flowr(FLC_[i_]))
toy('nut3',1.0,.46,.46,light=SOFTL,pitch=6.,catch=False)(nuty);toy('snw3',1.0,.46,.46,light=SOFTL,pitch=4.,catch=False)(snowy_)
def wob(a,t):return 1+.035*math.sin(a*3+1)+.02*math.sin(a*5+t*4)
@toy('stn3',1.9,.86,.86,light=SOFTL,pitch=6.,catch=False)
def _():o=ball((0,0,0),.76,m('#bcb7c2',.9),(1.,.86,.97),n=64);[egg((x,-.52-.02*i,z),(r,.16,r*.8),m('#a9a3b0',.9),n=20) for i,(x,z,r) in enumerate(((.44,-.34,.12),(-.48,-.40,.095),(.30,.50,.085),(-.12,-.58,.10),(-.58,.12,.07)))]
@toy('stnm',1.9,.95,.95,light=SOFTL,pitch=6.,catch=False)
def _():
    for i,(x,z,a) in enumerate(((-.46,.55,.24),(-.20,.68,.26),(.10,.72,.24),(.36,.62,.18),(-.62,.36,.15))):egg((x,-.18,z),(a,.42,a*.55),m(['#94cc7c','#82be6c'][i%2]),(0,-(x)*.9 if x<0 else -x*.9,0),26)
    for x,z in((-.30,.80),(.18,.86)):tube([(x,-.3,z-.10),(x+.02,-.3,z+.03)],.012,m('#6aae52'));[egg((x+.02+.035*math.cos(a),-.33,z+.06+.035*math.sin(a)),(.028,.016,.028),m('#fff'),n=10) for a in[TAU*k/5 for k in range(5)]];ball((x+.02,-.35,z+.06),.02,m('#ffd34d'),n=10)
@toy('stns',1.9,.98,.95,light=SOFTL,pitch=6.,catch=False)
def _():[egg((x,-.10,z),(a,.52,a*.62),m('#ffffff'),n=30) for x,z,a in((-.42,.58,.34),(0,.72,.42),(.42,.58,.32))]
def bridge(depth,pit):
    N=30;hz=lambda u:.54*math.sin(math.pi*u);c1,c2=m('#e9bf86'),m('#dca869');R_=m('#c98d55');q=RG(2);D=depth
    for i in range(N):
        u=(i+.5)/N;x=6*u;sl=math.atan2(.54*math.pi*math.cos(math.pi*u),6);o=box((x,-D/2,hz(u)-.05),(6/N*.93/math.cos(sl),D,.085),[c1,c2,m('#e3b478')][i%3],.022,3);o.rotation_euler=(0,-sl,0)
    tube([(6*u,-D-.01,hz(u)-.13) for u in[j/24 for j in range(25)]],.085,R_);tube([(6*u,-.02,hz(u)-.13) for u in[j/24 for j in range(25)]],.07,R_)
    for u in(0,.2,.4,.6,.8,1):x=6*u;tube([(x,-.03,hz(u)-.05),(x,-.03,hz(u)+.62)],.060,R_);ball((x,-.03,hz(u)+.66),.085,m('#ffd77a'),n=18)
    for z,r in((.50,.055),(.26,.038)):tube([(6*u,-.03,hz(u)+z) for u in[j/24 for j in range(25)]],r,m('#e6b27a'))
    for u in(.27,.73):tube([(6*u,-D+.02,hz(u)-.15),(6*u,-D+.02,-1.6)],.10,R_)
toy('brgL',6.5,1.55,1.30,light=SOFTL,pitch=15.,catch=False)(lambda:on2(-3.0,lambda:bridge(1.80,15)))
toy('brgP',6.5,1.55,2.70,light=SOFTL,pitch=26.,catch=False)(lambda:on2(-3.0,lambda:bridge(4.45,26)))
@toy('brgq',.42,.72,.20,light=SOFTL,pitch=10.,catch=False)
def _():tube([(0,0,-.10),(0,0,.44)],.078,m('#c98d55'));ball((0,0,.52),.13,mat('#ffd34d',.4,coat=.4),n=26)
def river(ice):
    sp=math.sin(math.radians(34));X0=lambda t:1.18-1.0*min(1,t)**.6;q=RG(9);Y=lambda t:-t*4.2/sp*.80;edge=lambda j,s:X0(j/34*1.42)+.05*math.sin(j*1.3+s*2)
    a=water(0,1,0,1,'#c3e6f4' if ice else '#86d2ec',0.);M=a.data.materials[0];bpy.data.objects.remove(a);n=34;v=[];f=[]
    for j in range(n+1):y=Y(j/n*1.42);v+=[(edge(j,0),y,0),(6-edge(j,1),y,0)]
    f=[(2*j,2*j+2,2*j+3,2*j+1) for j in range(n)];link('w',mesh(v,f),M,smooth=False)
    for s in(0,1):
        for j in range(36):
            t=(j+.4*q.random())/36*1.42;y=Y(t);x=X0(t)+q.uniform(-.06,.05);rock(x if s==0 else 6-x,y,.11+.07*q.random(),'#ffffff' if ice else ['#cfc8c0','#ded7cd','#bdb6b2'][j%3],j+s*40)
        if not ice:
            for j in range(11):t=.05+.12*j;y=Y(t);x=X0(t)-.13;tuft(x if s==0 else 6-x,y,['#7cc070','#8fcf7e'][j%2],.20,j)
    waves(1.6,4.4,-1.2,5,1);waves(1.2,4.8,-3.0,7,2);waves(1.0,5.0,-4.8,7,3)
    if not ice:
        for x,y in((1.9,-1.9),(4.3,-3.3),(1.6,-4.4)):cyl((x,y,.02),.20,.022,m('#7cc46c'),n=28,b=.008);[egg((x+.05*math.cos(a),y+.05*math.sin(a),.07),(.055,.03,.03),m('#ffb6cc'),(0,-.5,a),12) for a in[TAU*k/6 for k in range(6)]];ball((x,y,.08),.03,m('#ffd34d'),n=10)
    else:[egg((x,y,.02),(.40,.26,.06),m('#ffffff'),n=26) for x,y in((2.0,-2.0),(4.0,-3.4),(2.2,-4.8))]
toy('riv3',6.4,.10,4.3,light=SOFTL,pitch=34.,catch=False)(lambda:on2(-3.0,lambda:river(0)))
toy('riv4',6.4,.10,4.3,light=SOFTL,pitch=34.,catch=False)(lambda:on2(-3.0,lambda:river(1)))
def on2(dx,fn):
    sc=bpy.context.scene.collection;a=set(sc.objects);fn()
    for o in list(sc.objects):
        if o not in a and o.parent is None:o.location.x+=dx
@toy('fsh3',1.1,.40,.36,light=SOFTL,pitch=4.,catch=False)
def _():
    B=mat('#ff9f45',.35,coat=.4);egg((.06,0,0),(.27,.13,.20),B,n=40)
    for s in(-1,1):egg((-.29,0,s*.085),(.15,.04,.07),B,(0,s*.65,0),20)
    egg((.04,0,.19),(.12,.03,.07),m('#ffbf6a'),(0,.2,0),18);egg((.0,-.12,-.03),(.085,.03,.055),m('#ffbf6a'),(0,.3,0),16);egg((.12,-.06,-.10),(.16,.10,.08),m('#ffe3b8'),n=22);eye3(.19,-.118,.04,.040)
    [egg((x,-.112,.0),(.016,.04,.12),m('#fff0d8'),(0,.12,0),14) for x in(-.115,-.045)]
