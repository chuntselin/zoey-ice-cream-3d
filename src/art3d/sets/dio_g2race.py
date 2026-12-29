# the race: three cars made of food (the wheels are pt_whl, the painted car is pt_car), a ramp, a candy pole for the gates, a medal, and its stand for the menu
def RT(name,w,up,down=.02,pitch=4.):return toy('rc_'+name,w,up,down,light=SOFTL,pitch=pitch,catch=False)
def ring3(x,z,rx=.46,ry=.36,r=.085,c='#fff3e6'):tube([(x+rx*math.cos(TAU*i/40),-.06+ry*math.sin(TAU*i/40),z) for i in range(40)],r,GL(c),cyc=True)
def lampf(x,z,dy=.24,r=.12):[egg((x,s*dy,z),(.09,r,r),GL('#ffe9a0'),n=24) for s in(-1,1)]
@RT('bana',3.1,2.12)
def _():
    grp(lambda:(bansw(0,1),bstem()),(0,0,0),(-.02,0,1.20),1.66);ring3(-.12,1.10,.44,.34);lampf(1.20,1.02,.20,.10)
@RT('berry',3.1,1.90)
def _():
    def b():
        berb()
        for z,n,o in((-.45,6,0),(-.29,9,.5),(-.12,11,0),(.05,12,.5),(.21,12,0)):
            r=[a for (a,b_),(c,d) in zip(BERP,BERP[1:]) if b_<=z<=d][0]
            for i in range(n):a=TAU*(i+o)/n;egg((r*.985*math.cos(a),r*.985*math.sin(a),z),(.024,.028,.026),m('#ffdf8a'),(0,.25,a),12)
        calyx()
    e=grp(b,(0,-math.pi/2,0),(-.06,0,.92));e.scale=(1.12,1.12,2.15);ring3(-.10,1.50,.42,.32);lampf(1.16,.86,.22,.11)
@RT('cone',3.1,1.90)
def _():
    W_=m('#eab56c');z0=.86;R=lambda x:.60-.46*max(0,(x+.30)/1.62)
    def c():
        lathe((0,0,0),[(0,-1.36),(.08,-1.35),(.14,-1.30),(.60,.30),(.60,.36),(0,.36)],W_,n=70)
        for s in(-1,1):
            for i in range(9):
                a0=TAU*i/9;tube([((.605-.46*t)*math.cos(a0+s*t*2.6),(.605-.46*t)*math.sin(a0+s*t*2.6),.30-1.60*t) for t in[k/16 for k in range(17)]],.017,m('#cf9448'))
        tube([(.62*math.cos(TAU*i/60),.62*math.sin(TAU*i/60),.33) for i in range(60)],.055,m('#f5c987'),cyc=True)
    grp(c,(0,-math.pi/2,0),(-.10,0,z0))
    P=GL('#ff9fc4',.5);ball((-.86,0,1.00),.68,P,n=70)
    for i in range(10):a=TAU*i/10;ball((-.50,.60*math.cos(a),z0+.60*math.sin(a)),.17,P,n=24)
    for i in range(34):
        a=i*2.4;t=.25+1.5*((i+.5)/34);d=(-math.cos(t)*.75-.1,math.sin(t)*math.cos(a),math.sin(t)*math.sin(a));L=math.sqrt(sum(q*q for q in d));p=(-.86+.685*d[0]/L,.685*d[1]/L,1.00+.685*d[2]/L);egg(p,(.021,.021,.062),m(['#fff6ea','#ffd24a','#7fd0e6','#a7e08a'][i%4]),(i*1.3,i*.7,i),10)
    ball((-1.02,-.04,1.72),.15,GL('#f0475c',.25),n=36);ring3(.10,1.36,.42,.32);lampf(1.10,.82,.15,.09)
