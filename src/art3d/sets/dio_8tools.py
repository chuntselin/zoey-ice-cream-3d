# the doctor's things. 1 m = 100 units of the game; z = 0, x = 0 is where the tool touches the animal
def T8(name,w,up,down,pitch=4.,catch=False):return toy(name,w,up,down,light=SOFTL,pitch=pitch,catch=catch)
STL=lambda:mat('#cfd9e2',.20,metal=.60,coat=.5)
WHT=lambda:mat('#fffdf8',.42,coat=.25)
def line3(P,r,M,ends=True):tube(P,r,M);ends and [ball(q,r,M,n=16) for q in(P[0],P[-1])]
def face_s(x,y,z,k=1.,smile=True):
    for s in(-1,1):eye3(x+s*.105*k,y,z,.036*k);egg((x+s*.195*k,y+.01,z-.075*k),(.055*k,.022*k,.036*k),m('#ff9fb0'),n=14)
    if smile:tube([(x-.050*k,y-.005,z-.045*k),(x-.022*k,y-.012,z-.075*k),(x+.022*k,y-.012,z-.075*k),(x+.050*k,y-.005,z-.045*k)],.012*k,m('#6a4030'))
@T8('tspg',.92,.36,.50)
def _():
    box((0,0,.01),(.70,.40,.46),m('#ffdc5e',.85),.11,7);[egg((x,-.195,z),(r,.03,r*.85),m('#e6b43c',.9),n=16) for x,z,r in((-.18,.09,.05),(.05,.13,.038),(.19,-.03,.055),(-.07,-.07,.042),(-.25,-.10,.032),(.11,-.13,.034),(.26,.13,.03))]
    F=mat('#ffffff',.18,coat=.7);[ball((x,-.16,z),r,F,n=24) for x,z,r in((-.33,-.20,.10),(-.13,-.26,.125),(.11,-.25,.115),(.31,-.18,.105),(.0,-.33,.07),(-.24,-.30,.06),(.24,-.31,.065))]
@T8('tshw',1.62,1.05,.16)
def _():
    M=STL();tube([(.02,0,.28),(.14,0,.44),(.36,0,.72),(.54,0,.86),(.72,0,.90),(1.6,0,.92)],.075,M);lathe((0,0,-.02),[(.44,0),(.445,.05),(.40,.14),(.27,.28),(.12,.36),(0,.37)],M,n=54);cyl((0,0,-.02),.46,.09,mat('#7fb6cf',.3,coat=.5),n=54,b=.03);[ball((x,-.43,-.03),.018,m('#e8f6fc'),n=8) for x in(-.2,-.1,0,.1,.2)]
@T8('tleaf',.96,.46,.72)
def _():
    G_=m('#74b85e');tube([(.02,0,-.02),(.16,0,-.28),(.34,0,-.60)],.030,G_);v=[];f=[];n=14
    for i in range(n+1):
        t=i/n;w=.205*math.sin(math.pi*t)**.75*(1-.25*t);cx,cz=.08-.40*t,-.08+.44*t;nx,nz=.44/.595,.40/.595
        for j in range(7):u=(j-3)/3;v.append((cx+nx*w*u,-.02-.07*(1-u*u)*math.sin(math.pi*t),cz+nz*w*u))
    f=[(i*7+j,(i+1)*7+j,(i+1)*7+j+1,i*7+j+1) for i in range(n) for j in range(6)];o=link('l',mesh(v,f),m('#97dc80'));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.045;tube([(.08,-.10,-.08),(-.10,-.13,.12),(-.28,-.08,.31)],.014,m('#d9f5c8'))
def tongs(open_):
    M=STL();o=open_;line3([(0,-.02,0),(.26,-.02,.46),(.53+o,-.0,.92)],.040,M);line3([(.03,.03,.01),(.38,.03,.44),(.70+o,.03,.88)],.040,M);egg((.64+o*.8,0,.96),(.15,.10,.10),mat('#ff9fbc',.4,coat=.3),(0,-.6,0),24)
T8('ttwz0',1.7,1.12,.10)(lambda:tongs(.07));T8('ttwz1',1.7,1.12,.10)(lambda:tongs(0))
def fluff(c,r=.19):
    M=m(c,.95);[ball((r*a,-.03*abs(b),r*b),r*.64,M,n=26) for a,b in((0,.6),(.6,.1),(.4,-.5),(-.4,-.5),(-.62,.1))];ball((0,-.06,0),r*.72,M,n=26)
