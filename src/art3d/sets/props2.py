# landmarks and special pieces, built from props.py
from props import *
def fountain(x,y,k=1.,c='#f4ead9'):
    lathe((x,y,0),[(.62*k,0),(.66*k,.05*k),(.64*k,.24*k),(.68*k,.28*k),(.56*k,.28*k),(.55*k,.20*k),(0,.20*k)],m(c),n=52);cyl((x,y,.225*k),.55*k,.03*k,mat('#9fdcf0',.15,coat=.6),n=48,b=0);lathe((x,y,.2*k),[(.12*k,0),(.07*k,.12*k),(.07*k,.42*k),(.30*k,.50*k),(.32*k,.55*k),(0,.52*k)],m(c),n=40)
    for i in range(8):a=i*math.pi/4;[ball((x+r*k*math.cos(a),y+r*k*math.sin(a),z*k),.035*k,mat('#d9f3fb',.2,coat=.5),n=12) for r,z in((.10,.98),(.20,.94),(.28,.82))]
    ball((x,y,1.0*k),.06*k,mat('#d9f3fb',.2,coat=.5),n=14)
def umbrella(x,y,c=('#ff8f8a','#fff6ec'),h=1.05,r=.42):
    cyl((x,y,h/2),.016,h,m('#fff6ec'),n=12)
    for i in range(10):
        a=i*math.pi/5;v=[(x,y,h+.12)]+[(x+r*math.cos(a+k*math.pi/25),y+r*math.sin(a+k*math.pi/25),h-.05-.02*abs(k-2.5)) for k in range(6)];o=link('u',mesh(v,[(0,k+1,k+2) for k in range(5)]),m(c[i%2]));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.02
    ball((x,y,h+.13),.03,m(c[0]),n=12)
def cafe(x,y,c=('#ff8f8a','#fff6ec')):
    umbrella(x,y,c);cyl((x,y,.42),.27,.035,m('#fffaf2'),n=36)
    for s in(-1,1):cyl((x+s*.42,y,.24),.12,.035,m('#d99a62'),n=26);[tube([(x+s*.42+a,y+b,.23),(x+s*.42+a*1.2,y+b*1.2,0)],.012,m('#8a7a86')) for a,b in((-.07,-.05),(.07,-.05),(0,.08))];tube([(x+s*.53,y,.24),(x+s*.56,y,.5)],.014,m('#8a7a86'));box((x+s*.56,y,.47),(.03,.2,.13),m('#d99a62'),.012)
    cyl((x-.08,y-.06,.465),.045,.05,m('#fff'),n=20);cyl((x+.09,y+.02,.47),.05,.06,m('#ffb0c4'),n=20)
def gondola(x,y,s=1.,c='#4a4f6e',seat='#ef6a6a'):
    p=MK.emp((x,y,0),0,s);v=[];n=26
    pts=[((i/n*2-1)*.95,.05+.42*abs(i/n*2-1)**3.2) for i in range(n+1)]
    for i,(X,Z) in enumerate(pts):w=.17*max(.04,1-abs(i/n*2-1)**2.4);v+=[(X,-w,Z+.12),(X,-w*.6,Z-.02),(X,w*.6,Z-.02),(X,w,Z+.12)]
    f=[(4*i+a,4*i+4+a,4*i+5+a,4*i+1+a) for i in range(n) for a in range(3)]+[(4*i,4*i+3,4*i+7,4*i+4) for i in range(n)];o=link('g',mesh(v,f),mat(c,.35,coat=.4),parent=p);bev(o,.012,2,60);box((0,0,.20),(.5,.22,.06),m(seat),.025,parent=p);box((-.2,0,.28),(.05,.22,.2),m(seat),.02,parent=p);ball((.93,0,.60),.035,mat('#f2c14e',.3,metal=.5),n=12,parent=p)
