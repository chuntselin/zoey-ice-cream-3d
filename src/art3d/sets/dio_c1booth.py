# the second page of the park: holes for the moles, a bucket for the ice cream rain, the caterpillar and its branch, four stands and the arrow
SOIL=('#b98559','#a87549','#c6936a','#9a6840')
def soilring(front,R=1.,seed=3):
    """a ring of earth with a hole in it; the front half is a picture of its own, so an animal can stand in between"""
    prof=[(1.04,-.02),(1.03,.05),(.97,.125),(.87,.175),(.76,.170),(.675,.10),(.645,.0),(.64,-.10)];wv=lambda a:1+.020*math.sin(5*a+1)+.014*math.sin(9*a+2);n=64;a0,a1=(math.pi-.16,TAU+.16) if front else (-.05,math.pi+.05);v=[];f=[];P=len(prof)
    for i in range(n+1):
        a=a0+(a1-a0)*i/n;k=wv(a)
        for r,z in prof:v.append((R*r*k*math.cos(a),R*r*k*math.sin(a),R*z*(1+.10*math.sin(7*a))))
    for i in range(n):f+=[(i*P+j,(i+1)*P+j,(i+1)*P+j+1,i*P+j+1) for j in range(P-1)]
    o=link('s',mesh(v,f),mat(SOIL[0],.92,sheen=.3,bump=(9,.35)));q=RG(seed)
    for i in range(46):
        a=TAU*q.random();y=math.sin(a)
        if (y<0)!=front:continue
        r=R*q.uniform(.80,1.02);egg((r*math.cos(a),r*y,R*q.uniform(.10,.17)*(1.15-abs(r/R-.86)*3)),(R*q.uniform(.035,.075),)*2+(R*q.uniform(.03,.05),),m(SOIL[i%4],.95),(0,0,q.random()*3),14)
    for i in range(9):
        a=(math.pi if front else 0)+math.pi*(i+.5)/9+q.uniform(-.1,.1)
        if front and abs(math.cos(a))<.45:continue
        [egg((R*1.05*math.cos(a)+dx*R,R*1.05*math.sin(a),R*.085),(R*.026,R*.020,R*.105),m(('#6fbf62','#8fd07a','#5fb155')[j%3]),(0,dx*3.2,0),12) for j,dx in enumerate((-.055,0,.055))]
    if not front:cyl((0,0,.014),R*.76,.012,mat('#4f3324',1.),n=60,b=0);cyl((0,-.03*R,.024),R*.60,.010,mat('#38221a',1.),n=60,b=0)
@toy('molb',2.5,.62,.62,light=SOFTL,pitch=25.)
def _():soilring(False)
@toy('molf',2.5,.62,.62,light=SOFTL,pitch=25.,catch=False)
def _():soilring(True)
# ---- the bucket: back wall with the inside, front wall ----
def bucket(front):
    r0,r1,h,n,k=.47,.64,.86,14,8;C=[m('#ff9fb5',.55,coat=.2),m('#fff8ef',.55,coat=.2)]
    A=[(math.pi if front else 0)+math.pi*i/n for i in range(n)]
    if front:
        for i,a in enumerate(A):
            v=[];st=math.pi/n
            for z,r in((0,r0),(.04,r0+.022),(h*.5,(r0+r1)/2+.012),(h,r1)):v+=[(r*math.cos(a+st*j/k),r*math.sin(a+st*j/k),z) for j in range(k+1)]
            link('w',mesh(v,[(q*(k+1)+j,q*(k+1)+j+1,(q+1)*(k+1)+j+1,(q+1)*(k+1)+j) for q in range(3) for j in range(k)]),C[i%2])
        tube([(r0*1.03*math.cos(a),r0*1.03*math.sin(a),.03) for a in[math.pi+math.pi*j/40 for j in range(41)]],.042,m('#ff7f9b'))
        o=egg((0,-.588,.47),(.235,.05,.215),m('#fffdf7'),(-.19,0,0),40);heart3(0,-.655,.47,.20,'#ff6f8f')
    else:
        inn=mat('#e8809a',.8);v=[];q=48
        for z,r in((.02,r0*.95),(h,r1*.97)):v+=[(r*math.cos(TAU*j/q),r*math.sin(TAU*j/q),z) for j in range(q)]
        link('i',mesh(v,[(j,(j+1)%q,q+(j+1)%q,q+j) for j in range(q)]),inn);cyl((0,0,.05),r0*.95,.04,inn,n=q,b=0)
    tube([(r1*math.cos(a),r1*math.sin(a),h) for a in[(math.pi if front else 0)+math.pi*j/40 for j in range(41)]],.052,m('#fff8ef',.5,coat=.3))
    if front:[ball((s*r1,-.02,h-.03),.085,mat('#ffd45e',.35,coat=.4),n=24) for s in(-1,1)]
