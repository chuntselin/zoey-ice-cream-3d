# the castle: hall, dressing room, ballroom, three stages, the big crown, the mirror
GOLD=lambda:mat('#ffcf5a',.30,coat=.45,metal=.30)
def rosearch(x,y,w,h,z=0,cols=('#ff7f9f','#ffb0c4','#ffffff')):
    arch(x,y,w,h,.07,'#ffffff',.14);R=w/2+.035
    for j in range(17):
        a=math.pi*j/16;X,Z=x+R*math.cos(a),h+R*math.sin(a);egg((X,y-.06,Z),(.085,.07,.085),m(cols[j%len(cols)]),n=18);egg((X+.05*math.cos(a+1),y-.03,Z+.05*math.sin(a+1)),(.07,.04,.045),m(['#7cc970','#93d885'][j%2]),(0,a,0),14)
    for s in(-1,1):
        for k in range(5):egg((x+s*R+.02*math.sin(k*2),y-.06,.10+k*(h-.05)/5),(.06,.05,.06),m(cols[(k+s)%len(cols)] if k%2 else '#8bd07c'),n=16)
@toy('st_garden',2.72,2.62,.34)
def _():
    z=podium(1.,'#a9e8c0','#7fd0a0','#b5e69a')
    def f():
        rosearch(0,.42,.96,.82);[box((x,.50,.17),(.055,.035,.34),m('#ffffff'),.014) for x in[-.88+.12*i for i in range(4)]+[.52+.12*i for i in range(4)]];[box((s*.70,.51,z_),(.44,.025,.045),m('#ffffff'),.01) for s in(-1,1) for z_ in(.10,.24)]
        tree(-.66,.66,1.35,('#ffc0d6','#ffd3e2'),2);tree(.72,.66,1.2,('#94d880','#aee49a'),3,'#ff8a9a')
        for i in range(9):X=-.80+.20*i;[flower(X+.05*k,-.60-.20*(1-abs(X))-.05*k,['#ff8fab','#ffd34d','#ffffff','#c4a5f7'][(i+k)%4],.10,1.25) for k in range(2)]
        for s in(-1,1):bush(s*.80,-.12,.16,('#8bd07c','#a3de8e'),['#ff9fbc','#ffffff'],3+s);mush(s*.56,-.52,.12,'#ff7f7a' if s<0 else '#ffb35c')
    on(z,f)
@toy('st_closet',2.72,2.62,.34)
def _():
    z=podium(1.,'#ffc4d9','#ff9fc0','#ffe9f0')
    def f():
        for i,(X,Y,r,c) in enumerate(((-.58,.40,.42,'#ff9fc0'),(0,.52,0,'#fff3f7'),(.58,.40,-.42,'#ff9fc0'))):
            box((X,Y,.68),(.60,.06,1.30),m(c),.03,5,(0,0,r));cyl((X,Y+.004,1.32),.298,.055,m(c),n=52,rot=(math.pi/2,0,r),b=.02);C,S2=math.cos(r),math.sin(r);n_=(S2*.035,-C*.035);box((X+n_[0],Y+n_[1],.66),(.46,.03,1.06),m('#ffffff' if i!=1 else '#ffd9e6'),.025,4,(0,0,r));cyl((X+n_[0]*.9,Y+n_[1]*.9,1.19),.229,.03,m('#ffffff' if i!=1 else '#ffd9e6'),n=48,rot=(math.pi/2,0,r),b=.008);heart3(X+n_[0]*1.9,Y+n_[1]*1.9,1.36,.075,'#ff7fa5')
        G=GOLD();[(cyl((s*.62,.10,.70),.026,1.40,G,n=20),ball((s*.62,.10,1.42),.045,G,n=20),box((s*.62,.10,.03),(.07,.34,.05),G,.02)) for s in(-1,1)];cyl((0,.10,1.32),.022,1.26,G,n=18,rot=(0,math.pi/2,0))
        rug3(0,-.15,.62,'#ffb3cc','#fff6fa');gift(-.66,-.32,1.05,'#c9a5f7','#fff3c0');gift(.68,-.30,.95,'#8fd3ea','#ffffff');star3(-.40,-.70,.06,.07,'#ffd34d');heart3(.42,-.70,.05,.06,'#ff7fa5')
    on(z,f)