def pole(x,y,h=1.1,c=('#ef6a6a','#ffffff')):[cyl((x,y,h*(i+.5)/8),.035,h/8,m(c[i%2]),n=18,b=0) for i in range(8)];ball((x,y,h+.03),.05,mat('#f2c14e',.3,metal=.5),n=16)
def abridge(x,y,w=1.7,h=.62,c='#f2dcc4',d=.5):
    n=20;v=[];f=[]
    for i in range(n+1):
        t=i/n*2-1;X=x+t*w/2;Z=h*(1-t*t)+.10;zi=max(-.02,(h*.72)*(1-(t/.72)**2) if abs(t)<.72 else -.02)
        for Y in(-d/2,d/2):v+=[(X,y+Y,Z),(X,y+Y,zi)]
    for i in range(n):a=i*4;b=a+4;f+=[(a,b,b+1,a+1),(a+2,a+3,b+3,b+2),(a,a+2,b+2,b),(a+1,b+1,b+3,a+3)]
    link('br',mesh(v,f),m(c));
    for s in(-1,1):tube([(x+(i/n*2-1)*w/2,y+s*d/2,h*(1-(i/n*2-1)**2)+.30) for i in range(0,n+1,2)],.028,m('#fffaf0'));[cyl((x+t*w/2,y+s*d/2,h*(1-t*t)+.19),.018,.2,m('#fffaf0'),n=10,b=0) for t in(-.9,-.6,-.3,0,.3,.6,.9)]
def windmill(x,y,h=1.5,c='#fff6ea',rc='#e07f62',sail='#fffaf2'):
    lathe((x,y,0),[(h*.24,0),(h*.225,h*.1),(h*.15,h*.72),(h*.155,h*.74)],m(c),n=40);lathe((x,y,h*.74),[(h*.18,0),(h*.13,h*.10),(0,h*.24)],m(rc),n=40);door(x,y-h*.23,.2,.34,'#c9785a');win(x,y-h*.19,h*.45,.13,.15);Z=h*.80;cyl((x,y-h*.17,Z),.05,.10,m('#c98f5a'),n=20,rot=(math.pi/2,0,0))
    for i in range(4):
        a=i*math.pi/2+.35;ca,sa=math.cos(a),math.sin(a);tube([(x,y-h*.2,Z),(x+ca*h*.5,y-h*.2,Z+sa*h*.5)],.014,m('#c98f5a'))
        o=box((x+ca*h*.30-sa*.055,y-h*.195,Z+sa*h*.30+ca*.055),(h*.36,.018,.12),m(sail),.012);o.rotation_euler=(0,-a,0)
def lighthouse(x,y,h=1.8,c=('#ffffff','#ef6a6a'),lit=True):
    n=5
    for i in range(n):r0,r1=h*(.15-.013*i),h*(.15-.013*(i+1));lathe((x,y,h*.72*i/n),[(r0,0),(r1,h*.72/n)],m(c[i%2]),n=36,sub=0)
    cyl((x,y,h*.735),h*.125,h*.03,m('#fffaf2'),n=32);cyl((x,y,h*.81),h*.068,h*.13,glow('#ffe9a0',1.8) if lit else m('#ffe9a0'),n=28);cone(x,y,h*.87,h*.10,h*.13,m(c[1]))
def eiffel(x,y,h=2.6,c='#c9a58a'):
    M=m(c)
    for sx in(-1,1):
        for sy in(-1,1):tube([(x+sx*h*.20,y+sy*h*.10,0),(x+sx*h*.115,y+sy*h*.06,h*.24),(x+sx*h*.05,y+sy*h*.03,h*.55),(x+sx*h*.012,y,h*.92)],h*.017,M)
    for z,w in((.24,.27),(.42,.175)):box((x,y,h*z),(h*w,h*w*.55,h*.028),M,.012)
    for k in range(9):z=h*(.03+.055*k);w=h*(.19-.0175*k)+.0;[tube([(x-s*w,y-h*.06,z),(x+s*w,y-h*.06,z+h*.05)],h*.006,M) for s in(-1,1)] if z<h*.5 else None
    for k in range(7):z=h*(.56+.05*k);w=h*(.048-.006*k);box((x,y,z),(w*2,w,h*.008),M,.003)
    arch(x,y-h*.08,h*.22,h*.06,.03,c,.04);box((x,y,h*.90),(h*.05,h*.05,h*.03),M,.01);cyl((x,y,h*.97),h*.007,h*.12,M,n=10,b=0)
def bigben(x,y,h=2.5):
    c,d='#f0cf96','#d9b070';box((x,y,h*.34),(h*.17,h*.17,h*.68),m(c),.025);[box((x+k*h*.05,y-h*.087,h*.33),(h*.012,.02,h*.60),m(d),.004) for k in(-1,0,1)];box((x,y,h*.74),(h*.205,h*.205,h*.17),m(c),.03);cyl((x,y-h*.105,h*.74),h*.072,.03,m('#fffaf0'),n=40,rot=(math.pi/2,0,0));[tube([(x,y-h*.105-.03,h*.74),(x+a,y-h*.105-.03,h*.74+b)],.007,m('#5a4a5a')) for a,b in((0,h*.05),(h*.035,h*.012))]
    for r,z,H in((.12,.825,.06),(.085,.885,.10)):lathe((x,y,h*z),[(h*r*1.12,0),(h*r*.9,h*H*.3),(h*r*.62,h*H)],m('#7f9ab0'),n=4,rot=(0,0,math.pi/4),sub=1)
    cone(x,y,h*.97,h*.045,h*.14,m('#7f9ab0'))
