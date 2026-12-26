# the park: slide and merry-go-round; the boat and the train to the next island; the bedroom
def catm(P,n=8):
    """a smooth line through the points; the game uses the same one (play.js)"""
    o=[];Q=[P[0]]+list(P)+[P[-1]]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for j in range(n):t=j/n;o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in range(len(b))))
    return o+[tuple(P[-1])]
SLP=[(-1.30,2.50),(-.95,2.46),(-.45,2.05),(.15,1.42),(.70,.98),(1.20,.76),(1.70,.70),(2.12,.72)]
def nrm(P):
    o=[]
    for i in range(len(P)):a,b=P[max(0,i-1)],P[min(len(P)-1,i+1)];d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1;o.append((-(b[1]-a[1])/d,(b[0]-a[0])/d))
    return o
def sweep(P,sec,M):
    N=nrm(P);k=len(sec);v=[(x+n[0]*h,y,z+n[1]*h) for (x,z),n in zip(P,N) for y,h in sec];f=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(P)-1) for j in range(k)]+[tuple(range(k)),tuple((len(P)-1)*k+j for j in range(k-1,-1,-1))]
    o=link('sw',mesh(v,f),M,smooth=False);return o
def rail_(P,y,h,r,M):N=nrm(P);tube([(x+n[0]*h,y,z+n[1]*h) for (x,z),n in zip(P,N)],r,M)
def slide_(front):
    P=catm(SLP);PK,DK,CR_=m('#ffb3c6'),m('#ff8fab'),m('#fff6ec');Y=-.41 if front else .41
    if not front:
        sweep(P,[(-.38,-.05),(.38,-.05),(.38,.025),(-.38,.025)],PK)
        for y in(-.41,.41):sweep(P,[(y-.045,-.09),(y+.045,-.09),(y+.045,.17),(y-.045,.17)],DK);rail_(P,y,.18,.062,CR_)
        for y in(-.35,.35):
            tube([(-2.66,y,0),(-2.02,y,2.42)],.058,m('#8fd0f2'));[cyl((x,y,1.22),.055,2.44,m('#8fd0f2'),n=24) for x in(-1.98,-1.30)]
        for i in range(6):t=(i+.75)/6.4;box((-2.66+.64*t,0,2.42*t),(.22,.72,.065),m(['#ffd45e','#8fd6a8','#ff9fb5'][i%3]),.028,4)
        box((-1.64,0,2.45),(.84,.84,.10),m('#ffd45e'),.035,4)
        for x,z in((.18,1.28),(1.42,.62)):
            for y in(-.34,.34):cyl((x,y,z/2),.048,z,m('#8fd0f2'),n=22)
        tuft(-.7,.5,'#8fcf7e',.26,2);tuft(1.0,-.48,'#7cc070',.22,4);[flower(-.5+.36*j,-.62-.05*(j%2),['#ff8fab','#ffd34d','#ffffff','#c4a5f7'][j%4],.14,1.3) for j in range(4)]
    else:sweep(P,[(Y-.045,-.09),(Y+.045,-.09),(Y+.045,.17),(Y-.045,.17)],DK);rail_(P,Y,.18,.062,CR_)
    y=-.37 if front else .37;tube(catm([(-2.10,y,2.10),(-2.02,y,2.62),(-1.92,y,3.02),(-1.62,y,3.18),(-1.34,y,3.02),(-1.26,y,2.66)],5),.052,m('#ffd45e'))
