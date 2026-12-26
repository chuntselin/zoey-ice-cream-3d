# gathering on every island: a tree to shake, roots to pull, pods to knock open, a hen, a tub of grapes, snow, a pond of cranberries, cactus, roses, vanilla
def leafy(x,y,z,rx,rz,n,cols,k=1.,seed=1):
    """a round head of leaves, small leaves over big soft balls"""
    q=RG(seed)
    for i in range(7):a=TAU*i/7+.3;egg((x+rx*.52*math.cos(a),y+.10*math.sin(a),z+rz*.50*math.sin(a)),(rx*.56,rx*.50,rz*.56),m(cols[i%len(cols)]),n=36)
    egg((x,y+.05,z),(rx*.70,rx*.62,rz*.72),m(cols[0]),n=40)
    for i in range(n):
        a=TAU*q.random();r=q.random()**.5;X,Z=rx*.98*r*math.cos(a),rz*.98*r*math.sin(a);Y=-rx*.62*(max(0,1-r*r))**.5-.06
        egg((x+X,y+Y,z+Z),(.17*k,.05*k,.105*k),m(cols[i%len(cols)]),(0,-a*.6+q.random()-.5,0),16)
@toy('gtree',4.6,4.15,.34,light=SOFTL,pitch=6.)
def _():
    T=m('#b07d55');lathe((0,0,-.02),[(.50,0),(.36,.10),(.27,.30),(.235,.9),(.26,1.5),(.34,1.85)],T,n=44);[egg((.36*math.cos(a),.26*math.sin(a),.04),(.22,.12,.10),T,(0,0,a),24) for a in(-2.6,-1.75,-.8,.2,2.9)]
    for s,x in((-1,-.95),(1,.98)):tube([(s*.05,0,1.35),(s*.42,0,1.85),(x,0,2.25)],.13,T)
    tube([(.05,-.235,.45),(.16,-.24,.62),(.02,-.24,.78)],.018,m('#8f6040'));tube([(-.12,-.235,.95),(-.02,-.25,1.10),(-.13,-.245,1.22)],.018,m('#8f6040'))
    leafy(0,0,2.80,1.92,1.12,190,['#79c56c','#8dd47e','#66b45e'],1.15)
@toy('gpalm',4.4,4.15,.30,light=SOFTL,pitch=6.)
def _():
    T=m('#c39a6b');lathe((0,0,-.02),[(.40,0),(.29,.12),(.22,.4),(.19,1.6),(.18,2.9)],T,n=36);[cyl((0,0,.22+i*.24),.235-.004*i,.10,m(['#b1865a','#cda778'][i%2]),r2=.205-.004*i,n=30,b=.03) for i in range(11)]
    for i in range(11):
        a=TAU*i/11+.15;L=1.78;c,s=math.cos(a),math.sin(a);C=[m('#6cbb67'),m('#86d07a'),m('#5caa5a')];Q=lambda t:(c*L*t,s*L*t*.6,3.02+1.05*t-1.80*t*t);tube([Q(t) for t in(0,.25,.5,.75,1)],.034,m('#5a9f55'))
        for k in range(9):
            t=(k+.7)/9;X,Y,Z=Q(t);w=.40*math.sin(math.pi*min(.96,t*.80+.17));p=-math.atan((1.05-3.6*t)/L)
            egg((X,Y,Z),(L*.085,w*.62,.040),C[i%3],(0,p,a),20)
            for d in(-1,1):egg((X-s*w*.55*d+c*.05,Y+c*w*.42*d+s*.03,Z-.05),(.075,w*.50,.030),C[(i+1)%3],(.35*d,p,a+.45*d),16)
    for i in range(6):
        a=TAU*i/6+.5;c,s=math.cos(a),math.sin(a)
        for k in range(6):t=(k+.7)/6;w=.34*math.sin(math.pi*min(.96,t*.8+.17));egg((c*1.15*t,s*1.15*t*.6-.02,3.08+1.55*t-1.35*t*t),(.12,w*.62,.04),m(['#8ad67c','#74c470','#97de88'][i%3]),(0,-math.atan((1.55-2.7*t)/1.15),a),18)
    for x,y,z in((-.34,-.26,2.62),(.36,-.26,2.58),(.02,-.34,2.50)):tube([(x*.3,-.1,3.0),(x,y,z+.34)],.022,m('#e0a848'))