def cott(c):M=STL();line3([(.05,.03,.08),(.66,.03,.84)],.036,M);line3([(.12,.03,.02),(.80,.03,.74)],.036,M);fluff(c)
T8('tcot0',1.75,1.0,.36)(lambda:cott('#fffdf8'));T8('tcot1',1.75,1.0,.36)(lambda:cott('#f0dcc4'))
@T8('tswb',1.5,1.0,.22)
def _():line3([(.04,.02,.06),(.62,.02,.84)],.032,mat('#8fd0f2',.4,coat=.3));egg((0,-.01,0),(.135,.12,.105),m('#fffdf8',.95),(0,-.93,0),30);[ball((.055*math.cos(a),-.08,.04*math.sin(a)),.05,m('#ffffff',.95),n=16) for a in(0,1.6,3.1,4.6)]
@T8('ticb',1.24,.72,.50)
def _():
    B=mat('#a6dcf7',.30,coat=.5);egg((0,0,-.02),(.47,.34,.40),B,n=50);egg((0,.0,.24),(.28,.22,.20),B,n=36);cyl((0,0,.47),.19,.17,mat('#ff8f88',.35,coat=.4),n=40,b=.05);cyl((0,0,.36),.155,.06,m('#e8756e'),n=36,b=.02);[tube([(.19*math.cos(a),.19*math.sin(a),.41),(.19*math.cos(a),.19*math.sin(a),.53)],.012,m('#ffb0aa')) for a in[TAU*k/16 for k in range(16)]]
    W_=mat('#ffffff',.4)
    for X,Z,k in((-.27,.10,.12),(.25,-.17,.11),(.21,.21,.085)):Y=-.335*math.sqrt(max(0,1-(X/.47)**2-((Z+.02)/.42)**2))-.015;[tube([(X-k*math.cos(a),Y,Z-k*math.sin(a)),(X+k*math.cos(a),Y,Z+k*math.sin(a))],.016,W_) for a in(0,math.pi/3,2*math.pi/3)]
    face_s(0,-.335,-.03,1.)
@T8('trol',.66,.32,.32)
def _():
    M=m('#fffdf6');cyl((0,.05,0),.26,.30,M,n=60,rot=(math.pi/2,0,0),b=.04);[tube([(r*math.cos(a),-.115,r*math.sin(a)) for a in[TAU*k/50 for k in range(50)]],.014,m('#e2d3bf'),cyc=True) for r in(.20,.135)];cyl((0,-.03,0),.075,.20,m('#ff9fbc'),n=30,rot=(math.pi/2,0,0),b=.02)
@T8('tdrp',.62,1.06,.06)
def _():
    P_=mat('#ffa3bd',.35,coat=.4);lathe((0,0,.60),[(.165,0),(.19,.06),(.205,.18),(.18,.31),(.10,.385),(0,.40)],P_,n=44);cyl((0,0,.62),.215,.075,m('#fffaf0'),n=44,b=.025);lathe((0,0,-.0),[(.012,0),(.05,.10),(.10,.15),(.175,.22),(.20,.32),(.205,.58),(0,.58)],mat('#a8dcf6',.15,coat=.8),n=48);star3(0,-.205,.42,.095,'#fff3c0',.3);tube([(-.12,-.165,.28),(-.12,-.17,.52)],.016,mat('#ffffff',.3,emit='#ffffff',power=.5))
@T8('tcmb',1.24,.30,.30)
def _():
    M=mat('#ffb0c6',.38,coat=.35);box((0,0,.09),(1.08,.17,.22),mat('#ff98b6',.35,coat=.4),.085,6);[tube([(-.44+.11*i,0,.02),(-.44+.11*i,0,-.19)],.034,M) for i in range(9)];[ball((-.44+.11*i,0,-.19),.034,M,n=12) for i in range(9)];heart3(.38,-.095,.085,.055,'#ffffff')
@T8('tsh0',.62,.30,.30)
def _():cyl((-.32,0,0),.095,.22,mat('#ffd45e',.35,coat=.4),n=36,rot=(0,math.pi/2,0),b=.03);cyl((-.215,0,0),.06,.06,mat('#ffc23d',.35,coat=.4),n=30,rot=(0,math.pi/2,0),b=.015);tube([(-.20,0,0),(-.02,0,0)],.016,STL());ball((-.02,0,0),.016,STL(),n=10)
@T8('tsh1',.46,.32,.32)
def _():cyl((0,0,0),.235,.13,mat('#ff8f9f',.35,coat=.4),n=48,rot=(0,math.pi/2,0),b=.05)
@T8('tsh2',.40,.34,.34)
def _():cyl((0,0,0),.27,.12,mat('#7fd0c0',.35,coat=.4),n=48,rot=(0,math.pi/2,0),b=.045)
@T8('ttch',2.9,.36,.36)
def _():
    B=mat('#83c3ee',.35,coat=.4);cyl((-1.07,0,0),.145,.62,B,n=48,rot=(0,math.pi/2,0),b=.05);[tube([(x,.150*math.cos(a),.150*math.sin(a)) for a in[TAU*k/30 for k in range(30)]],.014,m('#5fa6dc'),cyc=True) for x in(-1.28,-1.22,-1.16)];Y=mat('#ffd45e',.35,coat=.4);o=cyl((-.66,0,0),.155,.24,Y,r2=.255,n=52,rot=(0,math.pi/2,0),b=.02);cyl((-.535,0,0),.27,.06,m('#fff3c4'),n=52,rot=(0,math.pi/2,0),b=.02);cyl((-.505,0,0),.225,.03,mat('#fffbe0',.3,emit='#fff0a0',power=2.),n=44,rot=(0,math.pi/2,0),b=.01);egg((-1.02,-.145,.0),(.075,.035,.055),mat('#ff8f9f',.35,coat=.4),n=22)