# ---- on the road
@RT('ramp',2.0,.95,.30,16.)
def _():
    slab([(-.92,0),(.92,0),(.92,.62),(.84,.66)],1.5,m('#ffb347'),.05)
    for i in range(3):
        x=-.42+.42*i;z=lambda x:(x+.92)/1.84*.66;o=lambda dx,dy:(x+dx,dy,z(x+dx)+.045);tube([o(-.10,-.42),o(.12,0),o(-.10,.42)],.055,m('#fff8ee'))
@RT('pole',.9,3.75,.12,10.)
def _():
    n=60;H=3.2;v=[];cs=[]
    for j in range(121):
        z=H*j/120
        for i in range(n):a=TAU*i/n;v.append((.13*math.cos(a),.13*math.sin(a),z));cs.append('#ff6f8a' if ((a/TAU*2+z*1.55)%1)<.5 else '#fffaf2')
    paint(v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(120) for i in range(n)],[ramp(0,[(0,c),(1,c)]) if isinstance(c,str) else c for c in cs],.35,.4)
    ball((0,0,3.36),.24,GL('#ffd24a',.28),n=44);cyl((0,0,.07),.30,.16,GL('#fff3e6'),n=50,b=.05)
@RT('med',1.1,.98,.62)
def _():
    slab([(-.36,.92),(-.06,.92),(.16,.22),(-.12,.22)],.05,m('#ff6f8a'),.015,y=.03);slab([(.36,.92),(.06,.92),(-.16,.22),(.12,.22)],.05,m('#5fb2f5'),.015,y=.06)
    g_=GL('#ffc93c',.26);cyl((0,0,-.06),.48,.16,g_,n=80,rot=(math.pi/2,0,0),b=.06,seg=6);cyl((0,-.07,-.06),.38,.06,GL('#ffe08a',.3),n=70,rot=(math.pi/2,0,0),b=.02);slab(heartP(.235,-.07),.08,GL('#ff6f8a',.3),.025,y=-.115)
# ---- its stand: a round track with two small cars, and a flag
@toy('st_race',2.72,2.62,.34)
def _():
    z=podium(1.,'#9fd0f7','#5aa9e8','#b5e69a')
    def f():
        n=80
        def rng(r0,r1,h,c):v=[(r*math.cos(TAU*i/n),r*.92*math.sin(TAU*i/n),h) for r in(r0,r1) for i in range(n)];link('t',mesh(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]),m(c))
        rng(.40,.90,.035,'#a99db0')
        for r in(.40,.90):
            for i in range(36):a=TAU*(i+.5)/36;o=box((r*math.cos(a),r*.92*math.sin(a),.05),(TAU*r/36*.96,.055,.06),m(['#ff8fa0','#fffaf2'][i%2]),.015,rot=(0,0,a+math.pi/2))
        def wh(k=1.):
            for x in(-.82,.86):
                for s in(-1,1):cyl((x,s*.44,.40),.42,.26,m('#5a4a4c'),n=36,rot=(math.pi/2,0,0),b=.08);cyl((x,s*.56,.40),.24,.06,m('#fff6ea'),n=30,rot=(math.pi/2,0,0),b=.02)
        def berry_():
            wh();e=grp(lambda:(berb(),calyx()),(0,-math.pi/2,0),(-.06,0,.92));e.scale=(1.12,1.12,2.15);ring3(-.10,1.50,.42,.32)
        def bana_():wh();grp(lambda:(bansw(0,1),bstem()),(0,0,0),(-.02,0,1.20),1.66);ring3(-.12,1.10,.44,.34)
        place(.30,-.30,-.62,.05,.10,berry_);place(.27,.46,-.34,.05,.62,bana_)
        tube([(.12,.30,0),(.12,.30,1.62)],.035,m('#fff8f0'));ball((.12,.30,1.65),.07,GL('#ffd24a'))
        for i in range(5):
            for j in range(3):
                y0=.30-.03*math.sin(i*1.1);box((.12+.09+.15*i,y0,1.52-.15*j),(.152,.03,.152),m(['#5a4a58','#fffaf2'][(i+j)%2]),.004)
        garden_(1.,16,front=False)
    on(z,f)
