# twenty small worlds, one for each island: the icons of the map
exec(open(HERE+'/more2.py').read().split("# ---- 泰國 ----")[1].split('def f_():')[0])
def ground(top,side,seed=1,snow=False):
    w=lambda a,t:1+.035*math.sin(a*5+seed)+.03*math.sin(a*8+seed*2)
    lathe((0,0,0),[(0,-1.0),(.20,-.97),(.42,-.80),(.66,-.55),(.88,-.27),(1.0,-.10),(1.02,-.02),(.98,.0),(0,.0)],m(side,.92),n=80,wave=w);lathe((0,0,-.05),[(1.0,-.05),(1.05,.0),(1.03,.06),(.95,.09),(0,.10)],m(top,.92),n=80,wave=w)
    for i in range(15):a=math.pi+math.pi*(i+.5)/15;r=1.02;egg((r*math.cos(a),r*math.sin(a),-.08-.05*sr(i+seed)),(.085,.05,.10+.09*sr(i*3+seed)),m(top,.92),n=16)
    for i in range(7):a=math.pi*1.1+math.pi*.8*i/6;r=.62+.12*sr(i+seed);rock(r*math.cos(a),r*math.sin(a),.12+.05*sr(i),side,i,.8);bpy.context.scene.collection.objects[-1].location.z=-.42-.14*sr(i+3)
def small(k,x,y,fn):
    """builds fn at the origin and makes it smaller"""
    sc=bpy.context.scene.collection;a=set(sc.objects);fn();e=MK.emp((x,y,0),0,k)
    for o in list(sc.objects):
        if o not in a and o.parent is None and o is not e:o.parent=e
def isle(n,top,side,fn,light=None):
    @toy(f'isle{n}',2.8,2.02,1.12,pitch=12.,catch=False,light=light or toyl)
    def _():ground(top,side,n);on(.045,fn)
def t101(x,y,h=1.45):
    box((x,y,h*.10),(h*.24,h*.20,h*.20),m('#9fd3cf'),.02);n=7
    for i in range(n):z=h*(.20+.085*i);lathe((x,y,z),[(h*.075,0),(h*.105,h*.075),(h*.112,h*.082),(0,h*.082)],mat(['#8fd0cb','#a5dcd6'][i%2],.35,coat=.3),n=4,rot=(0,0,math.pi/4),sub=0);bpy.context.scene.collection.objects[-1].data.polygons.foreach_set('use_smooth',[False]*len(bpy.context.scene.collection.objects[-1].data.polygons))
    box((x,y,h*.82),(h*.10,h*.10,h*.05),m('#8fd0cb'),.01);cyl((x,y,h*.91),h*.016,h*.16,m('#fff3df'),n=12)
def _():
    peak(-.42,.55,1.0,.62,'#8fcf8a',None,3);peak(.50,.60,.9,.50,'#a5dca0',None,4);t101(.05,.18);tree(-.62,.10,.55,('#7cc970','#94d886'),1);teabush(.62,.02,.17);teabush(.80,-.16,.13,('#8fd07c','#a5de90'))
    for s in(-1,1):cyl((s*.44,-.34,.22),.014,.44,m('#c97f5a'),n=10);lantern((s*.44,-.34,.46),.088,'#f0554a','#ff7a4a',.7)
    lantern((-.70,-.22,.30),.07,'#ffb13d','#ffb13d',.7);cyl((-.70,-.22,.12),.012,.24,m('#c97f5a'),n=10);[flower(X,Y,c,.10,1.3) for X,Y,c in((-.15,-.62,'#ff9fbc'),(.08,-.68,'#ffd34d'),(.26,-.58,'#ffffff'))]
isle(0,'#a5dc84','#c79a72',_)
def _():
    for i in range(6):z=.14*i;X=-.18+.030*i;cyl((X,.18,z+.07),.165,.10,m('#fffaf0'),n=30,b=.01);cyl((X,.18,z+.125),.185,.028,m('#f3dcc0'),n=30,b=.008);[cyl((X+.168*math.sin(a),.18-.168*math.cos(a),z+.065),.016,.10,m('#f3dcc0'),n=8) for a in(-1.1,-.7,-.3,.1,.5,.9)]
    cyl((-.01,.18,.90),.12,.10,m('#fffaf0'),n=26);cypress(.40,.36,.95);cypress(.60,.22,.75);house(.42,-.12,.46,.32,.34,'#ffd9a8','tiles',('#ef8a6c','#e07a5f'),.24,fl=False,wins=1);[planter(X,-.52,.62,('#ff8fab','#ffd166','#fff'),i) for i,X in enumerate((-.62,-.30))];umbrella(-.62,-.08,('#7fc9a5','#fff6ec'),.46,.22);cyl((-.62,-.08,.17),.11,.02,m('#fffaf0'),n=24)
