# cut the fruit, then blend it: nine fruits (whole and in two halves), the slice of the big melon, the blender without its glass
# (the glass and the juice are drawn by juice.js), its button and lid, and its stand for the menu.  1 m = 100 units
def JT(name,w,up=None,down=None,pitch=4.):return toy('j_'+name,w,up or w/2,down or w/2,light=SOFTL,pitch=pitch,catch=False)
def grp(fn,rot=(0,0,0),loc=(0,0,0),sc=1.):
    """what fn makes hangs under one empty that is turned as a whole"""
    a=set(bpy.data.objects);fn();e=bpy.data.objects.new('g',None);bpy.context.scene.collection.objects.link(e)
    for o in set(bpy.data.objects)-a-{e}:
        if o.parent is None:o.parent=e
    e.location=loc;e.rotation_euler=rot;e.scale=(sc,)*3;return e
def two(name,w,fn,rx=58,ry=28,up=None,down=None):
    """name+l and name+r: fn builds a half with the cut face up; both faces are turned to us and a little to each other"""
    for s,e in((1,'l'),(-1,'r')):JT(name+e,w,up,down)(lambda s=s:grp(fn,(math.radians(rx),math.radians(ry*s),0)))
def halff(r,skin,rings,sy=1.,n=72):
    """a half ball with a flat face: rings = (share of the radius, colour) from the skin to the middle"""
    o=lathe((0,0,0),[(r*math.sin(math.pi/2*j/14),-r*math.cos(math.pi/2*j/14)) for j in range(15)],skin,n=n,sub=0);o.scale=(1,sy,1)
    for i,(k,c) in enumerate(rings):a=cyl((0,0,.004+.006*i),r*k,.02,c,n=n,b=.008);a.scale=(1,sy,1)
    return .014+.006*len(rings)
FLESH=lambda c,r=.42:mat(c,r,coat=.35)
SM=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
def ramp(k,st):
    """colour at k from [(k, colour)...]"""
    for (a,c),(b,d) in zip(st,st[1:]):
        if k<=b:t=max(0,(k-a)/(b-a));p,q=hx(c),hx(d);return tuple(p[i]+(q[i]-p[i])*t for i in range(3))+(1.,)
    return hx(st[-1][1])
def paint(v,f,cs,rough=.42,coat=.35,smooth=True):
    """a mesh that carries its own colours, one per corner point"""
    me=mesh(v,f);A=me.color_attributes.new('C','FLOAT_COLOR','POINT');[setattr(A.data[i],'color',c) for i,c in enumerate(cs)];M=bpy.data.materials.new('vc');M.use_nodes=True;n=M.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12
    a=n.nodes.new('ShaderNodeVertexColor');a.layer_name='C';n.links.new(a.outputs['Color'],b.inputs['Base Color']);return link('vc',me,M,smooth=smooth)
def pball(rx,ry,rz,col,nu=200,nv=120,**k):
    """an egg with its poles on the x axis; col(t, a, x, y, z): t from the +x pole, a around the axis"""
    v=[];cs=[]
    for j in range(nv+1):
        t=math.pi*j/nv
        for i in range(nu):a=TAU*i/nu;x,y,z=math.cos(t),math.sin(t)*math.cos(a),math.sin(t)*math.sin(a);v.append((rx*x,ry*y,rz*z));cs.append(col(t,a,x,y,z))
    return paint(v,[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv) for i in range(nu)],cs,**k)
# ---- strawberry
def bez(a,b,c,d,n):return [tuple((1-t)**3*a[k]+3*(1-t)**2*t*b[k]+3*(1-t)*t*t*c[k]+t**3*d[k] for k in(0,1)) for t in[i/n for i in range(n+1)]]
BERP=bez((0,-.62),(.20,-.62),(.44,-.22),(.505,.10),16)+bez((.505,.10),(.55,.34),(.36,.46),(0,.42),14)[1:]
def calyx(y=0,back=1):
    for i in range(7 if back else 5):
        a=TAU*i/7 if back else math.pi+math.pi*(i+.5)/5;egg((.21*math.cos(a),y+.21*math.sin(a)*(1 if back else .5),.445-.02*abs(math.cos(a))),(.20,.085,.034),m('#69b956'),(0,.30,a),20)
    tube([(0,y,.42),(.02,y,.56),(.06,y,.66)],.036,m('#7cab56'))