@toy('datb',.86,.52,.52,light=SOFTL,pitch=4.,catch=False)
def _():
    q=RG(3);tube([(0,0,.50),(0,0,-.10)],.022,m('#e0a848'))
    for i in range(26):a=i*2.4;t=i/26;r=.085+.20*math.sin(math.pi*min(1,t*.9+.1));egg((r*math.cos(a),r*.7*math.sin(a)-.02,.30-.66*t),(.062,.058,.098),mat(['#a8551f','#c46a28','#8f4418'][i%3],.28,coat=.6),(0,.3*math.cos(a),0),18)
@toy('stmp',2.1,.86,.42,light=SOFTL,pitch=16.)
def _():
    B=m('#a9764f');lathe((0,0,-.02),[(.98,0),(.86,.10),(.80,.30),(.82,.50),(.80,.54)],B,n=60);cyl((0,0,.535),.80,.05,m('#efd2a4'),n=60,b=.02);[tube([(r*math.cos(t),r*math.sin(t),.563) for t in[TAU*j/50 for j in range(50)]],.012,m('#cf9f68'),cyc=True) for r in(.60,.40,.20)]
    for a in(-2.7,-2.1,-1.4,-.7,-.1):egg((.90*math.cos(a),.90*math.sin(a),.05),(.24,.13,.12),B,(0,0,a),22)
    tuft(-.92,-.42,'#7cc070',.24,1);tuft(.98,-.36,'#8fcf7e',.22,2)
@toy('malt',1.9,1.25,1.05,light=SOFTL,pitch=4.,catch=False)
def _():
    W_=m('#e2b27c');tube([(0,0,-.98),(0,0,.52)],.075,W_);ball((0,0,-.98),.10,W_,n=20);o=cyl((0,0,.74),.30,.92,m('#c98a55'),n=44,rot=(0,math.pi/2,0),b=.06);[cyl((s*.36,0,.74),.312,.10,m('#ff8f7e'),n=44,rot=(0,math.pi/2,0),b=.02) for s in(-1,1)];[cyl((s*.475,0,.74),.235,.02,m('#efd2a4'),n=40,rot=(0,math.pi/2,0),b=.006) for s in(-1,1)]
def ribs(c,rx,ry,rz,n,col,r=.03):
    for i in range(n):
        a=math.pi+math.pi*(i+.5)/n;tube([(c[0]+rx*math.sin(t),c[1]+ry*math.cos(t)*math.sin(a)*1.0,c[2]+rz*math.cos(t)*math.cos(a)) for t in[-1.45+2.9*j/18 for j in range(19)]],r,m(col))
@toy('caca0',2.16,.60,.50,light=SOFTL,pitch=8.,catch=False)
def _():
    lathe((-.80,0,0),[(0,0),(.16,.04),(.34,.30),(.42,.70),(.38,1.10),(.22,1.42),(.07,1.60),(0,1.66)],mat('#e8873f',.42,coat=.35),n=60,rot=(0,math.pi/2,0),wave=lambda a,t:1+.055*math.cos(a*10));tube([(-.80,0,0),(-.98,0,.05)],.055,m('#9a6b4a'))
