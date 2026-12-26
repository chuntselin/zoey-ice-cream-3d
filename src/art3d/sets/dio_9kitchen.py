# the kitchen: fruits, wafers, jugs, bottles, tubs, scoops, the counter, the awning and the machines of the first island. 1 m = 100 units
def K9(name,w,up,down,pitch=5.,catch=False):return toy(name,w,up,down,light=SOFTL,pitch=pitch,catch=catch)
def leafm(x,y,z,L,W,ang,c='#7cc46c',curl=.06,tilt=0.):
    """a pointed leaf from (x, z) towards the angle"""
    v=[];f=[];n=12;ca,sa=math.cos(ang),math.sin(ang)
    for i in range(n+1):
        t=i/n;w=W/2*math.sin(math.pi*t)**.8
        for j in range(5):u=(j-2)/2;a,b=L*t,w*u;v.append((x+a*ca-b*sa,y-curl*math.sin(math.pi*t)+curl*.9*u*u-tilt*t,z+a*sa+b*ca))
    f=[(i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1) for i in range(n) for j in range(4)];o=link('l',mesh(v,f),m(c));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.018;q=o.modifiers.new('u','SUBSURF');q.levels=q.render_levels=1;return o
GLO=lambda c,r=.26,k=.6:mat(c,r,coat=k)
FR={}
def fr(k):
    def q(f):FR[k]=f;K9('fr_'+k,.80,.42,.40,4.)(f);return f
    return q
fr('berry')(lambda:sberry_(0,0,-.015,.95))
@fr('mango')
def _():
    egg((0,0,0),(.285,.20,.215),GLO('#ffa62e'),(0,-.42,0),44);egg((.075,-.035,-.045),(.205,.175,.165),GLO('#ff8a3d'),(0,-.42,0),40);egg((.13,-.075,-.075),(.13,.125,.10),GLO('#f8705a'),(0,-.42,0),34);tube([(.215,0,.125),(.245,0,.175),(.29,0,.215)],.020,m('#8a6243'));leafm(.235,-.03,.165,.17,.085,.35)
@fr('blue')
def _():
    for i,(x,z) in enumerate(((-.125,-.07),(.125,-.07),(0,.105))):
        B=mat(['#5871cf','#5067c4','#6480da'][i],.38,coat=.35);y=-.03*i;ball((x,y,z),.148,B,n=36)
        for j in range(5):a=TAU*j/5+i;egg((x+.03+.036*math.cos(a),y-.135,z+.045+.036*math.sin(a)),(.026,.016,.018),m('#34468f'),(0,-a,0),10)
        ball((x+.03,y-.133,z+.045),.024,m('#2a3878'),n=12)
@fr('honey')
def _():
    C=GLO('#ffbb33',.16,.9);tube([(-.05,0,-.02),(.15,0,.36)],.030,m('#d9a06a'));ball((.155,0,.37),.042,m('#d9a06a'),n=16)
    for i,r in enumerate((.105,.142,.152,.142,.105)):o=cyl((-.045-.028*(i-1),0,.045-.062*i),r,.046,C,n=36,b=.018);o.rotation_euler=(0,.48,0)
    egg((-.085,0,-.05),(.115,.115,.17),C,(0,.48,0),26);egg((-.13,-.02,-.29),(.030,.03,.075),C,n=14)
@fr('milk')
def _():
    W_=m('#ffffff');B=m('#8fbcec');box((0,0,-.10),(.27,.24,.36),W_,.022,4);box((0,-.004,-.15),(.276,.246,.14),B,.015,3);o=link('g',mesh([(-.135,-.12,.08),(.135,-.12,.08),(.135,.12,.08),(-.135,.12,.08),(-.135,0,.22),(.135,0,.22)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(0,3,2,1)]),W_,smooth=False);bev(o,.015,3);box((0,0,.245),(.27,.035,.075),B,.012,3);cyl((.05,-.085,.155),.042,.05,m('#ff8f9f'),n=22,rot=(.86,0,0),b=.01);heart3(0,-.128,-.155,.040,'#ffffff')
@fr('sesame')
def _():
    for i in range(12):x=-.20+.135*(i%4)+.03*math.sin(i*2.1);z=.155-.155*(i//4)+.025*math.cos(i*3.);egg((x,-.02*(i%3),z),(.042,.034,.072),GLO(['#4a454d','#6d6772','#3d383f'][i%3],.4,.4),(0,i*1.3,0),16)
@fr('caramel')
def _():box((0,0,0),(.38,.30,.34),GLO('#eda640',.22,.8),.075,7,rot=(0,.10,.35));box((-.02,-.0,.165),(.29,.20,.03),GLO('#f8c163',.25,.7),.015,4,rot=(0,.10,.35))
@fr('cheese')
def _():
    Y=m('#ffd84f');o=link('w',mesh([(-.29,-.15,-.17),(.27,-.15,-.17),(.27,-.15,.19),(-.29,.13,-.17),(.27,.13,-.17),(.27,.13,.19)],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(0,2,5,3)]),Y,smooth=False);bev(o,.028,4);[egg((x,-.150,z),(r,.018,r),m('#e9ab2a'),n=22) for x,z,r in((-.05,-.09,.040),(.12,-.05,.055),(.19,.07,.034),(.04,-.0,.026))]
@fr('grape')
def _():
    for i,(x,z) in enumerate(((-.155,.06),(0,.085),(.155,.06),(-.085,-.055),(.085,-.055),(0,-.175),(-.02,-.03))):ball((x,-.05 if i<6 else -.11,z),.098,GLO(['#9b77d6','#8a65c8','#a886e0'][i%3],.25,.7),n=28)
    tube([(0,0,.14),(.02,0,.24),(.06,0,.30)],.022,m('#8a6243'));leafm(.03,-.05,.215,.20,.13,.2);leafm(.0,-.05,.215,.17,.11,2.7,'#94d484')
