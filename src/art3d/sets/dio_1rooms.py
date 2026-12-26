# the clinic: five rooms (L lying, P standing), and the furniture the game puts in front. the floor meets the wall on the ground line
import strip as _st
def indoor():sky(((-1,'#ffe9d9'),(-.02,'#fff6ec'),(.05,'#fdf8f4'),(1,'#f3f3fb')),.74);sun((.42,.70,-.62),1.75,'#fff0dc',14);sun((-.7,.45,-.35),.25,'#ffe0ee',30)
def heart3(x,y,z,r,c,rot=0.,gl=True):
    """a puffy heart; (x, z) is a little under its middle"""
    M=mat(c,.35,coat=.35) if gl else m(c);bv=r*.30;k=(r*1.02-bv)/16*1.06;cu=bpy.data.curves.new('h','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.001;cu.bevel_depth=bv;cu.bevel_resolution=7;q=cu.splines.new('POLY');tt=[.42+(math.pi-.84)*k/27 for k in range(28)];tt=tt+[math.pi+t for t in tt];n=len(tt);q.points.add(n-1);q.use_cyclic_u=True
    for i in range(n):
        t=tt[i];X=16*math.sin(t)**3;Z=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t);q.points[i].co=(X*k,(Z+1.)*k,0,1)
    return link('h',cu,M,(x,y,z+r*.02),(math.pi/2,rot,0),(1,1,.95))
def star3(x,y,z,r,c,d=.30,rot=0.):
    M=mat(c,.4,coat=.3);[egg((x+r*.50*math.cos(a),y,z+r*.50*math.sin(a)),(r*.56,r*d,r*.27),M,(0,-a,0),18) for a in[TAU*j/5+math.pi/2+rot for j in range(5)]];egg((x,y,z),(r*.46,r*d*1.05,r*.46),M,n=20)
def face3(x,y,z,r,k):
    """an animal face as a soft wall picture"""
    C=dict(bear=('#b9825f','#f3d6b4'),rab=('#fffaf6','#ffc4d4'),cat=('#ffb566','#fff3e0'),dog=('#e8c79a','#fff6e8'),frog=('#9ad36f','#d6f0b0'),pig=('#ffb9cb','#ff94ae'),chick=('#ffd84f','#ff9f3a'),panda=('#ffffff','#4c4654'))[k];M=m(C[0]);N=m(C[1]);e=lambda X,Z,rx,rz,mt,d=.10,ro=0.:egg((x+X*r,y-d*r,z+Z*r),(rx*r,.16*r,rz*r),mt,(0,ro,0),26)
    if k=='rab':[(e(s*.36,1.18,.20,.58,M,0,s*.12),e(s*.36,1.16,.10,.42,N,.10,s*.12)) for s in(-1,1)]
    elif k in('cat','pig'):[(lambda o:setattr(o,'scale',(1,.4,1)))(cone(x+s*.58*r,y,z+.48*r,.34*r,.62*r,M)) for s in(-1,1)]
    elif k=='dog':[e(s*.90,.16,.24,.52,m('#c99a6a'),0.,s*.25) for s in(-1,1)]
    elif k=='frog':[(e(s*.52,.78,.30,.30,M,0),e(s*.52,.80,.19,.19,m('#ffffff'),.16),e(s*.50,.80,.10,.12,m('#3a2c30'),.30)) for s in(-1,1)]
    elif k!='chick':[(e(s*.70,.72,.32,.32,M if k!='panda' else N,0),e(s*.70,.72,.18,.18,N if k!='panda' else N,.12)) for s in(-1,1)]
    e(0,0,1.,.90,M,0)
    if k=='panda':[e(s*.38,.06,.22,.27,N,.12,s*.4) for s in(-1,1)]
    if k!='frog':[(e(s*.38,.08,.105,.13,m('#3a2c30') if k!='panda' else m('#ffffff'),.17),k=='panda' and e(s*.38,.07,.06,.08,m('#2a2230'),.28)) for s in(-1,1)]
    if k=='chick':(lambda o:(setattr(o,'rotation_euler',(math.pi/2,0,0)),setattr(o,'scale',(1,.7,1))))(cone(x,y-.14*r,z-.16*r,.20*r,.24*r,N));[e(s*.16,.98,.08,.20,M,0,s*.3) for s in(-.6,.6)]
    elif k=='pig':e(0,-.24,.30,.22,N,.16);[e(s*.11,-.24,.05,.07,m('#c95f7a'),.32) for s in(-1,1)]
    elif k!='frog':e(0,-.26,.36,.28,N if k!='panda' else m('#fff6ee'),.12);e(0,-.14,.12,.085,m('#5a3a3a'),.28)
    if k=='frog':tube([(x+t*r*.5,y-.17*r,z-(.18+.16*(1-t*t))*r) for t in(-1,-.6,-.2,.2,.6,1)],.028*r,m('#4a7a3a'))
    [e(s*.66,-.20,.16,.11,m('#ff9fb0'),.10) for s in(-1,1)]