@toy('caca1',2.3,.62,.52,light=SOFTL,pitch=20.,catch=False)
def _():
    for s in(-1,1):
        X=s*.62;egg((X,.06,-.10),(.52,.40,.36),mat('#e8873f',.42,coat=.35),(0,s*.10,0),44);egg((X,-.10,.05),(.46,.34,.20),m('#fff3dd'),(0,s*.10,0),40)
        for i in range(7):a=TAU*i/6;egg((X+(0 if i==6 else .24*math.cos(a)),-.20+(0 if i==6 else .13*math.sin(a)),.20),(.125,.085,.075),mat('#7a4526',.35,coat=.5),(0,0,a),20)
@toy('cocn0',1.5,.68,.52,light=SOFTL,pitch=8.,catch=False)
def _():
    B=m('#9a6a42',.92);egg((0,0,.06),(.56,.52,.55),B,n=56);q=RG(4)
    for i in range(46):a=math.pi+math.pi*q.random();b=-1.2+2.4*q.random();R=.545;tube([(R*math.cos(a)*math.cos(b+d),R*.95*math.sin(a)*math.cos(b+d)-.01,.06+R*math.sin(b+d)) for d in(-.10,0,.10)],.012,m(['#b5855a','#7d5231'][i%2]))
    for x,z in((-.13,.30),(.13,.30),(0,.12)):egg((x,-.50+abs(z-.1)*.35,z),(.062,.03,.062),m('#5f3d26'),n=18)
@toy('cocn1',2.3,.66,.50,light=SOFTL,pitch=22.,catch=False)
def _():
    B=m('#9a6a42',.92);q=RG(7)
    for s in(-1,1):
        X=s*.60;R=(0,s*.10,0);lathe((X,0,0),[(0,-.47),(.20,-.44),(.40,-.27),(.51,-.02),(.53,.14),(.49,.14),(.38,.0),(0,-.12)],B,n=56,rot=R,sc=(1,.90,1));lathe((X,0,0),[(0,-.06),(.28,-.02),(.375,.09),(.415,.20),(.50,.21),(.525,.13),(.44,.07),(0,-.10)],m('#fffdf6'),n=56,rot=R,sc=(1,.90,1));o=cyl((X,0,.075),.365,.03,mat('#b9e3f4',.05,coat=1.),n=50,rot=R,b=.006);o.scale=(1,.90,1)
        for i in range(12):a=math.pi+math.pi*q.random();b=-.9+.8*q.random();tube([(X+.525*math.cos(a)*math.cos(b+d),.47*math.sin(a)*math.cos(b+d)-.012,.05+.50*math.sin(b+d)) for d in(-.09,0,.09)],.011,m(['#b5855a','#7d5231'][i%2]))
ICE=lambda c='#bfe8fa':mat(c,.10,coat=1.)
def iceblk(k):
    q=RG(6);box((0,0,.02),(1.30,1.0,1.02),ICE('#b8e4f8'),.12,8);box((-.10,-.10,.16),(.96,.84,.70),ICE('#d9f3ff'),.16,8)
    for i in range(9):x,z=-.5+q.random(),-.32+.78*q.random();tube([(x,-.515,z),(x+.10,-.52,z+.16*q.random()+.05)],.013,m('#ffffff'))
    for x,z in((-.52,.40),(.46,-.34),(.50,.42)):egg((x,-.50,z),(.10,.03,.05),mat('#ffffff',.2),(0,.6,0),16)
    if k:
        for P in([(-.10,-.525,.53),(.06,-.53,.30),(-.08,-.53,.12),(.14,-.53,-.12)],[(.06,-.53,.30),(.30,-.53,.22),(.44,-.53,.05)],[(-.08,-.53,.12),(-.34,-.53,.0),(-.46,-.53,-.22)]):tube(P,.022,m('#6fb2d4'))
