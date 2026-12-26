# the park: four stages, the popcorn machine; and the pointing hand
def corn3(x,y,k=1.,full=True):
    """a small popcorn cart"""
    R_=m('#ff6a66');W_=m('#fffaf2');box((x,y,.26*k),(.86*k,.50*k,.34*k),R_,.05*k,6);[box((x+(j-2)*.17*k,y-.255*k,.26*k),(.075*k,.02,.27*k),W_,.008) for j in range(5)];[wheel_(x+s*.28*k,y-.27*k,.11*k,.11*k) for s in(-1,1)]
    G=mat('#dff3fb',.08,coat=.8);box((x,y+.22*k,.76*k),(.80*k,.02,.62*k),mat('#fff3d0',.5),.006)
    for sx in(-1,1):
        for sy in(-1,1):cyl((x+sx*.39*k,y+sy*.22*k,.75*k),.018*k,.66*k,GOLD(),n=14)
    q=RG(3)
    for i in range(46):a=q.uniform(-.34,.34)*k;b=q.uniform(-.18,.16)*k;z=(.46+.22*q.random()**1.6)*k;ball((x+a,y+b,z),.045*k,m(['#fffaf0','#fff0cf','#ffe6b0'][i%3]),n=10)
    lathe((x,y,.80*k),[(.0,0),(.12*k,.02*k),(.15*k,.10*k),(.155*k,.14*k)],mat('#cfd9e0',.25,metal=.5,coat=.4),n=36);cyl((x,y,.99*k),.012*k,.14*k,GOLD(),n=12)
    awning((x,y,1.24*k),.98*k,.64*k,.12*k,['#ff6a66','#fffaf2'],8,.09*k);box((x,y+.05*k,1.26*k),(.92*k,.42*k,.06*k),R_,.02);ball((x,y-.05*k,1.36*k),.10*k,m('#ffd34d'),n=26)
def wheel_(x,y,z,r):
    R=(math.pi/2,0,0);tube([(x+r*.88*math.cos(t),y,z+r*.88*math.sin(t)) for t in[TAU*j/30 for j in range(30)]],r*.14,m('#7a5240'),cyc=True);tube([(x+r*.68*math.cos(t),y,z+r*.68*math.sin(t)) for t in[TAU*j/30 for j in range(30)]],r*.08,m('#fff6e6'),cyc=True)
    for i in range(8):t=TAU*i/8;tube([(x,y,z),(x+r*.7*math.cos(t),y,z+r*.7*math.sin(t))],r*.06,m('#ff8f7a'))
    cyl((x,y-.01,z),r*.24,.05,GOLD(),n=24,rot=R)
def cone3(x,y,k=1.,cols=('#ffb3cc','#fff3df','#a9dcc4')):
    lathe((x,y,0),[(.03*k,0),(.06*k,.03*k),(.26*k,.70*k),(.28*k,.74*k),(.24*k,.75*k)],m('#e8b06a'),n=48)
    for a in range(10):
        for s in(-1,1):tube([(x+(.035+.232*t)*k*math.sin(TAU*a/10+s*t*1.1),y-(.035+.232*t)*k*math.cos(TAU*a/10+s*t*1.1),(.03+.68*t)*k) for t in(0,.25,.5,.75,1.)],.010*k,m('#c98d4a'))
    for i,(dx,z,r,c) in enumerate(((-.13,.84,.22,cols[0]),(.13,.84,.22,cols[1]),(0,1.08,.23,cols[2]))):ball((x+dx*k,y-.03*k,z*k),r*k,m(c),n=44);[ball((x+(dx+r*.95*math.cos(a))*k,y-.05*k,(z-r*.55+.02*math.sin(a*3))*k),.055*k,m(c),n=16) for a in[math.pi+math.pi*j/6 for j in range(7)]]
    ball((x,y-.04*k,1.33*k),.07*k,mat('#ff4f6a',.25,coat=.6),n=24);[tube([(x+q[0]*k,y-.20*k,q[1]*k),(x+(q[0]+.03)*k,y-.21*k,(q[1]+.02)*k)],.010*k,m(c)) for q,c in(((-.18,.92),'#ffd34d'),((.10,.93),'#ff8fab'),((-.05,1.15),'#ffffff'),((.08,1.05),'#ff9f6a'),((.20,.80),'#8fc9f0'))]
