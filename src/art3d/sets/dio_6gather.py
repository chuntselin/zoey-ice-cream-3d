# honey, milk and strawberries. a unit of the game is a centimetre, z = 0 is the origin of the drawing
SOFTL=lambda:(sky(((-1,'#f6dccb'),(-.02,'#fff0e4'),(.05,'#f3f3fb'),(1,'#eaf0f8')),.76),sun((.42,.70,-.62),1.95,'#ffefd6',12))
@toy('hive',8.4,2.25,1.75,light=SOFTL,pitch=4.,catch=False)
def _():
    H_=m('#f4b444');D2=m('#e09a2c')
    for i,(y,a,b) in enumerate(((-122,62,30),(-88,92,34),(-48,112,36),(-4,120,38),(40,110,36),(78,84,32),(106,50,24))):egg((0,0,-y/100),(a/100,a/125,b/112),H_,n=64)
    for i,(y,a) in enumerate(((-105,78),(-68,103),(-26,117),(18,116),(59,98),(92,68))):tube([(a/102*math.cos(t),a/128*math.sin(t),-y/100) for t in[TAU*k/40 for k in range(40)]],.035,D2,cyc=True)
    cx,cz,Y=-.12,-.16,-.93;o=cyl((cx,Y,cz),.60,.12,m('#c8801f'),n=70,rot=(math.pi/2,0,0),b=.03);o.scale=(1,.88,1);tube([(cx+.60*math.cos(t),Y-.06,cz+.525*math.sin(t)) for t in[TAU*k/50 for k in range(50)]],.052,H_,cyc=True);C=mat('#ffc83f',.25,coat=.6,emit='#ffb52e',power=.12)
    for r in range(-2,3):
        for c in range(-3,4):
            X=cx+c*.225+(.1125 if r%2 else 0);Z=cz+r*.195
            if ((X-cx)/.50)**2+((Z-cz)/.43)**2<1.28:cyl((X,Y-.07,Z),.112,.06,C,n=6,rot=(math.pi/2,0,math.pi/6*0),b=.018)
    pts=[(-2.15,.05,1.66),(-1.2,.0,1.58),(0,.0,1.52),(1.2,.0,1.50),(2.6,.0,1.58),(4.3,.0,1.66)];B=m('#a9764f',.9)
    n=46
    for i in range(n):
        t=i/(n-1)*(len(pts)-1);k=min(int(t),len(pts)-2);u=t-k;p=[pts[k][a]*(1-u)+pts[k+1][a]*u for a in range(3)];r=.085+.24*(i/(n-1))**1.2;egg(p,(.13,r,r),B,n=22)
    tube([(-1.1,0,1.58),(-1.5,-.05,1.80),(-1.95,-.08,1.92)],.05,B);tube([(1.7,0,1.54),(2.1,-.1,1.82),(2.7,-.12,1.98)],.075,B);tube([(0,0,1.45),(0,0,1.25)],.10,B)
    for i in range(22):
        x=-2.2+6.4*(i+.5)/22;[egg((x+.10*sr(i+j*5),-.12-.05*j,1.72+.12*sr(i*3+j)+.10*(j%2)),(.24,.05,.115),m(['#7cc970','#94d886','#68b862'][(i+j)%3]),(0,-.5+1.1*sr(i+j*7),0),18) for j in range(2)]
    for x,z in((-1.55,1.98),(-.4,1.72),(1.1,1.78),(2.3,2.05)):[egg((x+.085*math.cos(a),-.25,z+.085*math.sin(a)),(.062,.03,.062),m('#fff0f4'),n=14) for a in[TAU*k/5 for k in range(5)]];ball((x,-.28,z),.045,m('#ffd34d'),n=14)