@toy('iceb0',1.9,.84,.64,light=SOFTL,pitch=12.,catch=False)
def _():iceblk(0)
@toy('iceb1',1.9,.84,.64,light=SOFTL,pitch=12.,catch=False)
def _():iceblk(1)
@toy('icep',.7,.36,.34,light=SOFTL,pitch=14.,catch=False)
def _():box((0,0,0),(.42,.36,.36),ICE('#cdeefc'),.07,6,rot=(.2,.25,.5));tube([(-.10,-.20,.08),(-.02,-.21,.14)],.014,m('#ffffff'))
@toy('snwh',3.7,1.45,.30,light=SOFTL,pitch=9.)
def _():
    S=m('#d9e7f4',.9);[egg((x,y,z),(a,b,c),S,n=44) for x,y,z,a,b,c in((0,0,.05,1.55,.80,1.05),(-.85,-.10,.0,.80,.60,.62),(.90,-.08,.0,.76,.58,.70),(.15,-.05,.72,.72,.52,.52),(-.35,-.42,.0,.70,.42,.44),(.45,-.46,.0,.62,.40,.36))];q=RG(2);[ball((-1.4+2.8*q.random(),-.62-.12*q.random(),.02),.045+.05*q.random(),S,n=14) for i in range(14)]
def shovel(k):
    H_=m('#ffb35c');tube([(0,0,.28),(.62,0,1.60)],.062,H_);tube([(.47,0,1.66),(.62,0,1.60),(.78,0,1.56)],.062,H_);B=m('#5fb4e8');o=box((-.16,0,-.10),(.66,.10,.76),B,.05,5,rot=(0,.42,0));[box((-.16+s*.30,-.07,-.10-s*.13),(.06,.12,.70),B,.025,4,rot=(0,.42,0)) for s in(-1,1)]
    if k:S=m('#dfebf6',.9);[egg((-.16+x,-.16,-.06+z),(a,.22,b),S,(0,.42,0),34) for x,z,a,b in((0,.02,.33,.36),(-.12,-.14,.24,.24),(.10,.18,.24,.24))]
@toy('shv0',1.8,1.85,.66,light=SOFTL,pitch=6.,catch=False)
def _():shovel(0)
@toy('shv1',1.8,1.85,.66,light=SOFTL,pitch=6.,catch=False)
def _():shovel(1)
CR=lambda i:mat(['#e6324f','#f2526a','#d02742'][i%3],.22,coat=.8)
@toy('pndb',4.3,1.42,1.0,light=SOFTL,pitch=26.)
def _():
    W_=m('#c98f5c');lathe((0,0,-.08),[(1.72,0),(1.80,.10),(1.86,.52),(1.90,.58),(1.80,.60),(1.76,.50),(1.70,.30),(0,.30)],W_,n=90);[tube([(r*math.cos(t),r*math.sin(t),z) for t in[TAU*j/70 for j in range(70)]],.030,m('#9f6a40'),cyc=True) for r,z in((1.80,.04),(1.86,.34))]
    cyl((0,0,.36),1.76,.04,mat('#7fd3ee',.06,coat=1.),n=90,b=.0);q=RG(5)
    for i in range(120):a=TAU*q.random();r=1.62*q.random()**.55;ball((r*math.cos(a),r*math.sin(a),.40),.085+.02*q.random(),CR(i),n=16)
def net(k):
    H_=m('#e2b27c');tube([(.44,0,.10),(1.30,0,.92)],.055,H_);tube([(.46*math.cos(t),.40*math.sin(t),.06*math.cos(t)) for t in[TAU*j/44 for j in range(44)]],.048,m('#ff9f5c'),cyc=True);N=m('#fff6e2')
    for j in range(12):a=TAU*j/12;tube([(.44*math.cos(a)*c,.38*math.sin(a)*c,z) for c,z in((1,.0),(.92,-.20),(.66,-.40),(.10,-.52))],.013,N)
    for c,z in((.95,-.12),(.84,-.28),(.62,-.41)):tube([(.44*c*math.cos(t),.38*c*math.sin(t),z) for t in[TAU*j/36 for j in range(36)]],.012,N,cyc=True)
    if k:q=RG(7);[ball((.34*r*math.cos(a),.28*r*math.sin(a),z),.092,CR(i),n=16) for i,(a,r,z) in enumerate((i*2.4,(i%7)/6.5,-.30+.33*(i/22)) for i in range(24))]