def berb(sq=1.,half=0):
    n=80;v=[];cs=[];P=len(BERP)
    for r,z in BERP:
        for i in range(n):a=TAU*i/n;y=r*math.sin(a)*sq;v.append((r*math.cos(a),max(0,y) if half else y,z));cs.append(ramp(z,[(-.62,'#e83a52'),(.0,'#f0475c'),(.30,'#f7626c'),(.42,'#ffa79c')]))
    paint(v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(P-1) for i in range(n)],cs,.40,.45)
@JT('berry',1.36,.80,.72)
def _():
    berb()
    for z,n,o in((-.45,6,0),(-.29,9,.5),(-.12,11,0),(.05,12,.5),(.21,12,0)):
        r=[a for (a,b),(c,d) in zip(BERP,BERP[1:]) if b<=z<=d][0]
        for i in range(n):a=TAU*(i+o)/n;egg((r*.985*math.cos(a),r*.985*math.sin(a),z),(.022,.026,.040),m('#ffdf8a'),(0,.25,a),12)
    calyx()
def berh():
    berb(.62,1);O=[(r,z) for r,z in BERP]+[(-r,z) for r,z in BERP[-2:0:-1]];N=len(O);v=[];cs=[];K=[1,.95,.90,.82,.72,.60,.48,.36,.24,.12,.0005]
    for k in K:
        for x,z in O:v.append((x*k,-.012-.02*(1-k),(z+.03)*k-.03));cs.append(ramp(k,[(0,'#fffaf4'),(.22,'#fff1ea'),(.42,'#ffcfca'),(.66,'#ff989c'),(.90,'#ff6d79'),(.955,'#ff6d79'),(.965,'#f0475c'),(1,'#f0475c')]))
    paint(v,[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(len(K)-1) for i in range(N)],cs,.42,.35)
    for i in range(13):
        a=-math.pi*.94+i*math.pi*1.88/12;q=[(k*.50*math.sin(a)*(1-.32*max(0,-math.cos(a))),k*.52*math.cos(a)*(.80 if math.cos(a)>0 else 1.08)-.03) for k in(.40,.78)];tube([(q[0][0],-.034,q[0][1]),(q[1][0],-.026,q[1][1])],.0085,m('#ffe9e4'),n=6)
    calyx(.06,0)
for s_,e_ in((1,'l'),(-1,'r')):JT('berry'+e_,1.36,.80,.72)(lambda s_=s_:grp(berh,(math.radians(-6),0,math.radians(24*s_))))
# ---- pineapple
def pcrown(z=.70,k=1.):
    for j in range(3):
        for i in range(8-j*2):a=TAU*i/(8-j*2)+j*.4;t=.70-.24*j;egg((.16*k*math.cos(a)*(1.3-.4*j),.16*k*math.sin(a)*(1.3-.4*j),z+.02+.16*j*k),(.055*k,.10*k,(.30-.03*j)*k),m(['#5fb35a','#7cc66d','#93d47c'][j]),(0,t,a),18)
@JT('pine',1.5,1.30,.76,5.)
def _():
    egg((0,0,0),(.52,.52,.66),m('#f3b23c',.7),n=50)
    for j in range(8):
        z=-.56+.16*j;k=math.sqrt(max(0,1-(z/.68)**2))*.53;n=max(5,int(11*k/.53))
        for i in range(n):a=TAU*(i+.5*(j%2))/n;egg((k*math.cos(a),k*math.sin(a),z),(.085,.085,.080),mat(['#f9c552','#efa938'][(i+j)%2],.6,coat=.15),n=14);ball((k*1.13*math.cos(a),k*1.13*math.sin(a),z+.01),.020,m('#b9772c'),n=8)
    pcrown()