def dipper(wet):
    W_=m('#d9a06a');C=mat('#ffc033',.18,coat=.8) if wet else m('#e3b07c');tube([(0,0,.20),(.36,0,1.46)],.060,W_);ball((.37,0,1.49),.085,W_,n=22)
    for i in range(5):r=(.20,.265,.285,.265,.20)[i];o=cyl((.0-.030*(i-0),0,.20-.105*i),r,.075,C,n=44,b=.03);o.rotation_euler=(0,.28,0)
    cyl((-.06,0,-.02),.12,.50,C,n=26).rotation_euler=(0,.28,0)
    if wet:[egg((x,-.18,z),(.05,.045,h),C,n=16) for x,z,h in((-.20,-.34,.16),(.02,-.36,.12),(.16,-.22,.14))]
@toy('dip0',1.3,1.62,.62,light=SOFTL,pitch=6.,catch=False)
def _():dipper(0)
@toy('dip1',1.3,1.62,.62,light=SOFTL,pitch=6.,catch=False)
def _():dipper(1)
@toy('bee3',.62,.34,.24,light=SOFTL,pitch=4.,catch=False)
def _():
    Y=m('#ffd23f');egg((0,0,0),(.20,.16,.165),Y,n=40);[tube([(x+.012*math.cos(t),.163*k*math.cos(t),.168*k*math.sin(t)) for t in[TAU*j/24 for j in range(24)]],.021,m('#5a463c'),cyc=True) for x,k in((-.075,.93),(.02,.995))]
    [ball((.135,-.115+.0*s,.035+.0),.022,mat('#33262a',.2,coat=.6),n=12) for s in(1,)];egg((.115,-.125,-.03),(.030,.015,.018),m('#ff9fa5'),n=12);tube([(.13,-.05,.14),(.19,-.06,.24)],.010,m('#5a463c'));ball((.19,-.06,.25),.020,m('#5a463c'),n=10);tube([(.08,-.05,.155),(.10,-.06,.26)],.010,m('#5a463c'));ball((.10,-.06,.27),.020,m('#5a463c'),n=10)
@toy('cowb',4.7,2.95,.20,light=SOFTL,pitch=7.,feet=-.30)
def _():
    W_=m('#fffaf4');B=m('#565063');HF=m('#7a6860')
    for x in(-1.16,.92):cyl((x,.30,.55),.18,1.10,m('#efe4d6'),n=36,b=.05);cyl((x,.30,.09),.195,.18,HF,n=36,b=.04)
    o=box((-.20,0,1.77),(3.16,1.05,1.68),W_,.74,14)
    for x in(-1.58,1.26):cyl((x,-.22,.60),.215,1.20,W_,n=40,b=.06);cyl((x,-.22,.10),.235,.20,HF,n=40,b=.05)
    for x,z,rx,rz,a in((-1.12,2.22,.52,.38,.3),(.36,1.36,.46,.33,-.2),(.92,2.36,.40,.26,.1),(-.20,2.42,.30,.16,0),(-1.40,1.35,.24,.20,.2)):egg((x,-.47,z),(rx,.10,rz),B,(0,a,0),40)
    egg((-.18,-.10,.98),(.60,.40,.40),m('#ffc0c8'),n=44);egg((1.42,-.05,2.10),(.62,.42,.46),W_,(0,-.35,0),44)
@toy('pail',1.4,.62,.50,light=SOFTL,pitch=10.)
def _():
    M=mat('#c4d4de',.22,metal=.55,coat=.5);lathe((0,0,-.14),[(.34,0),(.36,.02),(.47,.48),(.50,.50),(.47,.51),(.44,.47),(.34,.05),(0,.04)],M,n=60);[tube([(r*math.cos(t),r*math.sin(t),z) for t in[TAU*j/40 for j in range(40)]],.016,M,cyc=True) for r,z in((.385,.02),(.435,.22))];cyl((0,0,.24),.44,.02,m('#8fa3b0'),n=50,b=0)