@toy('st_ice',2.72,2.62,.34)
def _():
    z=podium(1.,'#ffc7a8','#ff9f7a','#fff0dc')
    def f():
        cone3(.56,.20,1.10);box((-.36,.36,.20),(.80,.34,.40),m('#8fd6c4'),.04,5);box((-.36,.35,.42),(.88,.42,.05),m('#fffaf2'),.02);[(cyl((-.62+.26*i,.30,.50),.085,.12,m(c),n=30,b=.02),ball((-.62+.26*i,.30,.58),.088,m(c2),n=26)) for i,(c,c2) in enumerate((('#fffaf2','#ff9fbc'),('#fffaf2','#ffd34d'),('#fffaf2','#a9dc8a')))]
        for s in(-1,1):cyl((-.36+s*.39,.38,.80),.018,.76,m('#fffaf2'),n=14)
        awning((-.36,.36,1.30),.94,.56,.14,['#ff9f7a','#fffaf2'],7,.11);[star3(X,Y,.05,.055,c) for X,Y,c in((-.72,-.30,'#ffd34d'),(.78,-.18,'#ff9fbc'))];garden_(1.,16,front=False)
    on(z,f)
@toy('st_corn',2.72,2.62,.34)
def _():
    z=podium(1.,'#ff9a94','#f06a66','#ffeccf')
    def f():
        corn3(0,.12,1.22);cornbox3(-.72,-.22,.80);cornbox3(.74,-.25,.72);garden_(1.,16,front=False)
        q=RG(9);[ball((q.uniform(-.5,.5),-.42-.3*q.random(),.03),.035,m('#fffaf0'),n=10) for i in range(12)]
    on(z,f)
@toy('st_bub',2.72,2.62,.34)
def _():
    z=podium(1.,'#a5d9f5','#7fbdf0','#b5e69a')
    def f():
        cyl((0,.10,.05),.62,.12,m('#ffffff'),n=70,b=.04);cyl((0,.10,.10),.54,.05,mat('#8fdcf0',.12,coat=.7),n=60,b=0);q=RG(4);[ball((q.uniform(-.42,.42),.10+q.uniform(-.30,.25),.13),q.uniform(.03,.075),mat('#ffffff',.2,coat=.6),n=16) for i in range(26)]
        b=.70;box((b,.34,.22),(.34,.30,.40),m('#ff9fbc'),.06,6);cyl((b,.20,.24),.10,.06,m('#fffaf2'),n=30,rot=(math.pi/2,0,0));tube([(b,.34,.42),(b,.34,.62),(b-.10,.32,.72),(b-.22,.30,.72)],.045,m('#ffd34d'));cyl((b-.26,.30,.72),.085,.07,m('#ffd34d'),r2=.05,n=26,rot=(0,math.pi/2,0));heart3(b,.17,.24,.05,'#ff6f95')
        tube([(-.72,.10,.0),(-.70,.10,.70)],.028,m('#ff9fbc'));tube([(-.70+.17*math.cos(a),.10,.87+.17*math.sin(a)) for a in[TAU*j/24 for j in range(24)]],.028,m('#ff9fbc'),cyc=True);garden_(1.,18,front=False);[flower(-.30+.12*j,-.66-.04*(j%2),['#ff8fab','#ffd34d','#ffffff','#c4a5f7'][j%4],.11,1.25) for j in range(6)]
    on(z,f)
@toy('st_bal',2.72,2.62,.34)
def _():
    z=podium(1.,'#d3b9f7','#b08cf0','#b5e69a')
    def f():
        C=['#ff7f8f','#ffb84d','#ffe066','#8fd9a0','#7fbdf0','#c4a5f7'];n=17
        for i in range(n):a=math.pi*i/(n-1);X,Z=.86*math.cos(a),.50+1.02*math.sin(a);[egg((X+dx,.42+dy,Z+dz),(r,r,r*1.12),mat(C[(i+j*2)%6],.30,coat=.45),n=26) for j,(dx,dy,dz,r) in enumerate(((0,0,0,.125),(.09*math.sin(a*3),-.08,.06,.09)))]
        for s in(-1,1):[egg((s*.86,.42,.14+.20*j),(.12,.12,.13),mat(C[(j*2+(s>0))%6],.30,coat=.45),n=24) for j in range(2)];gift(s*.55,-.10,1.15,'#ff9fbc' if s<0 else '#8fd3ea','#fff3c0')
        garden_(1.,16,front=False)
    on(z,f)