@toy('sldb',6.4,3.40,.36,light=SOFTL,pitch=8.)
def _():slide_(0)
@toy('sldf',6.4,3.40,.36,light=SOFTL,pitch=8.,catch=False)
def _():slide_(1)
BC=['#ff8fab','#ffd34d','#8fd0f2','#8fd6a8','#c4a5f7','#ffb067']
def pool_(front):
    q=RG(5);R=1.28
    for z,c in((.19,'#7fc4ee'),(.53,'#fff6ec')):tube([(R*math.cos(t),R*math.sin(t),z) for t in[(math.pi if front else 0)+math.pi*j/44 for j in range(45)]],.20,m(c))
    for i in range(150):
        a=TAU*q.random();r=1.10*q.random()**.55;x,y=r*math.cos(a),r*math.sin(a)
        if (y<-.42)!=front:continue
        ball((x,y,.50+.10*q.random()+(.05 if front else 0)),.135,mat(BC[i%6],.35,coat=.35),n=22)
    if not front:cyl((0,0,.42),1.15,.10,m('#7fb4dc'),n=60,b=0)
@toy('poolb',3.3,1.10,.72,light=SOFTL,pitch=16.)
def _():pool_(False)
@toy('poolf',3.3,1.10,.72,light=SOFTL,pitch=16.,catch=False)
def _():pool_(True)
# ---- the merry-go-round: floor, middle, roof; the horses go round between them ----
def fan(prof,cols,n):
    """a cone of stripes"""
    k=6
    for i in range(n):
        v=[];f=[]
        for r,z in prof:v+=[(r*(1+.018*math.sin(math.pi*j/k))*math.cos(TAU*(i+j/k)/n),r*(1+.018*math.sin(math.pi*j/k))*math.sin(TAU*(i+j/k)/n),z) for j in range(k+1)]
        for a in range(len(prof)-1):f+=[(a*(k+1)+j,a*(k+1)+j+1,(a+1)*(k+1)+j+1,(a+1)*(k+1)+j) for j in range(k)]
        link('fan',mesh(v,f),m(cols[i%len(cols)]))
@toy('crbb',5.7,1.05,.92,light=SOFTL,pitch=14.)
def _():
    cyl((0,0,.09),2.62,.18,m('#fff6ec'),n=120,b=.05,seg=5);cyl((0,0,.27),2.46,.30,m('#ff9fb5'),n=120,b=.04,seg=5);cyl((0,0,.435),2.50,.06,m('#ffd45e'),n=120,b=.025);cyl((0,0,.455),2.40,.05,m('#fff0dc',.9),n=120,b=.01)
    for r,c in((1.95,'#ffd9e2'),(1.30,'#cfe9f8')):tube([(r*math.cos(t),r*math.sin(t),.482) for t in[TAU*j/90 for j in range(90)]],.035,m(c),cyc=True)
    for i in range(28):a=TAU*(i+.5)/28;ball((2.50*math.cos(a),2.50*math.sin(a),.27),.075,mat(['#fff6ec','#ffd45e'][i%2],.4,coat=.4),n=18)
@toy('crbc',1.9,3.75,.30,light=SOFTL,pitch=14.,catch=False)
def _():
    lathe((0,0,.46),[(.74,0),(.76,.10),(.60,.22),(.50,.42),(.50,2.50),(.62,2.72),(.78,2.86),(.78,3.0),(0,3.0)],m('#fff0dc'),n=64)
    for z,r,c in((.56,.77,'#ff9fb5'),(.86,.54,'#ffd45e'),(2.92,.55,'#ffd45e'),(3.34,.80,'#ff9fb5')):tube([(r*math.cos(t),r*math.sin(t),z) for t in[TAU*j/60 for j in range(60)]],.05,m(c),cyc=True)
    for a in(-2.35,-1.57,-.79):x,y=.50*math.cos(a),.50*math.sin(a);egg((x*1.02,y*1.02,1.86),(.20,.06,.62),m('#ffd45e'),(0,0,a+math.pi/2),36);egg((x*1.10,y*1.10,1.86),(.155,.05,.54),mat('#cfeefb',.08,coat=1.),(0,0,a+math.pi/2),36)