@toy('milkt',1.1,.16,.16,light=SOFTL,pitch=10.,catch=False)
def _():cyl((0,0,0),.445,.03,mat('#ffffff',.2,coat=.6),n=60,b=.012)
def sberry_(x,y,z,k=1.):
    R_=mat('#f2475f',.28,coat=.6);lathe((x,y,z-.30*k),[(0,0),(.08*k,.02*k),(.20*k,.18*k),(.27*k,.36*k),(.265*k,.46*k),(.18*k,.535*k),(0,.54*k)],R_,n=52,sc=(1,.86,1))
    for r in range(4):
        zz=(.12+.105*r)*k;R=(.145,.215,.255,.262)[r]*k
        for j in range(5+r):a=math.pi+math.pi*(j+.5)/(5+r);egg((x+R*math.cos(a)*1.0,y+R*.86*math.sin(a)*1.02,z-.30*k+zz),(.016*k,.012*k,.026*k),m('#ffe49a'),n=10)
    for j in range(7):a=TAU*j/7;egg((x+.115*k*math.cos(a),y+.10*k*math.sin(a),z+.245*k),(.125*k,.045*k,.022*k),m(['#7cc970','#68b862'][j%2]),(0,.22,a),16)
    tube([(x,y,z+.24*k),(x+.02*k,y,z+.38*k)],.022*k,m('#68b862'))
@toy('sberry',.78,.44,.38,light=SOFTL,pitch=6.,catch=False)
def _():sberry_(0,0,0)
@toy('leafc',1.75,.72,.42,light=SOFTL,pitch=8.,catch=False)
def _():
    for j in range(15):
        a=-.15+3.45*j/14;r=.46+.10*(j%2);X,Z=r*math.cos(a),.02+r*.72*math.sin(a)
        for d in(-.42,0,.42):egg((X+.16*math.cos(a+d),-.10-.05*(j%3)-(.05 if d==0 else 0),Z+.16*math.sin(a+d)),(.165,.035,.115),m(['#6fbf66','#86d07a','#5fae5a'][(j+int(d*3))%3]),(0,-(a+d),0),18)
    egg((0,-.05,-.02),(.52,.20,.24),m('#6fbf66'),n=36);[egg((-.36+.18*j,-.24,-.02+.05*(j%2)),(.17,.05,.12),m(['#86d07a','#7cc970'][j%2]),(0,.5-.25*j,0),18) for j in range(5)]
    for x,z in((-.34,.24),(.32,.30),(.02,.10)):[egg((x+.085*math.cos(a),-.34,z+.085*math.sin(a)),(.068,.03,.068),m('#ffffff'),n=16) for a in[TAU*k/5 for k in range(5)]];ball((x,-.37,z),.050,m('#ffd34d'),n=16)
@toy('bask',2.1,.86,.16,light=SOFTL,pitch=9.)
def _():
    A=m('#dfae74');B=m('#c98f54');n=22
    for r in range(5):
        z=.05+.125*r;R=.62+.036*r
        for j in range(n):a=TAU*(j+(r%2)*.5)/n;egg((R*math.cos(a),R*.62*math.sin(a),z),(.115,.05,.075),[A,B][(j+r)%2],(0,0,a+math.pi/2),14)
    lathe((0,0,-.02),[(.58,0),(.74,.62),(.70,.62),(.56,.02),(0,.02)],m('#b57f48'),n=50,sc=(1,.62,1));tube([(.80*math.cos(a),.50*math.sin(a),.645) for a in[TAU*j/50 for j in range(50)]],.070,m('#ecc48c'),cyc=True)
@toy('baskh',2.1,1.72,.10,light=SOFTL,pitch=9.,catch=False)
def _():tube([(.70*math.cos(a),.0,.55+.98*math.sin(a)) for a in[math.pi*j/16 for j in range(17)]],.062,m('#d9a263'));[tube([(.70*math.cos(a+d),-.0,.55+.98*math.sin(a+d)) for d in(-.03,0,.03)],.075,m('#ecc48c')) for a in[math.pi*(j+.5)/14 for j in range(14)]]