@fr('peach')
def _():
    P_=m('#ffb7a0');egg((-.052,0,-.02),(.215,.21,.225),P_,n=40);egg((.062,.0,-.02),(.205,.205,.222),m('#ffa890'),n=40);egg((.10,-.09,-.06),(.12,.12,.14),m('#ff8f80'),n=30);cone(0,0,-.24,.05,.05,P_);tube([(0,0,.18),(.015,0,.25)],.018,m('#8a6243'));leafm(.01,-.05,.205,.24,.12,.45)
@fr('kiwi')
def _():
    egg((.0,.06,0),(.262,.17,.248),m('#94724a',.95),n=44);R=(math.pi/2,0,0);cyl((0,-.04,0),.246,.12,m('#8a6a42'),n=60,rot=R,b=.03);cyl((0,-.092,0),.222,.03,GLO('#a7d857',.25,.6),n=60,rot=R,b=.01);[egg((.135*math.cos(a),-.108,.135*math.sin(a)),(.062,.006,.022),m('#c3ea80'),(0,-a,0),14) for a in[TAU*k/14 for k in range(14)]];cyl((0,-.106,0),.072,.02,m('#f6f8dc'),n=36,rot=R,b=.01);[egg((.112*math.cos(a),-.112,.112*math.sin(a)),(.026,.012,.014),GLO('#2f3a1a'),(0,-a,0),12) for a in[TAU*(k+.5)/11 for k in range(11)]]
def coconut():
    egg((0,.05,-.01),(.285,.20,.27),m('#7f5a3c',.95),n=48);R=(math.pi/2-.12,0,0);cyl((0,-.05,.0),.272,.12,m('#6f4c31'),n=60,rot=R,b=.03);cyl((0,-.105,.007),.250,.03,m('#fffdf6'),n=60,rot=R,b=.012);o=ball((0,-.10,.01),.175,m('#efe9db'),(1,.35,1),n=40);cyl((0,-.121,.009),.165,.012,GLO('#e9f6f8',.12,.9),n=50,rot=R,b=.004)
fr('coco')(coconut)
@fr('coc')
def _():
    q=RG(4)
    for i in range(18):x,z=q.uniform(-.24,.24),q.uniform(-.17,.17);a=q.random()*6;tube([(x-.075*math.cos(a),-.02*(i%4),z-.075*math.sin(a)),(x+.02*math.sin(a),-.05-.02*(i%4),z+.02*math.cos(a)),(x+.075*math.cos(a),-.02*(i%4),z+.075*math.sin(a))],.026,m(['#ffffff','#fff8ea','#f7efdf'][i%3]))
def nut_():
    egg((0,0,-.03),(.205,.195,.215),GLO('#d99b5e',.32,.5),n=44);lathe((0,0,.035),[(.206,-.02),(.214,.03),(.17,.12),(.07,.185),(0,.20)],m('#a4703f'),n=40,wave=lambda a,t:1+.03*math.sin(a*8));cone(0,0,.215,.035,.05,m('#8f5f33'))
fr('nut')(nut_)
def pista(x=0,y=0,z=0,k=1.,ro=.42):
    e=lambda dx,dy,dz,s,M,r=0.:egg((x+k*(dx*math.cos(ro)+dz*math.sin(ro)),y+dy*k,z+k*(-dx*math.sin(ro)+dz*math.cos(ro))),tuple(q*k for q in s),M,(0,ro+r,0),32)
    e(-.085,.02,0,(.12,.13,.235),m('#ecd9ae'),.12);e(.085,.02,0,(.12,.13,.235),m('#e4cd9c'),-.12);e(0,-.045,.0,(.095,.12,.195),m('#a6c95c'));e(.03,-.09,.02,(.045,.08,.13),m('#bfdd78'))
fr('pist')(lambda:pista())
@fr('pist2')
def _():[pista(x,-.05*i,z,.62,r) for i,(x,z,r) in enumerate(((-.13,.08,.3),(.14,.06,-.5),(.0,-.11,1.1)))]
@fr('lemon')
def _():
    Y=GLO('#ffe04a',.3,.5);a=-.36;egg((0,0,0),(.255,.20,.20),Y,(0,a,0),44);[egg((s*.245*math.cos(a),0,-s*.245*math.sin(a)),(.062,.06,.055),Y,(0,a,0),20) for s in(-1,1)];leafm(.17,-.05,.15,.20,.11,.62);leafm(.17,-.03,.15,.16,.09,1.35,'#94d484')
@fr('choco')
def _():
    C=GLO('#7a4527',.3,.6);D_=GLO('#8d5534',.3,.6);box((0,0,0),(.42,.11,.50),C,.03,5);[box((x,-.055,z),(.165,.06,.205),D_,.03,5) for x in(-.095,.095) for z in(-.115,.115)]
def teal():leafm(-.02,-.02,-.20,.46,.21,2.05,'#8cba4a',.07);leafm(.02,-.07,-.20,.44,.21,1.02,'#abd063',.07);tube([(-.02,-.04,-.20),(-.02,-.03,-.28)],.018,m('#8cb14a'));tube([(-.03,-.10,-.17),(-.13,-.115,.02),(-.21,-.07,.18)],.008,m('#c4e08a'));tube([(.03,-.15,-.17),(.12,-.165,.0),(.225,-.12,.15)],.008,m('#d3ea9c'))
fr('matcha')(teal)
@fr('ice')
def _():
    I=mat('#cfeefb',.08,coat=1.);box((-.0,0,0),(.38,.34,.36),I,.07,7,rot=(.16,.05,.42));box((-.04,-.19,.09),(.12,.02,.045),mat('#ffffff',.3,emit='#ffffff',power=.7),.01,3,rot=(0,-.3,.42));box((-.0,-.0,.185),(.24,.20,.02),m('#f4fdff'),.01,3,rot=(.16,.05,.42))
