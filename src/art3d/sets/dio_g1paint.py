# painting: jam jars, a butterfly and a car to be painted, its stand. the dress on its stand comes from ../zoey.py stage
def NT(name,w,up,down=.1,pitch=4.):return toy(name,w,up,down,light=SOFTL,pitch=pitch,catch=False)
GL=lambda c,r=.36:mat(c,r,coat=.35)
def slab(P,d,mt,b=.06,hole=None,seg=5,y=0.):
    """an outline in the x-z plane, d deep, with round edges; hole = an outline with as many points as P"""
    n=len(P);v=[(x,y-d/2,z) for x,z in P]+[(x,y+d/2,z) for x,z in P];side=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    if not hole:f=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+side
    else:v+=[(x,y-d/2,z) for x,z in hole]+[(x,y+d/2,z) for x,z in hole];h=2*n;f=side+[(i,h+i,h+(i+1)%n,(i+1)%n) for i in range(n)]+[(n+i,n+(i+1)%n,h+n+(i+1)%n,h+n+i) for i in range(n)]+[(h+i,h+n+i,h+n+(i+1)%n,h+(i+1)%n) for i in range(n)]
    o=link('slab',mesh(v,f),mt);bpy.context.view_layer.objects.active=o
    import bmesh;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));return bev(o,b,seg,35)