@toy('st_ball',2.72,2.62,.34)
def _():
    z=podium(1.,'#a58af0','#8a6fe0','#6f58b8',bulbs='#fff0b0')
    def f():
        o=cyl((0,0,.004),.90,.02,m('#f7dcef',.35),n=90,b=0);[box((-.63+.21*i,-.63+.21*j,.012),(.205,.205,.012),mat(['#ffeaf6','#d9a5e6'][(i+j)%2],.28,coat=.4),.004,2) for i in range(7) for j in range(7) if math.hypot(-.63+.21*i,-.63+.21*j)<.80]
        R=.92;o=cyl((0,.60,.62),R,.06,m('#4d3f9e'),n=80,rot=(math.pi/2,0,0),b=.01);box((0,.606,.30),(R*2-.01,.05,.60),m('#4d3f9e'),.0);tube([(R*math.cos(a),.55,.62+R*math.sin(a)) for a in[math.pi*j/30 for j in range(31)]],.050,GOLD());[box((s*R,.56,.31),(.11,.11,.62),GOLD(),.03) for s in(-1,1)]
        q=RG(7);[star3(X,.555,Z,r_,'#ffe89a') for X,Z,r_ in((-.55,1.05,.07),(.10,1.32,.06),(.55,1.0,.05),(-.15,.95,.05),(.35,1.22,.045),(-.38,1.28,.045),(.72,.72,.055),(-.74,.70,.05))];egg((.42,.555,1.02-.0),(.13,.03,.13),glow('#fff0b8',1.),n=30)
        for s in(-1,1):[egg((s*(.80-.055*j),.47-.02*(j%2),.66),(.055,.05,.62-.05*j),m(['#ff8fb4','#ff9fc0'][j%2]),n=24) for j in range(4)];ball((s*.70,.40,.62),.05,GOLD(),n=20)
        for j in range(5):egg((-.60+.30*j,.44,1.36-.10*abs(j-2)*.6),(.19,.05,.11),m(['#ff8fb4','#ff9fc0'][j%2]),n=26)
        cyl((0,.05,1.95),.006,.50,m('#fffaf2'),n=8,b=0);b=ball((0,.05,1.62),.17,mat('#e6dcff',.10,metal=.75,coat=.6),n=26);b.data.polygons.foreach_set('use_smooth',[False]*len(b.data.polygons));[ball((.17*math.cos(a)*1.25,-.05,1.62+.17*math.sin(a)*1.25),.016,glow('#ffffff',5.),n=8) for a in(.6,1.9,3.4,5.1)]
    on(z,f)