def phonebox(x,y,k=1.):
    r='#e9524e';box((x,y,.40*k),(.34*k,.34*k,.80*k),m(r),.03);box((x,y,.85*k),(.38*k,.38*k,.07*k),m(r),.025);egg((x,y,.88*k),(.16*k,.16*k,.06*k),m(r),n=24);box((x,y-.17*k,.42*k),(.24*k,.02,.58*k),mat('#cfeaf5',.2,coat=.4),.01)
    for a in(-.06,.06):box((x+a*k,y-.185*k,.42*k),(.014*k,.014,.58*k),m('#fff'),.003)
    for b in(.24,.36,.48,.60):box((x,y-.185*k,b*k),(.24*k,.014,.014*k),m('#fff'),.003)
def bus(x,y,c='#e9524e',k=1.,dbl=True):
    H=.92 if dbl else .56;box((x,y,(.16+H/2)*k),(1.5*k,.5*k,H*k),m(c),.09*k,6)
    for lv in range(2 if dbl else 1):
        box((x,y-.25*k,(.42+.42*lv)*k),(1.36*k,.03,.22*k),mat('#d9f0f8',.2,coat=.4),.03*k);[box((x+a*k,y-.262*k,(.42+.42*lv)*k),(.03*k,.02,.22*k),m(c),.004) for a in(-.45,-.15,.15,.45)]
    box((x,y-.252*k,.63*k),(1.44*k,.02,.05*k),m('#fff3d9'),.01)
    for a in(-.45,.45):cyl((x+a*k,y-.22*k,.13*k),.13*k,.12*k,m('#4a4552'),n=30,rot=(math.pi/2,0,0),b=.03*k);cyl((x+a*k,y-.285*k,.13*k),.06*k,.02,m('#e6e6ea'),n=22,rot=(math.pi/2,0,0))
def taxi(x,y,k=.9,c='#ffc93c'):
    box((x,y,.27*k),(1.15*k,.46*k,.26*k),m(c),.09*k,6);box((x-.03*k,y,.47*k),(.66*k,.40*k,.24*k),m(c),.09*k,6);box((x-.03*k,y-.2*k,.47*k),(.54*k,.02,.14*k),mat('#d9f0f8',.2,coat=.4),.02);box((x-.03*k,y,.62*k),(.2*k,.12*k,.07*k),glow('#fff0b0',1.),.02);[box((x+(i-4.5)*.10*k,y-.235*k,.27*k),(.05*k,.015,.05*k),m(['#3a3540','#fff'][i%2]),.003) for i in range(10)]
    for a in(-.34,.34):cyl((x+a*k,y-.2*k,.12*k),.12*k,.12*k,m('#4a4552'),n=28,rot=(math.pi/2,0,0),b=.03*k);cyl((x+a*k,y-.262*k,.12*k),.055*k,.02,m('#e6e6ea'),n=20,rot=(math.pi/2,0,0))