def frame3(x,z,w,h,c,bg):box((x,-.03,z),(w,.06,h),m(c),.05,5);box((x,-.055,z),(w-.10,.04,h-.10),m(bg),.035,4)
def shelf3(x,z,w,c='#e3a873',d=.24):box((x,-d/2,z),(w,d,.045),m(c),.018);[box((x+s*(w/2-.10),-.07,z-.06),(.04,.12,.10),m(c),.012) for s in(-1,1)]
def bottle3(x,y,z,c,k=1.,lab='heart'):
    lathe((x,y,z),[(.072*k,0),(.085*k,.012*k),(.088*k,.15*k),(.075*k,.20*k),(.036*k,.235*k),(.034*k,.275*k),(0,.275*k)],mat(c,.22,coat=.6),n=36);cyl((x,y,z+.292*k),.046*k,.055*k,m('#fffaf0'),n=26,b=.010*k);cyl((x,y,z+.10*k),.0895*k,.085*k,m('#fffaf4'),n=36,b=.004);lab and heart3(x,y-.090*k,z+.098*k,.027*k,'#ff6f8f')
def jar3(x,y,z,c,k=1.,lid='#ff9fbc'):
    q=RG(int(x*97+z*31));lathe((x,y,z),[(.080*k,0),(.092*k,.015*k),(.092*k,.17*k),(.070*k,.20*k),(0,.20*k)],mat('#e9f6fb',.12,coat=.7),n=36);[ball((x+q.uniform(-.055,.055)*k,y-.055*k,z+(.03+.13*j/12)*k),.030*k,m(c[j%len(c)]),n=12) for j in range(12)];cyl((x,y,z+.22*k),.082*k,.05*k,m(lid),n=32,b=.014*k)
def aid3(x,y,z,k=1.,c='#fffaf4'):box((x,y,z+.095*k),(.30*k,.17*k,.19*k),m(c),.030*k,5);box((x,y-.088*k,z+.095*k),(.095*k,.012,.030*k),m('#ff6272'),.004);box((x,y-.089*k,z+.095*k),(.030*k,.013,.095*k),m('#ff6272'),.004);tube([(x-.06*k,y,z+.19*k),(x-.05*k,y,z+.225*k),(x+.05*k,y,z+.225*k),(x+.06*k,y,z+.19*k)],.010*k,m('#ff9fb0'))
def teddy3(x,y,z,k=1.,c='#c9946a',c2='#f7dcb8'):
    M=m(c);N=m(c2);egg((x,y,z+.12*k),(.10*k,.085*k,.12*k),M);egg((x,y-.06*k,z+.115*k),(.066*k,.04*k,.078*k),N);egg((x,y-.01*k,z+.29*k),(.115*k,.10*k,.10*k),M);[(egg((x+s*.085*k,y,z+.375*k),(.042*k,.03*k,.042*k),M,n=16),egg((x+s*.085*k,y-.025*k,z+.375*k),(.024*k,.015*k,.024*k),N,n=12),egg((x+s*.105*k,y-.03*k,z+.155*k),(.036*k,.04*k,.070*k),M,(0,-s*.5,0),16),egg((x+s*.07*k,y-.08*k,z+.035*k),(.046*k,.062*k,.042*k),M,n=16),egg((x+s*.07*k,y-.138*k,z+.04*k),(.026*k,.010*k,.026*k),N,n=12),ball((x+s*.042*k,y-.098*k,z+.305*k),.0125*k,mat('#33262a',.2,coat=.6),n=10)) for s in(-1,1)];egg((x,y-.09*k,z+.268*k),(.044*k,.03*k,.033*k),N,n=16);egg((x,y-.118*k,z+.283*k),(.016*k,.010*k,.012*k),m('#5a3a3a'),n=10)