@T8('ttmp',3.4,.24,.24)
def _():
    box((.73,0,0),(1.60,.20,.34),WHT(),.165,9);ball((.06,-.06,0),.145,mat('#f5485f',.2,coat=.8),n=34);box((.80,-.095,0),(1.18,.03,.115),m('#f2dbe0'),.055,5);[tube([(.42+.20*i,-.10,.145),(.42+.20*i,-.105,.085)],.010,m('#a98f8a')) for i in range(6)]
@T8('ttis',.80,.34,.34)
def _():
    n=16;v=[];f=[]
    for i in range(n+1):
        for j in range(n+1):a,b=i/n*2-1,j/n*2-1;v.append((.285*a*(1+.06*math.sin(b*3))+.03,-.045*math.sin(a*7+b*2)-.05*(1-a*a)*(1-b*b),.20*b*(1+.10*math.sin(a*4+1))))
    f=[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)];o=link('t',mesh(v,f),m('#ffffff',.9));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.022;heart3(.20,-.075,-.09,.045,'#ffb3c8')
@T8('tplm',2.7,.42,.62)
def _():
    S_=mat('#ffd9bf',.55,sss=.12,sheen=.2);W_=m('#fffdf8');tube([(-1.35,.02,-.40),(-.85,.0,-.235),(-.44,.0,-.115)],.185,W_);tube([(-.475,0,-.125),(-.435,0,-.112)],.196,m('#6cc7bb'));tube([(-.44,0,-.11),(-.20,0,-.05)],.125,S_);egg((-.06,0,-.03),(.215,.12,.20),S_,(0,.2,0),40)
    for a,b in(((.0,.11),(.22,.20)),((.06,.03),(.30,.06)),((.04,-.07),(.27,-.09)),((-.02,-.14),(.18,-.215))):tube([(a[0],0,a[1]),(b[0],0,b[1])],.070,S_);ball((b[0],0,b[1]),.070,S_,n=22)
    tube([(-.13,-.02,.10),(-.05,-.04,.29)],.072,S_);ball((-.05,-.04,.29),.072,S_,n=22)
@T8('tspn',1.8,.26,.52)
def _():
    M=STL();line3([(.14,0,-.05),(.40,0,-.13),(.84,0,-.34)],.045,M);o=lathe((0,0,0),[(.0,-.09),(.12,-.075),(.205,-.02),(.225,.03),(.205,.03),(.12,-.045),(0,-.06)],M,n=44,sc=(1.05,.9,1));o.rotation_euler=(.62,.18,0)
@T8('tbrs',2.7,.30,.66)
def _():
    P_=mat('#ff98b6',.35,coat=.4);box((-.02,0,-.075),(.72,.17,.16),P_,.075,6);tube([(.28,0,-.09),(.50,0,-.17),(1.30,0,-.53)],.075,P_);ball((1.30,0,-.53),.075,P_,n=20)
    for i in range(7):
        for j in(0,1):x=-.30+.098*i;tube([(x,-.04+.08*j,-.02),(x,-.04+.08*j,.185)],.044,m(['#bfe6fb','#ffffff'][(i+j)%2]));ball((x,-.04+.08*j,.185),.044,m(['#bfe6fb','#ffffff'][(i+j)%2]),n=12)
@T8('tcup',1.0,.20,.62,pitch=14.)
def _():
    Y=mat('#ffd45e',.38,coat=.4);lathe((.20,0,-.47),[(.165,0),(.185,.03),(.235,.50),(.25,.53),(.225,.53),(.17,.06),(0,.05)],Y,n=52);cyl((.20,0,.035),.226,.02,mat('#bfe9f7',.12,coat=.8),n=44,b=0);tube([(.20+.245*math.cos(a),.245*math.sin(a),.06) for a in[TAU*k/44 for k in range(44)]],.020,m('#ffe08a'),cyc=True);star3(.20,-.215,-.20,.10,'#fffbe6',.3)
@T8('tfan',1.1,.66,.90)
def _():
    line3([(0,.03,-.10),(.08,.03,-.80)],.045,m('#dfa574'));n=16
    for i in range(n):a=TAU*(i+.5)/n;egg((.24*math.cos(a),.0,.18+.24*math.sin(a)),(.22,.028,.060),m(['#ffd3e0','#ffe8f0'][i%2]),(0,-a,0),20)
    tube([(.44*math.cos(a),0,.18+.44*math.sin(a)) for a in[TAU*k/60 for k in range(60)]],.030,m('#ff9fbc'),cyc=True);heart3(0,-.055,.17,.185,'#ff7f9d')