def tower(x,y,w,h,c,rc,flag='#ffd34d',lit=None):
    cyl((x,y,h/2),w/2,h,m(c),n=40,b=.02);n=9
    for i in range(n):a=math.pi+i*math.pi/(n-1);egg((x+w*.52*math.cos(a),y+w*.52*math.sin(a),h-.03),(w*.085,w*.085,w*.085),m('#fffaf2'),n=12)
    cone(x,y,h+.01,w*.66,w*1.25,m(rc));win(x,y-w/2-.0,h*.62,w*.24,w*.28,lit,arch=True)
    if flag:cyl((x,y,h+w*1.4),.010,.28,m('#8a6458'),n=8,b=0);o=link('fl',mesh([(x+.01,y,h+w*1.4+.13),(x+.22,y,h+w*1.4+.06),(x+.01,y,h+w*1.4-.01)],[(0,1,2)]),m(flag),smooth=False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.015
def castle(x,y,k=1.,c='#fbe6ee',rc=('#c89af0','#ff9fbc'),lit=None):
    box((x,y,.42*k),(1.5*k,.5*k,.84*k),m(c),.03);[box((x+(i-3.5)*.21*k,y-.2*k,.89*k),(.12*k,.12*k,.12*k),m(c),.02) for i in range(8)]
    for s in(-1,1):tower(x+s*.86*k,y-.05,.42*k,1.05*k,c,rc[1],'#8fd6e8',lit)
    tower(x,y+.2,.5*k,1.55*k,c,rc[0],'#ffd34d',lit);door(x,y-.27*k,.36*k,.52*k,'#b9829f');[win(x+s*.42*k,y-.26*k,.52*k,.15*k,.18*k,lit,arch=True) for s in(-1,1)]
def taj(x,y,k=1.,c='#fffaf4'):
    box((x,y,.05*k),(2.5*k,1.1*k,.10*k),m('#f4e4d4'),.02);box((x,y,.42*k),(1.15*k,.7*k,.66*k),m(c),.03);arch(x,y-.36*k,.30*k,.34*k,.07*k,'#f2e2d4',.05);box((x,y-.35*k,.30*k),(.30*k,.03,.42*k),m('#d9b8a8'),.01)
    for s in(-1,1):[ (arch(x+s*.42*k,y-.36*k,.13*k,.12*k+.26*k*j,.03*k,'#f2e2d4',.04)) for j in range(1,2)];cyl((x+s*.36*k,y-.12*k,.80*k),.11*k,.12*k,m(c),n=26);onion(x+s*.36*k,y-.12*k,.85*k,.125*k,.22*k,c);cyl((x+s*1.12*k,y-.2*k,.62*k),.055*k,1.1*k,m(c),n=22);onion(x+s*1.12*k,y-.2*k,1.17*k,.07*k,.15*k,c);[cyl((x+s*1.12*k,y-.2*k,z*k),.07*k,.03*k,m('#f4e4d4'),n=22) for z in(.45,.80,1.12)]
    cyl((x,y,.84*k),.27*k,.18*k,m(c),n=36);onion(x,y,.90*k,.33*k,.58*k,c)
def mosque(x,y,k=1.,c='#eef4f6',rc='#6fb7d6',lit=None):
    box((x,y,.35*k),(1.5*k,.7*k,.7*k),m(c),.04);[win(x+(i-2)*.28*k,y-.36*k,.36*k,.13*k,.2*k,lit,arch=True) for i in(0,1,3,4)];door(x,y-.36*k,.24*k,.48*k,'#c9935a');lathe((x,y,.7*k),[(.46*k,0),(.45*k,.12*k),(.34*k,.34*k),(.14*k,.46*k),(0,.50*k)],m(rc),n=48);cone(x,y,1.19*k,.03*k,.18*k,mat('#f2c14e',.3,metal=.5))
    for s in(-1,1):lathe((x+s*.46*k,y-.1*k,.70*k),[(.21*k,0),(.19*k,.09*k),(.08*k,.20*k),(0,.22*k)],m(rc),n=36);cyl((x+s*.92*k,y,.75*k),.065*k,1.5*k,m(c),n=24);cyl((x+s*.92*k,y,1.12*k),.10*k,.05*k,m('#d9e6ea'),n=24);cone(x+s*.92*k,y,1.5*k,.08*k,.34*k,m(rc))
def barn(x,y,k=1.,c='#e0645a'):
    box((x,y,.45*k),(1.2*k,.8*k,.9*k),m(c),.03);gable(x,y,.88*k,1.2*k,.8*k,.5*k,'#fff3e6',.08);box((x,y-.41*k,.32*k),(.46*k,.03,.60*k),m('#fff3e6'),.02);box((x,y-.42*k,.32*k),(.40*k,.03,.54*k),m(c),.015);[tube([(x-.19*k*s,y-.445*k,.07*k),(x+.19*k*s,y-.445*k,.57*k)],.014*k,m('#fff3e6')) for s in(-1,1)];cyl((x+.86*k,y+.1,.62*k),.22*k,1.24*k,m('#e6e2dc'),n=34);lathe((x+.86*k,y+.1,1.24*k),[(.23*k,0),(.18*k,.13*k),(0,.2*k)],m('#9fb4c9'),n=34)
def hay(x,y,k=1.):cyl((x,y,.2*k),.2*k,.32*k,m('#f0cf7a'),n=36,rot=(math.pi/2,0,0),b=.03*k);tube([(x+r*k*math.cos(a),y-.165*k,.2*k+r*k*math.sin(a)) for a,r in((i*.8,.02+.011*i) for i in range(15))],.008*k,m('#d9b25c'))
def silo_mill(x,y,h=1.9):
    for a in range(4):t=a*math.pi/2+.78;tube([(x+.24*math.cos(t),y+.24*math.sin(t),0),(x,y,h*.92)],.018,m('#b98a68'))
    [box((x,y,h*z),(.36*(1-z),.36*(1-z),.02),m('#b98a68'),.004) for z in(.3,.55)];cyl((x,y-.06,h*.95),.05,.1,m('#c9d3d8'),n=18,rot=(math.pi/2,0,0))
    for i in range(12):a=i*math.pi/6;o=box((x+.21*math.cos(a),y-.10,h*.95+.21*math.sin(a)),(.26,.012,.075),m('#e6edf0' if i%2 else '#ef8a7a'),.006);o.rotation_euler=(.25,-a,0)
def reeds(x,y,h=.7,n=6,seed=1,c='#7fb468',cat_=True):
    q=RG(seed)
    for i in range(n):
        X=x+(i-n/2)*.07;H=h*(.7+.5*q.random());l=(q.random()-.5)*.16;tube([(X,y,0),(X+l*.4,y,H*.6),(X+l,y,H)],.012,m(c))
        if cat_ and i%2:egg((X+l,y,H+.05),(.028,.028,.085),m('#a9714a'),n=14)
def lily(x,y,r=.17,fl='#ff9fc4'):
    cyl((x,y,.022),r,.018,m('#6fbf7c'),n=30,b=.006)
    if fl:[egg((x+.045*math.cos(a),y+.04*math.sin(a),.075),(.045,.028,.05),m(fl),(0,.6,a),12) for a in[i*1.05 for i in range(6)]];ball((x,y,.085),.024,m('#ffd34d'),n=10)
def fern(x,y,k=1.,c=('#6fb56b','#8acb7a'),n=9,z0=0):
    for i in range(n):
        a=i*2*math.pi/n+.2;ca,sa=math.cos(a),math.sin(a);L=.62*k
        for j in range(6):t=(j+.7)/6;X,Z=x+ca*L*t,z0+k*(.50*math.sin(t*2.2)-.10*t);egg((X,y+sa*L*t*.55,Z),(L*.115,.075*k*(1.1-t),.016),m(c[(i+j)%2]),(0,.9-1.9*t if ca>0 else -.9+1.9*t,0),12)
def treefern(x,y,h=1.7,k=1.1):tube([(x,y,0),(x+.05,y,h*.5),(x,y,h)],.06,m('#8f6a4e'));fern(x,y,k,n=11,z0=h-.05)
def bigleaf(x,y,k=1.,c=('#5fae6a','#7cc47a'),n=6,seed=1):
    q=RG(seed)
    for i in range(n):
        a=(i-(n-1)/2)*.42+.1*(q.random()-.5);L=(.62+.25*q.random())*k;X,Z=x+math.sin(a)*L,math.cos(a)*L;tube([(x,y,0),(x+math.sin(a)*L*.5,y-.02*i,Z*.55),(X,y-.03*i,Z)],.014*k,m('#5a9a5a'));egg((X,y-.03*i,Z+.10*k),(.13*k,.03,.24*k),m(c[i%2]),(0,a,0),22)
def coral(x,y,k=1.,c='#ff8fa0',kind=0,seed=1):
    q=RG(seed)
    if kind==0:
        for i in range(6):a=(i-2.5)*.33;L=(.38+.3*q.random())*k;tube([(x,y,0),(x+math.sin(a)*L*.5,y,L*.6),(x+math.sin(a)*L*1.1,y,L*1.05)],.040*k,m(c));ball((x+math.sin(a)*L*1.1,y,L*1.05),.055*k,m(c),n=16)
    elif kind==1:
        for i in range(5):X=x+(i-2)*.11*k;H=(.22+.25*q.random())*k;lathe((X,y+.05*(i%2),0),[(.045*k,0),(.055*k,H*.6),(.085*k,H),(.06*k,H),(.04*k,H*.7)],m(c),n=20)
    else:egg((x,y,.12*k),(.30*k,.22*k,.20*k),m(c),n=30);[tube([(x-.22*k+.09*k*i,y-.15*k,.10*k),(x-.17*k+.09*k*i,y-.20*k,.20*k),(x-.12*k+.09*k*i,y-.12*k,.28*k)],.010*k,m('#ffd9c9')) for i in range(4)]
def weed(x,y,h=.9,c='#6fc48f',seed=1):
    q=RG(seed)
    for i in range(3):X=x+(i-1)*.10;p=q.random()*6;[egg((X+.06*math.sin(p+j*.9),y,h*(j+.5)/7),(.045,.018,h*.09),m(c),(0,.5*math.cos(p+j*.9),0),12) for j in range(7)]
def crystal(x,y,k=1.,c='#a5d8ff',n=5,seed=1,p=.35):
    q=RG(seed);M=mat(c,.2,coat=.5,emit=c,power=p)
    for i in range(n):a=(i-(n-1)/2)*.35;H=(.35+.4*q.random())*k*(1-abs(a)*.5);o=lathe((x+math.sin(a)*.12*k,y+.04*(i%2),0),[(.05*k,-.03),(.075*k,H*.7),(0,H)],M,n=6,rot=(0,a,0),sub=0);o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons));bev(o,.008,2)