# ---- the crown: empty settings, the game puts the stones in. a unit of the game is a centimetre ----
CTIP=((-108,-66),(-56,-92),(0,-112),(56,-92),(108,-66))
@toy('crown',2.7,1.36,.52,pitch=9.,catch=False,feet=0.,light=lambda:(sky(((-1,'#ffcf9a'),(-.1,'#ffe9c0'),(.1,'#fff6e4'),(1,'#dfe4ff')),.95),sun((.42,.70,-.60),2.2,'#fff0d0',10)))
def _():
    G=mat('#ffc53a',.26,coat=.5,metal=.42);D2=mat('#e79a24',.35,coat=.3,metal=.35);HOLE=m('#a8621f');t=math.radians(9);st_,ct=math.sin(t),math.cos(t);R=1.05
    zt=lambda px,py,r=R:(lambda c:(-py/100+r*c*st_)/ct)(math.sqrt(max(0,1-(px/100/r)**2)) if abs(px/100)<r else 0)
    n=120;A=[TAU*i/n for i in range(n)]
    T=[math.asin(max(-1,min(1,x/108))) for x,_ in CTIP];TZ=[zt(x,y,1.08)-.10 for x,y in CTIP]
    def top(a):
        """height of the edge at angle a (0 = front)"""
        a=(a+math.pi)%TAU-math.pi
        if abs(a)>math.pi/2:k=(abs(a)-math.pi/2)/(math.pi/2)*3;u=abs((k%1)-.5)*2;return .20+.36*u**1.3
        i=max(0,min(3,sum(a>=q for q in T)-1));u=(a-T[i])/(T[i+1]-T[i]);v=.17
        w=abs(u*2-1)**1.25;return v+((TZ[i] if u<.5 else TZ[i+1])-v)*w
    v=[];f=[];lv=10
    for i,a in enumerate(A):
        h=top(a);X,Y=math.sin(a),-math.cos(a)
        for j in range(lv+1):s=j/lv;r=R*(1.-.0*s+.03*max(0,h*s));v.append((X*r,Y*r,-.27+(h+.27)*s))
    for i in range(n):
        b=((i+1)%n)*(lv+1);a=i*(lv+1);f+=[(a+j,b+j,b+j+1,a+j+1) for j in range(lv)]
    o=link('cr',mesh(v,f),G);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.075;q.offset=0;bev(o,.02,3,60)
    for zz,r_,rr in((-.27,R+.02,.052),(-.035,R+.022,.026)):tube([((r_)*math.cos(a),(r_)*math.sin(a),zz) for a in[TAU*k/60 for k in range(60)]],rr,D2,cyc=True)
    def setting(px,py,r,rad):
        c=math.sqrt(max(0,1-min(1,abs(px/100)/rad)**2));y=-rad*c;z=zt(px,py,rad);d=Vector((px/100,y,0)).normalized();tq=Vector((d.x,d.y,.05)).to_track_quat('Z','Y').to_euler();p=Vector((px/100,y,z))+d*.03
        k=r/100;o=cyl(p,k*1.30,.05,G,n=30,b=.016);o.rotation_euler=tq;o=cyl(p+d*.012,k*1.02,.05,HOLE,n=28,b=.006);o.rotation_euler=tq
    for i in range(9):u=(i-4)/4;setting(u*96,4+12*(1-u*u),8.5,R+.02)
    for i in range(6):u=(i-2.5)/2.5;setting(u*82,-26+10*(1-u*u),9.5,R+.02)
    for (px,py) in CTIP:
        c=math.sqrt(max(0,1-min(1,abs(px)/108)**2));y=-1.08*c;z=zt(px,py,1.08);ball((px/100,y+.05,z),.155,G,n=30);o=cyl((px/100,y-.085,z+.012),.128,.05,HOLE,n=30,rot=(math.pi/2,0,0),b=.008)
    for k in(-120,-160,160,120):a=math.radians(k);ball((1.08*math.sin(a),-1.08*math.cos(a),top(a)+.06),.08,G,n=20)
# ---- hall ----
def pillar2(x,y,h,r=.14,c='#fff3f6'):
    lathe((x,y,0),[(r*1.55,0),(r*1.55,.07),(r*1.2,.12),(r*1.02,.20),(r*.95,h-.24),(r*1.1,h-.19),(r*1.1,h-.15)],m(c),n=40);G=GOLD();cyl((x,y,.16),r*1.22,.045,G,n=40);cyl((x,y,h-.17),r*1.25,.05,G,n=40);lathe((x,y,h-.15),[(r*1.1,0),(r*1.7,.12),(r*1.75,.15),(0,.15)],m(c),n=40)
def wallholes(w,h,xs,hw,hs,c,y=0.,t=.12,trim=True,z0=0.,sill=None):
    """a wall with round-topped openings; behind them the picture stays empty"""
    a=box((0,y,h/2),(w,t,h),m(c,.9),.0);a.data.polygons.foreach_set('use_smooth',[False]*len(a.data.polygons));K=[]
    for x in xs:
        for o in(box((x,y,z0+hs/2-.05),(hw,1.,hs+.1),m(c),.0),cyl((x,y,z0+hs),hw/2,1.,m(c),n=56,rot=(math.pi/2,0,0),b=.0)):
            q=a.modifiers.new('b','BOOLEAN');q.operation='DIFFERENCE';q.object=o;q.solver='EXACT';o.hide_render=True
        if trim:G=GOLD();tube([(x-hw/2,y-t/2-.01,z0)]+[(x-hw/2,y-t/2-.01,z0+hs*k) for k in(.34,.67)]+[(x-hw/2*math.cos(q),y-t/2-.01,z0+hs+hw/2*math.sin(q)) for q in[math.pi*k/18 for k in range(19)]]+[(x+hw/2,y-t/2-.01,z0+hs*k) for k in(.67,.34)]+[(x+hw/2,y-t/2-.01,z0)],.030,G)