@toy('bktb',1.66,1.16,.14,light=SOFTL,pitch=13.)
def _():bucket(False)
@toy('bktf',1.66,1.16,.14,light=SOFTL,pitch=13.,catch=False)
def _():bucket(True)
# ---- the caterpillar: two kinds of rings and a head without a face, a branch, the sleeping bag ----
def ringb(c,c2):
    ball((0,0,0),.40,m(c,.72),(1,.98,1.),n=48)
    for s in(-1,1):egg((s*.13,-.10,-.395),(.085,.10,.065),mat('#ffb35c',.6),n=22)
@toy('cat0',1.0,.50,.50,light=SOFTL,pitch=3.,catch=False)
def _():ringb('#8fd46a','#a5e07f')
@toy('cat1',1.0,.50,.50,light=SOFTL,pitch=3.,catch=False)
def _():ringb('#bdea8c','#cdf2a2')
@toy('cath',1.7,1.22,.66,light=SOFTL,pitch=3.,catch=False)
def _():
    ball((0,0,0),.58,m('#b4e884',.70),(1.06,.98,1.),n=60)
    for s in(-1,1):tube([(s*.20,-.02,.50),(s*.25,-.03,.74),(s*.33,-.04,.90),(s*.44,-.05,.98)],.036,m('#79b64f'));ball((s*.46,-.05,1.0),.095,mat('#ffb14d',.4,coat=.35),n=30)
    egg((.0,-.10,.55),(.085,.06,.16),m('#6fbf62'),(0,.5,0),24);egg((.12,-.10,.60),(.075,.05,.13),m('#8fd07a'),(0,1.0,0),24)
@toy('twig',10.4,.95,.95,light=SOFTL,pitch=6.,catch=False)
def _():
    P=[(-6.24+10.4*i/20,.015*math.sin(TAU*i/10),-.20+.030*math.sin(TAU*i/10+.6)) for i in range(25)];tube(P,.205,mat('#a9744c',.88,sheen=.25,bump=(7,.35)))
    for x,z,r in((-3.1,-.17,.10),(-.7,-.30,.11),(1.9,-.16,.09),(4.1,-.27,.10)):egg((x,-.18,z),(r,.05,r*.8),m('#8d5c39'),n=20);egg((x,-.215,z),(r*.55,.03,r*.42),m('#c08d64'),n=16)
    def leaf(x,z,a,k,c):egg((x+.24*k*math.cos(a),-.12,z+.24*k*math.sin(a)),(.27*k,.045,.125*k),m(c),(0,-a,0),26);tube([(x,-.14,z),(x+.42*k*math.cos(a),-.175,z+.42*k*math.sin(a))],.010*k,m('#5fa04f'))
    for i,x in enumerate((-4.6,-3.6,-2.3,-1.2,.35,1.35,2.75,3.6,4.55)):
        for j,a in enumerate((-.75,-1.45,-2.2)):leaf(x+.10*j,-.34,a+.2*math.sin(i*2),1.05+.15*sr(i+j),('#79c266','#93d47c','#66b257')[(i+j)%3])
        if i%3==1:flower(x+.30,-.16,['#ff9fbc','#ffffff','#ffd45e'][i%3],.0,2.2)