def fairy(x,y,h=1.2,w=.5,c='#f0cfa8',cap='#c99a78'):lathe((x,y,0),[(w*.62,0),(w*.54,h*.2),(w*.36,h*.6),(w*.24,h*.84),(w*.18,h*.88)],m(c,.9),n=36);lathe((x,y,h*.84),[(w*.10,0),(w*.42,h*.03),(w*.36,h*.12),(w*.12,h*.24),(0,h*.26)],m(cap,.9),n=36)
def karst(x,y,w=1.,h=1.9,c='#c9c0b4',g='#7cbf73',seed=1):
    q=RG(seed);lathe((x,y,-.05),[(w*.34,0),(w*.42,h*.12),(w*.46,h*.45),(w*.40,h*.75),(w*.24,h*.94),(0,h)],m(c,.9),n=44,sc=(1,.7,1),wave=lambda a,t:1+.09*math.sin(a*4+seed)+.05*math.sin(a*9))
    for i in range(8):a=i*2.4;t=.62+.4*q.random();egg((x+w*.40*(1.15-t)*math.cos(a)*1.8,y-w*.12,h*t),(w*.17,w*.14,h*.07),m([g,'#8fce82'][i%2]),n=20)
def hobbit(x,y,k=1.,c='#ffd34d',g='#8fcf70'):
    egg((x,y+.35*k,0),(.95*k,.6*k,.82*k),m(g),n=48);cyl((x,y-.24*k,.34*k),.36*k,.12*k,m('#fff3e2'),n=44,rot=(math.pi/2,0,0),b=.03*k);cyl((x,y-.29*k,.34*k),.295*k,.08*k,m(c),n=44,rot=(math.pi/2,0,0),b=.015*k);ball((x+.13*k,y-.35*k,.34*k),.028*k,mat('#f2c14e',.3,metal=.5),n=12)
    for s in(-1,1):cyl((x+s*.60*k,y-.13*k,.36*k),.13*k,.08*k,m('#fff3e2'),n=30,rot=(math.pi/2,0,0),b=.015*k);cyl((x+s*.60*k,y-.17*k,.36*k),.095*k,.03*k,mat('#fff0c0',.4,emit='#ffe0a0',power=.6),n=28,rot=(math.pi/2,0,0))
    cyl((x+.35*k,y+.35*k,.92*k),.07*k,.32*k,m('#e09a7a'),n=20)