def plant3(x,y,k=1.,pc='#fffaf4',c=('#74c08a','#8fd3a0')):
    lathe((x,y,0),[(.13*k,0),(.17*k,.02*k),(.20*k,.26*k),(.21*k,.30*k),(.17*k,.30*k),(0,.27*k)],m(pc),n=40)
    for i in range(13):a=(i-6)*.24;L=(.62+.14*sr(i))*k;X=x+math.sin(a)*L*.62;Z=.30*k+math.cos(a)*L*.86;tube([(x,y,.28*k),(x+(X-x)*.45,y,.28*k+(Z-.28*k)*.62),(X,y-.02*(i%2),Z)],.010*k,m(c[0]));egg((X,y-.03-.02*(i%3),Z),(.075*k,.035*k,.15*k),m(c[i%2]),(0,a*1.15,0),18)
def blocks3(x,y,k=1.):[(box((x+a*k,y+b*k,(z+.075)*k),(.15*k,.15*k,.15*k),m(c),.022*k,4,(0,0,r)),heart3(x+a*k,y+(b-.080)*k,(z+.072)*k,.030*k,'#fffaf2',gl=False) if j%2 else star3(x+a*k,y+(b-.082)*k,(z+.075)*k,.038*k,'#fffaf2')) for j,(a,b,z,c,r) in enumerate(((-.09,0,0,'#ff9f94',0),(.09,.0,0,'#8fc9f0',0),(0,.0,.15,'#ffd45e',0)))]
def cloudlamp(x,z,top,k=1.):tube([(x,-.35,z+.18*k),(x,-.35,top)],.008,m('#fffaf2'));[ball((x+a*k,-.35,z+b*k),r*k,mat('#fffdf6',.5,emit='#fff0c8',power=.55),n=26) for a,b,r in((-.16,0,.11),(0,.05,.15),(.17,0,.11),(.05,-.03,.12),(-.07,-.03,.11))]
def rug3(x,y,r,c,c2):[ (lambda o:setattr(o,'location',(x,y,.010+.008*j)))(cyl((0,0,0),r*q,.022,m(k,.95),n=90,b=.009)) for j,(q,k) in enumerate(((1.,c),(.80,c2),(.58,c)))]
def window3(x,z,w,h,cur='#ffb9cb',sky_=True):
    if sky_:
        box((x,-.034,z),(w,.02,h),mat('#a9e0fa',.6,emit='#a5defa',power=.62),.002);[egg((x+a*w,-.045,z+b*h),(r,.022,r),m('#ffffff'),n=20) for a,b,r in((-.20,.08,.075),(-.12,.11,.095),(-.04,.07,.07),(.18,-.12,.06),(.25,-.10,.08))];egg((x+.25*w,-.044,z+.24*h),(.085,.012,.085),glow('#ffe07a',1.1),n=26)
    for s in(-1,1):box((x+s*w/2,-.06,z),(.075,.12,h+.075),m('#fffaf2'),.022);box((x,-.0605,z+s*h/2),(w+.10,.12,.075),m('#fffaf2'),.022)
    box((x,-.07,z),(.035,.06,h),m('#fffaf2'),.01);box((x,-.0705,z),(w,.06,.035),m('#fffaf2'),.01);box((x,-.105,z-h/2-.062),(w+.26,.25,.05),m('#fffaf2'),.018);cyl((x,-.13,z+h/2+.14),.022,w+.60,m('#e3a873'),n=18,rot=(0,math.pi/2,0));[ball((x+s*(w/2+.32),-.13,z+h/2+.14),.042,m('#e3a873'),n=18) for s in(-1,1)]
    for s in(-1,1):[egg((x+s*(w/2+.17-.055*j),-.135-.018*(j%2),z+.02-.0*j+.05*j*.5),(.045,.040,(h/2+.12)*(1-.10*j)),m([cur,'#ffffff' if 0 else cur][j%2]),n=20) for j in range(5)]
def panels(w,z1,c,rail,c2=None,n=None):
    box((0,-.012,z1/2),(w+2,.05,z1),m(c2 or c),.004);n=n or int(w/.62)
    for i in range(n):box((-w/2+(i+.5)*w/n,-.045,z1*.47),(w/n*.80,.035,z1*.68),m(c),.030,4)
    box((0,-.055,z1),(w+2,.10,.075),m(rail),.025,4);box((0,-.05,.055),(w+2,.09,.11),m('#fffaf2'),.022)