@T8('tprb',.70,1.04,.12)
def _():
    lathe((.02,0,0),[(.165,.10),(.155,.28),(.115,.46),(.10,.62),(.10,.84),(.06,.93),(0,.95)],WHT(),n=44);lathe((.01,0,-.05),[(.0,.0),(.12,.01),(.20,.05),(.215,.12),(.205,.19),(0,.19)],mat('#86cbf0',.3,coat=.5),n=48);egg((.02,-.10,.62),(.055,.03,.055),mat('#ff8fb0',.35,coat=.4),n=20)
@T8('tste',.66,.33,.33)
def _():M=STL();cyl((0,.02,0),.255,.14,M,n=60,rot=(math.pi/2,0,0),b=.05);cyl((0,-.07,0),.185,.03,mat('#f4fafd',.25,coat=.6),n=50,rot=(math.pi/2,0,0),b=.012);tube([(.195*math.cos(a),-.075,.195*math.sin(a)) for a in[TAU*k/50 for k in range(50)]],.016,M,cyc=True)
def mot3(i,x,y,z,k):
    if i==0:star3(x,y,z,k*1.15,'#ff9f45',.3)
    elif i==1:heart3(x,y,z-.1*k,k,'#f5506c')
    else:[egg((x+k*.62*math.cos(a),y,z+k*.62*math.sin(a)),(k*.45,k*.22,k*.45),mat('#5a9be8',.4,coat=.3),n=16) for a in[TAU*j/5+.3 for j in range(5)]];ball((x,y-.02,z),k*.38,m('#ffd34d'),n=16)