def carpet(x,y,w,h,c,tilt=0.):
    z=h/2+.05;box((x,y,z),(w,.03,h),m(c[0]),.01);box((x,y-.012,z),(w*.84,.02,h*.88),m(c[1]),.008);box((x,y-.02,z),(w*.66,.02,h*.72),m(c[0]),.008)
    for i in range(3):o=box((x,y-.035,z+(i-1)*h*.22),(w*.22,.02,w*.22),m(c[2]),.004);o.rotation_euler=(0,math.pi/4,0)
def spice(x,y,c,k=1.):cyl((x,y,.10*k),.16*k,.2*k,m('#d9b98a'),n=30);cone(x,y,.19*k,.145*k,.24*k,m(c,.95))
def awn(x,y,w,h,cols,d=.7,poles=True):
    awning((x,y,h),w,d,.18,cols,max(4,int(w/.17)),.11)
    if poles:[cyl((x+s*(w/2-.05),y-d/2+.04,(h-.2)/2),.018,h-.2,m('#fff6ec'),n=12,b=0) for s in(-1,1)]
def shop(x,y,w,cols,body,goods=0,h=1.55,seed=1):
    """a small stand with things to look at"""
    box((x,y,.36),(w,.5,.72),m(body),.035);box((x,y-.02,.74),(w+.08,.6,.045),m('#c98a5a'),.015);[box((x+(i+.5)*w/6-w/2,y-.255,.36),(w/6-.02,.02,.58),m(body),.008) for i in range(6)];awn(x,y-.05,w+.2,h,cols);box((x,y+.27,1.05),(w,.03,.62),m('#a9707a'),.01);q=RG(seed)
    C=['#ff9f3a','#ef5468','#8fbf57','#ffd34d','#b58adf','#ff8fab']
    for i in range(int(w/.26)):
        X=x-w/2+.16+i*.26
        if goods==0:[ball((X+a,y-.12+b,.80+d),.05,m(C[(i+seed)%6],.45),n=16) for a,b,d in((-.06,0,0),(.06,0,0),(0,.05,0),(0,0,.075))]
        elif goods==1:pot(X,y-.1,.55,C[(i+seed)%6],'#fff6ec');bpy.context.scene.collection.objects[-1].location.z+=0
        elif goods==2:cone(X,y-.1,.765,.095,.17,m(C[(i+seed)%6],.95))
        else:egg((X,y-.1,.83),(.085,.07,.07),m(C[(i+seed)%6]),n=18)
