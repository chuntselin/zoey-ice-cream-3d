# the ice cream cart in three parts, and the land of the home page
def jug3(x,y,z,c,k=1.):
    lathe((x,y,z),[(.050*k,0),(.062*k,.01),(.066*k,.10*k),(.058*k,.150*k),(.064*k,.175*k),(.0,.170*k)],mat(c,.25,coat=.6),n=36);lathe((x,y,z+.165*k),[(.066*k,0),(.070*k,.012),(.045*k,.035*k),(.02*k,.06*k),(0,.062*k)],m('#fffaf2'),n=30);tube([(x+.055*k,y,z+.135*k),(x+.115*k,y,z+.13*k),(x+.115*k,y,z+.05*k),(x+.058*k,y,z+.045*k)],.013*k,m('#fffaf2'));cyl((x,y-.062*k,z+.085*k),.032*k,.02,m('#fffaf2'),n=24,rot=(math.pi/2,0,0),b=.004)
def wheel3(x,y,z,r=.15,cam=True):
    a=set(bpy.context.scene.collection.objects);R=(math.pi/2,0,0);tube([(x+r*.88*math.cos(t),y,z+r*.88*math.sin(t)) for t in[TAU*j/36 for j in range(36)]],r*.13,m('#7a5240'),cyc=True);tube([(x+r*.70*math.cos(t),y-.005,z+r*.70*math.sin(t)) for t in[TAU*j/36 for j in range(36)]],r*.075,m('#fff6e6'),cyc=True)
    for i in range(8):t=TAU*i/8+.2;tube([(x,y-.004,z),(x+r*.72*math.cos(t),y-.004,z+r*.72*math.sin(t))],r*.055,m('#ff8f7a'))
    cyl((x,y-.012,z),r*.24,.07,mat('#ffc94a',.4,metal=.2),n=32,rot=R,b=.02);ball((x,y-.052,z),r*.10,m('#fff6e6'),n=16)
    if not cam:
        for o in bpy.context.scene.collection.objects:
            if o not in a:o.visible_camera=False
@toy('cartb',2.0,1.66,.16,feet=-.29)
def _():
    B=m('#ffe2b4');W=m('#d99f68');M_=m('#8fd3bd');C=m('#ff8f86')
    box((0,0,.385),(1.16,.52,.43),B,.075,7);box((0,0,.235),(1.18,.54,.155),M_,.05,5);box((0,-.002,.325),(1.185,.545,.022),m('#fffaf2'),.008)
    [box((x,-.262,.455),(.008,.012,.22),m('#eebf85'),.003) for x in(-.47,.47)]
    box((0,0,.625),(1.27,.64,.065),W,.030,6);box((0,-.005,.598),(1.21,.60,.03),m('#b97f4c'),.01)
    box((0,-.268,.468),(.70,.035,.200),C,.016,5);box((0,-.283,.468),(.655,.035,.158),m('#fffaf0'),.016,5)
    for sx in(-1,1):
        for sy in(-1,1):cyl((sx*.50,sy*.235,.92),.024,.60,m('#fffaf2'),n=22)
    awning((0,0,1.375),1.32,.74,.17,['#ff8f86','#fff8ee'],8,.135);cyl((0,.37,1.372),.034,1.36,C,n=26,rot=(0,math.pi/2,0),b=.02)
    for i,c in enumerate(('#ff6f8f','#ffb52e','#9ccb5a')):jug3(-.31+.23*i,-.10,.657,c,1.12)
    tube([(-.50,-.18,.50),(-.62,-.20,.555),(-.735,-.20,.60)],.024,m('#c98d55'));cyl((-.735,-.20,.605),.036,.155,C,n=26,b=.03,seg=5)
    tube([(.41,-.18,1.20),(.41,-.18,1.10)],.010,m('#b98a4a'))
    for s in(-1,1):wheel3(s*.34,.27,.15);wheel3(s*.34,-.29,.15,cam=False)
@toy('wheel',.34,.32,.02,pitch=0.,catch=False)
def _():wheel3(0,0,.15)
@toy('bellc',.34,.05,.30,pitch=6.,catch=False)
def _():
    G=mat('#ffc53d',.28,coat=.5,metal=.25);lathe((0,0,-.205),[(.115,0),(.118,.012),(.088,.05),(.075,.12),(.045,.165),(0,.175)],G,n=48);ball((0,0,-.215),.030,mat('#e8982a',.35,coat=.4),n=22);tube([(.026*math.cos(t),0,-.018+.026*math.sin(t)) for t in[TAU*j/16 for j in range(16)]],.009,G,cyc=True)