def shell(w,up,down,wall,fl,mo,size=(.74,.74)):
    o=_st.paving((fl[0],fl[1],fl[0]),mo,size,down/.2419+1.2);o.data.vertices[2].co.y=o.data.vertices[3].co.y=0;box((0,.06,up/2),(w+3,.10,up+.4),m(wall,.92),.0)
def decal(w,z0,z1,n,cols,seed=1,kinds=('heart','star')):
    q=RG(seed)
    for i in range(n):x=-w/2+w*(i+.5)/n;z=mix(z0,z1,(i*.618+.1*q.random())%1);(heart3 if kinds[i%len(kinds)]=='heart' else star3)(x,-.0,z,.05+.018*q.random(),cols[i%len(cols)])
SZ=dict(L=(8.4,2.62,1.62),P=(4.3,5.2,3.6))
def room(name,fn):
    for o in 'LP':
        @toy(f'r_{name}{o}',*SZ[o],light=indoor,pitch=14.,catch=False)
        def _(o=o):fn(o,*SZ[o])
# ---- the examination room ----
def exam(o,w,up,down):
    P_=o=='P';shell(w,up,down,'#d2f5ea',('#ffdcc2','#ffd2b2'),'#eebd9a');panels(w,.62,'#fff8ec','#8fd6c4','#f7ead8')
    decal(w,.95,up-.2,26 if P_ else 24,('#ffc2d2','#fff3c0','#ffffff'),3)
    x,z=(-1.30,1.62) if P_ else(-1.95,.98);k=.80 if P_ else 1.;shelf3(x,z,1.15*k);shelf3(x,z+.50*k,1.15*k);jar3(x-.40*k,-.13,z+.02,('#fffdf8','#ffe9ef'),k);jar3(x-.16*k,-.13,z+.02,('#ff7f9a','#ffb13d','#7bc9a4','#8f7fe0'),k,'#ffd45e');bottle3(x+.09*k,-.13,z+.02,'#ff9fb5',.85*k);aid3(x+.36*k,-.12,z+.02,k);teddy3(x-.32*k,-.12,z+.50*k+.02,.95*k);bottle3(x+.0,-.13,z+.50*k+.02,'#ffc84f',.9*k);bottle3(x+.20*k,-.13,z+.50*k+.02,'#8fc9f0',.9*k);jar3(x+.42*k,-.13,z+.50*k+.02,('#8fd0f2','#c4e6fa'),.9*k,'#8fd0c4')
    X,Z=(-1.34,.98) if P_ else(-.86,1.42);frame3(X,Z,.56,.80,'#ffd45e','#fffdf6');heart3(X,-.09,Z+.22,.095,'#ff6f8f');[star3(X+s*.12,-.09,Z+.02,.075,'#ffb13d') for s in(-1,1)];[ball((X+(j-1)*.14,-.085,Z-.14),.040,m('#6fb0f0'),n=18) for j in range(3)];[box((X+(j-2)*.09,-.085,Z-.27),(.05,.03,.05),m('#7fd08a'),.012) for j in range(5)]
    # the giraffe that measures
    gx=1.62 if P_ else -3.05;[box((gx,-.05,.75+.16*j),(.20,.05,.165),m(['#ffd96a','#ffe48f'][j%2]),.02) for j in range(6)];face3(gx,-.06,1.83,.17,'dog');[(cyl((gx+s*.07,-.05,2.03),.012,.13,m('#c99a5a'),n=10),ball((gx+s*.07,-.05,2.10),.030,m('#a9714a'),n=12)) for s in(-1,1)];[ball((gx+(.05 if j%2 else -.05),-.085,.72+.17*j),.030,m('#e8a94f'),n=12) for j in range(6)]
    if P_:face3(.10,-.05,1.95,.20,'rab');face3(.72,-.05,2.05,.20,'panda');face3(1.36,-.05,2.6,.18,'frog');cloudlamp(-.72,3.05,up+.1);cloudlamp(1.0,3.3,up+.1,.9);plant3(1.72,-1.6,1.15);blocks3(1.55,-4.2,1.1);rug3(.23,-5.0,1.62,'#a9e0d2','#fff6ea')
    else:face3(.10,-.05,1.36,.20,'rab');face3(.72,-.05,1.60,.20,'panda');cloudlamp(-1.35,2.06,up+.1);cloudlamp(.42,2.12,up+.1,.9);plant3(2.62,-1.3,1.15);blocks3(2.25,-3.4,1.15);rug3(.26,-4.9,1.75,'#a9e0d2','#fff6ea');plant3(-3.6,-1.4,1.2,'#ffd45e');plant3(3.6,-1.4,1.2,'#ffb9cb')