isle(1,'#b5dc84','#d9a56f',_)
def _():
    peak(.05,.58,1.55,1.12,'#a9b5de','#ffffff',4,.58);on(0,lambda:None);small(.50,-.52,.10,lambda:acacia(0,0,1.25,('#93c060','#a9d272'),1));small(.42,.60,.05,lambda:acacia(0,0,1.25,('#93c060','#a9d272'),3));rock(.10,-.32,.13,'#e0b88f',2);[tuft(X,Y,'#e6bd62',.17,i) for i,(X,Y) in enumerate(((-.62,-.42),(-.10,-.62),(.38,-.52),(.75,-.30),(-.18,-.12)))]
isle(2,'#e6cf7c','#c98f5f',_)
def _():
    peak(.08,.62,1.55,1.18,'#9fb9e6','#ffffff',3,.60);tree(-.62,.12,.82,('#ffc0d6','#ffd3e2'),2);tree(.68,.20,.70,('#ffb3cb','#ffc9da'),4);torii(.08,-.14,.56,.52);small(.30,-.36,.34,lambda:pagoda(0,0,1.0,3,'#fff0e4','#e0705f'));[flower(X,Y,c,.10,1.3) for X,Y,c in((-.35,-.60,'#ff9fbc'),(.38,-.58,'#ffffff'),(.60,-.38,'#ff9fbc'))]
isle(3,'#b0e090','#c49a7c',_)
def _():
    egg((-.30,.52,0),(.30,.24,.78),m('#8fcf8a'),n=36);egg((.16,.58,0),(.36,.26,.42),m('#a3dc9c'),n=36);small(.52,-.66,-.02,lambda:palm(0,0,1.9,-.25,2));small(.58,.66,.02,lambda:palm(0,0,1.9,.22,3))
    for i,(X,c) in enumerate(((-.16,'#ff9fb5'),(.10,'#ffd35c'),(.36,'#7fcfc4'))):box((X,.05,.17),(.24,.24,.34+.06*(i%2)),m(c),.02);box((X,-.075,.12),(.07,.02,.14),m('#ffffff'),.006);gable(X,.05,.34+.03*(i%2),.24,.24,.12,'#f07f6a',.03)
    egg((.02,-.50,.10),(.12,.10,.10),m('#ffffff'),n=26);bigleaf(-.40,-.45,.45,seed=2);bigleaf(.52,-.42,.42,seed=3)
isle(4,'#9fdc84','#d9b07c',_)
def berg3(x,y,k,s=1):lathe((x,y,-.02),[(.34*k,0),(.30*k,.45*k),(.05*k,1.0*k)],mat(['#d3edfa','#bfe2f6'][s%2],.3,coat=.4),n=6,rot=(0,0,s),sub=0);o=bpy.context.scene.collection.objects[-1];o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons));bev(o,.02,3)
def _():
    berg3(-.52,.42,.95,1);berg3(-.18,.55,1.15,2);berg3(.18,.50,.85,3);pine(.70,.20,.80,'#6fae98','#ffffff',1);box((.30,.0,.16),(.44,.34,.32),m('#e8705f'),.02);gable(.30,.0,.32,.44,.34,.22,'#ffffff',.06);door(.22,-.175,.11,.19,'#fff3df');win(.40,-.175,.18,.09,.09,'#ffd98a');snowman(-.42,-.22,.52);egg((.0,-.60,.0),(.30,.16,.06),m('#ffffff'))
isle(5,'#f1f7fc','#a9c6de',_)
def _():
    for j in range(5):box((-.08,.34,.07+.14*j),(1.0-.18*j,.62-.11*j,.145),m(['#f3d9a5','#e8c98f'][j%2],.9),.015)
    box((-.08,.10,.36),(.18,.36,.72),m('#fae6be'),.01);box((-.08,.34,.78),(.24,.20,.14),m('#f3d9a5'),.015);cactus(-.72,-.05,.62,'#6fbf80','#ff8fab');cactus(.62,-.10,.80,'#7cc98a','#ffd34d');pot(.28,-.46,.72,'#ef8a63','#fff3df');pot(.02,-.55,.55,'#5fb8b0','#fff3df');rock(-.38,-.48,.09,'#e8b98a',2)