@toy('cocn',1.9,1.62,.20,light=SOFTL,pitch=6.)
def _():
    n=9;H=1.42;prof=lambda t:.56*math.sin(math.pi*min(1.,.10+.86*t))**.62
    for i in range(n):
        t0,t1=i/n,(i+1)/n;q=[(prof(t0+(t1-t0)*j/6)*(1+.045*math.sin(math.pi*j/6)),H*(t0+(t1-t0)*j/6)) for j in range(7)];lathe((0,0,0),q,m(['#bfeedd','#fff8ea'][i%2],.85),n=60,sub=0)
    egg((0,-.36,.98),(.345,.24,.305),m('#fffaf0',.8),(-.10,0,0),44);egg((0,-.405,.98),(.300,.225,.262),m('#b4e884',.7),(-.10,0,0),44)
    tube([(0,-.555,.70),(0,-.60,.45),(0,-.53,.16)],.022,mat('#ffd45e',.4,coat=.3));ball((0,-.575,.70),.05,mat('#ffd45e',.35,coat=.4),n=20);[tube([(s*.10,0,1.38),(s*.13,0,1.50),(s*.20,0,1.55)],.022,m('#79b64f')) for s in(-1,1)];[ball((s*.21,0,1.555),.055,mat('#ffb14d',.4,coat=.35),n=22) for s in(-1,1)]
# ---- the arrow that turns the page ----
@toy('arrw',1.3,.62,.62,light=SOFTL,pitch=0.,catch=False)
def _():
    R_=(math.pi/2,0,0);cyl((0,.05,0),.56,.16,m('#fffaf2'),n=80,rot=R_,b=.05,seg=6);cyl((0,-.02,0),.475,.12,mat('#ff8f7e',.5,coat=.25),n=80,rot=R_,b=.05,seg=6)
    W=mat('#fffdf8',.5,coat=.2);[tube(p,.072,W,n=8) for p in([(-.23,-.12,0),(.21,-.12,0)],[(.01,-.12,.215),(.23,-.12,0)],[(.01,-.12,-.215),(.23,-.12,0)])];[ball(p,.072,W,n=20) for p in((.23,-.12,0),(-.23,-.12,0),(.01,-.12,.215),(.01,-.12,-.215))]
# ---- the four stands of the menu ----
def eyes3(x,y,z,k=1.):
    for s in(-1,1):ball((x+s*.17*k,y,z),.075*k,mat('#3a241a',.15,coat=.8),(1,.5,1),n=24);ball((x+s*.17*k-.025*k,y-.040*k,z+.030*k),.024*k,glow('#ffffff',1.),n=12)
def scoop3(x,y,z,k,c,c2):
    M=m(c,.62);ball((x,y,z),.20*k,M,(1,1,.92),n=36);[ball((x+.185*k*math.cos(a),y+.185*k*math.sin(a),z-.075*k),.060*k,m(c2,.62),n=18) for a in[TAU*j/12 for j in range(12)]]
@toy('st_mole',2.72,2.62,.34)
def _():
    z=podium(1.,'#cdb6f5','#ab8ce8','#b5e69a')
    def f():
        for x,y,k in((-.44,-.24,.40),(.47,-.30,.36),(.10,.36,.36)):place(k,x,y,.0,0,lambda:(soilring(False,1.,4),soilring(True,1.,5)))
        garden_(1.,16,front=False);[flower(-.02+.12*j,-.70-.04*(j%2),['#ff8fab','#ffd34d','#ffffff'][j%3],.11,1.2) for j in range(3)]
    on(z,f)