room('exam',exam)
# ---- the dentist ----
def tooth3(x,y,z,k,c='#ffffff'):
    M=mat(c,.28,coat=.5);egg((x,y,z+.05*k),(.52*k,.30*k,.42*k),M,n=44);[egg((x+s*.24*k,y,z+.20*k),(.30*k,.27*k,.30*k),M,n=32) for s in(-1,1)];[egg((x+s*.24*k,y,z-.34*k),(.17*k,.18*k,.34*k),M,(0,-s*.14,0),26) for s in(-1,1)];[(egg((x+s*.17*k,y-.29*k,z+.10*k),(.045*k,.03*k,.062*k),mat('#4a3a40',.2,coat=.6),n=16),egg((x+s*.33*k,y-.26*k,z-.02*k),(.065*k,.025*k,.042*k),m('#ff9fb0'),n=16)) for s in(-1,1)];tube([(x+t*.12*k,y-.31*k,z-.01*k-.055*k*(1-t*t)) for t in(-1,-.6,-.2,.2,.6,1)],.015*k,m('#c95f6f'))
def dent(o,w,up,down):
    P_=o=='P';shell(w,up,down,'#b9dff5',('#dff3ea','#d0ebe0'),'#a9d3c4');n=int(w/.42);Q=int((up-.6)/.42)
    [box((-w/2+(i+.5)*w/n,.0,.66+.42*(j+.5)),(w/n-.035,.045,.385),mat(['#d6eefb','#cbe8f8','#e0f3fd'][(i*3+j*5)%3],.35,coat=.35),.035,4) for i in range(n) for j in range(Q)];panels(w,.62,'#ffffff','#7cc3e8','#e9f3f9')
    x,z=(-1.22,1.62) if P_ else(-1.95,1.28);k=.62 if P_ else .74;frame3(x,z,1.55*k,1.72*k,'#ffd45e','#fff6e0');tooth3(x,-.12,z+.04*k,.88*k);[star3(x+a*k,-.10,z+b*k,.085*k,'#ffb93d') for a,b in((-.55,.60),(.56,.55),(.55,-.55),(-.56,-.58))]
    x,z=(1.22,1.10) if P_ else(2.05,.88);shelf3(x,z,1.05);[(lathe((x+(j-1)*.32,-.13,z+.02),[(.085,0),(.10,.01),(.115,.20),(.095,.20),(.085,.04),(0,.03)],m(c),n=32),heart3(x+(j-1)*.32,-.235,z+.12,.035,'#fffaf4'),tube([(x+(j-1)*.32+.02,-.12,z+.06),(x+(j-1)*.32+.06,-.12,z+.36)],.018,m(['#ff8fab','#ffd45e','#8fc9f0'][j])),box((x+(j-1)*.32+.065,-.15,z+.40),(.045,.07,.10),m('#ffffff'),.014)) for j,c in enumerate(('#ffd45e','#ff9fbc','#7fbdf0'))]
    if P_:cloudlamp(1.1,3.3,up+.1,.9);face3(.95,-.06,2.2,.20,'cat');face3(-1.35,-.06,2.85,.18,'chick');plant3(1.72,-1.5,1.1,'#ffd9e4');rug3(.23,-5.0,1.62,'#ffffff','#b9e0f7')
    else:cloudlamp(-.70,2.08,up+.1);face3(-.62,-.06,1.30,.20,'cat');face3(1.05,-.06,1.75,.19,'chick');plant3(2.75,-1.3,1.15,'#ffd9e4');rug3(.26,-4.9,1.75,'#ffffff','#b9e0f7');plant3(-3.5,-1.4,1.2,'#ffd45e');blocks3(3.4,-2.2,1.2)