def flow(x,y,seed,n=7,cols=('#ff8fab','#ffd34d','#ffffff','#c4a5f7')):[flower(x+.16*math.cos(i*2.4)*(.4+.1*i),y+.20*math.sin(i*2.4)*(.4+.1*i),cols[(i+seed)%4],.12+.04*sr(i+seed),1.35) for i in range(n)]
SIDE=[]
def road(pts,w=.34,c='#f8e4bd',e='#ecdcc4',z=.014,n=60):
    """a soft sandy path along points, with small stones"""
    Q=[Vector((*p[:2],0)) for p in pts];Wd=[p[2] if len(p)>2 else w for p in pts];C=[];L=[]
    for i in range(n+1):
        t=i/n*(len(Q)-1);j=min(int(t),len(Q)-2);u=t-j;p0,p1,p2,p3=Q[max(j-1,0)],Q[j],Q[j+1],Q[min(j+2,len(Q)-1)];C.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3));L.append(Wd[j]+(Wd[j+1]-Wd[j])*u)
    v=[];S_=[]
    for i,q in enumerate(C):
        d=(C[min(i+1,n)]-C[max(i-1,0)]).normalized();N=Vector((-d.y,d.x,0));k=L[i]*(1+.05*math.sin(i*1.3));a,b=q+N*k,q-N*k;v+=[(a.x,a.y,z),(b.x,b.y,z)];S_.append((a,b))
    link('rd',mesh(v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]),m(c,.95),smooth=False)
    for i in range(0,n,2):[rock(p.x,p.y,.05+.02*sr(i*3+k),e,i) for k,p in enumerate(S_[i]) if sr(i*7+k)<.62 and not(abs(p.x)<.62 and z<.012) and not(z>.012 and any(abs(p.y-q)<.42 for q in SIDE))]
def sheep3(x,y,k,f):
    [egg((x+a*k,y-b*k,z*k),(r*k,)*3,m('#fffdf8'),n=18) for a,b,z,r in((0,0,.24,.15),(-.13,.02,.25,.12),(.13,.02,.25,.12),(-.06,.05,.33,.11),(.07,.05,.33,.11),(0,.06,.18,.12))];egg((x+.24*f*k,y-.05*k,.29*k),(.075*k,.065*k,.085*k),m('#6a5c6a'),n=18);[cyl((x+a*k,y,.06*k),.022*k,.12*k,m('#6a5c6a'),n=10) for a in(-.10,.10)]
def land(w,near,far,hz,port):
    HK=1.35 if port else 1.
    gnd('#a3dc7c','#bdeb98',far,.3,2.2,-near);F=bpy.data.objects['floor'];F.data.vertices[0].co.x=F.data.vertices[3].co.x=-w/2-2;F.data.vertices[1].co.x=F.data.vertices[2].co.x=w/2+2;R=w/2
    # the sea behind and soft hills
    for i in range(9):X=-R*1.25+R*2.5*(i+.5)/9;hill(X,far+.55,1.9+.5*sr(i),(.30+.22*sr(i+2))*HK,['#8fd079','#a3dc8a','#97d582'][i%3],.35)
    for i in range(7):X=-R*1.3+R*2.6*(i+.5)/7;hill(X,far+1.6,2.6,(.42+.26*sr(i+7))*HK,['#a9dcb4','#b5e3c0'][i%2],.3)
    for i in range(5):X=-R*1.2+R*2.4*(i+.5)/5;peak(X,far+2.6,2.1+.5*sr(i),(.72+.30*sr(i+3))*HK,['#b0cdf0','#bcd6f4'][i%2],'#ffffff',i+3)
    for i in range(46):
        X,Y=-R+2*R*sr(i),-near+.2+(near+far-.4)*sr(i*3+1)
        if abs(X)<.80 and Y<.8 or(-2.4<Y<.4 and not port and 1.<abs(X)<3.):continue
        tuft(X,Y,['#8fd06e','#a5de84'][i%2],.12+.05*sr(i),i)