@toy('crbt',6.2,5.45,-2.0,light=SOFTL,pitch=14.,catch=False)
def _():
    fan([(2.80,3.35),(2.76,3.50),(2.05,3.86),(1.25,4.26),(.55,4.62),(.12,4.84)],['#ff9fb5','#fff6ec'],20)
    for i in range(40):a=TAU*(i+.5)/40;egg((2.80*math.cos(a),2.80*math.sin(a),3.27),(.21,.06,.20),m(['#ff9fb5','#fff6ec'][(i//2)%2]),(0,0,a+math.pi/2),20)
    tube([(2.82*math.cos(t),2.82*math.sin(t),3.42) for t in[TAU*j/90 for j in range(90)]],.065,m('#ffd45e'),cyc=True);[ball((2.90*math.cos(a),2.90*math.sin(a),3.42),.062,glow('#fff0b0',1.7),n=14) for a in[TAU*(j+.5)/30 for j in range(30)]]
    ball((0,0,4.92),.17,GOLD(),n=30);star3(0,-.05,5.20,.20,'#ffd34d',.34)
def horse_(B,M,S_):
    """a wooden horse in the middle of a jump, looking right"""
    H=mat(B,.42,coat=.25);N=m(M);D_=m('#6b5146');egg((0,0,.80),(.50,.225,.265),H,n=44);egg((.32,0,.86),(.25,.215,.26),H,n=36);egg((-.34,0,.83),(.25,.225,.27),H,n=36);tube(catm([(.36,0,.92),(.52,0,1.12),(.60,0,1.34)],6),.145,H);egg((.72,0,1.40),(.235,.145,.155),H,(0,.42,0),36);egg((.85,0,1.32),(.125,.118,.110),m('#fff3e6') if B!='#fffaf4' else m('#ffe3d8'),(0,.42,0),28)
    [egg((.60,s*.085,1.565),(.045,.035,.095),H,(0,-.15,0),16) for s in(-1,1)];ball((.735,-.128,1.445),.030,mat('#33262a',.15,coat=.8),n=16);ball((.744,-.153,1.456),.010,m('#ffffff'),n=8);egg((.70,-.128,1.365),(.045,.018,.028),m('#ffb0b8'),n=12)
    for i in range(7):t=i/6;x=.62-.36*t-.04*math.sin(t*3);z=1.58-.62*t;egg((x-.10,0,z),(.105,.10,.105),N,n=20)
    egg((.68,0,1.58),(.12,.09,.075),N,(0,.3,0),18);[tube(catm([(-.55,y,.92),(-.76,y*1.4,.96),(-.90,y*1.6,.78),(-.94,y,.52-.05*j)],5),.062-.008*j,N) for j,y in enumerate((0,.05,-.05))]
    for s,L in((-1,(((.34,.68),(.58,.60),(.62,.36)),((-.36,.66),(-.58,.50),(-.80,.42)))),(1,(((.40,.70),(.66,.72),(.80,.52)),((-.30,.66),(-.48,.44),(-.66,.28))))):
        for a,b,c in L:tube([(a[0],s*.12,a[1]),(b[0],s*.13,b[1]),(c[0],s*.13,c[1])],.068,H);ball((b[0],s*.13,b[1]),.070,H,n=18);egg((c[0],s*.13,c[1]-.02),(.082,.078,.065),D_,n=18)
    egg((-.02,0,.985),(.27,.235,.105),m(S_),n=36);egg((-.02,-.03,.86),(.20,.232,.14),m('#fff6ec'),n=30);egg((-.02,-.05,.88),(.155,.228,.105),m(S_),n=30);tube([(-.24,0,1.06),(-.29,0,1.13)],.06,m('#ffd45e'))
    tube(catm([(.80,-.13,1.40),(.62,-.165,1.22),(.30,-.225,1.06)],5),.014,m('#ffd45e'));tube([(.795+.0*math.cos(t),.135*math.cos(t),1.40+.135*math.sin(t)) for t in[TAU*j/24 for j in range(24)]],.014,m('#ffd45e'),cyc=True);heart3(.36,-.225,.86,.055,'#ff6f8f')
for i_,a_ in enumerate((('#fffaf4','#ff9fb5','#8fc9f0'),('#ffe3b8','#8fc9f0','#ff9f94'),('#e9d9f9','#ffd45e','#8fd6a8'))):
    @toy(f'hrs{i_}',2.1,1.78,.10,light=SOFTL,pitch=5.,catch=False)
    def _(a=a_):horse_(*a)
# ---- the boat ----
def boat_(front):
    n=46;k=12;W_=lambda u:.80*(max(0,1-abs(u)**2.7))**.62;T_=lambda u:.66+(.42*u**2.4 if u>0 else .20*u*u);s=-1 if front else 1
    def side(v0,v1,c,o=0.):
        v=[];f=[]
        for i in range(n+1):
            u=-1+2*i/n;w=W_(u)+o;t=T_(u);X=2.55*u
            for j in range(k+1):a=v0+(v1-v0)*j/k;b=a*math.pi/2;v.append((X*(1-.10*a*(u*u)),s*w*math.cos(b),t-(t+.55)*math.sin(b)))
        for i in range(n):f+=[(i*(k+1)+j,i*(k+1)+j+1,(i+1)*(k+1)+j+1,(i+1)*(k+1)+j) for j in range(k)]
        o_=link('hull',mesh(v,f),mat(c,.5,coat=.2));q=o_.modifiers.new('s','SOLIDIFY');q.thickness=.05;return o_
    side(0,.20,'#fff6ec');side(.20,.27,'#ffd45e',.012);side(.27,1.,'#ff8f7e' if front else '#e87c6c');tube([(2.55*u,s*W_(u),T_(u)) for u in[-1+2*i/40 for i in range(41)]],.062,m('#c98a55'))
    if front:
        for x in(-1.35,.75):tube([(x+.21*math.cos(t),-.80,.16+.21*math.sin(t)) for t in[TAU*j/30 for j in range(30)]],.068,m('#fffaf4'),cyc=True);[tube([(x+.21*math.cos(t),-.805,.16+.21*math.sin(t)) for t in[TAU*(j/4)+.14*q-.14 for q in(0,1,2)]],.072,m('#ff6f7e')) for j in range(4)]
        star3(-.30,-.84,.14,.17,'#ffd34d')
    else:
        cyl((0,0,.30),1.,.06,m('#dba873'),n=50,b=0).scale=(2.25,.70,1);tube([(-.15,.28,.3),(-.15,.28,4.55)],.068,m('#c98a55'));ball((-.15,.28,4.62),.11,GOLD(),n=22);tube([(-.15,.28,1.86),(-2.15,.28,1.80)],.050,m('#c98a55'))
        def sail(A,B,C,cols,by=.22):      # corner at the mast bottom, mast top, far corner
            N_=8
            for c in range(N_):
                v=[];f=[]
                for i in range(7):
                    for j in range(3):
                        a=(c+j/2)/N_;b=i/6;x=A[0]+(B[0]-A[0])*a+(C[0]-A[0])*b*(1-a);z=A[1]+(B[1]-A[1])*a+(C[1]-A[1])*b*(1-a);v.append((x,.28-by*math.sin(math.pi*b)*(1-a*.8),z))
                f=[(i*3+j,i*3+j+1,(i+1)*3+j+1,(i+1)*3+j) for i in range(6) for j in range(2)];o_=link('sail',mesh(v,f),m(cols[c%2]));q=o_.modifiers.new('s','SOLIDIFY');q.thickness=.03
        sail((-.24,1.92),(-.24,4.45),(-2.12,1.86),['#ff9fb5','#fff6ec']);sail((.02,1.75),(-.06,4.25),(1.85,1.62),['#8fd0f2','#fff6ec'],.18)
        egg((.10,.26,4.60),(.30,.02,.13),m('#ffd45e'),(0,.15,0),20)
@toy('bot0',5.9,4.85,.72,light=SOFTL,pitch=7.,catch=False)
def _():boat_(0)
@toy('bot1',5.9,4.85,.72,light=SOFTL,pitch=7.,catch=False)
def _():boat_(1)
# ---- the train ----
@toy('loco',3.3,2.62,.16,light=SOFTL,pitch=4.,catch=False)
def _():
    R_=(0,math.pi/2,0);BL,CO,CR_=mat('#6fbdea',.4,coat=.35),mat('#ff8f7e',.45,coat=.25),m('#fff6ec');box((.02,0,.46),(2.55,.86,.13),m('#5a6f8f'),.04,4)
    cyl((.50,0,1.00),.46,1.50,BL,n=60,rot=R_,b=.07,seg=5);[cyl((x,0,1.00),.475,.075,GOLD(),n=60,rot=R_,b=.02) for x in(-.08,.42,.92)];cyl((1.22,0,1.0),.42,.12,m('#5a6f8f'),n=54,rot=R_,b=.05);ball((1.30,0,1.0),.13,GOLD(),n=26)
    lathe((.86,0,1.40),[(.15,0),(.15,.30),(.17,.36),(.27,.58),(.28,.64),(.20,.64),(.16,.50),(0,.48)],BL,n=44);tube([(.86+.265*math.cos(t),.265*math.sin(t),2.03) for t in[TAU*j/36 for j in range(36)]],.035,GOLD(),cyc=True);lathe((.28,0,1.42),[(.20,0),(.20,.12),(.13,.24),(0,.28)],GOLD(),n=36)
    egg((1.16,0,1.52),(.12,.11,.12),mat('#fff3c0',.2,emit='#ffe9a0',power=1.2),n=26);box((1.12,0,1.42),(.16,.18,.05),GOLD(),.015)
    box((-.72,-.41,.84),(1.02,.06,.66),CO,.045,5);box((-.72,.41,.84),(1.02,.06,.66),m('#e87c6c'),.03,4);box((-.24,0,.95),(.07,.80,.84),CO,.02,4);heart3(-.72,-.45,.80,.17,'#fff6ec');box((-.72,-.42,1.19),(1.10,.10,.07),CR_,.025,4)
    for x in(-1.19,-.25):
        for y in(-.40,.40):cyl((x,y,1.72),.045,1.06,CR_,n=20)
    o=lathe((-.72,0,2.24),[(.66,0),(.67,.06),(.55,.16),(.30,.235),(0,.26)],CO,n=60);o.scale=(1.08,.84,1.);tube([(-.72+.72*math.cos(t),.56*math.sin(t),2.27) for t in[TAU*j/50 for j in range(50)]],.04,CR_,cyc=True)
    [tube([(1.28+.02*j,-.30+.12*j,.44),(1.52-.012*(j-2.5)**2,-.36+.145*j,.13)],.034,m('#ffd45e')) for j in range(6)];tube([(1.50,-.38,.12),(1.54,0,.12),(1.50,.38,.12)],.040,m('#ffd45e'));tube([(-1.25,0,.46),(-1.50,0,.46)],.05,m('#5a6f8f'))
for i_,c_ in enumerate((('#ffd45e','#ff9f7a'),('#8fd6a8','#ffd45e'),('#ff9fb5','#8fd0f2'))):
    @toy(f'wag{i_}',2.2,1.36,.16,light=SOFTL,pitch=4.,catch=False)
    def _(c=c_):
        box((0,0,.42),(1.66,.84,.11),m('#5a6f8f'),.04,4);v=box((0,0,.82),(1.60,.88,.72),mat(c[0],.45,coat=.25),.13,8);box((0,0,1.20),(1.72,.98,.10),m('#fff6ec'),.045,5);box((0,-.02,1.225),(1.48,.80,.07),m('#8a6a56'),.02,3);[cyl((x,-.445,.82),.085,.05,m(c[1]),n=26,rot=(math.pi/2,0,0),b=.02) for x in(-.55,.55)];(star3 if c_[1]=='#ffd45e' else heart3)(0,-.45,.80,.17,'#fff6ec');tube([(.84,0,.46),(1.10,0,.46)],.045,m('#5a6f8f'))
@toy('twhl',.86,.43,.43,light=SOFTL,pitch=0.,catch=False)
def _():wheel_(0,0,0,.36)
@toy('prtl',2.3,6.6,.5,light=SOFTL,pitch=4.,catch=False)
def _():
    q=RG(3);G_=['#b9aea6','#cbbfb4','#a99d96']
    for i in range(13):z=.10+i*.50;box((.05*math.sin(i*2.1),0,z),(1.02+.10*(i%2),.92,.50),m(G_[i%3],.92),.15,6,rot=(0,.03*math.sin(i*3),0))
    for i in range(16):z=.2+6.2*q.random();a=.62*(1 if q.random()>.5 else -1);egg((a,-.35+.2*q.random(),z),(.26,.20,.22),m(['#79c56c','#8dd47e','#66b45e'][i%3]),n=20)
    for i in range(7):egg((-.75+.25*i,-.30,.02+.05*(i%2)),(.30,.24,.24),m(['#79c56c','#8dd47e'][i%2]),n=22)
# ---- the two new pictures of the park menu: the same toys, small ----
def place(k,x,y,z,rz,fn):
    sc=bpy.context.scene.collection;a=set(sc.objects);fn();e=bpy.data.objects.new('e',None);sc.objects.link(e)
    for o in list(sc.objects):
        if o not in a and o is not e and o.parent is None:o.parent=e
    e.location=(x,y,z);e.rotation_euler=(0,0,rz);e.scale=(k,k,k);return e
@toy('st_slide',2.72,2.62,.34)
def _():
    z=podium(1.,'#ffe08f','#ffc94f','#b5e69a')
    def f():place(.40,-.06,.10,0,0,lambda:slide_(0));place(.34,.66,-.34,0,0,lambda:(pool_(False),pool_(True)));garden_(1.,16,front=False)
    on(z,f)
@toy('st_caro',2.72,2.62,.34)
def _():
    z=podium(1.,'#a9e0cf','#7cc9b2','#fff0dc')
    def f():
        def g():
            D['crbb']['f']();D['crbc']['f']();D['crbt']['f']()
            for i in range(6):
                a=TAU*i/6-1.57;place(1.05,1.72*math.cos(a),1.72*math.sin(a),.62+.22*(i%2),a+math.pi/2,D[f'hrs{i%3}']['f']);cyl((1.72*math.cos(a),1.72*math.sin(a),1.95),.045,3.0,GOLD(),n=14)
        place(.355,0,.02,-.02,0,g);garden_(1.,16,front=False)
    on(z,f)
# ---- the bedroom at night ----
def bedl():sky(((-1,'#ffe3d0'),(-.02,'#fdeee6'),(.05,'#ece9fb'),(1,'#d9defa')),.62);sun((.42,.70,-.62),1.55,'#ffe9cf',14);sun((-.7,.45,-.35),.25,'#cfd6ff',30)
def bedroom(o,w,up,down):
    P_=o=='P';shell(w,up,down,'#bcc7f0',('#ecd0b2','#e2bf9b'),'#c9a07a');panels(w,.58,'#f1eefc','#a3b0e8','#e3e3f8');decal(w,.95,up-.12,26 if P_ else 22,('#d5dcfa','#ffeeb8','#e9e2fb'),5,('star','heart','star'))
    X,Z,ww,hh=(0,2.02,2.95,2.1) if P_ else(0,1.70,3.7,1.60);box((X,-.034,Z),(ww,.02,hh),mat('#2c3d7d',.7,emit='#31468f',power=.55),.002);[egg((X+a*ww,-.042,Z-hh/2+.17*hh*q),(ww*r,.012,hh*.17*q),mat('#22316a',.8,emit='#22306a',power=.35),n=26) for a,r,q in((-.36,.20,1.),(-.05,.26,.8),(.30,.24,1.1))];window3(X,Z,ww,hh,'#ffc3cf',sky_=False)
    if P_:
        rug3(0,-1.75,1.75,'#ffb9cb','#fff0dc')
    else:
        shelf3(-2.95,1.42,1.30);teddy3(-3.30,-.14,1.44,1.25);blocks3(-2.62,-.14,1.05) if False else None;jar3(-2.86,-.13,1.44,('#ffd45e','#8fd0f2','#ff9fb5'),1.15);bottle3(-2.58,-.13,1.44,'#ff9fb5',1.05);shelf3(2.95,1.42,1.30);teddy3(3.28,-.14,1.44,1.25,'#e8b0bd','#fff0f2');star3(2.90,-.14,1.64,.18,'#ffd34d');heart3(2.58,-.14,1.60,.13,'#ff8fa8');[frame3(s*2.95,2.18,.62,.50,'#ffd45e' if s<0 else '#8fd6a8','#fdfbff') for s in(-1,1)];heart3(-2.95,-.09,2.16,.10,'#ff8fa8');star3(2.95,-.09,2.18,.10,'#ffb13d');rug3(0,-1.25,2.15,'#ffb9cb','#fff0dc')
for o_ in 'LP':
    @toy(f'r_bed{o_}',*SZ[o_],light=bedl,pitch=14.,catch=False)
    def _(o=o_):bedroom(o,*SZ[o])
@toy('bedz',2.5,1.95,.62,light=bedl,pitch=14.)
def _():
    box((0,.42,.86),(1.96,.16,1.50),m('#ff9fb5'),.075,6);box((0,.34,.92),(1.66,.06,1.14),m('#ffc3d0'),.028,4);heart3(0,.29,1.20,.15,'#fff6ec');[ball((s*.98,.42,1.64),.12,m('#ffd45e'),n=26) for s in(-1,1)];box((0,-.55,.28),(1.86,1.85,.24),m('#fff6ec'),.06,5);box((0,-.55,.50),(1.76,1.80,.26),m('#fdfbff'),.11,7);[cyl((s*.84,-1.36,.12),.075,.26,m('#ffd45e'),n=24) for s in(-1,1)]
    egg((0,.08,.76),(.68,.36,.20),m('#ffffff'),n=48);tube([(.68*math.cos(t),.08+.34*math.sin(t),.74) for t in[TAU*j/40 for j in range(40)]],.026,m('#cfe0fb'),cyc=True)
@toy('bedb',2.5,1.95,.62,light=bedl,pitch=14.,catch=False)
def _():
    B=m('#8fc4f2');box((0,-.98,.47),(1.92,1.20,.66),B,.17,9);egg((0,-1.0,.70),(.80,.52,.16),B,n=44);[star3(x,-1.60,z,.10,'#fff3c0') for x,z in((-.62,.52),(-.20,.34),(.24,.54),(.66,.36))];[star3(x,y,.84,.085,'#fff3c0') for x,y in((-.40,-1.05),(.36,-.95))]
    tube(catm([(-.97,-.44,.60),(-.92,-.40,.80),(-.45,-.38,.89),(0,-.38,.90),(.45,-.38,.89),(.92,-.40,.80),(.97,-.44,.60)],6),.115,m('#fff6ec'))
@toy('cush',1.7,.36,.40,light=bedl,pitch=14.)
def _():egg((0,0,.12),(.72,.50,.17),m('#ececec'),n=50);tube([(.72*math.cos(t),.50*math.sin(t),.12) for t in[TAU*j/50 for j in range(50)]],.036,m('#ffffff'),cyc=True)
@toy('blnk',1.7,1.06,.16,light=bedl,pitch=8.,catch=False)
def _():
    B=m('#dcdcdc');box((0,0,.46),(1.34,.30,.86),B,.145,9);[tube([(x,-.155,.72),(x+.03,-.165,.42),(x-.01,-.15,.16)],.020,m('#cfcfcf')) for x in(-.34,.02,.36)];tube(catm([(-.70,-.02,.74),(-.60,-.12,.90),(0,-.16,.95),(.60,-.12,.90),(.70,-.02,.74)],6),.098,m('#ffffff'));[star3(x,-.17,z,.07,'#ffffff') for x,z in((-.42,.56),(.20,.60),(-.10,.30),(.46,.28))]
def nlamp(on_):
    cyl((0,0,.42),.42,.84,m('#fff6ec'),n=56,b=.05,seg=5);cyl((0,0,.86),.50,.08,m('#ffd45e'),n=56,b=.03);cyl((0,-.41,.45),.075,.04,m('#ffd45e'),n=24,rot=(math.pi/2,0,0),b=.015);lathe((0,0,.90),[(.20,0),(.18,.04),(.075,.10),(.06,.44),(0,.44)],m('#ff9fb5'),n=40)
    S_=mat('#ffe7b0',.6,emit='#ffd98a',power=1.5) if on_ else m('#f0d9b8');lathe((0,0,1.24),[(.50,0),(.52,.05),(.46,.26),(.30,.46),(0,.54)],S_,n=56);tube([(.505*math.cos(t),.505*math.sin(t),1.26) for t in[TAU*j/44 for j in range(44)]],.032,m('#fffaf0'),cyc=True);[egg((.44*math.cos(a),.44*math.sin(a),1.46+.10*(j%2)),(.075,.05,.075),mat('#fff8e4',.6,emit='#fff0c8',power=1.4) if on_ else m('#fbeedb'),n=16) for j,a in enumerate((-2.5,-2.0,-1.5,-1.0,-.5))]
@toy('nlmp0',1.5,1.95,.40,light=bedl,pitch=10.)
def _():nlamp(0)
@toy('nlmp1',1.5,1.95,.40,light=bedl,pitch=10.)
def _():nlamp(1)
@toy('moonb',1.42,1.02,.66,light=SOFTL,pitch=0.,catch=False)
def _():
    Y_=mat('#ffd96a',.45,coat=.3);cu=bpy.data.curves.new('mo','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.02;cu.bevel_depth=.085;cu.bevel_resolution=7;q=cu.splines.new('POLY');A=[(.44*math.cos(t),.44*math.sin(t)) for t in[.95+(TAU-1.9)*j/50 for j in range(51)]];r=.40;cx=.27;t0=math.atan2(A[-1][1],A[-1][0]-cx);t1=math.atan2(A[0][1],A[0][0]-cx)
    if t0>0:t0-=TAU
    B_=[(cx+r*.92*math.cos(t),r*.92*math.sin(t)) for t in[t0-(t0-t1+TAU)*j/30 for j in range(1,30)]];pts=A+B_;q.points.add(len(pts)-1);q.use_cyclic_u=True
    for p_,(X,Z) in zip(q.points,pts):p_.co=(X,Z,0,1)
    link('mo',cu,Y_,(.02,0,-.02),(math.pi/2,.32,0))
    tube(catm([(-.36,-.13,.07),(-.31,-.14,.02),(-.24,-.14,.04)],5),.016,m('#7a4a2a'));egg((-.33,-.12,-.10),(.055,.025,.038),m('#ffab7a'),n=16);tube(catm([(-.24,-.14,-.10),(-.19,-.14,-.14),(-.13,-.13,-.12)],5),.014,m('#7a4a2a'))
    lathe((-.20,-.0,.37),[(.245,0),(.235,.10),(.17,.26),(.085,.40),(0,.46)],m('#8fb4f2'),n=40,rot=(0,-.42,0));tube([(-.20+.245*math.cos(t)*math.cos(.42),.245*math.sin(t),.37+.245*math.cos(t)*math.sin(.42)) for t in[TAU*j/36 for j in range(36)]],.062,m('#ffffff'),cyc=True);ball((-.40,-.0,.79),.085,m('#ffffff'),n=26);[star3(x,-.21,z,.045,'#fff3c0') for x,z in((-.22,.54),(-.30,.66))];star3(.36,-.04,-.10,.13,'#ffd34d')