def pinh():
    z=halff(.52,m('#e8a53a',.75),[(.985,m('#e8a53a')),(.90,FLESH('#ffdf62')),(.24,FLESH('#fff3c4'))])
    for i in range(14):a=TAU*i/14;tube([(.155*math.cos(a),.155*math.sin(a),z-.004),(.43*math.cos(a+.06),.43*math.sin(a+.06),z-.006)],.009,m('#f3c23f'),n=6)
    for q in(-.12,-.33,-.52):
        k=math.sqrt(max(0,1-(q/.95)**2))
        for i in range(12):a=TAU*(i+(.5 if q==-.33 else 0))/12;ball((.52*k*math.cos(a),.52*k*math.sin(a),.52*q*1.05),.078,mat(['#f9c552','#efa938'][i%2],.6,coat=.15),n=12)
two('pine',1.5,pinh)
# ---- banana
BANT=lambda u:math.pi*(1.10+.80*u)
BANP=lambda u:(.76*math.cos(BANT(u)),0,.52+.92*math.sin(BANT(u)))
BANR=lambda u:.235*math.sin(math.pi*(.15+.70*u))**.62
def bansw(u0,u1,q=90,n=60):
    v=[];cs=[]
    for j in range(q+1):
        u=u0+(u1-u0)*j/q;t=BANT(u);p=BANP(u);dx,dz=-.76*math.sin(t),.92*math.cos(t);L=math.hypot(dx,dz);nx,nz=-dz/L,dx/L;r=BANR(u)*(math.sqrt(max(.0,1-(1-min(1,u/.05))**2)) if u<.05 else 1)*(math.sqrt(max(.0,1-(1-min(1,(1-u)/.05))**2)) if u>.95 else 1)+.001
        for i in range(n):f=TAU*i/n;R=r*(1+.030*math.cos(5*f+.6));v.append((p[0]+R*math.cos(f)*nx,R*math.sin(f),p[2]+R*math.cos(f)*nz));cs.append(ramp(u,[(0,'#8a7038'),(.03,'#d6c04c'),(.10,'#ffd63f'),(.5,'#ffdc50'),(.88,'#ffd63f'),(.97,'#cfcb58'),(1,'#b7b04e')]))
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(q) for i in range(n)];paint(v,F,cs,.45,.35)
def bstem():p=BANP(1);tube([(p[0]-.01,0,p[2]-.05),(p[0]+.03,0,p[2]+.10),(p[0]+.05,0,p[2]+.20)],.060,m('#bdb250'));ball((p[0]+.052,0,p[2]+.205),.063,m('#7a5a34'),n=16)
@JT('bana',2.06,.66,.70)
def _():bansw(0,1);bstem()
def banc(u,sg):
    """the round cut end at u, looking along the banana (sg=1) or back"""
    p=BANP(u);t=BANT(u);R=BANR(u);dx,dz=-.76*math.sin(t)*sg,.92*math.cos(t)*sg
    def f():
        cyl((0,0,-.005),R*1.0,.03,mat('#ffd94a',.45,coat=.35),n=60,b=.008);cyl((0,0,.014),R*.89,.02,FLESH('#fff1c2'),n=60,b=.008);cyl((0,0,.022),R*.40,.02,FLESH('#ffe6a6'),n=40,b=.008);[tube([(.02*math.cos(a),.02*math.sin(a),.033),(R*.60*math.cos(a),R*.60*math.sin(a),.030)],.011,m('#d9ad5e'),n=6) for a in(.3,.3+TAU/3,.3+2*TAU/3)]
    grp(f,(0,math.atan2(dx,dz),0),p)
JT('banal',1.5,.80,.70)(lambda:grp(lambda:(bansw(0,.47),banc(.47,1)),(0,0,math.radians(-52)),(.24,0,.12)))
JT('banar',1.5,.80,.70)(lambda:grp(lambda:(bansw(.53,1),bstem(),banc(.53,-1)),(0,0,math.radians(52)),(-.24,0,.12)))
# ---- lemon
@JT('lemon',1.62,.86,.72)
def _():
    Y=mat('#ffde3c',.38,coat=.4,bump=(34,.12));a=-.30;egg((0,0,0),(.60,.49,.49),Y,(0,a,0),56);[egg((s*.60*math.cos(a),0,-s*.60*math.sin(a)),(.13,.13,.115),Y,(0,a,0),26) for s in(-1,1)];leafm(.36,-.10,.40,.42,.23,.62);leafm(.36,-.06,.40,.32,.18,1.5,'#94d484')