@toy('st_rain',2.72,2.62,.34)
def _():
    z=podium(1.,'#ffc1d0','#ff9ab2','#b5e69a')
    def f():
        for x,y,q,r in((-.42,.25,1.62,.24),(-.12,.22,1.76,.32),(.24,.25,1.72,.29),(.52,.26,1.60,.21),(.05,.20,1.56,.26)):ball((x,y,q),r,m('#ffffff',.9),(1.08,.8,.88),n=36)
        for x,y,q,c,c2 in((-.48,.05,1.12,'#ff8fab','#f7708a'),(.02,-.02,1.28,'#ffd166','#f5b93f'),(.50,.05,1.02,'#a9dd8a','#8cc96c')):scoop3(x,y,q,.86,c,c2)
        place(.52,.0,-.22,.0,0,lambda:(bucket(False),bucket(True)));scoop3(-.10,-.22,.50,.72,'#c4a5f7','#ab88ea');scoop3(.13,-.24,.50,.72,'#fff6e6','#f0dcbc');garden_(1.,16,front=False)
    on(z,f)
@toy('st_train',2.72,2.62,.34)
def _():
    z=podium(1.,'#a9d8f7','#7dbdf0','#b5e69a')
    def f():
        WD,WL=m('#c98d55'),m('#f0cd9c')
        L=[(.08+.52*math.cos(a),.18,.86+.52*math.sin(a)) for a in[TAU*j/60 for j in range(60)]];tube(L,.060,WD,cyc=True);tube([(x,y-.045,q) for x,y,q in L],.040,WL,cyc=True)
        B=[(-.96,-.06,.30),(-.60,-.05,.44),(-.24,.02,.36),(.06,.14,.335),(.40,.06,.36),(.72,-.04,.40),(.96,-.06,.30)];tube(catm(B,6),.060,WD);tube([(x,y-.045,q) for x,y,q in catm(B,6)],.040,WL)
        for x,y,q in((-.60,-.05,.42),(.68,-.03,.38),(-.44,.18,.86),(.60,.18,.86)):cyl((x,y+.03,q/2),.030,q,m('#fff6ec'),n=16)
        place(.215,-.30,-.20,.30,0,D['loco']['f']);garden_(1.,16,front=False)
    on(z,f)
@toy('st_worm',2.72,2.62,.34)
def _():
    z=podium(1.,'#cdeeb0','#a4d97e','#b5e69a')
    def f():
        BR=mat('#a9744c',.88,sheen=.25);tube([(-.92,.02,.34),(-.5,.0,.42),(0,.0,.42),(.5,.0,.40),(.92,.02,.46)],.085,BR);cyl((-.86,.05,.17),.075,.36,BR,n=20);cyl((.84,.05,.20),.075,.42,BR,n=20)
        n=11
        for i in range(n):a=math.pi*(1-i/(n-1));ball((-.14+.40*math.cos(a),-.02,.60+.62*math.sin(a)),.155,m(['#8fd46a','#bdea8c'][i%2],.72),n=30)
        ball((.40,-.06,.72),.225,m('#b4e884',.7),(1.06,1,1),n=40);eyes3(.43,-.275,.745,.62);tube([(.37,-.275,.655),(.43,-.29,.63),(.49,-.275,.655)],.012,m('#5a3a2c'))
        for s in(-1,1):tube([(.40+s*.08,-.06,.92),(.40+s*.10,-.06,1.02),(.40+s*.16,-.06,1.07)],.015,m('#79b64f'));ball((.40+s*.17,-.06,1.08),.038,mat('#ffb14d',.4,coat=.35),n=18)
        for x,q,a in((-.70,.50,.9),(.72,.52,.7),(-.62,.36,-1.1),(.60,.34,-1.0)):egg((x+.10*math.cos(a),-.06,q+.10*math.sin(a)),(.15,.03,.07),m('#79c266'),(0,-a,0),20)
        scoop3(.74,-.10,.62,.62,'#ff8fab','#f7708a');garden_(1.,16,front=False)
    on(z,f)