@toy('homeL',8.4,2.75,1.35,light=lambda:day(),pitch=14.,catch=False)
def _():
    SIDE[:]=[-1.5];land(8.4,6.2,3.9,0,0);road([(0,-6.4,.62),(.05,-3.6,.56),(-.05,-1.7,.50),(0,.3,.42)]);road(z=.010,pts=[(-.3,-1.5,.34),(-1.5,-1.35,.32),(-2.35,-.6,.32),(-2.55,.3,.34)]);road(z=.010,pts=[(.3,-1.5,.34),(1.5,-1.35,.32),(2.35,-.6,.32),(2.55,.3,.34)])
    for X,Y,H,i in((-3.95,1.9,1.55,1),(-3.45,2.9,1.35,2),(3.95,1.9,1.55,3),(3.4,2.9,1.35,4),(-1.42,3.3,1.05,5),(1.50,3.3,1.05,6),(-3.9,-.6,1.2,7),(3.9,-.6,1.2,8)):tree(X,Y,H,[('#7fcf72','#97dd88'),('#ffc0d6','#ffd3e2'),('#8fd67f','#a6e294')][i%3],i,'#ff8a7a' if i%3==0 else None)
    house(-1.05,3.0,.62,.42,.5,'#fff0dc','tiles',('#ff9f8a','#f78f7a'),.30,dc='#7fb8d9',fl=False,wins=1);house(1.12,3.0,.60,.42,.5,'#ffe9c4','tiles',('#7fc4d9','#6fb6cc'),.30,dc='#d98a6a',fl=False,wins=1);windmill(-2.6,3.2,1.0);lighthouse(2.75,3.5,1.15)
    fence(-1.75,-1.15,-.55);fence(1.15,1.75,-.55);sheep3(-1.45,-.25,.75,1);sheep3(1.42,-.20,.7,-1);sheep3(1.72,-.38,.55,-1)
    for i,(X,Y) in enumerate(((-1.15,-2.2),(1.2,-2.1),(-3.5,-2.2),(3.5,-2.1),(-2.4,-3.6),(2.5,-3.5),(-3.6,-4.6),(3.6,-4.7),(-1.3,-4.6),(1.4,-4.7),(-1.2,1.2),(1.2,1.2),(-3.9,.6),(3.9,.6))):flow(X,Y,i)
    for X,Y,i in((-3.7,-1.5,1),(3.7,-1.5,2),(-1.25,2.0,3),(1.3,2.1,4)):bush(X,Y,.22,('#7cc96f','#93d885'),['#ff9fbc','#ffffff'],i)
    mush(-1.9,-2.3,.20);mush(2.0,-2.4,.18,'#ffb35c');[rock(X,Y,.12,'#cfc9c2',i) for i,(X,Y) in enumerate(((-2.9,-2.9),(3.0,-2.8),(-.9,-3.4),(.95,-3.6)))]
@toy('homeP',4.6,3.9,4.9,light=lambda:day(),pitch=14.,catch=False)
def _():
    SIDE[:]=[-8.8];land(4.6,21.,4.4,0,1);road([(-.9,-21.,.60),(-.7,-16.,.60),(-.1,-11.5,.54),(.05,-6.,.50),(0,.3,.44)]);road(z=.010,pts=[(-.1,-9.,.36),(-.7,-8.0,.34),(-1.0,-6.6,.34),(-1.02,-5.0,.34)]);road(z=.010,pts=[(.2,-9.,.36),(.8,-8.,.34),(1.0,-6.6,.34),(1.02,-5.0,.34)])
    for X,Y,H,i in((-2.05,2.2,1.35,1),(2.05,2.2,1.35,2),(-2.1,-1.6,1.05,5),(2.1,-1.6,1.05,6)):tree(X,Y,H,[('#7fcf72','#97dd88'),('#ffc0d6','#ffd3e2'),('#8fd67f','#a6e294')][i%3],i,'#ff8a7a' if i%3==0 else None)
    house(-1.55,3.4,.62,.42,.5,'#fff0dc','tiles',('#ff9f8a','#f78f7a'),.30,dc='#7fb8d9',fl=False,wins=1);windmill(1.6,3.5,1.0);sheep3(-1.6,-3.0,.8,1);sheep3(1.6,-3.2,.75,-1)
    for i in range(26):X=(-1 if i%2 else 1)*(1.1+1.1*sr(i));Y=1.-21.*(i+.5)/26;flow(X,Y,i,6)
    for X,Y,i in((-1.95,-9.6,1),(1.95,-9.6,2),(2.0,-14.,3),(-2.0,.8,4),(2.,.8,5)):bush(X,Y,.22,('#7cc96f','#93d885'),['#ff9fbc','#ffffff'],i)
    mush(1.5,-11.,.20);mush(-1.7,-12.4,.18,'#ffb35c');[rock(X,Y,.13,'#cfc9c2',i) for i,(X,Y) in enumerate(((1.75,-6.8),(-1.8,-7.0),(.9,-13.5),(1.9,-17.)))]