def chand(x,z,top,k=1.):
    G=GOLD();tube([(x,-.6,z+.2*k),(x,-.6,top)],.010,G);tube([(x+.30*k*math.cos(a),-.6+.30*k*math.sin(a),z) for a in[TAU*j/30 for j in range(30)]],.022*k,G,cyc=True);[tube([(x,-.6,z+.22*k),(x+.30*k*math.cos(a),-.6+.30*k*math.sin(a),z)],.010*k,G) for a in[TAU*j/6 for j in range(6)]];ball((x,-.6,z+.22*k),.045*k,G,n=20)
    for j in range(8):a=TAU*(j+.5)/8;X,Y=x+.30*k*math.cos(a),-.6+.30*k*math.sin(a);cyl((X,Y,z+.05*k),.018*k,.09*k,m('#fffaf2'),n=12);egg((X,Y,z+.125*k),(.026*k,.026*k,.045*k),glow('#ffd98a',5.),n=14)
    [ball((x+.16*k*math.cos(a),-.6+.16*k*math.sin(a),z-.10*k),.022*k,mat('#f3e6ff',.1,coat=.8),n=12) for a in[TAU*j/7 for j in range(7)]]
def checker(w,down,c1,c2,s=.62,gl=.30):
    d=down/.2419+2;o=link('ck',mesh([(-w/2-2,-d,0),(w/2+2,-d,0),(w/2+2,0,0),(-w/2-2,0,0)],[(0,1,2,3)]),None,smooth=False);k=bpy.data.materials.new('ck');k.use_nodes=True;n=k.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=gl;b.inputs['Coat Weight'].default_value=.35;t=n.nodes.new('ShaderNodeTexCoord');c=n.nodes.new('ShaderNodeTexChecker');c.inputs['Scale'].default_value=1/s;c.inputs['Color1'].default_value=hx(c1);c.inputs['Color2'].default_value=hx(c2);mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Location'].default_value=(s*.5,.01,.013);n.links.new(t.outputs['Object'],mp.inputs[0]);n.links.new(mp.outputs[0],c.inputs['Vector']);n.links.new(c.outputs[0],b.inputs['Base Color']);o.data.materials.append(k)
    G=m('#ffffff' if c1!='#ffe6ee' else '#fff0f6');[box((x,-d/2,.001),(.012,d,.004),G,.0) for x in[(i-int(w/s/2)-1.5)*s for i in range(int(w/s)+4)]] if 0 else None
SH=dict(L=(8.4,2.62,1.66),P=(4.3,3.4,3.5))
for o in 'LP':
    @toy(f'r_hall{o}',*SH[o],light=indoor,pitch=14.,catch=False)
    def _(o=o):
        w,up,down=SH[o];P_=o=='P';n=7 if not P_ else 3;st=w/(n+.0) if not P_ else 1.30;xs=[(i-(n-1)/2)*st for i in range(n)];wallholes(w+3,up+.5,xs,.66,1.22,'#ffd3e2',z0=.42)
        for x in xs:window_=[tube([(x+d,-.02,.42),(x+d,-.02,1.62)],.014,m('#fffaf4')) for d in(-.11,.11)];[tube([(x-.32,-.02,z),(x+.32,-.02,z)],.014,m('#fffaf4')) for z in(.80,1.20)];box((x,-.13,.40),(.86,.20,.06),m('#fffaf4'),.02)
        for i in range(n+1):x=(i-n/2)*st;pillar2(x,-.24,up+.2 if not P_ else 2.55);[heart3(x,-.42,1.45 if not P_ else 1.5,.07,'#ff8fb0')] if 0 else None
        for x in[(i-(n-1)/2)*st for i in range(n)]:[egg((x-st/2+st*(j+.5)/9,-.30,(1.98 if not P_ else 2.12)-.20*math.sin(math.pi*(j+.5)/9)),(st/13,.05,.055),m(['#ffffff','#ffb3cc'][j%2]),n=16) for j in range(9)]
        if P_:box((0,-.02,2.95),(w+3,.10,.16),GOLD(),.03)
        for i in range(int(w/.7)+2):x=(i-int(w/.7)/2)*.7;box((x,-.07,.20),(.56,.04,.24),m('#fff0f5'),.02,4)
        box((0,-.08,.36),(w+3,.10,.05),GOLD(),.015);box((0,-.08,.04),(w+3,.10,.10),m('#fffaf4'),.02);checker(w,down,'#fff3f6','#f7c9dc')
        cw=.78 if not P_ else .62;box((0,-9.,.004),(cw*2,17.6,.03),m('#ff7f9f',.95),.01);[box((s*(cw-.09),-9.,.012),(.07,17.6,.03),GOLD(),.008) for s in(-1,1)]
        if not P_:[chand(x,2.02,up+.4,.9) for x in(-2.4,2.4)];[planter(x,-.75,1.5,('#ff8fab','#ffffff','#ffd166'),i,'#fff3df') for i,x in enumerate((-3.3,3.3))]
        else:[chand(x,2.62,up+.4,.8) for x in(-1.05,1.05)]