def lemh():
    z=halff(.56,mat('#ffde3c',.4,coat=.3),[(.985,m('#ffde3c')),(.91,m('#fffbe2')),(.83,FLESH('#fff3a0'))])
    for i in range(9):a=TAU*i/9;egg((.252*math.cos(a),.252*math.sin(a),z-.004),(.205,.078,.018),FLESH('#ffe45a',.3),(0,0,a),22)
    cyl((0,0,z),.035,.012,m('#fffbe2'),n=20)
two('lemon',1.5,lemh)
# ---- mango
@JT('mango',1.96,.92,.76)
def _():
    d=Vector((.62,-.52,-.58)).normalized();o=pball(.66,.48,.51,lambda t,a,x,y,z:ramp(SM(-.55,1.05,x*d.x+y*d.y+z*d.z),[(0,'#ffb62f'),(.40,'#ffa636'),(.72,'#ff9048'),(1,'#ff7a5e')]),rough=.34,coat=.5);o.rotation_euler=(0,-.42,0)
    tube([(.50,0,.29),(.57,0,.41),(.64,0,.50)],.042,m('#8a6243'));leafm(.52,-.06,.38,.38,.19,.52);leafm(.50,-.05,.40,.30,.16,1.6,'#94d484')
def manh():
    r=.60;z=halff(r,mat('#ff9a3a',.4,coat=.4),[(.985,m('#ff9a3a')),(.90,FLESH('#ffbf3d'))],sy=.76)
    for k in(-.52,-.17,.17,.52):
        q=r*.86;w=math.sqrt(1-(k)**2);tube([(k*q,-q*.76*w,z-.001),(k*q,q*.76*w,z-.001)],.013,m('#ee9120'),n=6)
    for k in(-.34,.0,.34):q=r*.86;w=math.sqrt(1-(k/.76*.76)**2*1.6 if k else 1);tube([(-q*w,k*q,z-.001),(q*w,k*q,z-.001)],.013,m('#ee9120'),n=6)
two('mango',1.6,manh)
# ---- one big blueberry
def bcrown(r):
    cyl((0,0,.955*r),.27*r,.05*r,m('#33438f'),n=40,b=.01)
    for j in range(6):a=TAU*j/6;o=cone(.27*r*math.cos(a),.27*r*math.sin(a),.955*r,.13*r,.24*r,mat('#7288e2',.45,coat=.3),n=20);o.scale=(1,.42,1);o.rotation_euler=(0,.95,a)
@JT('blue',1.30,.70,.62)
def _():grp(lambda:(ball((0,0,0),.54,mat('#5b74d4',.42,coat=.35),(1.04,1.04,.96),n=64),bcrown(.54)),(math.radians(40),math.radians(16),0))
def bluh():
    r=.54;z=halff(r,mat('#5b74d4',.42,coat=.3),[(.985,m('#5b74d4')),(.90,FLESH('#a9a6ec')),(.74,FLESH('#dcdcfb')),(.34,FLESH('#c3bff2'))])
    for i in range(12):a=TAU*i/12;egg((r*.52*math.cos(a),r*.52*math.sin(a),z-.012),(.050,.020,.012),m('#8f8ad8'),(0,0,a),12)
two('blue',1.30,bluh)
# ---- coconut
@JT('coco',1.50,.80,.70)
def _():
    ball((0,0,0),.60,m('#8a6242',.98,bump=(26,.6)),(1.02,1,1),n=64);q=RG(3)
    for i in range(46):
        a=q.random()*TAU;h=q.uniform(-.85,.8);L=q.uniform(.16,.34);P=[(.613*math.sqrt(max(0,1-(h+L*(t-.5))**2))*math.cos(a+.10*t),.605*math.sqrt(max(0,1-(h+L*(t-.5))**2))*math.sin(a+.10*t),.603*(h+L*(t-.5))) for t in(0,.5,1)];tube(P,.011,m(['#a97e58','#6f4c31','#bb9068'][i%3],.95),n=5)
    for x,z in((-.15,.20),(.15,.20),(0,-.02)):egg((x,-.575,z),(.062,.035,.062),m('#4c3322'),(.25,0,x),20)
    for i in range(7):a=TAU*i/7;tube([(.04*math.cos(a),.04*math.sin(a),.58),(.07*math.cos(a),.07*math.sin(a),.68),(.13*math.cos(a),.13*math.sin(a),.75)],.016,m('#b48a60',.95),n=6)