def arc(cx,cz,r,a0,a1,n,rz=None):return [(cx+r*math.cos(a0+(a1-a0)*i/n),cz+(rz or r)*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def rrect(w,h,r,z0=0.,k=8):
    x=w/2;return arc(x-r,z0+r,r,-math.pi/2,0,k)+arc(x-r,z0+h-r,r,0,math.pi/2,k)+arc(-x+r,z0+h-r,r,math.pi/2,math.pi,k)+arc(-x+r,z0+r,r,math.pi,math.pi*1.5,k)
def heartP(r,z,n=40):return [(r*16*math.sin(t)**3/17,z+r*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17) for t in[-TAU*i/n for i in range(n)]]
def starP(r,z,n=5):return [((r if i%2==0 else r*.52)*math.sin(TAU*i/(2*n)),z+(r if i%2==0 else r*.52)*math.cos(TAU*i/(2*n))) for i in range(2*n)][::-1]
# ---- jam jars: the colours of the paint
PTC=['#ff7db2','#f4485e','#ff9c38','#ffd02e','#7fcf5a','#4faaf2','#9b7bee']
def jamjar(cols):
    """a round jar full of jam, with a heart on it; several colours lie in layers"""
    n=len(cols);R=[(0,0),(.44,0),(.52,.05),(.56,.16),(.575,.34),(.57,.56),(.53,.70),(.485,.77),(.485,.84)]
    rr_=lambda z:next((a[0]+(b[0]-a[0])*(z-a[1])/max(1e-6,b[1]-a[1]) for a,b in zip(R[1:],R[2:]) if a[1]<=z<=b[1]),R[-1][0])
    for i,c in enumerate(cols):
        z0,z1=.84*i/n,.84*(i+1)/n;P=[(rr_(z0+(z1-z0)*j/10),z0+(z1-z0)*j/10) for j in range(11)];lathe((0,0,0),([(0,0),(.44,0)] if i==0 else [])+P,mat(c,.16,coat=1.),n=80,sub=0)
    top=mat(cols[-1],.14,coat=1.);lathe((0,0,.84),[(.485,0),(.44,.05),(.30,.11),(.12,.15),(0,.155)],top,n=70)
    tube([(.50*math.cos(TAU*i/70),.50*math.sin(TAU*i/70),.865) for i in range(70)],.060,GL('#fff8ee'),cyc=True)
    o=slab(heartP(.20,.37),.06,m('#fff8ee'),.02);o.location.y=-.565;o.rotation_euler[0]=.03
for i_,c_ in enumerate(PTC):
    @toy('pt_j%d'%i_,1.36,1.24,.20,light=SOFTL,pitch=17.,catch=False)
    def _(c_=c_):jamjar([c_])
@toy('pt_j7',1.36,1.24,.20,light=SOFTL,pitch=17.,catch=False)
def _():jamjar(['#9b7bee','#4faaf2','#7fcf5a','#ffd02e','#ff9c38','#f4485e'])
# ---- a butterfly and a car, white, to be painted
@NT('pt_fly',3.34,1.52,1.24)
def _():
    w=mat('#fbf7f1',.6)
    for s in(-1,1):
        egg((s*.78,.05,.44),(.82,.11,.70),w,(0,-s*.44,0),70);egg((s*.62,.09,-.48),(.57,.10,.56),w,(0,s*.5,0),60)
@NT('pt_flyb',1.0,1.36,.90)
def _():
    p=m('#a98af0');q=m('#c3abf7')
    for i in range(5):ball((0,-.14,.26-.21*i),.175-.018*i,[p,q][i%2],n=34)
    ball((0,-.18,.62),.30,p,n=54)
    for s in(-1,1):tube([(s*.11,-.18,.87),(s*.17,-.18,1.07),(s*.31,-.18,1.17)],.026,p);ball((s*.325,-.18,1.19),.070,GL('#ffd24a'))
def carb(see=True):
    w=mat('#fbf7f1',.5,coat=.3);k=m('#ff96a8')
    P=arc(.98,.70,.42,-math.pi/2,math.pi/2,14)+[(.62,1.16),(.30,1.24),(-.70,1.24)]+arc(-.98,.90,.34,math.pi*.5,math.pi,10)+arc(-.96,.62,.36,math.pi,math.pi*1.5,10);slab(P,1.05,w,.24,seg=9)
    tube([(.46*math.cos(TAU*i/40)-.22,-.10+.36*math.sin(TAU*i/40),1.28) for i in range(40)],.085,k,cyc=True)
    for s in(-1,1):egg((1.33,s*.27,.80),(.11,.14,.14),GL('#ffe08a'),n=24)
    box((-1.16,0,1.50),(.40,1.10,.09),k,.04);[box((-1.06,s*.34,1.36),(.11,.09,.26),k,.03) for s in(-1,1)]
@NT('pt_car',3.1,1.62,.02)
def _():carb()
@NT('pt_whl',.92,.46,.46,0.)
def _():
    cyl((0,0,0),.42,.30,m('#5a4a4c'),n=60,rot=(math.pi/2,0,0),b=.09,seg=6);cyl((0,-.13,0),.25,.08,m('#fff6ea'),n=50,rot=(math.pi/2,0,0),b=.03);ball((0,-.17,0),.09,GL('#ff96a8'),(1,.5,1))
    for i in range(5):a=TAU*i/5;ball((.165*math.cos(a),-.175,.165*math.sin(a)),.035,m('#ffb8c6'),(1,.4,1),n=16)
# ---- its stand on the third page of the playground: an easel with a picture, jars of jam
@toy('st_paint',2.72,2.62,.34)
def _():
    z=podium(1.,'#c9b2f6','#a98af0','#b5e69a')
    def easel():
        o=m('#eebd82');[tube([(x0,y0,0),(x1,y1,2.62)],.075,o) for x0,y0,x1,y1 in((-.80,-.20,-.20,.02),(.80,-.20,.20,.02),(0,.72,0,.06))];box((0,-.17,.70),(1.70,.30,.11),o,.04)
        def pic():
            slab(rrect(1.86,1.46,.10),.10,m('#fffdf8'),.03)
            f=-.058
            for i,c in enumerate(('#f4485e','#ff9c38','#ffd02e','#7fcf5a','#4faaf2','#9b7bee')):r=.74-.088*i;tube([(r*math.cos(math.pi*j/30),f,.34+r*math.sin(math.pi*j/30)) for j in range(31)],.047,m(c))
            for x,c in((-.62,'#ffffff'),(.62,'#ffffff')):[ball((x+dx,f-.01,.26+dz),r,m('#dff0ff'),(1,.35,1),n=20) for dx,dz,r in((-.13,0,.12),(.02,.05,.15),(.16,0,.11))]
            slab(heartP(.17,.24),.04,m('#ff7db2'),.015,y=f)
        grp(pic,(-.10,0,0),(0,-.20,.78))
    def f():
        place(.52,.02,.12,.0,0,easel)
        for x,y,k,i in((-.66,-.34,.36,1),(-.34,-.62,.36,3),(.36,-.60,.36,5),(.70,-.30,.36,4)):place(k,x,y,.02,0,lambda i=i:jamjar([PTC[i]]))
        garden_(1.,16,front=False)
    on(z,f)