room('dent',dent)
# ---- the pharmacy: a wall of drawers and bottles ----
def pharm(o,w,up,down):
    P_=o=='P';shell(w,up,down,'#ffe9c4',('#f3cfa4','#eac295'),'#d3a578');box((0,-.02,.055),(w+2,.09,.11),m('#fffaf2'),.022)
    rows,n=(6,6) if P_ else(4,14);W2=4.0 if P_ else 8.6;z0=.30;dz=.60;H_=rows*dz+.12;box((0,-.06,z0+H_/2-.04),(W2+.12,.16,H_+.12),m('#d99f6e'),.03)
    C=['#ffd15e','#ff9fbc','#8fc9f0','#a9dba0','#c9b0f5']
    for r in range(rows):
        z=z0+r*dz;box((0,-.17,z+dz/2),(W2,.02,dz*.90),m('#fbe0bd'),.01);box((0,-.26,z+.015),(W2+.10,.36,.05),m('#e3ab78'),.016)
        for i in range(n):
            x=-W2/2+(i+.5)*W2/n;v=(i*3+r*2)%6;Z=z+.04
            if v in(0,3):bottle3(x,-.28,Z,C[(i+r)%5],1.28)
            elif v==1:jar3(x,-.28,Z,(C[i%5],C[(i+2)%5],'#fffaf2'),1.35,C[(i+1)%5])
            elif v==2:aid3(x,-.28,Z,1.15,['#fffaf4','#ffe3ea','#e3f2fb'][(i+r)%3])
            elif v==4:[bottle3(x+(j-.5)*.20,-.28,Z,C[(i+j*2)%5],.85) for j in range(2)]
            else:teddy3(x,-.27,Z,.98,*(('#c9946a','#f7dcb8') if (i+r)%2 else('#fff3ea','#ffc4d4')))
    for i in range(n+1):box((-W2/2+i*W2/n,-.22,z0+H_/2-.05),(.035,.28,H_-.06),m('#e3ab78'),.01)
    if P_:cloudlamp(-1.0,4.4,up+.1);cloudlamp(1.0,4.5,up+.1);plant3(1.75,-1.5,1.1,'#ffd9e4');rug3(.23,-5.0,1.62,'#ffc99a','#fff3df')
    else:rug3(.26,-4.9,1.75,'#ffc99a','#fff3df');plant3(2.75,-1.3,1.15,'#ffd9e4');plant3(-3.5,-1.4,1.2,'#8fd0c4')
room('pharm',pharm)
# ---- the ward ----
def ward(o,w,up,down):
    P_=o=='P';shell(w,up,down,'#dccff7',('#f3cfb9','#ecc3aa'),'#d6a58c');panels(w,.62,'#fbf6ff','#b9a0ea','#eee4fb');decal(w,.95,up-.2,30 if P_ else 26,('#ffffff','#ffd9e6','#fff0b8'),5,('star','star','heart'))
    if P_:face3(-1.35,-.06,1.70,.22,'bear');face3(-.70,-.06,2.05,.19,'rab');cloudlamp(-1.0,3.2,up+.1);rug3(.23,-5.0,1.7,'#c9b4f4','#fbf6ff');blocks3(1.65,-3.4,1.1)
    else:face3(-2.05,-.06,1.34,.24,'bear');face3(-1.42,-.06,1.62,.20,'rab');face3(-.80,-.06,1.30,.20,'cat');cloudlamp(-1.9,2.10,up+.1);cloudlamp(.35,2.14,up+.1,.9);rug3(.26,-4.9,1.9,'#c9b4f4','#fbf6ff');blocks3(2.4,-3.6,1.2);plant3(-3.5,-1.4,1.2,'#ffd45e')
    shelf3(-1.30 if P_ else -3.1,1.05,.8);teddy3(-1.42 if P_ else -3.22,-.12,1.07,.9,'#ffd9e4','#ffffff');jar3(-1.12 if P_ else -2.92,-.12,1.07,('#ffd45e','#ff9fbc','#8fc9f0'),.9)