# ---- dressing room ----
SB=dict(L=(8.4,3.4,.95),P=(4.3,4.4,2.7))
for o in 'LP':
    @toy(f'r_boud{o}',*SB[o],light=indoor,pitch=14.,catch=False)
    def _(o=o):
        w,up,down=SB[o];P_=o=='P';shell(w,up,down,'#ffd0de',('#f3c9a5','#eabf98'),'#d3a27c',(1.3,.36));n=int(w/.42);[box((-w/2+(i+.5)*w/n,.0,up/2+.3),(w/n*.5,.045,up),m('#ffdfe9'),.01) for i in range(n)];panels(w,.66,'#fff8fb','#ffb3cc','#ffe9f1');decal(w,1.0,up-.35,22 if P_ else 26,('#ffffff','#fff0b8','#ffb3cc'),4,('heart','star'))
        x0=-1.35 if P_ else -3.35;window3(x0 if not P_ else 1.38,2.2 if P_ else 1.9,.86,1.0,'#e6a5d9')
        if not P_:window3(3.5,1.9,.86,1.0,'#e6a5d9');chand(-.55,2.72,up+.3,.8);plant3(-3.0,-.5,1.2,'#ffd45e')
        else:chand(-1.2,2.75,up+.3,.7);face3(-1.55,-.05,1.6,.16,'rab')
@toy('mirror',2.05,2.52,.12,light=indoor,pitch=6.,catch=False,feet=-.05)
def _():
    G=GOLD();a,b=.72,.985;Z=1.10+.04;P_=[(a*math.cos(t),0,Z+b*math.sin(t)) for t in[TAU*k/64 for k in range(64)]];tube(P_,.075,G,cyc=True);tube([(p[0]*.925,-.03,Z+(p[2]-Z)*.945) for p in P_],.024,m('#fff3e6'),cyc=True)
    for i in range(16):t=TAU*(i+.5)/16;ball((a*1.0*math.cos(t),-.07,Z+b*math.sin(t)),.042,m(['#fffdf6','#ff9fbc'][i%2],.35),n=18)
    o=cyl((0,.02,Z),1.,.02,mat('#dff1fc',.12,coat=.8,emit='#cfe9fb',power=.25),n=80,rot=(math.pi/2,0,0),b=0);o.scale=(a*.93,b*.945,1);heart3(0,-.07,Z+b+.10,.13,'#ff6f95');[tube([(s*.10,0,Z+b+.02),(s*.24,-.01,Z+b+.14),(s*.38,0,Z+b+.05),(s*.34,0,Z+b-.04)],.030,G) for s in(-1,1)]
    for s in(-1,1):tube([(s*.30,0,.18),(s*.48,-.04,.08),(s*.62,-.06,.03)],.045,G);ball((s*.64,-.06,.04),.055,G,n=20)
@toy('curt',1.25,3.60,.06,light=indoor,pitch=0.,catch=False)
def _():
    C=[m('#ef6f92'),m('#e85f86')];n=9
    for i in range(n):
        u=i/(n-1);x=-.60+1.16*u;v=[];K=26;prof=[]
        for k in range(K+1):
            z=3.58*(1-k/K);t=(3.58-z)/3.58;g0=x;g1=-.60+.36*u;pinch=math.exp(-((t-.50)/.13)**2) if t<.5 else math.exp(-((t-.50)/.34)**2);X=g0+(g1-g0)*pinch-(.12*u if t>.5 else 0);prof.append((X,-.05-.05*(i%2)-.10*pinch*(1-u),z))
        cu=tube(prof[::2],.082,C[i%2]);
    G=GOLD();tube([(-.62,-.24,1.76),(-.44,-.30,1.72),(-.22,-.26,1.80)],.040,G);ball((-.20,-.26,1.80),.055,G,n=20)