@toy('net0',2.8,1.1,.70,light=SOFTL,pitch=22.,catch=False)
def _():net(0)
@toy('net1',2.8,1.1,.70,light=SOFTL,pitch=22.,catch=False)
def _():net(1)
@toy('cranf',1.1,.34,.30,light=SOFTL,pitch=24.,catch=False)
def _():q=RG(8);[ball((.40*r*math.cos(a),.40*r*math.sin(a),.02+.10*(1-r)),.095,CR(i),n=18) for i,(a,r) in enumerate((i*2.4,((i+.5)/24)**.5) for i in range(24))]
@toy('cran',.62,.32,.30,light=SOFTL,pitch=6.,catch=False)
def _():[ball((x,y,z),.155,CR(i),n=30) for i,(x,y,z) in enumerate(((-.14,0,-.08),(.15,-.02,-.10),(.01,-.06,.13)))];egg((.17,0,.20),(.13,.03,.07),m('#7cc970'),(0,-.5,0),18)
@toy('cactb',3.6,3.75,.34,light=SOFTL,pitch=6.)
def _():
    C=m('#6fbf7e');D_=m('#5aa96c');cyl((0,0,1.72),.50,3.40,C,r2=.44,n=44,b=.40,seg=10)
    for s,z,h in((-1,1.15,1.55),(1,1.62,1.35)):tube([(s*.30,0,z),(s*1.00,0,z),(s*1.16,0,z+.22),(s*1.16,0,z+h)],.30,C);ball((s*1.16,0,z+h),.30,C,n=30)
    for a in[-1.0+.4*i for i in range(6)]:tube([(.505*math.sin(a),-.505*math.cos(a),.15),(.50*math.sin(a),-.50*math.cos(a),2.0),(.40*math.sin(a),-.42*math.cos(a),3.25)],.022,D_)
    q=RG(3);[tube([(x,-.50,z),(x+.03,-.60,z+.05)],.010,m('#fff6e2')) for x,z in((-.30+.6*q.random(),.3+2.8*q.random()) for _ in range(26))];[rock(x,-.45,.17,'#d9b38c',i) for i,x in enumerate((-.85,.80,1.15))];tuft(-1.1,-.4,'#8fcf7e',.24,3)
@toy('prik',.72,.44,.38,light=SOFTL,pitch=6.,catch=False)
def _():
    P=mat('#e8407c',.35,coat=.5);lathe((0,0,-.33),[(0,0),(.13,.02),(.23,.18),(.26,.38),(.22,.56),(.17,.62),(.10,.58),(0,.56)],P,n=44,sc=(1,.9,1));[egg((.17*math.cos(a),.15*math.sin(a),.28),(.05,.03,.075),m('#ffd34d'),(0,.3*math.cos(a),0),12) for a in[TAU*j/7 for j in range(7)]];[ball((x,-.22,z),.018,m('#fff3dd'),n=10) for x,z in((-.10,.02),(.08,.10),(.02,-.14),(.15,-.06),(-.14,-.12))]
@toy('rosb',5.6,2.05,.32,light=SOFTL,pitch=8.)
def _():
    q=RG(4);G_=['#5fae5a','#74c06a','#8ad07c'];[egg((x,.08,.62),(.80,.55,.86),m(G_[i%3]),n=40) for i,x in enumerate((-2.0,-1.2,-.4,.4,1.2,2.0))];[egg((x,.0,1.10),(.70,.48,.62),m(G_[(i+1)%3]),n=40) for i,x in enumerate((-1.6,-.8,0,.8,1.6))]
    for i in range(420):
        x=-2.62+5.24*q.random();t=q.random()**.9;w=(1-(abs(x)/2.8)**3.2)**.5;z=.06+1.60*w*t;y=-.62+.26*t**3;egg((x,y+.05*q.random(),z),(.150,.045,.095),m(G_[(i*7)%3]),(0,6*q.random(),0),14)