def plas(i):
    c,d=(('#ffd45e','#fff3c0'),('#ff9fbc','#ffe3ec'),('#8fc9f0','#e2f3ff'))[i];box((0,0,0),(.68,.09,.27),m(c),.125,8);box((0,-.035,0),(.27,.06,.23),m(d),.04,5);mot3(i,0,-.085,.0,.085)
    [ball((s*(.19+.085*(q%2)),-.046,(-.045,.045)[q//2]),.013,m('#d9a56a' if i==0 else '#d97a96' if i==1 else '#5f9cc8'),n=8) for s in(-1,1) for q in range(4)]
def coolp(i):box((0,0,0),(.70,.10,.36),mat(('#ffeeb0','#ffd6e2','#c8ecff')[i],.35,coat=.5),.14,8);box((0,-.03,0),(.56,.08,.24),mat(('#fff8dc','#ffedf2','#e8f7ff')[i],.35,coat=.5),.10,7);mot3(i,0,-.09,.0,.09)
def syrup(i):
    c=(('#ffd257','#ffb732'),('#ff9dbd','#f0608a'),('#8fcbff','#4c96dc'))[i];lathe((0,0,.0),[(.22,0),(.265,.03),(.285,.10),(.285,.48),(.25,.58),(.13,.64),(.11,.70),(0,.70)],mat(c[0],.14,coat=.9),n=56,sc=(1,.72,1));cyl((0,0,.72),.105,.10,mat('#eef9ff',.2,coat=.6),n=36,b=.01);cyl((0,0,.815),.155,.17,m('#fffaf0'),n=44,b=.045);[tube([(.157*math.cos(a),.157*math.sin(a),.76),(.157*math.cos(a),.157*math.sin(a),.86)],.010,m('#efe0cc')) for a in[TAU*k/22 for k in range(22)]]
    o=cyl((0,-.185,.28),.165,.05,m('#fffdf8'),n=44,rot=(math.pi/2,0,0),b=.015);mot3(i,0,-.235,.28,.095);tube([(-.215,-.125,.20),(-.215,-.125,.48)],.018,mat('#ffffff',.3,emit='#ffffff',power=.5))
for i_ in range(3):T8(f'tpl{i_}',.84,.24,.24)(lambda i_=i_:plas(i_));T8(f'tco{i_}',.84,.26,.26)(lambda i_=i_:coolp(i_));T8(f'tsy{i_}',.74,1.0,.08,6.,True)(lambda i_=i_:syrup(i_))
@T8('tdol',1.0,1.14,.10,6.,True)
def _():
    H_=m('#eda055');S_=mat('#ffeedd',.6,sheen=.2);R=mat('#f0607a',.4,coat=.3)
    for s in(-1,1):tube([(s*.09,0,.26),(s*.12,0,.07)],.050,S_);egg((s*.135,-.04,.045),(.095,.13,.060),R,n=26);tube([(s*.10,-.0,.50),(s*.27,-.02,.385)],.045,S_);ball((s*.275,-.02,.38),.055,S_,n=18);egg((s*.12,0,.50),(.09,.08,.075),m('#8fc9f0'),n=20)
    lathe((0,0,.17),[(.27,0),(.285,.03),(.20,.24),(.13,.40),(0,.42)],m('#8fc9f0'),n=48,sc=(1,.8,1),wave=lambda a,t:1+.05*math.sin(a*9)*(1-t));[ball((x,-.215+.10*(z-.17),z),.026,m('#ffffff'),n=10) for x,z in((-.12,.27),(0,.33),(.12,.27),(0,.22))]
    ball((0,.01,.77),.235,S_,(1.0,.92,.90),n=48);o=ball((0,.055,.80),.262,H_,(1.02,.95,.95),n=48)
    egg((0,-.11,.945),(.225,.12,.095),H_,(-.2,0,0),32);[egg((s*.17,-.13,.90),(.09,.09,.10),H_,(0,s*.6,0),22) for s in(-1,1)]
    for s in(-1,1):ball((s*.275,.03,.78),.05,R,n=16);egg((s*.335,.03,.70),(.095,.09,.135),H_,(0,-s*.35,0),26);egg((s*.145,-.195,.70),(.045,.02,.030),m('#ffb0a8'),n=12)
def bunn(k=1.):
    P_=m('#ffdbe6');Q=m('#ff9fbc');W_=m('#fffaf6')
    for s in(-1,1):egg((s*.095,.02,.50),(.085,.07,.22),P_,(0,s*.16,0),28);egg((s*.095,-.04,.50),(.040,.03,.145),Q,(0,s*.16,0),20);egg((s*.135,-.06,-.24),(.105,.13,.085),P_,n=26);egg((s*.135,-.185,-.235),(.05,.02,.045),Q,n=14);egg((s*.205,-.04,-.03),(.07,.075,.125),P_,(0,-s*.6,0),24)
    egg((0,0,-.09),(.20,.17,.215),P_,n=36);egg((0,-.10,-.10),(.12,.085,.14),W_,n=26);egg((0,-.02,.18),(.235,.20,.205),P_,n=44)
    for s in(-1,1):eye3(s*.088,-.195,.20,.033);egg((s*.155,-.18,.125),(.045,.02,.028),m('#ffa0b4'),n=12)
    egg((0,-.225,.145),(.030,.02,.022),mat('#f5607c',.4),n=12);tube([(-.04,-.215,.115),(-.018,-.222,.095),(0,-.224,.112),(.018,-.222,.095),(.04,-.215,.115)],.0095,m('#7a4a4a'))
T8('tbun',.78,.76,.36)(bunn)
@T8('tpin',.96,.48,.48)
def _():
    for i,c in enumerate(('#ff8fae','#ffd34d','#8fd6b4','#8fc9f0','#c8a6f0','#ffb070')):
        a=TAU*i/6;v=[];f=[];n=8;ca,sa=math.cos(a),math.sin(a)
        for p in range(n+1):
            for q in range(n+1):
                u,w=p/n,q/n;x=.40*u;z=(.02+.36*u)*(w)*(1-.25*u*w);y=-.03-.10*math.sin(math.pi*w)*u;v.append((x*ca-z*sa,y,x*sa+z*ca))
        f=[(p*(n+1)+q,(p+1)*(n+1)+q,(p+1)*(n+1)+q+1,p*(n+1)+q+1) for p in range(n) for q in range(n)];o=link('b',mesh(v,f),mat(c,.45,coat=.3));q_=o.modifiers.new('s','SOLIDIFY');q_.thickness=.018
    ball((0,-.12,0),.07,m('#fffaf0'),n=24)
@T8('tlmp',.96,.86,.16,6.,True)
def _():
    cyl((0,0,.02),.27,.12,m('#dfa574'),n=52,b=.05);lathe((0,0,.07),[(.12,0),(.145,.10),(.13,.26),(.12,.36)],m('#fff6e8'),n=40);lathe((0,0,.33),[(.0,.0),(.30,-.02),(.37,.04),(.36,.14),(.26,.31),(.12,.39),(0,.405)],mat('#ff9f8a',.4,coat=.35),n=60);[egg((x,y,z),(r,r*.5,r*.85),m('#fff8ee'),n=20) for x,y,z,r in((-.17,-.285,.50,.060),(.05,-.29,.60,.068),(.21,-.27,.47,.050),(-.03,-.335,.42,.040))];face_s(0,-.135,.24,.52)
MEDC_=('#f0605a','#ff9f45','#f7c531','#74c47a','#5a9be8','#a583d6','#ff8fc4','#dcd6cf')
def medal(i):
    c=MEDC_[i];on=i<7
    for s in(-1,1):o=box((s*.045,.045+.022*s,-.17),(.115,.030,.40),m(c if s<0 or not on else '#fffaf0'),.012,3);o.rotation_euler=(0,-s*.22,0)
    [ball((.215*math.cos(a),0,-.46+.215*math.sin(a)),.072,m(c),(1,.55,1),n=18) for a in[TAU*k/12 for k in range(12)]];cyl((0,-.03,-.46),.215,.09,mat('#ffd24d',.25,metal=.35,coat=.5) if on else m('#e8e2da'),n=52,rot=(math.pi/2,0,0),b=.03);cyl((0,-.075,-.46),.165,.03,mat('#ffe48f',.3,coat=.4) if on else m('#f4f0ea'),n=46,rot=(math.pi/2,0,0),b=.012);star3(0,-.10,-.465,.125,'#ff9f45' if on else '#d8d2ca',.3)
for i_ in range(8):T8(f'tmd{i_}',.68,.06,.80)(lambda i_=i_:medal(i_))
@T8('tcap',.80,.38,.18)
def _():
    lathe((0,.06,-.06),[(.275,0),(.30,.04),(.335,.20),(.31,.27),(.18,.31),(0,.315)],m('#fffdfa'),n=54,sc=(1,.7,1));tube([(.285*math.cos(a),.06+.20*math.sin(a),-.045) for a in[TAU*k/40 for k in range(40)]],.026,m('#ffd3df'),cyc=True);heart3(0,-.19,.10,.085,'#ff5f86')
def hold_():
    if 'HOLD' in bpy.data.materials:return bpy.data.materials['HOLD']
    k=bpy.data.materials.new('HOLD');k.use_nodes=True;n=k.node_tree;n.nodes.clear();h=n.nodes.new('ShaderNodeHoldout');o=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(h.outputs[0],o.inputs[0]);return k
def flat_(P,y,M,d=.02):
    """a flat plate with the outline P (x, z)"""
    cu=bpy.data.curves.new('p','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=d/2;q=cu.splines.new('POLY');q.points.add(len(P)-1);q.use_cyclic_u=True
    for p,(a,b) in zip(q.points,P):p.co=(a,b,0,1)
    return link('p',cu,M,(0,y,0),(math.pi/2,0,0))
def round_(P,r,n=7):
    """rounds the corners of an outline"""
    O=[];L=len(P)
    for i in range(L):
        a,b,c=Vector(P[i-1]),Vector(P[i]),Vector(P[(i+1)%L]);u=(a-b);w=(c-b);k=min(r,u.length*.48,w.length*.48);p=b+u.normalized()*k;q=b+w.normalized()*k
        for j in range(n+1):t=j/n;O.append(tuple(p*(1-t)**2+b*2*t*(1-t)+q*t*t))
    return O
def solid_(P,y0,y1,M,bv):
    cu=bpy.data.curves.new('p','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=max(.001,(y1-y0)/2-bv);cu.bevel_depth=bv;cu.bevel_resolution=5;q=cu.splines.new('POLY');q.points.add(len(P)-1);q.use_cyclic_u=True
    for p,(a,b) in zip(q.points,P):p.co=(a,b,0,1)
    return link('p',cu,M,(0,(y0+y1)/2,0),(math.pi/2,0,0),smooth=False)
# the ambulance: back end (left of -.80), one window for one animal (-.80 .. -.02), the driver (right of -.02). the game cuts the picture there and repeats the middle, one window for every animal
@T8('tamb',3.3,1.86,.12,5.,True)
def _():
    W_=mat('#fffdf8',.38,coat=.35);B_=round_([(-1.00,.20),(-1.00,1.32),(.60,1.32),(.92,1.12),(1.10,.78),(1.42,.66),(1.42,.20)],.17);solid_(B_,-.42,.55,W_,.07)
    P_=m('#ffa9bd');box((.20,-.425,.475),(2.40,.05,.15),P_,.02);box((.21,-.40,.20),(2.44,.12,.13),m('#c6d2da'),.05);box((1.44,-.05,.235),(.17,.96,.17),m('#c6d2da'),.07);box((-1.03,-.05,.235),(.13,.96,.17),m('#c6d2da'),.06)
    M_=m('#ff9fb4');w1=round_([(-.715,.66),(-.715,1.20),(-.105,1.20),(-.105,.66)],.13);w2=round_([(.10,.66),(.10,1.20),(.56,1.20),(.80,1.08),(.955,.80),(.955,.66)],.11);H=hold_()
    for w in(w1,w2):
        tube([(x,-.445,z) for x,z in w],.034,M_,cyc=True);flat_(w,-.60,H,.004)
    cyl((.33,.0,1.40),.34,.07,m('#c6d2da'),n=40,b=.02).scale=(1,.6,1);box((.33,0,1.52),(.52,.36,.20),mat('#ff8293',.2,coat=.7),.09,6);egg((.24,-.17,1.565),(.10,.02,.03),mat('#ffffff',.3,emit='#ffffff',power=.4),n=12)
    egg((1.415,-.33,.52),(.065,.09,.10),mat('#ffe58a',.2,coat=.6,emit='#ffd34d',power=.5),n=24);cyl((.53,-.44,.36),.175,.05,m('#fffaf0'),n=44,rot=(math.pi/2,0,0),b=.015);heart3(.53,-.485,.35,.105,'#ff5f86');tube([(.98,-.44,.60),(.98,-.44,.28)],.010,m('#e6dcd4'));box((.86,-.45,.60),(.12,.03,.035),m('#c6d2da'),.012)
# what a wheel sits in, drawn over the side of the car
@T8('tama',.66,.33,.05,5.)
def _():tube([(.265*math.cos(a),-.43,.265*math.sin(a)) for a in[math.pi*k/18 for k in range(19)]],.045,m('#e6dcd4'));cyl((0,-.30,0),.235,.30,m('#4a4048'),n=44,rot=(math.pi/2,0,0),b=.02)
@T8('tamw',.58,.27,.27)
def _():
    cyl((0,0,0),.235,.16,m('#51464f'),n=54,rot=(math.pi/2,0,0),b=.05);cyl((0,-.07,0),.145,.05,mat('#dfe6ec',.25,metal=.4,coat=.4),n=44,rot=(math.pi/2,0,0),b=.02);[egg((.085*math.cos(a),-.10,.085*math.sin(a)),(.030,.012,.030),m('#a9b6c0'),n=12) for a in[TAU*k/5 for k in range(5)]];ball((0,-.10,0),.038,m('#ff9fb4'),n=16)
@T8('tech',2.2,.92,1.52,5.)
def _():
    W_=WHT();solid_(round_([(-.92,-.70),(-.92,.72),(.92,.72),(.92,-.70)],.20),-.16,.16,W_,.08);solid_(round_([(-.80,-.48),(-.80,.60),(.80,.60),(.80,-.48)],.13),-.20,-.12,m('#9fd8ea'),.03);flat_(round_([(-.76,-.44),(-.76,.56),(.76,.56),(.76,-.44)],.11),-.30,hold_(),.004)
    [egg((x,-.17,-.585),(.062,.05,.062),mat(c,.3,coat=.5),n=20) for x,c in((-.34,'#ff8f9f'),(0,'#ffd45e'),(.34,'#7fd0c0'))];cyl((0,.05,-1.05),.085,.80,m('#dfe7ec'),n=30,b=.01);box((0,.05,-1.40),(1.02,.55,.12),m('#c6d2da'),.055,6);[ball((s*.40,-.16,-1.46),.055,m('#8a96a0'),n=16) for s in(-1,1)]
@T8('thwb',1.7,2.36,.12,4.)
def _():solid_(round_([(-.76,-.06),(-.76,2.24),(.76,2.24),(.76,-.06)],.14),-.0,.14,m('#fff0c8'),.05);[tube([((.50 if i%2 else .36),-.02,.08+.20*i),(.68,-.02,.08+.20*i)],.018 if i%2 else .024,m('#e0a566')) for i in range(11)];tube([(x,-.02,z) for x,z in round_([(-.68,.02),(-.68,2.16),(.68,2.16),(.68,.02)],.10)],.014,m('#ffd98f'),cyc=True)
@T8('thwf',1.4,.16,.48,8.)
def _():box((0,-.05,-.02),(1.22,.60,.17),mat('#86d3b3',.4,coat=.3),.075,6);cyl((0,-.32,-.20),.225,.10,m('#fffdf8'),n=52,rot=(math.pi/2,0,0),b=.03);tube([(.225*math.cos(a),-.345,-.20+.225*math.sin(a)) for a in[TAU*k/50 for k in range(50)]],.020,m('#7cc4a8'),cyc=True);[ball((.155*math.cos(a),-.375,-.20+.155*math.sin(a)),.020,m('#f0506a' if i==2 else '#d9b8a0'),n=10) for i,a in enumerate([math.pi*(-.1-.2*k)+math.pi for k in range(5)])]
@T8('thwc',.66,.50,.12,10.)
def _():
    W2=m('#e9b572');lathe((0,0,-.04),[(0,0),(.12,0),(.127,.012),(.168,.18),(.207,.34),(.21,.36),(.0,.36)],W2,n=44);[tube([(.128*(1+t*.66)*math.cos(a+t*.9*s)*1.01,.128*(1+t*.66)*math.sin(a+t*.9*s)*1.01,-.03+.35*t) for t in(0,.25,.5,.75,1)],.010,m('#cf9450')) for a in[TAU*k/12 for k in range(12)] for s in(-1,1)];cyl((0,0,.355),.25,.12,m('#f3c78c'),n=48,b=.045)
SCP=('#ff9fbc','#ffe08a','#a9e0c4','#a9d4f5','#d3b8f5')
for i_ in range(5):T8(f'tsc{i_}',.66,.28,.28,8.)(lambda i_=i_:(egg((0,0,.02),(.245,.23,.215),m(SCP[i_],.85),n=44),[egg((.215*math.cos(a),.20*math.sin(a),-.115+.02*math.sin(a*3)),(.075,.07,.055),m(SCP[i_],.85),n=16) for a in[TAU*k/11 for k in range(11)]]))
@T8('tbpc',.70,.34,.34)
def _():B=mat('#6fa8e6',.6);solid_(round_([(-.22,-.19),(-.22,.19),(.22,.19),(.22,-.19)],.10),-.10,.10,B,.06);box((0,-.09,0),(.46,.05,.12),m('#4f86c8'),.02);heart3(0,-.13,-.01,.095,'#ffffff')
@T8('tbpb',.72,.40,.34)
def _():R=mat('#f37a6e',.32,coat=.55);lathe((0,0,-.25),[(.0,0),(.15,.02),(.265,.14),(.27,.27),(.18,.42),(.095,.48),(0,.48)],R,n=54);cyl((0,0,.265),.10,.12,STL(),n=36,b=.02)
@T8('tbpg',.80,.38,.38)
def _():
    cyl((0,.02,0),.325,.13,mat('#8fc9f0',.35,coat=.4),n=60,rot=(math.pi/2,0,0),b=.05);cyl((0,-.05,0),.275,.03,m('#fffefa'),n=56,rot=(math.pi/2,0,0),b=.01)
    for i,c in enumerate(('#8fc9f0','#8fd6b4','#8fd6b4','#ffd34d','#ffd34d','#ff9f45','#f0506a')):a=math.pi*(.8+i*.233);ball((.215*math.cos(a),-.07,-.215*math.sin(a)),.028,m(c),n=12)
    heart3(0,-.075,-.155,.050,'#ff8fae')
@T8('tbel',.78,.44,.46,6.)
def _():
    G_=mat('#ffd040',.22,metal=.35,coat=.6);tube([(0,0,.05),(0,0,.30)],.060,m('#dfa574'));ball((0,0,.32),.075,m('#dfa574'),n=20);lathe((0,0,-.27),[(.27,0),(.275,.03),(.225,.09),(.19,.20),(.155,.32),(.07,.375),(0,.38)],G_,n=56);tube([(.265*math.cos(a),.265*math.sin(a),-.255) for a in[TAU*k/44 for k in range(44)]],.028,mat('#ffe08a',.25,coat=.5),cyc=True);ball((0,-.02,-.32),.068,mat('#dc9820',.3,coat=.5),n=20)
@T8('tneb',.92,.74,.10,6.,True)
def _():solid_(round_([(-.33,.0),(-.33,.50),(.33,.50),(.33,.0)],.17),-.20,.20,mat('#d6f1fa',.35,coat=.45),.09);cyl((0,0,.56),.11,.14,mat('#86cbf0',.35,coat=.4),n=36,b=.03);face_s(0,-.215,.30,.98);[tube([(-.10,-.21,.105-.03*k),(.10,-.21,.105-.03*k)],.009,m('#9fcfe0')) for k in range(3)]
def dstar(c,f):
    M=mat(c,.22,coat=.7);R=.44;[egg((R*.50*math.cos(a),0,R*.50*math.sin(a)),(R*.56,.13,R*.29),M,(0,-a,0),30) for a in[TAU*j/5+math.pi/2 for j in range(5)]];egg((0,0,0),(R*.50,.145,R*.50),M,n=36)
T8('tdr0',1.0,.48,.48)(lambda:dstar('#fff8dc',0));T8('tdr1',1.0,.48,.48)(lambda:dstar('#ffd24d',1))
@T8('txry',2.3,.92,.92)
def _():
    E=round_([(-.98,-.80),(-.98,.80),(.98,.80),(.98,-.80)],.24);I_=round_([(-.88,-.70),(-.88,.70),(.88,.70),(.88,-.70)],.17);solid_(E,-.06,.08,mat('#bfe4f5',.35,coat=.4),.05);flat_(I_,-.20,hold_(),.004);[box((s*1.0,-.03,0),(.15,.18,.36),mat('#ff98b6',.35,coat=.4),.07,6) for s in(-1,1)];[ball((x,-.10,z),.028,m('#8fb9cc'),n=10) for x in(-.92,.92) for z in(-.74,.74)]
@T8('ttbg',.86,.42,.38)
def _():
    P_=m('#bfa3f5');egg((0,0,0),(.19,.16,.18),P_,n=40)
    for s in(-1,1):tube([(s*.06,0,.13),(s*.11,0,.24)],.018,m('#8b6fd0'));ball((s*.11,0,.265),.046,mat('#ffd34d',.35,coat=.4),n=16);tube([(s*.14,-.02,-.01),(s*.25,-.02,.07)],.028,m('#a98af0'));ball((s*.255,-.02,.075),.036,m('#a98af0'),n=14);tube([(s*.06,0,-.13),(s*.08,0,-.21)],.030,m('#a98af0'));egg((s*.09,-.03,-.225),(.055,.065,.032),m('#8b6fd0'),n=16)
    face_s(0,-.155,.02,.68)
@T8('tldy',.42,.26,.22)
def _():
    egg((0,0,.095),(.070,.06,.060),m('#40343f'),n=22);R=mat('#f4544c',.25,coat=.7);egg((0,0,-.015),(.125,.10,.125),R,n=34);tube([(0,-.095,.08),(0,-.105,0),(0,-.085,-.12)],.009,m('#40343f'));[egg((x,-.085,z),(.026,.02,.026),m('#40343f'),n=12) for x,z in((-.06,.03),(.06,.03),(-.05,-.06),(.05,-.06))]
    for s in(-1,1):tube([(s*.02,0,.14),(s*.055,0,.205)],.008,m('#40343f'));ball((s*.055,0,.21),.014,m('#40343f'),n=8);ball((s*.030,-.055,.105),.016,m('#ffffff'),n=10)
@T8('tpol',.9,.10,.16,6.,True)
def _():cyl((0,0,.03),.31,.06,m('#c6d2da'),n=50,b=.025);cyl((0,0,.09),.10,.10,m('#e6edf1'),n=34,b=.03)