@toy('valan',2.0,.12,.42,light=indoor,pitch=0.,catch=False)
def _():
    for i in range(-3,4):
        x=i*.5;[tube([(x-.25+.03*0,-.04-.02*k,-.02-.055*k),(x-.13,-.10-.02*k,-.10-.075*k),(x,-.12-.02*k,-.13-.080*k),(x+.13,-.10-.02*k,-.10-.075*k),(x+.25,-.04-.02*k,-.02-.055*k)],.050,m(['#ef6f92','#f58aa8'][(i+k)%2])) for k in range(4)];ball((x+.25,-.16,-.02),.060,GOLD(),n=20)
    box((0,0,.04),(4.,.16,.12),m('#e85f86'),.03)
@toy('rug',2.1,.10,.36,light=indoor,pitch=14.,catch=False,feet=0.)
def _():
    for j,(q,k) in enumerate(((1.,'#d58fc4'),(.86,'#fff0f8'),(.72,'#e8aad6'))):cyl((0,-.0,.012+.008*j),.98*q,.024,m(k,.95),n=100,b=.010)
    [ball((.98*math.cos(a),.98*math.sin(a),.02),.030,m('#fff0f8'),n=12) for a in[TAU*j/40 for j in range(40)]]
# ---- ballroom, the sky shows through the arches ----
SG=dict(L=(8.4,2.75,1.75),P=(4.3,3.9,3.0))
for o in 'LP':
    @toy(f'r_ball{o}',*SG[o],light=lambda:(sky(((-1,'#c9a0d6'),(-.02,'#ffd9d0'),(.05,'#f3cfe6'),(1,'#b0a5ec')),.80),sun((.42,.70,-.62),1.7,'#ffe3c4',14),sun((-.7,.45,-.35),.30,'#c4b5ff',30)),pitch=14.,catch=False)
    def _(o=o):
        w,up,down=SG[o];P_=o=='P';st=1.40;n=7 if not P_ else 4;xs=[(i-(n-1)/2)*st for i in range(n)];h=1.36 if not P_ else 2.0;wallholes(w+3,up+.6,xs,.86,h,'#e6b5d3',z0=.10);[box((x,-.10,.07),(1.02,.22,.10),m('#fff3f6'),.03) for x in xs]
        for i in range(n+1):pillar2((i-n/2)*st,-.26,up-.10 if not P_ else 2.95,.13,'#fbe3ee')
        box((0,-.10,up-.06 if not P_ else 3.02),(w+3,.34,.12),GOLD(),.03)
        for x in xs:
            for s in(-1,1):[egg((x+s*(.50-.05*j),-.14-.02*(j%2),(h+.62)*.52+.1),(.045,.05,(h+.40)*.5-.09*j),m(['#c97fd0','#b86fc4'][j%2]),n=22) for j in range(3)]
        checker(w,down,'#ffe6ee','#d9a5cf',.70,.16);[chand(x,(2.18 if not P_ else 2.55),up+.4,1.05 if not P_ else .85) for x in((-2.8,0,2.8) if not P_ else(-1.05,1.05))]
# a cut stone in white; the game colours it
@toy('gem0',1.04,.42,.52,light=lambda:(sky(((-1,'#8f93a8'),(-.2,'#ffffff'),(.2,'#b9bfd6'),(1,'#ffffff')),1.0),sun((.45,.70,-.60),2.2,'#ffffff',6)),pitch=0.,catch=False)
def _():
    M=mat('#d9dbe6',.10,coat=.9,metal=.15);n=10;v=[];R0,R1=.27,.46;z0,z1,z2=.34,.08,-.44
    for i in range(n):a=TAU*i/n;v.append((R0*math.cos(a),R0*math.sin(a),z0))
    for i in range(n):a=TAU*(i+.5)/n;v.append((R1*math.cos(a),R1*math.sin(a),z1))
    v+=[(0,0,z0),(0,0,z2)];f=[(2*n,i,(i+1)%n) for i in range(n)]+[(i,n+i,(i+1)%n) for i in range(n)]+[((i+1)%n,n+i,n+(i+1)%n) for i in range(n)]+[(n+(i+1)%n,n+i,2*n+1) for i in range(n)]
    o=link('g',mesh(v,f),M,rot=(.16,0,.31),smooth=False);bev(o,.012,2,10)