def rose(c1,c2,k=1.):
    A,B=m(c1,.6),m(c2,.6)
    for j in range(6):a=TAU*j/6+.2;egg((.215*k*math.cos(a),.02,.215*k*math.sin(a)),(.165*k,.06*k,.15*k),A,(0,-a,0),26)
    for j in range(5):a=TAU*j/5+.6;egg((.125*k*math.cos(a),-.06*k,.125*k*math.sin(a)),(.13*k,.06*k,.12*k),B,(0,-a,0),24)
    for r in(.115,.065):tube([(r*k*math.cos(t),-.135*k-.05*k*(t/6.3),r*k*math.sin(t)) for t in[j*.45 for j in range(14)]],.030*k,A)
@toy('rosf',1.0,.46,.46,light=SOFTL,pitch=4.,catch=False)
def _():rose('#ff7f9f','#ff9db6');[egg((x,.05,z),(.15,.03,.08),m('#74c06a'),(0,r,0),18) for x,z,r in((-.30,-.24,-.7),(.32,-.22,.7))]
@toy('kiwh',.70,.46,.40,light=SOFTL,pitch=6.,catch=False)
def _():
    egg((0,0,-.04),(.245,.225,.305),m('#a47c48',.95),n=44);q=RG(1)
    for i in range(80):a=math.pi+math.pi*q.random();b=-1.3+2.6*q.random();x,y,z=.245*math.cos(a)*math.cos(b),.225*math.sin(a)*math.cos(b),-.04+.305*math.sin(b);tube([(x,y,z),(x*1.08,y*1.08,z-.035)],.005,m('#c39a62'))
    tube([(0,0,.24),(.02,0,.42)],.024,m('#6a9f4e'));egg((0,-.02,.27),(.07,.06,.03),m('#7a5a36'),n=14)
@toy('lych',.70,.42,.34,light=SOFTL,pitch=6.,catch=False)
def _():
    P=mat('#ef5a72',.5,coat=.25);ball((0,0,-.04),.235,P,n=44);n=150
    for i in range(n):
        z=1-2*(i+.5)/n;r=(1-z*z)**.5;a=i*2.39996
        if r*math.sin(a)<.25:ball((.225*r*math.cos(a),.225*r*math.sin(a),-.04+.225*z),.028,P,n=10)
    tube([(0,0,.17),(.02,0,.33)],.020,m('#a9764f'));egg((.13,-.02,.27),(.13,.03,.065),m('#74c06a'),(0,-.45,0),18)
@toy('brch',6.8,.78,.62,light=SOFTL,pitch=6.,catch=False)
def _():
    T=m('#b07d55');tube([(-3.1,0,-.02),(-1.6,0,.03),(0,0,-.03),(1.6,0,.02),(3.5,0,.10)],.155,T);tube([(1.8,0,.02),(3.5,0,.08)],.20,T);tube([(-1.9,0,.02),(-2.5,0,.32),(-2.9,0,.42)],.07,T);tube([(.9,0,.0),(1.2,-.05,-.28),(1.6,-.05,-.40)],.06,T);q=RG(6);C=['#79c56c','#8dd47e','#66b45e']
    for x,z,n,r in((-2.95,.34,26,.42),(-3.05,-.10,16,.30),(1.62,-.40,16,.26),(3.05,.48,26,.44),(.05,-.22,8,.20)):
        for i in range(n):a=TAU*q.random();d=r*q.random()**.5;egg((x+d*1.2*math.cos(a),-.17-.10*q.random(),z+d*.72*math.sin(a)),(.155,.045,.095),m(C[i%3]),(0,6*q.random(),0),14)