def gift(x,y,k=1.,c='#ef6a6a',r='#ffe08a'):box((x,y,.13*k),(.26*k,.26*k,.26*k),m(c),.02*k);box((x,y,.13*k),(.055*k,.27*k,.27*k),m(r),.006);box((x,y,.13*k),(.27*k,.055*k,.27*k),m(r),.006);[egg((x+s*.05*k,y-.01,.29*k),(.055*k,.025*k,.035*k),m(r),(0,s*.5,0),14) for s in(-1,1)]
def torch(x,y,z):cyl((x,y,z),.03,.3,m('#9a6b4a'),n=14);lathe((x,y,z+.14),[(.05,0),(.075,.07),(.04,.16),(0,.24)],glow('#ffb24a',3.),n=22);point((x,y-.2,z+.3),5,'#ffb060',.08)
def carousel(x,y,k=1.):
    cyl((x,y,.08*k),.72*k,.16*k,m('#ffd9e6'),n=48);cyl((x,y,.6*k),.06*k,1.1*k,m('#ffe9b0'),n=20)
    for i in range(12):
        a=i*math.pi/6;v=[(x,y,1.45*k)]+[(x+.80*k*math.cos(a+j*math.pi/30),y+.80*k*math.sin(a+j*math.pi/30),1.05*k) for j in range(6)];o=link('c',mesh(v,[(0,j+1,j+2) for j in range(5)]),m(['#ff9fbc','#fffaf2'][i%2]));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.03;egg((x+.79*k*math.cos(a+.26),y+.79*k*math.sin(a+.26),1.02*k),(.10*k,.10*k,.08*k),m(['#ffd166','#8fd0b4'][i%2]),n=16)
    for i in range(6):
        a=math.pi+.25+i*.53;X,Y=x+.55*k*math.cos(a),y+.55*k*math.sin(a);cyl((X,Y,.6*k),.012*k,.9*k,m('#f2c14e'),n=10,b=0);c=m(['#fff','#ffd9b0','#d9c4ff'][i%3]);egg((X,Y-.03,.46*k),(.14*k,.07*k,.08*k),c,n=20);egg((X+.12*k,Y-.03,.58*k),(.05*k,.045*k,.09*k),c,(0,.5,0),16);[cyl((X+s*.08*k,Y-.03,.36*k),.018*k,.16*k,c,n=10) for s in(-1,1)]
    ball((x,y,1.5*k),.07*k,m('#ffd166'),n=20)