room('ward',ward)
# ---- the reception: floor at .8 of the height (lying), .7 (standing) ----
SZ2=dict(L=(8.4,3.25,.95),P=(4.3,6.3,2.7))
for o in 'LP':
    @toy(f'r_recep{o}',*SZ2[o],light=indoor,pitch=14.,catch=False)
    def _(o=o):
        w,up,down=SZ2[o];P_=o=='P';shell(w,up,down,'#ffe0c4',('#cdeadb','#bfe2d0'),'#9fcdb8');n=int(w/.42)
        [box((-w/2+(i+.5)*w/n,.0,up/2+.3),(w/n*.5,.045,up),m('#fff0de'),.01) for i in range(n)];panels(w,.72,'#fffaf2','#ff9f94','#ffeadb')
        if P_:window3(-1.05,2.35,.92,.92);face3(.95,-.05,2.55,.22,'bear');face3(1.52,-.05,2.30,.18,'chick');face3(.42,-.05,2.25,.18,'frog');plant3(1.72,-1.0,1.2,'#ffd45e');[bench_c(x,-.55) for x in()];rug3(-.75,-6.6,1.25,'#ffc4d0','#fff6ea')
        else:
            window3(-2.05,1.80,1.15,1.0);face3(-.62,-.05,2.30,.19,'chick');face3(1.55,-.05,2.42,.21,'bear');face3(2.15,-.05,2.10,.19,'rab');face3(2.62,-.05,2.55,.17,'frog');plant3(-2.72,-.45,1.35,'#ffd45e');rug3(-1.62,-2.7,1.15,'#ffc4d0','#fff6ea');window3(-3.75,1.8,.9,1.0);window3(3.6,1.8,.9,1.0)
            for j in range(3):x=-1.62+(j-1)*.62;c=['#ff9fb0','#ffd45e','#8fc9f0'][j];box((x,-.42,.36),(.52,.42,.10),m(c),.045,5);box((x,-.23,.66),(.52,.09,.52),m(c),.045,5);[cyl((x+a,-.42+b,.16),.022,.32,m('#fffaf2'),n=12) for a in(-.20,.20) for b in(-.15,.15)]
# ---- furniture. a unit of the game is 5 mm; origin on the floor ----
@toy('b_exam',1.75,.62,.20,light=indoor,pitch=12.,feet=-.32)
def _():
    M=m('#fffaf2');h=.335
    for sx in(-1,1):
        for sy in(-1,1):cyl((sx*.50,sy*.26,(h-.10)/2),.034,h-.10,M,n=20)
    box((0,0,.13),(.98,.46,.15),m('#ffc4d0'),.035,5);heart3(0,-.245,.125,.062,'#ffffff');box((0,0,h-.075),(1.30,.68,.11),m('#7fd0bc'),.05,6);box((0,0,h-.012),(1.22,.62,.05),m('#fffdf8'),.024,5);box((-.44,.06,h+.045),(.30,.44,.09),m('#ffffff'),.042,6)
@toy('b_dent',1.62,1.62,.20,light=indoor,pitch=12.,feet=-.30)
def _():
    B=mat('#7cc3e8',.42,coat=.25);L=mat('#b5e0f7',.42,coat=.25);h=.335;cyl((0,0,.045),.38,.08,m('#dfe9ee'),n=52,b=.03);cyl((0,0,.17),.075,.24,m('#eef4f7'),n=30)
    box((0,.22,h+.44),(.66,.15,1.02),B,.072,8,(-.10,0,0));box((0,.135,h+.44),(.50,.06,.80),L,.05,6,(-.10,0,0));box((0,.12,h+.93),(.40,.10,.17),mat('#ffffff',.45,coat=.2),.05,6,(-.10,0,0));box((0,-.03,h-.045),(1.10,.56,.155),B,.07,7);box((0,-.04,h+.02),(.96,.48,.06),L,.03,5)
    for s in(-1,1):box((s*.50,.0,h+.20),(.13,.44,.075),B,.035,6);cyl((s*.50,.02,h+.09),.030,.18,m('#dfe9ee'),n=16)
@toy('b_pharm',1.80,.66,.20,light=indoor,pitch=12.,feet=-.34)
def _():
    h=.335;box((0,0,(h-.05)/2),(1.28,.62,h-.05),m('#f3bd88'),.035,5);[(box((-.42+.42*i,-.315,.155),(.36,.03,.20),m('#ffe0b8'),.022,4),heart3(-.42+.42*i,-.345,.155,.034,'#ff9fb0')) for i in range(3)];box((0,-.01,h-.03),(1.42,.74,.08),m('#d99a6a'),.036,6);box((0,-.01,h+.012),(1.36,.69,.02),m('#e8b283'),.009)