@JT('cocol',1.44)
def _():grp(cocw,(math.radians(58),math.radians(28),0))
@JT('cocor',1.44)
def _():grp(cocw,(math.radians(58),math.radians(-28),0))
def cocw():
    """open bowl: brown outside, thick white flesh, hollow in the middle"""
    r=.60;B=m('#7f5a3c',.98,bump=(26,.5));lathe((0,0,0),[(0,-r)]+[(r*math.sin(math.pi/2*j/14),-r*math.cos(math.pi/2*j/14)) for j in range(1,15)]+[(r*.985,.018),(r*.905,.018),(r*.90,-.05),(r*.5,-.34),(0,-.42)],B,n=80,sub=0)
    lathe((0,0,0),[(0,-.33),(r*.5,-.25),(r*.915,-.03),(r*.915,.018),(r*.88,.028),(r*.66,.026),(r*.615,.004),(r*.58,-.07),(r*.46,-.19),(r*.25,-.27),(0,-.29)],m('#fffdf6',.55,coat=.2),n=80,sub=1)
# ---- dragon fruit
def dleaf(r,Z,n=8,sz=1.):
    for j,z in enumerate(Z):
        k=math.sqrt(max(.04,1-(z/1.08)**2))
        for i in range(n):
            a=TAU*(i+.5*(j%2))/n;x,y=r*1.0*k*math.cos(a),r*1.0*k*math.sin(a);egg((x*1.02,y*1.02,r*z),(r*.07*sz,r*.17*sz,r*.21*sz),m('#f77bb2'),(0,.55,a),16);egg((x*1.13,y*1.13,r*z+r*.12*sz),(r*.05*sz,r*.11*sz,r*.17*sz),m('#9ad873'),(0,.75,a),16)
@JT('drag',1.72,.98,.80)
def _():
    egg((0,0,0),(.58,.58,.68),mat('#f0569a',.45,coat=.3),n=60);dleaf(.60,(-.72,-.30,.14,.56),7)
    for i in range(6):a=TAU*i/6;egg((.12*math.cos(a),.12*math.sin(a),.74),(.045,.075,.18),m('#9ad873'),(0,.45,a),16)
def drah():
    r=.60;z=halff(r,mat('#f0569a',.45,coat=.3),[(.985,m('#f0569a')),(.90,FLESH('#fffdf9'))]);q=RG(6);P=[]
    while len(P)<54:
        a=q.random()*TAU;d=r*.82*math.sqrt(q.random());p=(d*math.cos(a),d*math.sin(a))
        if all(math.hypot(p[0]-b[0],p[1]-b[1])>.062 for b in P):P.append(p)
    for x,y in P:egg((x,y,z-.002),(.0165,.0125,.010),m('#2c2226'),(0,0,x*40),10)
    grp(lambda:dleaf(r,(-.18,-.58),8,.92),(0,0,0))
two('drag',1.72,drah)
# ---- the big melon and one slice of it
def melc(t,a,x,y,z):
    w=.36*math.sin(t*10+1.7*math.sin(a*3+.5))+.17*math.sin(t*23+a*5)+.10*math.sin(t*41+a*9);b=math.cos(9*a+w*2.1);v=math.cos(27*a+w*5+math.sin(t*17)*1.2);e=min(t,math.pi-t)
    k=SM(.10,.42,b);k=max(k,.30*SM(.80,.98,v)*(1-k));k=max(k,SM(.24,.10,e)*.9);return ramp(k,[(0,'#86d472'),(.35,'#6cc264'),(1,'#2c8547')])