def flagpole(x,y,h=1.3,c='#ff8f8a'):cyl((x,y,h/2),.014,h,m('#fff6ec'),n=12,b=0);o=link('fg',mesh([(x+.01,y,h),(x+.32,y,h-.09),(x+.01,y,h-.19)],[(0,1,2)]),m(c),smooth=False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.015
def teabush(x,y,r=.26,c=('#74b968','#8aca79'),seed=1):
    for i in range(3):egg((x+(i-1)*r*.8,y,r*.45),(r*.62,r*.6,r*.62),m(c[(i+seed)%2]),n=26)
def train(x,y,k=1.,n=3,c='#ef5f55'):
    for i in range(n+1):
        X=x-i*.92*k;box((X,y,.34*k),(.80*k,.36*k,.40*k),m(c),.07*k,5);box((X,y-.185*k,.40*k),(.66*k,.02,.16*k),mat('#d9f0f8',.25,coat=.4),.02);box((X,y-.19*k,.22*k),(.80*k,.02,.045*k),m('#fff3d9'),.006);box((X,y,.56*k),(.84*k,.40*k,.05*k),m('#7a5a66'),.02);[cyl((X+a*k,y-.17*k,.09*k),.09*k,.06*k,m('#5a4a55'),n=22,rot=(math.pi/2,0,0)) for a in(-.24,.24)]
    cyl((x+.52*k,y,.32*k),.17*k,.34*k,m(c),n=30,rot=(0,math.pi/2,0),b=.04*k);cyl((x+.58*k,y,.56*k),.05*k,.2*k,m('#5a4a55'),r2=.075*k,n=20);[egg((x+(.5-.12*i)*k,y,(.78+.16*i)*k),(.08+.04*i,)*3,m('#ffffff'),n=18) for i in range(3)]
def candytree(x,y,h=1.3,c=('#ffb0d0','#fff3fa'),seed=1):
    cyl((x,y,h*.3),.035,h*.6,m('#fff6fb'),n=16);[cyl((x,y,h*(.08+.12*i)),.038,.035,m('#ff9fc4'),n=16,b=0) for i in range(5)]
    for i in range(4):R=h*.30*(1-i*.23);tube([(x+R*math.cos(a),y-.05-.012*i,h*.78+R*math.sin(a)) for a in[j*math.pi/12 for j in range(24)]],h*.040,m(c[i%2]),cyc=True)
    cyl((x,y,h*.78),h*.30,.08,m(c[0]),n=44,rot=(math.pi/2,0,0),b=.03)
def rainbow(x,y,r=1.3,z=0,k=1.):[tube([(x+(r-.09*i)*math.cos(a),y,z+(r-.09*i)*math.sin(a)) for a in[j*math.pi/20 for j in range(21)]],.047,m(c)) for i,c in enumerate(('#ff9f9a','#ffc98a','#fff0a0','#a9e0b0','#a5cdf7','#cdb0f0'))]
def cloudb(x,y,z,k=1.,c='#ffffff',seed=1):
    q=RG(seed)
    for i in range(7):t=i/6-.5;egg((x+t*1.1*k,y+(i%2)*.08*k,z+.12*k*math.cos(t*3)+.04*q.random()),((.20+.10*(1-abs(t)*1.6))*k,)*3,m(c,.9),n=24)
def cake(x,y,k=1.):
    for i,(r,h,c) in enumerate(((.55,.32,'#ffd9e6'),(.40,.28,'#fff6ea'),(.26,.24,'#d9ecff'))):
        z=sum((.32,.28,.24)[:i]);cyl((x,y,(z+h/2)*k),r*k,h*k,m(c),n=48,b=.04*k,seg=5);[ball((x+r*k*math.cos(a),y+r*k*math.sin(a),(z+h)*k),.045*k,m('#ffffff'),n=14) for a in[j*math.pi/9 for j in range(18)]]
    for i in range(5):a=i*1.256;cyl((x+.14*k*math.cos(a),y+.14*k*math.sin(a),.94*k),.016*k,.2*k,m(['#ff8f8a','#8fd0b4','#ffd166'][i%3]),n=12);egg((x+.14*k*math.cos(a),y+.14*k*math.sin(a),1.08*k),(.022*k,.022*k,.04*k),glow('#ffd070',5.),n=12)
def yurtlamp(x,y,z,c):lantern((x,y,z),.10,c,c,1.1)
def fall(x,y,w,h):
    [tube([(x+(i-3)*w/7,y-.03*(i%2),h),(x+(i-3)*w/7,y-.16-.03*(i%2),h*.85),(x+(i-3)*w/6.6,y-.20,h*.4),(x+(i-3)*w/6,y-.22,0)],w*.085,mat(['#dff4fb','#bfe6f4'][i%2],.35,coat=.3)) for i in range(7)];[egg((x+(i-4)*w/6.5,y-.30-.05*(i%2),.05),(.13,.11,.10),m('#ffffff'),n=18) for i in range(9)]
def shelfwall(P):
    box((P/2,1.5,1.5),(P+.4,.1,3.2),m('#ffe9d4'),0)
    for i in range(int(P/.42)):
        for j in range(3):box((i*.42+.21,1.44,.18+j*.36),(.40,.03,.34),m(['#fffaf4','#fdeee0'][(i+j)%2],.4),.015)