isle(6,'#f0d28c','#d9925f',_)
def _():
    mosque(-.10,.32,.50,'#ffffff','#6fc0e0');hotair(.56,.30,.92,.42,('#ff8f8a','#fff3df'));fairy(-.76,.0,.52,.26,'#f7dcb8','#d9a582');fairy(.80,-.02,.42,.24,'#f7dcb8','#d9a582');[tube([(X,-.45-.08*(i%2),0),(X,-.45-.08*(i%2),.13)],.008,m('#6fae5a')) and egg((X,-.46-.08*(i%2),.165),(.035,.035,.045),m(['#ff6a6a','#ffd34d','#ff9fc4'][i%3]),n=12) for i,X in enumerate([-.55+.12*j for j in range(10)])]
isle(7,'#b5e096','#dba878',_)
def opera(x,y,k=1.):
    box((x,y,.05*k),(1.0*k,.5*k,.10*k),m('#f0d3b8'),.02)
    for i,(a,r,h) in enumerate(((-.36,.13,.30),(-.18,.17,.44),(.04,.21,.60),(.28,.15,.40))):
        o=cone(x+a*k,y,.09*k,r*k,h*k,mat('#ffffff',.35,coat=.4),n=44,b=.02);o.rotation_euler=(0,-.42,0);o.scale=(1.,.8,1.)
def _():
    lathe((-.15,.52,0),[(.62,0),(.58,.12),(.48,.30),(.30,.38),(0,.40)],m('#e8875a',.9),n=50,sc=(1,.5,1));opera(.28,-.02,.80);tube([(-.55,-.02,0),(-.53,-.02,.35),(-.56,-.02,.62)],.035,m('#fbf3e6'));[egg((-.55+a,-.02,z),(r,r*.8,r*.62),m(c),n=22) for a,z,r,c in((-.03,.74,.20,'#a5d3a0'),(.15,.68,.14,'#b9e0b0'),(-.20,.66,.14,'#b9e0b0'))];[tuft(X,Y,'#d9b86a',.14,i) for i,(X,Y) in enumerate(((-.30,-.50),(.05,-.62),(.55,-.55)))]
isle(8,'#f0b27c','#c9714a',_)
def _():
    pyramid(-.02,.45,1.05,.78,'#f7dca5','#eed093',8);pyramid(-.62,.40,.55,.40,'#f7dca5','#eed093',5);small(.46,.62,.14,lambda:palm(0,0,1.9,.25,2));small(.36,.82,.0,lambda:palm(0,0,1.9,-.15,3));bark(-.30,-.38,.42,'#e8a06a','#fff3df',('#ffffff','#ffffff'));cyl((-.30,-.40,.004),.44,.02,mat('#6fd0e0',.1,coat=.6),n=50,b=0);bpy.context.scene.collection.objects[-1].scale=(1,.5,1);pot(.36,-.40,.62,'#e0805f','#fff3df')
isle(9,'#f5dda0','#dda668',_)
def _():
    eiffel(.0,.35,1.42,'#e0a88c');tree(-.58,.22,.72,('#94d880','#aee49a'),1);tree(.60,.25,.64,('#ffc0d6','#ffd3e2'),2);umbrella(-.48,-.32,('#ff9fb0','#fffaf0'),.46,.22);cyl((-.48,-.32,.17),.11,.02,m('#fffaf0'),n=24);small(.55,.46,-.30,lambda:bench(0,0,'#8fc9b0'));[flower(X,-.62,c,.10,1.3) for X,c in((-.12,'#ff9fbc'),(.06,'#ffffff'),(.22,'#c4a5f7'))]
isle(10,'#b5e29a','#c9a288',_)
def _():
    chedi(-.52,.36,.62);wat(.18,.36,.52);small(.44,.80,.16,lambda:palm(0,0,1.9,.15,2));small(.34,-.86,.05,lambda:palm(0,0,1.9,-.15,4));lily(-.20,-.42,.13,'#ff9fc4');lily(.22,-.50,.11,'#ffffff');cyl((.0,-.44,.003),.46,.02,mat('#7fd6cf',.1,coat=.6),n=50,b=0);bpy.context.scene.collection.objects[-1].scale=(1,.42,1)