@JT('melon',2.10,1.02,.94)
def _():
    pball(.88,.80,.80,melc,360,240,rough=.40,coat=.4);tube([(.86,0,.0),(.96,0,.05),(1.01,0,.15),(.98,0,.24)],.036,m('#9aa85a'));cyl((.872,0,0),.10,.04,m('#7f9a4e'),n=30,rot=(0,math.pi/2,0),b=.012)
def melh():
    r=.82;z=halff(r,mat('#3f9a50',.42,coat=.3),[(.985,m('#3f9a50')),(.955,m('#eaf7d2')),(.89,m('#ffc9c6')),(.865,FLESH('#ff5566'))])
    for k,n,o in((.60,14,0),(.33,7,.3)):[egg((r*k*math.cos(a),r*k*math.sin(a),z-.004),(.047,.028,.018),mat('#3a2420',.3,coat=.5),(0,0,a),14) for a in[TAU*i/n+o for i in range(n)]]
two('melon',2.10,melh)
def slc():
    A=math.radians(37);n=26;T_=.13
    def wedge(r0,r1,c,t,zz=0):
        v=[];f=[]
        for y in(-t,t):
            for j in range(n+1):a=-math.pi/2-A+2*A*j/n;v+=[(r0*math.cos(a),y,r0*math.sin(a)),(r1*math.cos(a),y,r1*math.sin(a))]
        N=2*(n+1)
        for j in range(n):b=2*j;f+=[(b,b+2,b+3,b+1),(N+b,N+b+1,N+b+3,N+b+2),(b+1,b+3,N+b+3,N+b+1),(b,N+b,N+b+2,b+2)]
        f+=[(0,1,N+1,N),(2*n,N+2*n,N+2*n+1,2*n+1)];o=link('w',mesh(v,f),c,smooth=False);bev(o,.018,3);return o
    wedge(.02,1.02,FLESH('#ff5566'),T_);wedge(1.02,1.09,m('#f2fae0'),T_*.99);wedge(1.09,1.19,mat('#3f9a50',.42,coat=.3),T_)
    for k,n_ in((.80,4),(.52,2)):[egg((k*math.cos(a),-T_-.004,k*math.sin(a)),(.032,.018,.055),mat('#3a2420',.3,coat=.5),(0,math.pi/2-a+math.pi,0),14) for a in[-math.pi/2-A*.62+A*1.24*i/(n_-1) for i in range(n_)]]
JT('slice',1.56,.70,.76)(lambda:grp(slc,(math.radians(-6),0,math.radians(14)),(0,0,.62)))
# ---- the blender: foot (without its button), button, lid
def bfoot():
    M=mat('#8fdcc6',.42,coat=.35);lathe((0,0,0),[(1.00,.0),(1.05,.05),(1.045,.18),(1.00,.40),(.90,.64),(.78,.82),(.72,.90),(.0,.90)],M,n=96,sub=1);cyl((0,0,.955),.735,.13,mat('#fff8ef',.42,coat=.35),n=96,b=.045,seg=6)
    tube([(1.055*math.cos(a),1.055*math.sin(a),.075) for a in[TAU*j/80 for j in range(80)]],.055,mat('#fff8ef',.42,coat=.35),cyc=True)
    grp(lambda:cyl((0,0,0),.375,.12,mat('#fff8ef',.42,coat=.35),n=80,b=.045,seg=6),(math.radians(76),0,0),(0,-.965,.43))
    for s in(-1,1):heart3(s*.66,-.80,.40,.115,'#fff3e2')
JT('foot',2.4,1.30,.16,9.)(bfoot)
JT('butn',.84,.42,.42,9.)(lambda:grp(lambda:(cyl((0,0,0),.29,.14,mat('#ff5f82',.34,coat=.55),n=80,b=.06,seg=8),ball((0,0,.05),.25,mat('#ff6d8d',.34,coat=.55),(1,1,.26),n=60)),(math.radians(76),0,0)))
@JT('lid',2.2,.66,.22,9.)
def _():
    cyl((0,0,.03),.955,.20,mat('#ff9fb5',.42,coat=.35),n=96,b=.075,seg=7);cyl((0,0,.18),.76,.16,mat('#ffb7c8',.42,coat=.35),n=96,b=.07,seg=7);cyl((0,0,.27),.12,.12,m('#fff8ef'),n=40,b=.02);ball((0,0,.40),.17,mat('#ffd45e',.32,coat=.5),n=44)