@toy('b_ward',1.72,1.62,.20,light=indoor,pitch=12.,feet=-.36)
def _():
    h=.335;W_=m('#e3a873');L=m('#fbdcb4')
    for s in(-1,1):cyl((s*.58,-.28,.20),.050,.40,W_,n=22,b=.02);ball((s*.58,-.28,.42),.058,W_,n=20);cyl((s*.58,.34,.55),.050,1.10,W_,n=22,b=.02);ball((s*.58,.34,1.12),.062,W_,n=20)
    arch_=lathe;box((0,.34,h+.30),(1.12,.09,.72),W_,.04,5);cyl((0,.342,h+.64),.42,.082,W_,n=60,rot=(math.pi/2,0,0),b=.02);box((0,.285,h+.30),(.96,.03,.58),L,.03,4);cyl((0,.288,h+.62),.33,.03,L,n=56,rot=(math.pi/2,0,0),b=.01);heart3(0,.26,h+.66,.085,'#ff9fb5');box((0,0,.16),(1.12,.66,.14),W_,.03,5);box((0,-.01,h-.055),(1.14,.70,.17),m('#fffdf8'),.075,8)
    egg((0,.14,h+.20),(.44,.13,.22),m('#ffffff'),n=44);[egg((s*.30,.10,h+.16),(.16,.11,.17),m('#ffffff'),n=28) for s in(-1,1)]
@toy('wframe',1.62,.72,.66,light=indoor,pitch=0.,catch=False)
def _():window3(0,0,.86,.72,'#ffb3c8',False)
@toy('nstand',.62,.44,.16,light=indoor,pitch=12.,feet=-.19)
def _():
    h=.335;box((0,0,(h-.03)/2),(.38,.36,h-.03),m('#f7c792'),.03,5);[(box((0,-.185,.085+.13*j),(.30,.025,.105),m('#ffe3c0'),.016,4),ball((0,-.205,.085+.13*j),.018,m('#d99a6a'),n=14)) for j in range(2)];box((0,0,h-.02),(.46,.42,.05),m('#e3a873'),.022,5)
@toy('sink',.56,.72,.14,light=indoor,pitch=12.,feet=-.14)
def _():
    cyl((0,0,.03),.13,.05,m('#dfe9ee'),n=36,b=.02);cyl((0,0,.22),.040,.40,m('#eef4f7'),n=22);lathe((0,0,.36),[(.04,0),(.13,.05),(.185,.14),(.195,.16),(.165,.155),(.10,.09),(0,.075)],mat('#ffffff',.3,coat=.4),n=48);cyl((0,0,.475),.155,.02,mat('#a5e0f5',.12,coat=.7),n=44,b=0);tube([(.12,.06,.50),(.13,.06,.60),(.06,.03,.625),(.02,.0,.58)],.016,mat('#c9d6de',.25,metal=.5))
@toy('dlamp',.72,.20,.26,light=indoor,pitch=0.,catch=False)
def _():
    lathe((0,0,0),[(.20,-.05),(.21,-.03),(.16,.07),(.07,.13),(0,.14)],mat('#8fd0f2',.35,coat=.4),n=48,rot=(0,.42,0));cyl((.018,0,-.045),.175,.02,mat('#fffbe0',.4,emit='#fff2c0',power=1.4),n=44,rot=(0,.42,0));ball((-.06,0,.12),.035,m('#dfe9ee'),n=18)
def deskfront(w,h,n):
    box((0,0,(h-.06)/2),(w-.10,.60,h-.06),m('#ffc99a'),.05,6);[box((-(w-.3)/2+(i+.5)*(w-.3)/n,-.30,(h-.08)*.47),((w-.3)/n*.86,.035,(h-.10)*.80),m(['#ffd8b0','#ffd2a6'][i%2]),.03,4) for i in range(n)];box((0,-.02,h-.02),(w,.74,.10),m('#fffaf2'),.045,7);box((0,-.31,.06),(w-.08,.06,.12),m('#f0a878'),.02)
@toy('deskL',3.75,2.00,.10,light=indoor,pitch=12.,feet=-.31)
def _():deskfront(3.45,1.62,8)
@toy('deskP',4.6,1.95,.10,light=indoor,pitch=12.,feet=-.31)
def _():deskfront(4.4,1.56,9)
@toy('board',1.30,.36,.36,light=indoor,pitch=0.,catch=False)
def _():box((0,0,0),(1.10,.16,.48),mat('#6a5a86',.4,coat=.3),.10,8);box((0,-.075,0),(.98,.05,.36),mat('#443a5e',.25,coat=.5),.07,6);[ball((s*.35,.0,.24),.03,m('#ffd45e'),n=16) for s in(-1,1)]