# the title, one letter at a time. the white rim comes from a widened picture of the letter: moving the outline itself gives spikes
def rimcurve(ttf,ch,grow,ext,bv,mt,y,size=1.10):
    import cv2,numpy as np
    from PIL import Image as I,ImageDraw as ID,ImageFont as IF
    U=400;N=int(1.9*U);im=I.new('L',(N,N),0);f=IF.truetype(ttf,int(size*U));b=f.getbbox(ch);ID.Draw(im).text((N/2-(b[0]+b[2])/2,N/2-(b[1]+b[3])/2),ch,font=f,fill=255);a=np.asarray(im);r=int(grow*U);a=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)));a=cv2.GaussianBlur(a,(0,0),5);_,a=cv2.threshold(a,127,255,0);C,H=cv2.findContours(a,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    cu=bpy.data.curves.new('r','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=ext;cu.bevel_depth=bv;cu.bevel_resolution=4
    for c,h in zip(C,H[0]):
        if h[3]>=0 and cv2.contourArea(c)<.012*U*U:continue
        c=c[::7,0,:];q=cu.splines.new('POLY');q.points.add(len(c)-1);q.use_cyclic_u=True
        for p,v in zip(q.points,c):p.co=((v[0]-N/2)/U,(N/2-v[1])/U,0,1)
    return link('r',cu,mt,(0,y,0),(math.pi/2,0,0)),(b,U)
def letter(i,ch,c,c2):
    @toy(f'ltr{i}',1.46,.76,.76,pitch=0.,catch=False,light=lambda:(sky(((-1,'#f6dccb'),(0,'#fff0e4'),(1,'#eef3fb')),.70),sun((.35,.72,-.62),2.1,'#fff2de',10)))
    def _():
        T=HERE+f'/title/{i}.ttf';rimcurve(T,ch,.066,.045,.024,m('#fffaf1',.55),.12);rimcurve(T,ch,.075,.03,.018,m(c2,.6),.215)
        F=bpy.data.fonts.load(T);cu=bpy.data.curves.new('x','FONT');cu.body=ch;cu.font=F;cu.size=1.10;cu.offset=.002;cu.extrude=.055;cu.bevel_depth=.032;cu.bevel_resolution=5;cu.resolution_u=10;o=link('t',cu,mat(c,.34,coat=.45,sheen=.1),(0,-.02,0),(math.pi/2,0,0));bpy.context.view_layer.update();B=[Vector(v) for v in o.bound_box];X=[v.x for v in B];Y=[v.y for v in B];o.location=(-(min(X)+max(X))/2,-.02,-(min(Y)+max(Y))/2)
for i,ch in enumerate('小羽的冰淇淋車'):letter(i,ch,['#ff7f7a','#ffa63d','#f06fa8','#5fb8e8','#ffa63d','#f06fa8','#ff7f7a'][i],['#e8a59a','#e8bf8f','#e5a5c0','#a5c4dc','#e8bf8f','#e5a5c0','#e8a59a'][i])
@toy('cloud0',2.6,1.15,.25,pitch=4.,catch=False,light=lambda:(sky(((-1,'#dfe6f6'),(0,'#ffffff'),(1,'#ffffff')),.80),sun((.35,.62,-.70),1.5,'#fff3e0',20)))
def _():
    for x,y,z,r in((0,0,.42,.42),(-.45,.05,.30,.31),(.46,.04,.33,.33),(-.82,.08,.17,.20),(.84,.08,.18,.21),(-.20,-.10,.24,.30),(.25,-.12,.24,.30),(.10,.12,.62,.30)):ball((x,y,z),r,m('#ffffff',.95),n=44)
@toy('cloud1',2.6,.95,.25,pitch=4.,catch=False,light=lambda:(sky(((-1,'#dfe6f6'),(0,'#ffffff'),(1,'#ffffff')),.80),sun((.35,.62,-.70),1.5,'#fff3e0',20)))
def _():
    for x,y,z,r in((-.30,0,.36,.36),(.22,.04,.28,.30),(-.70,.05,.20,.24),(.60,.06,.18,.22),(.92,.08,.11,.14),(-.98,.08,.12,.15),(0,-.10,.18,.26),(-.05,.10,.46,.26)):ball((x,y,z),r,m('#ffffff',.95),n=44)
@toy('hota0',1.1,.62,.90,pitch=3.,catch=False)
def _():hotair(0,0,0,1.,('#ff8f8a','#fff3df'));[ball((.485*math.cos(a),.485*math.sin(a),.06),.028,m('#ffd34d'),n=12) for a in[TAU*j/20 for j in range(20)]]
@toy('hota1',1.1,.62,.90,pitch=3.,catch=False)
def _():hotair(0,0,0,1.,('#7fc4ea','#fff3df'));[ball((.485*math.cos(a),.485*math.sin(a),.06),.028,m('#ff9fb4'),n=12) for a in[TAU*j/20 for j in range(20)]]