# ---- its stand on the second page of the playground
@toy('st_juice',2.72,2.62,.34)
def _():
    z=podium(1.,'#ffb7a6','#ff927e','#b5e69a')
    def blender():
        bfoot();grp(lambda:cyl((0,0,0),.285,.16,mat('#ff5f82',.34,coat=.55),n=80,b=.07,seg=8),(math.radians(76),0,0),(0,-1.03,.43))
        z0=1.02;lathe((0,0,z0),[(0,.02),(.60,.02),(.63,.06),(.79,1.28),(.77,1.30),(0,1.30)],mat('#ff9417',.30,coat=.5,emit='#ff8a10',power=.12),n=80,sub=0)
        for i,(a,h) in enumerate(((-1.9,.40),(-1.2,.86),(-1.62,1.05),(-2.2,.98),(-.9,.36))):R=.66+.13*h;egg((R*math.cos(a),R*math.sin(a),z0+h),(.10,.03,.10),FLESH(['#ff6d79','#ffe06a','#ff6d79','#ffe06a','#fff1c2'][i]),(0,0,a+math.pi/2),20)
        lathe((0,0,z0),[(.68,0),(.72,.05),(.94,1.98)],mat('#e8f6fb',.05,coat=1.,alpha=.22),n=90,sub=0);tube([(.945*math.cos(a),.945*math.sin(a),z0+1.98) for a in[TAU*j/80 for j in range(80)]],.045,m('#f7fdff',.2,coat=.6),cyc=True)
        tube([(.88,0,z0+1.70),(1.22,0,z0+1.66),(1.27,0,z0+1.18),(1.18,0,z0+.70),(.80,0,z0+.60)],.085,m('#f7fdff',.2,coat=.6),n=8)
        for x in(-.72,-.66):tube([(x,-.36,z0+.45),(x-.10,-.40,z0+1.50)],.022,m('#ffffff',.2,coat=.8))
        on(z0+2.0,lambda:(cyl((0,0,.03),.955,.20,mat('#ff9fb5',.42,coat=.35),n=96,b=.075,seg=7),cyl((0,0,.18),.76,.16,mat('#ffb7c8',.42,coat=.35),n=96,b=.07,seg=7),ball((0,0,.38),.17,mat('#ffd45e',.32,coat=.5),n=44)))
    def f():
        place(.50,.0,.10,.0,0,blender)
        place(.42,-.68,-.10,.42,-.35,lambda:grp(lambda:halff(.82,mat('#3f9a50',.42,coat=.3),[(.985,m('#3f9a50')),(.955,m('#eaf7d2')),(.89,m('#ffc9c6')),(.865,FLESH('#ff5566'))]) and [egg((.82*k*math.cos(a),.82*k*math.sin(a),.036),(.055,.034,.02),mat('#3a2420',.3,coat=.5),(0,0,a),12) for k,n,o in((.60,11,0),(.30,5,.3)) for a in[TAU*i/n+o for i in range(n)]],(math.radians(66),0,0)))
        def pine():
            egg((0,0,.66),(.52,.52,.66),m('#f3b23c',.7),n=40)
            for j in range(7):
                q=-.52+.17*j;k=math.sqrt(max(0,1-(q/.68)**2))*.53
                for i in range(11):a=TAU*(i+.5*(j%2))/11;ball((k*math.cos(a),k*math.sin(a),.66+q),.088,mat(['#f9c552','#efa938'][(i+j)%2],.6,coat=.15),n=12)
            on(.66,pcrown)
        place(.50,.74,.02,.0,.2,pine);place(.36,.44,-.52,.20,0,lambda:(berb(),calyx()));place(.36,.76,-.42,.17,0,lambda:(egg((0,0,0),(.60,.49,.49),mat('#ffde3c',.38,coat=.4),(0,-.3,.3),40),[egg((s*.57,s*.15,s*.17),(.13,.13,.115),mat('#ffde3c',.38,coat=.4),(0,-.3,.3),20) for s in(-1,1)]))
        garden_(1.,16,front=False)
    on(z,f)