# the machine of the popcorn game, without glass: the game puts kettle, corn and shine in. a unit is half a centimetre
@toy('cornm',2.25,2.62,.16,feet=-.36)
def _():
    R_=m('#ff6a66');W_=m('#fffaf2');k=2.;box((0,0,.44),(1.72,.62,.62),R_,.07,7);[box((-.60+.30*j,-.312,.44),(.15,.03,.50),W_,.02) for j in range(5)];cyl((0,-.33,.45),.25,.06,m('#fffaf0'),n=60,rot=(math.pi/2,0,0),b=.02);q=RG(2);[ball((q.uniform(-.13,.13),-.38,.45+q.uniform(-.11,.11)),.045,m(['#fffaf0','#fff0cf','#ffe6b0'][i%3]),n=12) for i in range(22)];tube([(.25*math.cos(a),-.355,.45+.25*math.sin(a)) for a in[TAU*j/40 for j in range(40)]],.020,GOLD(),cyc=True)
    box((0,0,.765),(1.78,.68,.05),GOLD(),.02);[wheel_(s*.59,-.37,.145,.145) for s in(-1,1)];box((0,.28,1.47),(1.62,.03,1.40),mat('#fff0c4',.6,emit='#ffe2a0',power=.25),.01)
    for sx in(-1,1):
        for sy in(-1,1):cyl((sx*.80,sy*.27,1.47),.032,1.40,GOLD(),n=20)
    box((0,0,2.20),(1.74,.64,.07),GOLD(),.02)
@toy('cornt',2.25,.62,.40,feet=-.36,catch=False)
def _():
    R_=m('#ff6a66');box((0,.03,.06),(1.66,.52,.16),R_,.05,5);awning((0,.0,.07),1.90,.80,.16,['#ff6a66','#fffaf2'],9,.14);cyl((0,-.10,.17),.15,.08,GOLD(),n=44,rot=(math.pi/2,0,0),b=.02);q=RG(2);[ball((.075*math.cos(a)*(i>0),-.16,.17+.075*math.sin(a)*(i>0)),.052,m(['#fffaf0','#fff0cf','#ffe6b0'][i%3]),n=14) for i,a in enumerate([TAU*j/6 for j in range(7)])]
@toy('fing',1.10,.10,1.16,pitch=0.,catch=False,light=lambda:(sky(((-1,'#ffdcc8'),(0,'#fff3ea'),(1,'#ffffff')),.85),sun((.42,.70,-.60),1.9,'#fff0dc',14)))
def _():
    S_=mat('#ffd9bf',.6,sss=.12,sheen=.3);S2=mat('#ffd0b2',.6,sss=.12,sheen=.3);r=.118
    for z in[-.05-.62*j/12 for j in range(13)]:pass
    o=cyl((0,0,-.36),r,.52,S_,n=44,b=0);ball((0,0,-.10),r,S_,n=40);egg((.0,-.085,-.115),(.072,.045,.080),mat('#ffb9a5',.35,coat=.4),n=26)
    egg((.155,.02,-.74),(.285,.165,.225),S_,n=48);[egg((.155+.125*j,-.115,-.60-.018*j),(.082,.105,.125),S2 if j%2 else S_,(0,.08*j,0),30) for j in range(3)];[tube([(-.02,-.05,-.86),(-.16,-.07,-.76),(-.235,-.08,-.62),(-.235,-.08,-.54)],.088,S_)];ball((-.235,-.08,-.54),.088,S_,n=26);ball((-.02,-.05,-.86),.088,S_,n=20)
    cyl((.155,.02,-.99),.235,.18,m('#ff9fb5'),n=56,b=.05);tube([(.155+.235*math.cos(a),.02+.16*math.sin(a),-.905) for a in[TAU*j/40 for j in range(40)]],.045,m('#ffffff'),cyc=True)

@toy('stargold',.92,.46,.46,pitch=0.,catch=False)
def _():star3(0,0,-.02,.42,'#ffc531',.34)
@toy('stargrey',.92,.46,.46,pitch=0.,catch=False)
def _():star3(0,0,-.02,.42,'#e3dacd',.34)
def token(c,c2,dish):
    cyl((0,0,0),.56,.16,m(c),n=90,rot=(math.pi/2,0,0),b=.06,seg=6);cyl((0,-.055,0),.475,.08,m(c2),n=80,rot=(math.pi/2,0,0),b=.02);cyl((0,-.075,0),.455,.07,m(dish,.6),n=80,rot=(math.pi/2,0,0),b=.03)
for n_,a_ in(('tokg',('#ffc94a','#f3a92e','#fffaf0')),('tokp',('#ff9a94','#f07a76','#fffaf0')),('tokx',('#cfc8c0','#b5aea6','#e3ddd6'))):
    @toy(n_,1.28,.64,.70,pitch=0.,catch=False)
    def _(a=a_):token(*a)