@fr('cherry')
def _():
    R=GLO('#ee3f55',.16,.9)
    for s in(-1,1):o=ball((s*.135,-.02*s,-.11),.128,R,(1,.95,.97),n=36);tube([(s*.135,-.02*s,.0),(s*.10,0,.14),(.02,0,.29)],.014,m('#6fae52'))
    leafm(.02,-.03,.285,.22,.12,-.15);ball((.02,0,.29),.024,m('#6fae52'),n=12)
def corn1(x,y,z,k,i=0):
    q=RG(i+3);[ball((x+k*a,y-k*.05*(j%3),z+k*b),k*r,m(['#fffaf0','#fff3d9','#ffefc4'][(i+j)%3]),n=22) for j,(a,b,r) in enumerate(((-.10,.02,.105),(.09,.05,.11),(0,.13,.115),(-.05,-.09,.095),(.09,-.08,.09),(.0,.02,.12)))];ball((x+k*.02,y-k*.17,z-k*.02),k*.045,m('#e8a548'),n=12)
@fr('pcorn')
def _():[corn1(x,-.04*i,z,k,i) for i,(x,z,k) in enumerate(((-.17,-.07,.72),(.17,-.08,.72),(.0,.12,.80)))]
@fr('rainbow')
def _():
    C=('#f7708a','#5a9be8','#ffd34d','#74c47a','#ff9fc4','#ff9f45','#a583d6');q=RG(7)
    for i in range(12):x=-.21+.14*(i%4)+.02*(i//4);z=.17-.165*(i//4)+.02*math.sin(i*2.);a=i*1.15;line3([(x-.052*math.cos(a),-.02*(i%3),z-.052*math.sin(a)),(x+.052*math.cos(a),-.02*(i%3),z+.052*math.sin(a))],.030,GLO(C[i%7],.35,.5))
@fr('orangef')
def _():egg((0,0,-.03),(.245,.235,.235),mat('#ff9f35',.5,coat=.3,bump=(60,.25)),n=48);cyl((.01,0,.205),.03,.03,m('#6fae52'),n=12);leafm(.01,-.05,.21,.23,.12,.38)
@fr('apple')
def _():
    lathe((0,0,-.26),[(0,.045),(.07,.012),(.15,.03),(.225,.14),(.245,.27),(.20,.40),(.11,.445),(.04,.41),(0,.385)],GLO('#ee4350',.2,.8),n=56);tube([(0,0,.12),(.02,0,.22),(.05,0,.29)],.020,m('#8a6243'));leafm(.03,-.03,.215,.22,.12,.35)
@fr('stars')
def _():[star3(x,-.05*i,z,r,c,.30,a) for i,(x,z,r,c,a) in enumerate(((-.13,-.08,.19,'#ff9fc4',.3),(.16,-.08,.18,'#8fd8ff',-.2),(.01,.12,.22,'#ffd34d',.05)))]
@fr('sugar')
def _():
    W_=mat('#ffffff',.55,bump=(90,.5));[box((x,-.03*i,z),(.20,.19,.19),W_,.022,4,rot=(.05,.03*i,a)) for i,(x,z,a) in enumerate(((-.13,-.10,.25),(.14,-.10,-.3),(.01,.105,.5)))]
# wafers and other things to stick in
def wf(k,w=1.2,up=.72,down=.70):
    def q(f):K9('wf_'+k,w,up,down,4.)(f);return f
    return q
WFC='#ebb46c';WFD='#cf924a'
@wf('umb',1.24,.72,.60)
def _():
    n=8;C=('#f7708a','#fff8ec');R0=.54;H_=.44;z0=.16
    for i in range(n):
        v=[];f=[];a0,a1=TAU*i/n,TAU*(i+1)/n
        for j in range(8):
            t=j/7
            for q in range(5):u=q/4;a=a0+(a1-a0)*u;s=math.sin(math.pi*u);r=R0*t*(1-.05*s*t);z=z0+H_*(1-t**1.35)+.035*s*t**4;v.append((r*math.cos(a),r*math.sin(a),z))
        f=[(j*5+q,(j+1)*5+q,(j+1)*5+q+1,j*5+q+1) for j in range(7) for q in range(4)];o=link('u',mesh(v,f),m(C[i%2]));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.012;tube([(R0*t*math.cos(a0),R0*t*math.sin(a0),z0+H_*(1-t**1.35)+.008) for t in(0,.25,.5,.75,1)],.008,m('#ffd9b0'))
    tube([(0,0,.58),(0,0,-.52)],.022,m('#e8bf85'));ball((0,0,.62),.042,GLO('#ffd34d'),n=16)
@wf('flag',1.3,.72,.60)
def _():
    tube([(0,0,.62),(0,0,-.52)],.024,m('#e8bf85'));ball((0,0,.64),.035,GLO('#ffd34d'),n=14);n=16;v=[];f=[]
    for i in range(n+1):
        for j in range(6):t=i/n;v.append((.015+.52*t,-.05*math.sin(t*5.),.60-.36*j/5+.035*math.sin(t*4+.6)))
    f=[(i*6+j,(i+1)*6+j,(i+1)*6+j+1,i*6+j+1) for i in range(n) for j in range(5)];o=link('f',mesh(v,f),m('#8fd6b8'));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.018;heart3(.27,-.075,.42,.085,'#fffaf0')
def roll9(x,ro):
    e=link('e',mesh([(0,0,0),(.001,0,0),(0,.001,0)],[(0,1,2)]),m(WFC));a=set(bpy.context.scene.collection.objects);tube([(0,0,-.46),(0,0,.58)],.098,m(WFC));[tube([(.100*math.cos(t),.100*math.sin(t),-.40+.92*t/TAU/5.5) for t in[TAU*5.5*k/80 for k in range(81)]],.013,m(WFD))];cyl((0,0,.585),.06,.012,m('#a9713a'),n=24,b=0)
    for o in list(bpy.context.scene.collection.objects):
        if o not in a:o.parent=e
    e.location=(x,.04*x,0);e.rotation_euler=(0,ro,0)
@wf('stickw')
def _():roll9(-.09,.10);roll9(.10,.27)
@wf('heartw',1.1,.50,.50)
def _():
    M=m(WFC);bv=.05;k=.0245;cu=bpy.data.curves.new('h','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.03;cu.bevel_depth=bv;cu.bevel_resolution=5;q=cu.splines.new('POLY');tt=[.30+(math.pi-.60)*i/29 for i in range(30)];tt+=[math.pi+t for t in tt];q.points.add(59);q.use_cyclic_u=True;P=[(16*math.sin(t)**3*k,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)+2)*k) for t in tt]
    for p,(a,b) in zip(q.points,P):p.co=(a,b,0,1)
    link('h',cu,M,(0,0,0),(math.pi/2,0,0))
    def inside(x,z):
        c=False;j=len(P)-1
        for i in range(len(P)):
            if(P[i][1]>z)!=(P[j][1]>z) and x<(P[j][0]-P[i][0])*(z-P[i][1])/(P[j][1]-P[i][1]+1e-9)+P[i][0]:c=not c
            j=i
        return c
    for s in(-1,1):
        for i in range(-6,7):
            seg=[];n=60
            for j in range(n+1):
                u=-.6+1.2*j/n;x,z=(u+i*.115)*.7071,(u-i*.115)*.7071*s
                if inside(x*1.03,z*1.03):seg.append((x,-.082,z))
            len(seg)>3 and tube([seg[0],seg[len(seg)//2],seg[-1]],.017,m('#f7cd8f'))
@wf('pocky',.9,.72,.66)
def _():
    for x0,z0,x1,z1 in((-.05,-.54,-.17,.62),(.05,-.54,.17,.62)):
        mx,mz=x0+(x1-x0)*.27,z0+(z1-z0)*.27;line3([(x0,0,z0),(mx,0,mz)],.052,m('#edc185'));line3([(mx,0,mz),(x1,0,z1)],.066,GLO('#6b3b22',.3,.6));[ball((mx+(x1-mx)*t+.055*math.sin(i*3.),-.05,mz+(z1-mz)*t),.018,m(['#ff9fc4','#ffd34d','#8fd8ff','#ffffff'][i%4]),n=8) for i,t in enumerate((.2,.34,.48,.62,.76,.9))]
def star5v(r,c,d,bv,y=0.):
    P=[(r*(1 if i%2==0 else .50)*math.sin(TAU*i/10),r*(1 if i%2==0 else .50)*math.cos(TAU*i/10)) for i in range(10)];return solid_(round_(P,r*.16),y-d,y+d,m(c) if isinstance(c,str) else c,bv)
@wf('starw_w',1.0,.50,.46)
def _():star5v(.36,WFC,.07,.05);star5v(.21,'#f7cd8f',.03,.02,-.07);[ball((.23*math.sin(a),-.085,.23*math.cos(a)),.016,m(WFD),n=8) for a in[TAU*k/5 for k in range(5)]]
@wf('straw',1.0,.72,.72)
def _():
    P=[(-.04,0,-.66),(.02,0,-.10),(.075,0,.34),(.10,0,.42),(.17,0,.49),(.38,0,.66)];tube(P,.066,GLO('#ff7f97',.35,.5));[tube([(x-.067,-.022,z-.045),(x,-.070,z),(x+.067,-.022,z+.045)],.017,m('#ffffff')) for x,z in((-.028,-.52),(-.008,-.34),(.012,-.16),(.033,.02),(.055,.20))];[tube([(.092+.02*i+.06*math.cos(a)*.6,.066*math.sin(a),.40+.025*i-.06*math.cos(a)*.6) for a in[TAU*k/16 for k in range(17)]],.012,GLO('#ff9fb2',.35,.5)) for i in range(4)]
@wf('scarf_w',1.24,.42,.60)
def _():
    R=m('#f0605a',.95);tube([(-.42,.05,.18),(-.22,-.05,.06),(0,-.08,.02),(.22,-.05,.06),(.42,.05,.18)],.095,R);box((.24,-.13,-.20),(.22,.075,.46),R,.03,4,rot=(0,-.12,0));[box((.243+.012*i,-.172,-.10-.10*i),(.225,.02,.030),m('#fffaf0'),.008,2,rot=(0,-.12,0)) for i in range(3)];[tube([(.195+.045*i,-.13,-.43),(.20+.045*i,-.13,-.50)],.016,R) for i in range(5)];ball((.20,-.13,.05),.10,R,(1,.8,.9),n=22)
@wf('hat_w',1.0,.60,.34)
def _():
    B=m('#5b98ea',.95);lathe((0,0,-.10),[(.27,0),(.275,.10),(.245,.24),(.16,.36),(.06,.405),(0,.41)],B,n=54,sc=(1,.9,1));[tube([(.278*math.cos(a)*math.cos(t),.25*math.sin(a)*math.cos(t),-.02+.33*math.sin(t)) for t in(0,.4,.8,1.2,1.5)],.013,m('#79aef2')) for a in[TAU*k/22 for k in range(22)]];tube([(.285*math.cos(a),.25*math.sin(a),-.09) for a in[TAU*k/50 for k in range(50)]],.085,m('#a9cdf8',.95),cyc=True);q=RG(2);[ball((.05*q.uniform(-1,1),-.02+.05*q.uniform(-1,1),.36+.05*q.uniform(-1,1)),.075,m('#ffffff',.95),n=16) for _ in range(9)]
@wf('nose_w',.7,.56,.62)
def _():
    O=m('#ff9340');lathe((0,0,-.52),[(.0,0),(.03,.04),(.085,.36),(.135,.66),(.13,.74),(.06,.79),(0,.80)],O,n=36,wave=lambda a,t:1+.03*math.sin(t*22));[tube([(.10*(1-.28*i)*math.cos(a)*1.02,-.02+.10*(1-.28*i)*math.sin(a),.12-.16*i) for a in(-2.6,-2.1,-1.6)],.009,m('#d9702a')) for i in range(3)];[leafm(.02*s,-.02*abs(s),.24,.30,.10,math.pi/2-s*.42,['#6fae5a','#86cc70','#7cc46c'][s+1],.04) for s in(-1,0,1)]
@wf('star_w',1.0,.50,.46)
def _():
    star3(0,0,.02,.40,'#ffd23f',.30)
    for s in(-1,1):eye3(s*.075,-.145,.045,.034);egg((s*.150,-.13,-.01),(.04,.02,.028),m('#ffab8a'),n=12)
    tube([(-.035,-.155,-.02),(-.012,-.16,-.04),(.012,-.16,-.04),(.035,-.155,-.02)],.010,m('#8a5a30'))
@wf('ring_w',.9,.44,.46)
def _():
    Y=mat('#ffd23f',.2,metal=.5,coat=.6);tube([(.235*math.cos(a),0,-.14+.235*math.sin(a)) for a in[TAU*k/50 for k in range(50)]],.045,Y,cyc=True);cyl((0,0,.115),.10,.05,Y,n=30,b=.015);o=lathe((0,0,.12),[(.0,-.02),(.10,.06),(.19,.165),(.125,.245),(0,.25)],mat('#7fd6f7',.05,coat=1.),n=8,sub=0);o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons));o.rotation_euler=(.25,0,.3);[ball((s*.13,-.05,.115),.035,Y,n=14) for s in(-1,1)]
@wf('crown_w',1.0,.46,.40)
def _():
    Y=mat('#ffcf3a',.22,metal=.4,coat=.6);n=80;R=.36;v=[];f=[]
    for i in range(n):a=TAU*i/n;h=.20+.24*(1-abs(((i/n*7+.75)%1)*2-1))**.9;v+=[(R*math.cos(a),R*.62*math.sin(a),-.24),(R*1.10*math.cos(a),R*.68*math.sin(a),-.24+h)]
    f=[(2*i,2*((i+1)%n),2*((i+1)%n)+1,2*i+1) for i in range(n)];o=link('c',mesh(v,f),Y);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.035
    tube([(R*1.01*math.cos(a),R*.63*math.sin(a),-.235) for a in[TAU*k/44 for k in range(44)]],.040,GLO('#ffe08a'),cyc=True)
    for i in range(7):a=TAU*(i+.25-.0)/7+.0;t=(i+.5-.75)/7*TAU;ball((R*1.10*math.cos(t),R*.68*math.sin(t),.225),.042,GLO('#ffe9a0'),n=16)
    [ball((x,-R*.66*math.sqrt(max(0,1-(x/R)**2))-.01,-.13),.042,GLO(c,.12,.9),n=18) for x,c in((-.19,'#f0506a'),(0,'#5a9be8'),(.19,'#6cc47a'))]
# jug, bottle, shaker, tub: the coloured part is white and gets its colour in the game
GR=lambda:mat('#d9d9d9',.20,coat=.7)
@K9('jugb',1.5,1.36,.10,7.)
def _():lathe((0,0,0),[(0,0),(.33,.0),(.385,.05),(.415,.30),(.41,.62),(.385,.93),(0,.93)],GR(),n=60)
@K9('jugt',1.7,1.40,.10,7.)
def _():
    W_=WHT();lathe((0,0,.92),[(.392,0),(.40,.03),(.405,.27),(.375,.30),(.36,.27),(0,.25)],W_,n=60);v=[];o=lathe((0,0,0),[(0,1.17),(.30,1.17),(.36,1.19),(.33,1.225),(0,1.235)],m('#ffa3b6'),n=50);ball((0,0,1.27),.07,m('#ff8fa5'),n=20)
    P_=[(-.33,.0,.98),(-.46,.0,1.06),(-.575,.0,1.225)];tube([P_[0],P_[1],P_[2]],.095,W_);egg((-.575,0,1.225),(.085,.085,.055),m('#f3e6d6'),(0,-.7,0),20);tube([(.37,0,1.03),(.60,0,1.02),(.665,0,.66),(.60,0,.36),(.385,0,.30)],.058,W_);cyl((0,-.385,.50),.295,.06,m('#fffdf8'),n=56,rot=(math.pi/2,0,0),b=.02);tube([(-.315,-.255,.24),(-.33,-.255,.50),(-.32,-.255,.80)],.022,mat('#ffffff',.3,emit='#ffffff',power=.5))
@K9('saub',.72,1.42,.05,4.)
def _():lathe((0,0,.30),[(.0,0),(.17,.0),(.255,.05),(.265,.16),(.255,.75),(.22,.89),(.13,.95),(0,.95)],GR(),n=52)
@K9('saut',.72,1.46,.05,4.)
def _():
    lathe((0,0,.0),[(.028,0),(.05,.0),(.13,.29),(.155,.31),(.155,.34),(0,.34)],m('#fff6ea'),n=40);cyl((0,0,1.27),.185,.15,GLO('#ff8f8a',.35,.4),n=44,b=.045);[tube([(.187*math.cos(a),.187*math.sin(a),1.225),(.187*math.cos(a),.187*math.sin(a),1.315)],.011,m('#ffb0aa')) for a in[TAU*k/22 for k in range(22)]];tube([(-.175,-.185,.52),(-.175,-.185,1.02)],.021,mat('#ffffff',.3,emit='#ffffff',power=.5))
@K9('shkt',.80,1.16,.10,6.)
def _():
    R=GLO('#ff8f8a',.35,.45);lathe((0,0,.0),[(.0,0),(.24,.0),(.285,.04),(.29,.22),(.26,.28),(0,.28)],R,n=50);[ball((.085*(i-2),-.275+.012*abs(i-2),.08),.020,m('#8a4a48'),n=10) for i in range(5)];lathe((0,0,.96),[(.0,0),(.255,.0),(.27,.03),(.255,.11),(.10,.14),(0,.14)],m('#fffaf0'),n=50);[tube([(.272*math.cos(a),.272*math.sin(a),.985),(.262*math.cos(a),.262*math.sin(a),1.055)],.009,m('#efe0cc')) for a in[TAU*k/30 for k in range(30)]]
@K9('tubc',1.5,.96,.08,9.)
def _():
    lathe((0,0,0),[(0,0),(.40,.0),(.43,.03),(.565,.72),(.545,.72),(.40,.06),(0,.05)],m('#fffaf4'),n=64);tube([(.60*math.cos(a),.60*math.sin(a),.745) for a in[TAU*k/64 for k in range(64)]],.058,GLO('#8fd6bb',.4,.4),cyc=True);[tube([(.435*math.cos(a)*(1+.0),.435*math.sin(a),.05),(.56*math.cos(a),.56*math.sin(a),.69)],.010,m('#d8f0e6')) for a in[TAU*k/28 for k in range(28)]];cyl((0,-.515,.375),.245,.06,m('#fffefb'),n=48,rot=(math.pi/2+.20,0,0),b=.02)
def scoop9(k=1.,skirt=True):
    M=mat('#e2e2e2',.72,bump=(7,1.));q=RG(3);o=egg((0,0,.02),(.45*k,.42*k,.405*k),M,n=56)
    if skirt:[egg((.40*k*math.cos(a),.37*k*math.sin(a),(-.20+.03*math.sin(a*3+1))*k),((.12+.02*q.random())*k,.115*k,(.085+.02*q.random())*k),M,(0,0,a),18) for a in[TAU*j/12 for j in range(12)]]
    [egg((.40*k*math.cos(a)*math.cos(b),-.37*k*abs(math.sin(a))*math.cos(b)-.0,(.02+.36*math.sin(b))*k),((.05+.05*q.random())*k,.05*k,(.02+.02*q.random())*k),M,(0,.5-q.random(),0),12) for a,b in((.6,.5),(1.3,.1),(2.1,.6),(2.6,.15),(1.7,.95))]
K9('scp1',1.2,.50,.44,8.)(lambda:scoop9());K9('scp0',1.2,.50,.44,8.)(lambda:scoop9(1.,False))
# the counter: thick planks seen a little from above, with a round front edge at the back
def counter(w,d):
    q=RG(8);L=d/math.sin(math.radians(40));n=max(4,round(L/(1.12 if w>9 else 1.5)));H_=L/n;cols=('#f3cf9c','#eec58c','#f6d7a8','#e9bd82','#f1ca94')
    for i in range(n):
        y=-H_*(i+.5);x=-w/2-1.;j=0
        while x<w/2+1:
            l=3.2+2.6*q.random();c=cols[(i*3+j*2)%5];M=bpy.data.materials.get('pl'+c) or plank9(c);box((x+l/2,y,-.06-.012*q.random()),(l-.010,H_-.016,.12),M,.030,4);x+=l;j+=1
    box((0,-L/2,-.155),(w+3,L+.6,.03),m('#a86c38'),.0,1);tube([(-w/2-1,.06,.0),(0,.06,.0),(w/2+1,.06,.0)],.11,m('#d99e62'))
def plank9(c):
    k=bpy.data.materials.new('pl'+c);k.use_nodes=True;n=k.node_tree;L=n.links.new;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.55;b.inputs['Coat Weight'].default_value=.18;t=n.nodes.new('ShaderNodeTexCoord');M_=n.nodes.new('ShaderNodeMapping');M_.inputs['Scale'].default_value=(.55,7.,1);N=n.nodes.new('ShaderNodeTexNoise');N.inputs['Scale'].default_value=1.6;N.inputs['Detail'].default_value=5;L(t.outputs['Object'],M_.inputs[0]);L(M_.outputs[0],N.inputs['Vector']);r=n.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.30;e[1].position=.70;e[0].color=hx(blend3(c,'#b97c42',.30));e[1].color=hx(blend3(c,'#fff2da',.22));L(N.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color']);q=n.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=.16;q.inputs['Distance'].default_value=.02;L(N.outputs[0],q.inputs['Height']);L(q.outputs[0],b.inputs['Normal']);return k
CLT=lambda:(sky(((-1,'#f6dccb'),(-.02,'#fff0e4'),(.05,'#f6f1f2'),(1,'#f3eff0')),.70),sun((.38,.46,-.80),1.75,'#ffeccf',14))
toy('cntL',11.4,.10,3.6,light=CLT,pitch=40.,catch=False)(lambda:counter(11.4,3.9))
toy('cntP',7.5,.10,6.5,light=CLT,pitch=40.,catch=False)(lambda:counter(7.5,6.8))
def awning9():
    for i,c in enumerate(('#f4837e','#fff8ec')):
        x0=-1.+i;v=[];f=[];U,V=10,12
        for j in range(V+1):
            t=j/V
            for k in range(U+1):u=k/U;s=math.sin(math.pi*u);z=.62-1.02*t-(.40*math.sqrt(max(0,1-(2*u-1)**2)) if t>=1 else .40*math.sqrt(max(0,1-(2*u-1)**2))*t**3);v.append((x0+u,-.10-.16*s-.10*math.sin(t*1.4),z))
        f=[(j*(U+1)+k,j*(U+1)+k+1,(j+1)*(U+1)+k+1,(j+1)*(U+1)+k) for j in range(V) for k in range(U)];o=link('a',mesh(v,f),m(c));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.05;q=o.modifiers.new('u','SUBSURF');q.levels=q.render_levels=2
toy('awn3',2.0,.60,.95,light=SOFTL,pitch=2.,catch=False)(awning9)
# machines of the first island. z = 0 is the middle of the work
MNT=lambda:GLO('#8fd6bb',.38,.45)
@K9('mch_soft',2.6,2.30,.10,6.)
def _():
    M=MNT();solid_(round_([(-1.06,.54),(-1.06,1.70),(1.06,1.70),(1.06,.54)],.26),-.42,.42,M,.09);tube([(x,-.44,z) for x,z in round_([(-.70,.82),(-.70,1.48),(.70,1.48),(.70,.82)],.16)],.045,m('#fffaf0'),cyc=True);flat_(round_([(-.67,.85),(-.67,1.45),(.67,1.45),(.67,.85)],.14),-.60,hold_(),.004)
    lathe((0,0,1.68),[(.33,0),(.36,.02),(.54,.32),(.56,.36),(.52,.36),(.33,.05)],m('#fffaf0'),n=56);tube([(.56*math.cos(a),.56*math.sin(a),2.05) for a in[TAU*k/50 for k in range(50)]],.055,GLO('#ff8f8a',.35,.4),cyc=True);lathe((0,-.05,.30),[(.10,0),(.15,.02),(.27,.24),(.27,.30),(0,.30)],STL(),n=44);[ball((x,-.46,z),.035,STL(),n=12) for x in(-.92,.92) for z in(.68,1.56)];[ball((-.90,-.46,1.04+.14*i),.045,GLO(c,.3,.6),n=16) for i,c in enumerate(('#ff8f9f','#ffd45e','#8fc9f0'))]
@K9('mch_lev',1.0,.60,.64,4.)
def _():line3([(0,0,0),(.27,-.02,-.36)],.055,STL());ball((.28,-.03,-.38),.145,GLO('#ff8f8a',.3,.6),n=30);cyl((0,0,0),.12,.14,m('#fffaf0'),n=30,rot=(math.pi/2,0,0),b=.03)
@K9('mch_shav',2.8,1.98,1.62,6.)
def _():
    B=GLO('#7fbdd6',.35,.5)
    for s in(-1,1):tube([(s*1.04,.05,1.50),(s*1.12,.05,-1.44)],.085,B);cyl((s*1.12,.05,-1.47),.17,.09,m('#e6edf1'),n=30,b=.03)
    box((0,.0,1.61),(2.50,.52,.38),B,.17,8);box((0,-.25,1.61),(1.6,.04,.16),m('#a9d6e8'),.05,4);box((0,0,.31),(2.44,.62,.22),B,.09,7);cyl((0,-.02,.19),.38,.07,STL(),n=44,b=.02);[ball((s*1.10,-.32,.31),.045,STL(),n=12) for s in(-1,1)]
@K9('mch_crk',1.8,.52,.52,4.)
def _():cyl((0,0,0),.30,.16,m('#fffaf0'),n=50,rot=(math.pi/2,0,0),b=.05);line3([(0,-.12,0),(.66,-.12,0)],.060,m('#cf9560'));ball((.66,-.20,0),.19,GLO('#ffd045',.28,.6),n=34);ball((0,-.12,0),.085,STL(),n=20)
@K9('mch_blk',1.4,1.05,.10,8.)
def _():
    I=mat('#c9ecfa',.07,coat=1.);box((0,0,.45),(1.02,.80,.88),I,.10,7);[box((x,-.415,z),(w,.012,h),mat('#ffffff',.3,emit='#ffffff',power=.8),.005,2) for x,z,w,h in((-.35,.52,.07,.52),(-.20,.62,.04,.30))];[ball((x,-.42,z),r,m('#e9f8fd'),n=10) for x,z,r in((.2,.3,.03),(.3,.55,.045),(.12,.7,.025),(.33,.22,.02))]
@K9('mch_cap',1.6,.42,.12,6.)
def _():cyl((0,0,.10),.66,.18,m('#fff8ee'),n=60,b=.05).scale=(1,.72,1);cyl((0,0,.24),.13,.12,STL(),n=30,b=.02)
@K9('mch_slic',3.1,.82,1.62,6.)
def _():
    P_=GLO('#ffa9bb',.38,.45)
    for s in(-1,1):tube([(s*1.12,.05,.60),(s*1.17,.05,-1.44)],.085,P_);cyl((s*1.17,.05,-1.47),.17,.09,m('#fff3ee'),n=30,b=.03)
    box((0,0,.57),(2.68,.60,.24),P_,.10,7);cyl((0,-.02,.44),.46,.07,STL(),n=44,b=.02);box((0,-.30,.57),(1.5,.03,.08),m('#ffd0da'),.03,3)
@K9('mch_pus',1.3,.42,.12,6.)
def _():box((0,0,.13),(1.0,.62,.28),m('#cf9560'),.12,7);box((0,-.02,.27),(.62,.34,.03),m('#e3b07c'),.012,3)
@K9('mch_pan',4.6,.40,1.62,24.)
def _():
    I=mat('#6b6373',.38,coat=.35);D_=mat('#4f4857',.42,coat=.3);lathe((0,0,-.92),[(0,0),(1.40,.0),(1.50,.06),(1.58,.24),(1.54,.28),(1.46,.22),(1.38,.13),(0,.12)],I,n=90);lathe((0,0,-.805),[(0,-.0),(.98,-.0),(1.04,.035),(1.09,.035),(1.10,.0)],D_,n=80);tube([(1.54,.0,-.72),(1.80,.0,-.70),(2.15,.0,-.70)],.12,m('#cf9560'));ball((2.15,0,-.70),.12,m('#cf9560'),n=20);tube([(1.48,0,-.74),(1.66,0,-.71)],.14,I)
@K9('mch_mol',2.5,1.62,1.62,5.)
def _():
    M=MNT();tube([(1.0*math.cos(a),.62*math.sin(a),1.38) for a in[TAU*k/70 for k in range(70)]],.13,M,cyc=True)
    for s in(-1,1):line3([(s*.44,.0,-1.28),(s*.60,-.05,-1.46)],.065,m('#cf9560'))
# what the desserts stand in. z = 0 is the middle of the dessert
@K9('dsh_plt',2.9,.32,.32,8.)
def _():
    W_=mat('#fffdfb',.22,coat=.6);lathe((0,0,-.075),[(0,0),(.62,0),(.66,.02),(1.05,.05),(1.29,.105),(1.30,.125),(1.27,.135),(1.02,.085),(.70,.055),(0,.05)],W_,n=110);tube([(1.275*math.cos(a),1.275*math.sin(a),.052) for a in[TAU*k/110 for k in range(110)]],.016,GLO('#ffb0c2',.3,.5),cyc=True);tube([(.78*math.cos(a),.78*math.sin(a),-.018) for a in[TAU*k/90 for k in range(90)]],.022,m('#e3d3dc'),cyc=True);cyl((0,0,-.03),.76,.02,m('#f4eaf0'),n=90,b=0)
@K9('dsh_wfl',1.7,-.16,1.86,5.)
def _():
    C_=m('#ebb46c');P=[(.0,-1.76),(.03,-1.75),(.36,-1.04),(.70,-.33),(.72,-.31)];lathe((0,0,0),[(r,z) for r,z in P]+[(.64,-.33),(0,-.40)],C_,n=70,sub=0)
    for s in(-1,1):
        for k in range(13):
            a0=TAU*k/13;pts=[]
            for j in range(15):t=j/14;z=-1.70+1.38*t;r=.055+.655*t;a=a0+s*1.25*t;pts.append((r*1.01*math.cos(a),r*1.01*math.sin(a),z))
            tube(pts,.017,m('#cf924a'))
    tube([(.715*math.cos(a),.715*math.sin(a),-.325) for a in[TAU*k/70 for k in range(70)]],.040,m('#f3c78c'),cyc=True)
@K9('dsh_gls',2.6,-.20,1.74,7.)
def _():
    G_=mat('#d3eef2',.12,coat=1.);lathe((0,0,0),[(0,-1.62),(.58,-1.62),(.60,-1.59),(.42,-1.545),(.16,-1.50),(.13,-1.42),(.20,-1.32),(.52,-1.22),(.86,-1.02),(1.06,-.76),(1.13,-.48),(1.08,-.48),(1.0,-.76),(.80,-.98),(0,-1.15)],G_,n=100);tube([(1.14*math.cos(a),1.14*math.sin(a),-.475) for a in[TAU*k/100 for k in range(100)]],.062,GLO('#ff8f95',.3,.5),cyc=True)
    for x in(-.42,0,.42):heart3(x,-1.03*math.sqrt(max(0,1-(x/1.03)**2))+.06,-.88,.085,'#ffffff')
    tube([(-.80,-.62,-.62),(-.74,-.62,-.80),(-.62,-.62,-.97)],.030,mat('#ffffff',.3,emit='#ffffff',power=.6))
@K9('dsh_cup',2.4,-.18,1.72,6.)
def _():
    n=22;v=[];f0=[];f1=[]
    for i in range(n):
        a0,a1=TAU*(i-.5)/n-math.pi/2,TAU*(i+.5)/n-math.pi/2
        vv=[];ff=[]
        for j in range(5):a=a0+(a1-a0)*j/4;b=1+.018*math.sin(math.pi*j/4);vv+=[(.72*b*math.cos(a),.72*b*math.sin(a),-1.56),(1.0*b*math.cos(a),1.0*b*math.sin(a),-.42)]
        ff=[(2*j,2*j+2,2*j+3,2*j+1) for j in range(4)];link('s',mesh(vv,ff),m(['#fffaf0','#8fd3b6'][i%2]))
    cyl((0,0,-1.545),.72,.05,m('#f3e6d6'),n=70,b=.02);tube([(1.02*math.cos(a),1.02*math.sin(a),-.415) for a in[TAU*k/90 for k in range(90)]],.066,GLO('#ff8f95',.32,.45),cyc=True)
@K9('dsh_bwl',2.6,-.20,1.70,7.)
def _():lathe((0,0,0),[(0,-1.50),(.46,-1.50),(.50,-1.48),(.86,-1.24),(1.06,-.92),(1.12,-.50),(1.06,-.50),(.98,-.90),(0,-1.2)],GR(),n=100)
@K9('dsh_rim',2.6,-.20,.74,7.)
def _():tube([(1.13*math.cos(a),1.13*math.sin(a),-.475) for a in[TAU*k/100 for k in range(100)]],.072,GR(),cyc=True)
@K9('dsh_stk',.5,-1.0,2.24,4.)
def _():box((0,0,-1.62),(.25,.085,1.10),m('#e6bd85'),.042,5);box((0,-.035,-1.60),(.13,.03,.80),m('#dcae72'),.014,3)