@toy('snwt',1.1,.42,.24,light=SOFTL,pitch=16.,catch=False)
def _():S=m('#d9e7f4',.9);[egg((x,y,z),(a,b,c),S,n=36) for x,y,z,a,b,c in((0,0,0,.44,.38,.22),(-.12,-.05,.12,.26,.24,.18),(.16,-.02,.09,.22,.22,.16))]
@toy('henn',2.1,1.62,.34,light=SOFTL,pitch=9.)
def _():
    q=RG(9);S_=['#f2cf7e','#e6bb62','#ffdf9a']
    for i in range(110):a=TAU*q.random();r=.62+.26*q.random();z=.04+.28*q.random();tube([(r*math.cos(a-.2),r*.66*math.sin(a-.2),z),(r*1.04*math.cos(a),r*.69*math.sin(a),z+.03),(r*math.cos(a+.2),r*.66*math.sin(a+.2),z-.02)],.026,m(S_[i%3]))
    egg((0,0,.18),(.72,.46,.20),m('#e6bb62'),n=36);W_=m('#fffaf2');egg((-.04,0,.66),(.62,.46,.44),W_,n=50);egg((.40,-.04,1.02),(.27,.26,.34),W_,(0,.18,0),44);[egg((-.58-.05*i,.0,.84+.12*i),(.24,.10,.11),m(['#fffaf2','#f3e2cc','#fffaf2'][i]),(0,.55+.18*i,0),24) for i in range(3)]
    R_=m('#f2505c');[ball((.30+.10*i,-.03,1.36-.03*(i-1)**2),.085,R_,n=20) for i in range(3)];egg((.55,-.20,.86),(.05,.04,.095),R_,n=18);cone(.66,-.06,.98,.075,.20,m('#ffb732')).rotation_euler=(0,math.pi/2,0) if cone(.66,-.06,.98,.001,.001,m('#ffb732')) else None
    ball((.49,-.245,1.07),.042,mat('#33262a',.15,coat=.8),n=20);ball((.503,-.283,1.085),.013,m('#ffffff'),n=10);egg((.42,-.262,.96),(.055,.02,.036),m('#ffb0b8'),n=14)
    for i,(x,z,r) in enumerate(((-.10,.70,.30),(-.18,.60,.26),(-.24,.51,.21))):egg((x,-.42-.02*i,z),(r,.06,.12),m(['#f7e9d6','#fffaf2','#f3e2cc'][i]),(0,.12,0),24)
@toy('eggw',.52,.32,.28,light=SOFTL,pitch=6.,catch=False)
def _():lathe((0,0,-.24),[(0,0),(.09,.01),(.175,.12),(.185,.22),(.14,.36),(.06,.45),(0,.465)],mat('#fff1dd',.42,coat=.3),n=44)
def staves(front):
    W_,D_=m('#c98a55'),m('#b5784a');n=40
    for i in range(n):
        a=TAU*(i+.5)/n;s=math.sin(a)
        if (s<0)!=front:continue
        cyl((1.46*math.cos(a),1.46*.62*s,.62),.125,1.30,[W_,D_][i%2],r2=.14,n=14,b=.02)
    for z in(.24,.98):P=[(1.575*math.cos(t),1.575*.62*math.sin(t),z) for t in[(math.pi if front else 0)+math.pi*j/36 for j in range(37)]];tube(P,.045,m('#8f8a96'))
    P=[(1.47*math.cos(t),1.47*.62*math.sin(t),1.30) for t in[(math.pi if front else 0)+math.pi*j/36 for j in range(37)]];tube(P,.10,m('#dba36e'))