isle(11,'#b0e08c','#cf9f70',_)
def liberty(x,y,h=1.):
    c=m('#8fd6bd');box((x,y,h*.12),(h*.26,h*.22,h*.24),m('#ecd9bd'),.02);lathe((x,y,h*.24),[(h*.10,0),(h*.105,h*.10),(h*.07,h*.36),(h*.055,h*.46),(0,h*.48)],c,n=30);ball((x,y,h*.76),h*.062,c,n=24);[cone(x+h*.075*math.sin(a),y-.0,h*.80+h*.03*math.cos(a),h*.012,h*.07,c) for a in(-1.,-.5,0,.5,1.)];tube([(x+h*.05,y,h*.62),(x+h*.12,y,h*.80),(x+h*.12,y,h*.95)],h*.024,c);egg((x+h*.12,y,h*1.02),(h*.035,h*.035,h*.055),glow('#ffcf5a',1.4),n=16)
def _():
    for i,(X,Y,hh,c) in enumerate(((-.62,.36,.86,'#ffc4b0'),(-.36,.48,1.16,'#c4d9f3'),(-.08,.44,.94,'#fae0b4'),(.72,.40,.78,'#d9cdf3'))):
        box((X,Y,hh/2),(.24,.22,hh),m(c),.02);[box((X+a*.055,Y-.115,z),(.05,.02,.065),mat('#e6f6fd',.3,coat=.3),.006) for a in(-1,1) for z in[.14+.13*k for k in range(int((hh-.14)/.13))]]
    liberty(.32,.16,1.02);taxi(-.35,-.28,.42);flower(.55,-.45,'#ff9fbc',.10,1.3);flower(.15,-.62,'#ffd34d',.10,1.3);bush(.72,-.02,.13,('#8fd07c','#a5de90'),['#ffffff'],2)
isle(12,'#b0de90','#c99f7c',_)
def _():
    box((-.02,.30,.34),(1.05,.26,.68),m('#f0a582'),.02);arch(-.02,.155,.36,.26,.05,'#fff0dc',.05);door(-.02,.165,.35,.29,'#b5604f');box((-.62,.34,.58),(.26,.26,1.16),m('#eb9a76'),.02);box((-.62,.34,1.22),(.17,.17,.16),m('#fff0dc'),.015);onion(-.62,.34,1.30,.085,.14,'#5fb8b0');[box((X,.165,.60),(.07,.03,.07),m('#5fb8b0'),.006) for X in(-.36,-.18,.14,.32)];small(.48,.70,.06,lambda:palm(0,0,1.9,.15,2));spice(-.55,-.28,'#ffb020',.75);spice(-.28,-.38,'#e0503a',.75);pot(.30,-.35,.72,'#5fb0b0','#fff3df');pot(.52,-.30,.55,'#e08a5f','#fff3df')
isle(13,'#f3c090','#c9774f',_)
def _():
    peak(-.40,.58,1.0,.72,'#a5c4e0','#ffffff',2,.60);peak(.42,.60,.95,.58,'#b0cce6','#ffffff',3,.60);hobbit(-.05,.18,.62,'#ffd34d','#93d872');sheep3(-.55,-.28,.58,1);sheep3(.45,-.36,.62,-1);fence(.10,.80,-.05,'#fff3e2',.18);tree(.74,.24,.56,('#7cc970','#94d886'),2)
isle(14,'#a9e07c','#b99f72',_)
def _():
    bigben(-.42,.30,1.45);bus(.28,.10,k=.56);phonebox(-.72,-.20,.50);tree(.80,.36,.70,('#94d880','#aee49a'),2);tree(-.02,.52,.66,('#94d880','#aee49a'),4);lamp(.05,-.45,.52,'#5f7a96',p=1.4);[flower(X,-.55,c,.10,1.3) for X,c in((.35,'#ff8f9f'),(.50,'#ffffff'),(-.35,'#8fb0f0'))]
isle(15,'#b0dc96','#bfa08c',_)
def _():
    taj(0,.36,.62);cypress(-.72,.14,.60);cypress(.72,.14,.60);box((0,-.32,.012),(.34,.46,.03),mat('#8fdcec',.1,coat=.6),.006);[planter(s*.42,-.36,.58,('#ff9a3c','#ffd34d','#ff8fab'),i) for i,s in enumerate((-1,1))];[flower(X,-.66,c,.10,1.3) for X,c in((-.20,'#ff9a3c'),(.22,'#ffd34d'))]
isle(16,'#b9e098','#dba680',_)
def llama3(x,y,k,c='#fff6e6'):
    M=m(c);egg((x,y,.30*k),(.20*k,.12*k,.13*k),M,n=22);tube([(x+.15*k,y,.34*k),(x+.20*k,y,.55*k)],.055*k,M);egg((x+.23*k,y-.01,.60*k),(.085*k,.06*k,.06*k),M,n=18);[cone(x+(.19+a)*k,y,.64*k,.018*k,.08*k,M) for a in(0,.05)];[cyl((x+a*k,y,.10*k),.026*k,.22*k,M,n=12) for a in(-.12,.12)];box((x,y,.40*k),(.18*k,.25*k,.05*k),m('#ef6a8a'),.015);ball((x+.27*k,y-.06*k,.62*k),.012*k,m('#3a2a2a'),n=8)
def _():
    peak(.05,.62,.75,1.15,'#8fc58a',None,2);peak(-.45,.62,.7,.70,'#a3d29a',None,3)
    for r in range(3):box((.10,.34-.0*r+.10*r,.07+.14*r),(1.15-.18*r,.42-.06*r,.14),m(['#a5dc84','#b5e494'][r%2]),.02);[box((-.42+.09*r+.115*j,.12+.10*r,.07+.14*r),(.105,.05,.125),m(['#d9d0c4','#c9c0b4','#e3dace'][(j*5+r)%3]),.015) for j in range(int((1.05-.18*r)/.115))]
    for X,z,Y in((-.10,.42,.36),(.28,.42,.38)):box((X,Y,z+.10),(.20,.16,.20),m('#d9cebf'),.012);gable(X,Y,z+.20,.20,.16,.12,'#e6b86f',.03)
    llama3(-.50,-.25,.66);llama3(.48,-.32,.58,'#e0b48a');flower(-.05,-.60,'#ff9fbc',.10,1.3);flower(.14,-.56,'#ffd34d',.10,1.3)
isle(17,'#a5dc84','#b99a78',_)
def _():
    small(.50,-.36,.22,lambda:baobab(0,0,2.2,1));small(.40,.44,.34,lambda:baobab(0,0,2.2,2));bush(.05,-.30,.14,('#b5c86a','#c6d680'),['#ff8f6a'],2);[tuft(X,Y,'#dcb95f',.17,i) for i,(X,Y) in enumerate(((-.62,-.35),(.36,-.48),(.70,-.18),(-.18,-.60)))];rock(-.55,.0,.10,'#e0a070',3)
isle(18,'#f0bd84','#c9743f',_)
def penguin3(x,y,k=1.):
    egg((x,y,.22*k),(.13*k,.12*k,.21*k),m('#5a6482'),n=30);egg((x,y-.05*k,.20*k),(.095*k,.085*k,.165*k),m('#ffffff'),n=28);egg((x,y,.42*k),(.11*k,.10*k,.10*k),m('#5a6482'),n=26);egg((x,y-.045*k,.41*k),(.080*k,.065*k,.070*k),m('#ffffff'),n=22);[ball((x+s*.04*k,y-.105*k,.43*k),.014*k,mat('#2a2230',.2,coat=.6),n=10) for s in(-1,1)];cone(x,y-.10*k,.40*k,.026*k,.03*k,m('#ffb13d')).rotation_euler=(math.pi/2,0,0);[egg((x+s*.13*k,y,.22*k),(.030*k,.06*k,.12*k),m('#5a6482'),(0,-s*.35,0),16) for s in(-1,1)];[egg((x+s*.05*k,y-.09*k,.02*k),(.05*k,.07*k,.022*k),m('#ffb13d'),n=14) for s in(-1,1)]
def _():
    berg3(-.55,.46,.95,3);berg3(.60,.48,1.10,2);igloo(-.02,.34,.44);penguin3(-.42,-.28,.92);penguin3(.40,-.34,.80);penguin3(.66,-.12,.62);egg((.0,-.62,.0),(.24,.12,.05),m('#ffffff'))
isle(19,'#f3f8fd','#9fc4e6',_)