@toy('tubb',3.7,1.70,.30,light=SOFTL,pitch=16.)
def _():staves(False);cyl((0,0,.10),1.42,.10,m('#8f5f3c'),n=60,b=0).scale=(1,.62,1)
@toy('tubf',3.9,1.70,.75,light=SOFTL,pitch=16.,catch=False)
def _():staves(True);tube([(-1.20,-.62,.92),(-1.76,-.80,.84)],.105,m('#dba36e'));cyl((-1.78,-.81,.836),.12,.05,m('#8f8a96'),n=30,rot=(0,-1.45,.30),b=.01)
@toy('grpl',3.1,.62,.80,light=SOFTL,pitch=22.,catch=False)
def _():
    q=RG(11)
    for i in range(170):a=i*2.39996;r=1.30*((i+.5)/170)**.5;ball((r*math.cos(a),r*.66*math.sin(a),.05*q.random()),.115+.02*q.random(),mat(['#8b5fd0','#7547b8','#a47be0'][i%3],.25,coat=.7),n=18)
    for x,y,r in((-.6,-.2,.4),(.7,.1,-.5),(.1,.35,.1),(.2,-.5,-.2)):egg((x,y,.17),(.20,.12,.03),m('#7cc970'),(0,0,r),18)
@toy('soil',6.6,.52,.52,light=SOFTL,pitch=9.,catch=False)
def _():
    q=RG(12);[egg((-2.9+.58*i,.0,-.10),(.52,.42,.38+.05*(i%2)),m(['#a8754c','#9a6a44'][i%2],.95),n=34) for i in range(11)];[ball((-3+6*q.random(),-.38-.06*q.random(),-.18+.36*q.random()),.035+.045*q.random(),m(['#c49268','#8a5c3a','#e0c8a8'][i%3]),n=12) for i in range(60)]
def tops(k,n=9):
    for i in range(n):
        a=-1.15+2.3*i/(n-1);h=.62+.16*math.cos(a);x,z=math.sin(a)*h,.06+math.cos(a)*h;tube([(0,0,-.02),(x*.45,0,z*.62),(x,-.04*(i%3),z)],.026,m('#6aae58'))
        for d in(-.32,.32):egg((x+.13*math.cos(a+d*2)*(1 if d>0 else -1),-.06-.04*(i%3),z-.03),(.165,.045,.10),m(['#74c06a','#8ad07c','#5fae5a'][(i+(d>0))%3]),(0,a+d*2.4,0),18)
        if k:egg((x,-.10,z+.08),(.12,.05,.13),m(['#8ad07c','#74c06a'][i%2]),(0,a,0),18)
@toy('pnut',2.0,1.10,1.02,light=SOFTL,pitch=5.,catch=False)
def _():
    tops(0);P=m('#e6bd84',.85)
    for i,(x,z,r) in enumerate(((-.42,-.52,.5),(.40,-.46,-.55),(-.12,-.72,.12),(.20,-.80,-.2),(-.50,-.22,.9),(.52,-.18,-.9))):
        tube([(0,0,-.02),(x*.5,0,z*.45),(x*.92,0,z+.12)],.018,m('#c49a68'));c,s=math.cos(r),math.sin(r);[egg((x-s*d,-.05,z+c*d),(.105,.10,.125),P,(0,-r,0),24) for d in(-.095,.095)];egg((x,-.05,z),(.080,.078,.10),P,n=16)
@toy('yamp',2.0,1.10,1.02,light=SOFTL,pitch=5.,catch=False)
def _():
    tops(1);A=mat('#b0568f',.55,coat=.2)
    for x,z,r,k in((0,-.50,.05,1.),(-.34,-.34,.55,.62),(.36,-.32,-.6,.62)):o=lathe((x,-.03,z-.44*k),[(0,0),(.05*k,.03*k),(.20*k,.26*k),(.255*k,.50*k),(.20*k,.74*k),(.07*k,.90*k),(0,.92*k)],A,n=40,rot=(0,-r*.0,0));[tube([(x-.13*k+.05*j*k,-.03-.21*k,z-.12*k+.12*j*k),(x+.02*k+.05*j*k,-.03-.24*k,z-.10*k+.12*j*k)],.010,m('#8f3f74')) for j in range(3)]
