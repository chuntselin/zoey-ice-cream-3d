# toy props for the sets, in metres; x along the street, y away from the viewer, z up. every one is a few round solids in matte colours
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from kit import *
import market as MK
def m(c,r=.78,**k):return mat(c if len(c)==7 else '#'+''.join(q*2 for q in c[1:]),r,sheen=.25,**k)
def glow(c,p=2.):return mat(c,.5,emit=c,power=p)
RG=random.Random
def egg(c,r,mt,rot=(0,0,0),n=28):return ball(c,1.,mt,r,rot,n)
def cone(x,y,z,r,h,mt,r2=.0,n=36,b=.03):
    k=max(r2,.02);return lathe((x,y,z),[(r*.90,0),(r,h*.03),(r*.985,h*.075),(mix(r,k,.5),h*.52),(k*1.6 if r2==0 else k*1.02,h*.94),(k*.9,h*.985),(0,h)],mt,n=n)
def mix(a,b,t):return a+(b-a)*t
def lobes(x,y,z,r,cols,seed,k=6,sq=.86):
    q=RG(seed)
    for i in range(k):a=i*2.4+q.random();d=0 if i==0 else r*(.55+.2*q.random());s=r*(1.02 if i==0 else .56+.22*q.random());egg((x+d*math.cos(a),y+d*math.sin(a)*.6-.02*i,z+(0 if i==0 else (q.random()-.35)*r*.9)),(s,s*.9,s*sq),m(cols[i%len(cols)]),n=30)
def tree(x,y,h=1.7,cols=('#7cc070','#8fcf7e','#6cb364'),seed=1,fruit=None,trunk='#a9764f',r=None):
    q=RG(seed);r=r or h*.29;tube([(x,y,-.05),(x+.02,y,h*.3),(x+(q.random()-.5)*.1,y,h*.62)],h*.045,m(trunk));lobes(x,y,h*.74,r,cols,seed)
    if fruit:
        for i in range(9):a=i*2.4;e=.35+.6*q.random();egg((x+r*1.12*e*math.cos(a),y-r*.86,h*.74+r*.9*e*math.sin(a)),(.045,)*3,m(fruit,.5),n=14)
def pine(x,y,h=1.7,col='#5fa873',snow=None,seed=1,tiers=3):
    cyl((x,y,h*.08),h*.045,h*.2,m('#9a6b4a'),n=18);q=RG(seed)
    for i in range(tiers):
        t=i/tiers;r=h*(.30-.075*i);z=h*(.12+.24*i);cone(x,y,z,r,h*(.42-.02*i),m(col))
        if snow:lathe((x,y,z+h*.13),[(r*.74,0),(r*.70,h*.03),(r*.40,h*.14),(0,h*.30-.02*i)],m(snow),n=30)
def palm(x,y,h=1.9,lean=.25,seed=1,leaf=('#6fbf6a','#84cd78'),nuts=True):
    q=RG(seed);T=[(x,y,-.03),(x+lean*.15,y,h*.4),(x+lean*.6,y,h*.75),(x+lean,y,h)];tube(T,.055,m('#c39a6b'));X,Z=T[-1][0],h
    for i in range(6):t=(i+1)/7;p=(x+lean*t*t,y,h*t);cyl(p,.064,.03,m('#a97f55'),n=20,b=.006)
    for i in range(9):
        a=i*2*math.pi/9+.2;L=.62+.1*q.random();c,s=math.cos(a),math.sin(a)
        for k in range(4):
            t=(k+.6)/4;w=.105*math.sin(math.pi*min(.95,t*.86+.14));egg((X+c*L*t,y+s*L*t*.6,Z+.10-.42*t*t*(.6+.5*abs(c))),(L*.20,w,.028),m(leaf[(i+k)%2]),(0,.35*t*1.8+.1,a if abs(c)>.01 else a),18)
    if nuts:[ball((X+.07*math.cos(i*2.1),y-.05+.05*math.sin(i*2.1),Z-.03),.055,m('#9a6b48'),n=16) for i in range(3)]
def acacia(x,y,h=1.8,cols=('#93b85a','#a5c66a'),seed=1):
    tube([(x,y,-.03),(x+.05,y,h*.5),(x-.25,y,h*.86)],.05,m('#9a6e50'));tube([(x+.04,y,h*.45),(x+.2,y,h*.7),(x+.4,y,h*.86)],.038,m('#9a6e50'));q=RG(seed)
    for i in range(7):t=i/6-.5;egg((x+t*1.5,y+(i%2)*.1,h*.92+.10*math.cos(t*3)),(.34,.26,.13),m(cols[i%2]),n=26)
def cypress(x,y,h=1.6,col='#5f9f68'):cyl((x,y,.08),.035,.2,m('#9a6b4a'),n=14);egg((x,y,h*.53),(h*.115,h*.115,h*.47),m(col),n=30)
def cactus(x,y,h=1.1,col='#6fb57c',flower='#ff8fab'):
    cyl((x,y,h*.45),h*.13,h*.9,m(col),r2=h*.12,n=26,b=h*.10,seg=6);a=h*.085
    for s,z in((-1,.42),(1,.55)):tube([(x+s*h*.08,y,h*z),(x+s*h*.30,y,h*z),(x+s*h*.34,y,h*(z+.10)),(x+s*h*.34,y,h*(z+.30))],a,m(col));ball((x+s*h*.34,y,h*(z+.31)),a,m(col),n=18)
    if flower:egg((x,y,h*.92),(h*.07,h*.07,h*.04),m(flower),n=16)
def bamboo(x,y,h=3.1,col='#86c272',r=.045,seed=1):
    q=RG(seed);n=int(h/.34)
    for i in range(n):cyl((x,y,(i+.5)*.34),r,.33,m(col),n=18,b=.012);cyl((x,y,(i+1)*.34-.005),r*1.16,.022,m('#a9d98f'),n=18,b=.005)
    for i in range(6):z=.9+i*.36+q.random()*.2;s=1 if i%2 else -1;[egg((x+s*(.10+.05*k),y-.03,z+.05*k),(.105,.022,.020),m(['#8fcf78','#7cc068'][k%2]),(0,s*(.5-.5*k),0),12) for k in range(3)]
def baobab(x,y,h=2.2,seed=1):
    lathe((x,y,-.02),[(.44,0),(.40,.10),(.34,h*.3),(.32,h*.55),(.36,h*.70),(.20,h*.76)],m('#c08a62'),n=40);q=RG(seed)
    for i in range(6):a=-1.2+i*.48;X=x+math.sin(a)*.62;Z=h*.95+math.cos(a)*.14;tube([(x+math.sin(a)*.2,y,h*.70),(x+math.sin(a)*.42,y,h*.82),(X,y,Z)],.05,m('#c08a62'));egg((X,y,Z+.06),(.24,.20,.13),m(['#9cc06a','#8ab45c'][i%2]),n=24)
def bush(x,y,r=.26,cols=('#7cc070','#8fcf7e'),fl=None,seed=1):
    q=RG(seed)
    for i in range(5):t=i/4-.5;s=r*(.62+.4*(1-abs(t)*1.6)+.1*q.random());egg((x+t*r*2.3,y+(i%2)*.05,s*.62),(s,s*.85,s*.86),m(cols[i%len(cols)]),n=26)
    if fl:
        for i in range(8):a=q.random()*2-1;egg((x+a*r*1.15,y-r*.72,r*(.35+.6*q.random()*(1-abs(a)*.6))),(.032,.02,.032),m(fl[i%len(fl)],.6),n=12)
def flower(x,y,c='#ff9fbc',h=.16,k=1.):
    tube([(x,y,0),(x,y,h*.6),(x+.008,y,h)],.008*k,m('#6fae5a'))
    for i in range(5):a=i*1.2566;egg((x+.030*k*math.cos(a),y-.012,h+.030*k*math.sin(a)),(.024*k,.012*k,.024*k),m(c,.6),n=12)
    ball((x,y-.024*k,h),.016*k,m('#ffd34d'),n=10);egg((x+.03*k,y,h*.4),(.035*k,.012,.014*k),m('#7cc070'),(0,-.5,0),10)
def flowers(x0,x1,y0,y1,n,cols,seed=1,k=1.2):q=RG(seed);[flower(q.uniform(x0,x1),q.uniform(y0,y1),cols[i%len(cols)],.11+.08*q.random(),k*(.8+.4*q.random())) for i in range(n)]
def tuft(x,y,c='#7cc070',h=.14,seed=1):
    q=RG(seed)
    for i in range(5):a=(i-2)*.3;tube([(x+(i-2)*.018,y,0),(x+(i-2)*.03,y,h*.6),(x+(i-2)*.018+math.sin(a)*h*.8,y,h*(1-abs(a)*.3))],.011,m(c))
def tufts(x0,x1,y0,y1,n,cols=('#7cc070','#8fcf7e'),seed=1,h=.13):q=RG(seed);[tuft(q.uniform(x0,x1),q.uniform(y0,y1),cols[i%len(cols)],h*(.7+.6*q.random()),i) for i in range(n)]
def rock(x,y,r=.2,c='#b9b4b0',seed=1,sq=.7):
    q=RG(seed);v=[];n=9
    egg((x,y,r*sq*.55),(r,r*.8,r*sq),m(c,.9),(0,q.uniform(-.2,.2),q.random()*3),14)
def rocks(x0,x1,y0,y1,n,c='#c9c0b8',seed=1,r=.09):q=RG(seed);[rock(q.uniform(x0,x1),q.uniform(y0,y1),r*(.6+.8*q.random()),c,i) for i in range(n)]
def mush(x,y,h=.2,c='#f2736b'):lathe((x,y,0),[(h*.22,0),(h*.17,h*.3),(h*.18,h*.6)],m('#fff3e2'),n=20);lathe((x,y,h*.52),[(h*.10,0),(h*.52,.0),(h*.50,h*.14),(h*.30,h*.36),(0,h*.46)],m(c,.6),n=30);[ball((x+h*.28*math.cos(a),y-h*.30,h*.80+h*.10*math.sin(a*2)),h*.06,m('#fff8f0'),n=10) for a in(.4,1.6,2.7)]
def hill(x,y,w,h,c,sq=.5):egg((x,y,0),(w/2,w*sq/2,h),m(c),n=56)
def peak(x,y,w,h,c,cap=None,seed=1,cut=.62):
    q=RG(seed);ph=q.random()*6;W=lambda a,t:1+(.09*math.sin(a*3+ph)+.06*math.sin(a*5+ph*2))*(1-t*.6);P=[(w*.5,0),(w*.42,h*.12),(w*.29,h*.38),(w*.17,h*.66),(w*.075,h*.88),(w*.03,h*.975),(0,h)];lathe((x,y,0),P,m(c,.9),n=60,sc=(1,.55,1),wave=W)
    if cap:
        def pr(t):
            for a,b in zip(P,P[1:]):
                if a[1]<=t*h<=b[1]:u=(t*h-a[1])/(b[1]-a[1]);return mix(a[0],b[0],u)
            return 0
        lathe((x,y-.012,0),[(pr(cut)*1.05,cut*h)]+[(pr(cut+(1-cut)*k/6)*1.06+.01*w*.1,h*(cut+(1-cut)*k/6)+.012) for k in range(1,6)]+[(0,h*1.012)],m(cap,.8),n=60,sc=(1,.55,1),wave=lambda a,t:W(a,cut+(1-cut)*t)*(1+(1-t)**2*.16*math.sin(a*7+ph)))
def mesa(x,y,w,h,c1,c2,seed=1,lay=4):
    q=RG(seed);z=0
    for i in range(lay):H=h/lay;r=w/2*(1-.10*i)*(1+.05*math.sin(i*2.3+seed));lathe((x+q.uniform(-.03,.03),y,z),[(r*.96,0),(r,H*.2),(r,H*.8),(r*.95,H)],m([c1,c2][i%2],.9),n=44,sc=(1,.6,1),wave=lambda a,t:1+.05*math.sin(a*4+i+seed)+.03*math.sin(a*7+i*2));z+=H*.97
def dune(x,y,w,h,c):lathe((x,y,-.07),[(w/2,0),(w*.44,h*.16),(w*.30,h*.55),(w*.14,h*.88),(0,h)],m(c,.9),n=56,sc=(1,.5,1),wave=lambda a,t:1+.10*math.sin(a*2+1)*(1-t))
def water(x0,x1,y0,y1,c='#7fd0e6',z=.012,foam=True):
    a=mat(c,.12,coat=.6);o=link('w',mesh([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)]),a,smooth=False);n=a.node_tree
    if not n.nodes.get('rip'):
        t=n.nodes.new('ShaderNodeTexNoise');t.name='rip';t.inputs['Scale'].default_value=5.;q=n.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=.25;q.inputs['Distance'].default_value=.03;c_=n.nodes.new('ShaderNodeTexCoord');n.links.new(c_.outputs['Object'],t.inputs['Vector']);n.links.new(t.outputs[0],q.inputs['Height']);n.links.new(q.outputs[0],n.nodes['Principled BSDF'].inputs['Normal'])
    return o
def waves(x0,x1,y,n,seed=1,c='#ffffff'):q=RG(seed);[tube([(X-.13,Y,.02),(X-.05,Y,.045),(X+.05,Y,.045),(X+.13,Y,.02)],.011,m(c)) for X,Y in((q.uniform(x0,x1),y+q.uniform(-.5,.5)) for _ in range(n))]
def bark(x,y,s=1.,c='#d98f5a',c2='#fff3df',sail=('#ffffff','#ff8f86')):
    p=MK.emp((x,y,0),0,s);v=[];f=[];N=14;prof=[(0,-.02),(.16,0),(.22,.10),(.24,.20)]
    lathe((0,0,0),[(.02,-.02),(.16,.0),(.23,.10),(.25,.20),(.22,.20),(.16,.08),(0,.05)],m(c),n=40,sc=(1.9,.8,1),parent=p);lathe((0,0,.17),[(.255,0),(.262,.035),(.235,.035)],m(c2),n=40,sc=(1.9,.8,1),parent=p)
    if sail:
        cyl((0,0,.72),.016,1.15,m('#b67f4e'),n=14,parent=p)
        for d,sx,h in((sail[0],1,.98),(sail[1],-1,.80)):
            w=.46 if sx>0 else .34;v=[];f=[];n=9
            for i in range(n+1):
                for j in range(n+1):
                    a,b=i/n,j/n;v.append((sx*(.03+w*a*(1-b)),-.02-.16*math.sin(math.pi*min(1,a*(1-b)*1.6+.05))*math.sin(math.pi*(b*.8+.1)),.30+h*b))
            f=[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)];o=link('sail',mesh(v,f),m(d),parent=p);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.02
    return p
def win(x,y,z,w,h,lit=None,frame='#fff6ec',arch=False,p=None):
    g=mat('#fff0c0',.5,emit=lit,power=1.3) if lit else mat('#a9d6ea',.25,coat=.4);box((x,y,z),(w+.05,.05,h+.05),m(frame),.02,3,parent=p);box((x,y-.02,z),(w,.04,h),g,.02,3,parent=p)
    if arch:cyl((x,y+.004,z+h/2),w/2+.025,.05,m(frame),n=30,rot=(math.pi/2,0,0),b=.0,parent=p);cyl((x,y-.017,z+h/2),w/2,.04,g,n=30,rot=(math.pi/2,0,0),b=.0,parent=p)
    else:box((x,y-.045,z),(.018,.02,h),m(frame),.004,2,parent=p);box((x,y-.045,z),(w,.02,.018),m(frame),.004,2,parent=p)
def door(x,y,w,h,c='#d98a6a',arch=True,p=None):
    box((x,y,h*.45),(w,.06,h*.9),m(c),.02,3,parent=p)
    if arch:cyl((x,y+.004,h*.9),w/2,.06,m(c),n=30,rot=(math.pi/2,0,0),b=.0,parent=p)
    ball((x+w*.32,y-.045,h*.45),.02,mat('#f2c14e',.3,metal=.5),n=12,parent=p)
def gable(x,y,z,w,d,h,c,ov=.1,p=None):
    w2,d2=w/2+ov,d/2+ov;o=link('r',mesh([(x-w2,y-d2,z),(x+w2,y-d2,z),(x+w2,y+d2,z),(x-w2,y+d2,z),(x-w2*.72,y,z+h),(x+w2*.72,y,z+h)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(0,3,2,1)]),m(c),smooth=False,parent=p);return bev(o,.045,4)
def tiles(x,y,z,w,d,h,c1,c2,ov=.1,p=None):
    gable(x,y,z,w,d,h,c1,ov,p);n=max(4,int(w/.17));L=math.hypot(d/2+ov,h)
    for r in range(3):
        t=(r+.5)/3;Y=y-(d/2+ov)*(1-t)-.012;Z=z+h*t+.012;ww=(w/2+ov)*(1-.28*t)
        for i in range(n):X=x-ww+2*ww*(i+.5)/n;egg((X,Y,Z),(ww/n*1.02,.055,L*.16),m([c1,c2][(i+r)%2]),(math.atan2(d/2+ov,h)-math.pi,0,0),14)
def house(x,y,w=1.3,h=1.1,d=.8,c='#ffe0b8',roof='tiles',rc=('#e07f62','#d97055'),rh=.5,lit=None,dc='#c9785a',wins=2,arch=False,seed=1,chim=False,fl=True,frame='#fff6ec',up=0):
    box((x,y,h/2),(w,d,h),m(c),.05,5);f=y-d/2;q=RG(seed)
    if roof=='tiles':tiles(x,y,h,w,d,rh,*rc)
    elif roof=='gable':gable(x,y,h,w,d,rh,rc[0])
    elif roof=='flat':box((x,y,h+.03),(w+.10,d+.10,.11),m(rc[0]),.035,4)
    elif roof=='dome':lathe((x,y,h),[(w*.46,0),(w*.45,rh*.25),(w*.34,rh*.7),(w*.12,rh*.97),(0,rh)],m(rc[0]),n=48);box((x,y,h+.01),(w+.06,d+.06,.07),m(rc[1]),.03)
    elif roof=='thatch':
        gable(x,y,h-.02,w,d,rh,rc[0],.16);n=int(w/.10)
        for i in range(n+2):egg((x-w/2-.1+(w+.2)*i/(n+1),y-d/2-.15,h-.03),(.055,.05,.11),m(rc[i%2]),(.3,0,0),12)
    dx=x if wins!=1 else x-w*.2;door(dx,f-.01,min(.34,w*.26),min(.62,h*.62),dc)
    for i in range(wins):
        X=x+(w*.31 if i%2 else -w*.31) if wins>1 else x+w*.24;win(X,f-.01,h*.52,min(.24,w*.19),.28,lit,frame,arch)
        if fl:
            box((X,f-.09,h*.52-.20),(min(.32,w*.25),.09,.07),m('#d98f62'),.015);[ball((X+(k-1)*.075,f-.10,h*.52-.145),.035,m(['#ff8fab','#ffd166','#ffffff'][(k+i)%3],.6),n=12) for k in range(3)]
    for j in range(up):[win(x+(k-.5)*w*.5,f-.01,h*.62+.5*(j+1)*.62,.22,.26,lit,frame,arch) for k in range(2)]
    if chim:box((x+w*.27,y,h+rh*.75),(.15,.15,.42),m('#d9a08a'),.025);[egg((x+w*.27+k*.05,y,h+rh*.75+.32+k*.16),(.07+.03*k,)*3,m('#ffffff'),n=16) for k in range(3)]
def fence(x0,x1,y,c='#fff3e2',h=.32):
    n=int((x1-x0)/.16)
    for i in range(n+1):X=x0+(x1-x0)*i/n;box((X,y,h/2),(.075,.03,h),m(c),.014,3);ball((X,y,h),.038,m(c),(1,.45,1),n=14)
    for z in(.3,.72):box(((x0+x1)/2,y+.02,h*z),(x1-x0,.025,.045),m(c),.01)
def lamp(x,y,h=1.5,c='#6b7fa8',g='#ffe2a0',p=2.2):
    lathe((x,y,0),[(.10,0),(.09,.05),(.045,.10),(.03,.22),(.026,h*.9)],m(c),n=24);cyl((x,y,h*.93),.075,.035,m(c),n=24);egg((x,y,h+.06),(.095,.095,.12),glow(g,p),n=24);cone(x,y,h+.14,.12,.10,m(c))
def bench(x,y,c='#d99a62',w=.8):
    for k in range(3):box((x,y-.08+k*.09,.26),(w,.075,.03),m(c),.012)
    for k in range(2):box((x,y+.15,.38+k*.11),(w,.03,.085),m(c),.012)
    for s in(-1,1):box((x+s*w*.4,y,.13),(.05,.26,.26),m('#8a7a86'),.015)
def barrel(x,y,k=1.,c='#c98a5a'):lathe((x,y,0),[(.12*k,0),(.155*k,.12*k),(.155*k,.24*k),(.12*k,.36*k),(.10*k,.36*k)],m(c),n=30);[cyl((x,y,z*k),.150*k,.03*k,m('#8f8a96'),n=30,b=.004) for z in(.08,.28)]
def pot(x,y,k=1.,c='#e0805f',c2=None):
    lathe((x,y,0),[(.07*k,0),(.15*k,.10*k),(.17*k,.20*k),(.11*k,.33*k),(.07*k,.38*k),(.095*k,.42*k),(.07*k,.42*k)],m(c),n=36)
    if c2:lathe((x,y,.16*k),[(.167*k,0),(.175*k,.03*k),(.165*k,.06*k)],m(c2),n=36)
def planter(x,y,k=1.,cols=('#ff8fab','#ffd166','#ffffff'),seed=1,pc='#e07a5f'):
    lathe((x,y,0),[(.12*k,0),(.15*k,.20*k),(.165*k,.21*k),(.165*k,.25*k),(.14*k,.25*k)],m(pc),n=32,sub=0);q=RG(seed)
    for i in range(7):a=i*2.4;egg((x+.08*k*math.cos(a),y+.06*k*math.sin(a),(.31+.05*(i%2))*k),(.085*k,.08*k,.075*k),m(['#7cc070','#8fcf7e'][i%2]),n=18)
    for i in range(6):a=i*1.05;ball((x+.10*k*math.cos(a),y-.07*k,(.36+.05*math.sin(a*2))*k),.032*k,m(cols[i%len(cols)],.6),n=12)
def lines(P,y,z,cols,n=7,sag=.16,kind='flag',half=None):
    """bunting or lanterns over the street, seamless over one loop"""
    h=half or P/2
    for q in range(-1,int(P/h)+1):
        pts=cat((q*h,y,z),((q+1)*h,y,z),sag,n*2);tube(pts,.0055,m('#8a6458'))
        for i in range(n):
            v=pts[i*2+1];c=cols[(i+q*3)%len(cols)]
            if kind=='flag':
                o=link('f',mesh([(v[0]-.075,y-.004,v[2]),(v[0]+.075,y-.004,v[2]),(v[0],y-.004,v[2]-.17)],[(0,1,2)]),m(c),smooth=False);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.014
            elif kind=='lan':lantern((v[0],v[1],v[2]-.13),.092,c,c,.75)
            elif kind=='bulb':ball((v[0],v[1],v[2]-.03),.028,glow(c,5.),n=12)
def balloons(x,y,z,cols,k=1.,n=5,seed=1):
    q=RG(seed)
    for i in range(n):a=i*2.4;X,Z=x+.16*k*math.cos(a)*(i>0),z+.14*k*math.sin(a)*(i>0);egg((X,y-.03*i,Z),(.12*k,.12*k,.145*k),mat(cols[i%len(cols)],.35,coat=.3),n=26);tube([(X,y,Z-.14*k),(x,y,z-.7*k)],.004,m('#8a6458'))
def arch(x,y,w,h,t,c,d=.3,p=None):
    """a wall piece with a round opening"""
    for s in(-1,1):box((x+s*(w/2+t/2),y,h*.5),(t,d,h),m(c),.02,3,parent=p)
    n=16;v=[];R=w/2
    for i in range(n+1):
        a=math.pi*i/n
        for r,o in((R,0),(R+t,1)):[v.append((x+r*math.cos(a),y+e*d/2,h+r*math.sin(a))) for e in(-1,1)]
    f=[]
    for i in range(n):a=i*4;b=a+4;f+=[(a,a+2,b+2,b),(a+1,b+1,b+3,a+3),(a+2,a+3,b+3,b+2),(a,b,b+1,a+1)]
    return link('ar',mesh(v,f),m(c),parent=p)
def pillar(x,y,h,r=.10,c='#fff3e2'):lathe((x,y,0),[(r*1.5,0),(r*1.5,.05),(r*1.1,.08),(r,.13),(r*.92,h-.12),(r*1.15,h-.07),(r*1.5,h-.05),(r*1.5,h),(0,h)],m(c),n=32,sub=0)
def onion(x,y,z,r,h,c,tip='#f2c14e'):lathe((x,y,z),[(r*.72,0),(r*.98,h*.14),(r,h*.30),(r*.78,h*.52),(r*.36,h*.74),(r*.10,h*.92),(0,h)],m(c),n=44);ball((x,y,z+h),r*.09,mat(tip,.3,metal=.5),n=12);cone(x,y,z+h,r*.05,h*.22,mat(tip,.3,metal=.5))
def pagoda(x,y,w,tiers,c='#f2d9c0',rc='#d9736a',lit=None,k=.55):
    z=0
    for i in range(tiers):
        W=w*(1-.2*i);box((x,y,z+k*.5),(W,W*.6,k),m(c),.03);[win(x+s*W*.26,y-W*.3-.01,z+k*.52,W*.18,k*.42,lit) for s in(-1,1)];z+=k
        lathe((x,y,z-.04),[(W*.98,.02),(W*.92,.0),(W*.60,.10),(W*.42,.22),(0,.24)],m(rc),n=4,rot=(0,0,math.pi/4),sc=(1,.72,1),sub=2);[egg((x+s*W*.56,y-W*.36,z+.03),(.035,.03,.035),m('#f2c14e'),n=12) for s in(-1,1)];z+=.13
    cone(x,y,z+.06,.05,.35,mat('#f2c14e',.35,metal=.4))
def torii(x,y,w=1.3,h=1.5,c='#ef6a55'):
    for s in(-1,1):cyl((x+s*w*.38,y,h*.5),.06,h,m(c),n=24);cyl((x+s*w*.38,y,.05),.085,.10,m('#6b5a66'),n=24)
    tube([(x-w*.62,y,h+.10),(x-w*.3,y,h+.03),(x+w*.3,y,h+.03),(x+w*.62,y,h+.10)],.075,m(c));tube([(x-w*.64,y,h+.20),(x-w*.3,y,h+.12),(x+w*.3,y,h+.12),(x+w*.64,y,h+.20)],.04,m('#6b5a66'));box((x,y,h*.80),(w*.98,.07,.09),m(c),.02)
def igloo(x,y,r=.6):
    M=m('#eef6fd');G=m('#b9d6ec');egg((x,y,0),(r,r*.85,r*.86),M,n=56);on=lambda a,t,k=1.004:(x+r*k*math.cos(t)*math.cos(a),y+r*.85*k*math.cos(t)*math.sin(a),r*.86*k*math.sin(t));T=(0,.36,.72,1.08,1.40)
    for t in T[1:]:tube([on(math.pi+math.pi*i/24,t) for i in range(25)],.011*r/.6,G)
    for j in range(4):
        n=(9,8,6,4)[j]
        for i in range(n):a=math.pi+(i+(.5 if j%2 else .15))*math.pi/n;tube([on(a,T[j]+(T[j+1]-T[j])*k/4) for k in range(5)],.010*r/.6,G)
    k=r/.6;B=m('#7fa9d6');arch(x,y-r*.80,.30*k,.15*k,.085*k,'#ffffff',.34*k);cyl((x,y-r*.80-.112*k,.15*k),.1525*k,.05*k,B,n=40,rot=(math.pi/2,0,0),b=0);box((x,y-r*.80-.106*k,.075*k),(.303*k,.048*k,.15*k),B,.0,1)
def snowman(x,y,k=1.):
    for r,z in((.22,.18),(.165,.46),(.125,.69)):ball((x,y,z*k),r*k,m('#ffffff'),n=30)
    [ball((x+s*.045*k,y-.115*k,.72*k),.017*k,m('#3a2119',.3),n=10) for s in(-1,1)];o=cone(x,y-.12*k,.68*k,.022*k,.12*k,m('#ff9a4a'));o.rotation_euler=(math.pi/2,0,0);lathe((x,y,.56*k),[(.13*k,0),(.15*k,.02*k),(.15*k,.06*k),(.12*k,.08*k)],m('#f2736b'),n=28);cyl((x,y,.80*k),.15*k,.025*k,m('#6b7fa8'),n=26);cyl((x,y,.88*k),.095*k,.15*k,m('#6b7fa8'),n=26,b=.02)
def tent(x,y,w=1.2,h=.85,c=('#ffb35c','#ffe0a6')):
    o=link('t',mesh([(x-w/2,y-.35,0),(x+w/2,y-.35,0),(x,y-.30,h),(x-w/2,y+.5,0),(x+w/2,y+.5,0),(x,y+.45,h)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)]),m(c[0]),smooth=False);bev(o,.03,3);o=link('t2',mesh([(x-w*.16,y-.375,0),(x+w*.16,y-.375,0),(x,y-.33,h*.72)],[(0,1,2)]),m(c[1]),smooth=False);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.02
def fire(x,y,k=1.):
    for i in range(5):a=i*1.26;cyl((x+.08*k*math.cos(a),y+.06*k*math.sin(a),.05*k),.035*k,.34*k,m('#a9714a'),n=14,rot=(0,1.25,a))
    for r,h,c,p in((.13,.40,'#ff8a3a',2.),(.085,.28,'#ffc24a',3.),(.045,.17,'#fff0a0',4.)):lathe((x,y-.02*p,.06*k),[(r*.6*k,0),(r*k,h*.24*k),(r*.72*k,h*.55*k),(r*.2*k,h*.88*k),(0,h*k)],glow(c,p*.7),n=26)
    point((x,y-.2,.4*k),7*k,'#ffb060',.1)
def hotair(x,y,z,k=1.,cols=('#f2867c','#fff3df')):
    n=10
    for i in range(n):
        a0=2*math.pi*i/n;v=[];f=[];U,V=5,14;prof=[(.10,-.50),(.26,-.34),(.42,-.12),(.50,.10),(.47,.30),(.33,.47),(.14,.555),(0,.57)]
        for j in range(V+1):
            t=j/V*(len(prof)-1);q=min(int(t),len(prof)-2);u=t-q;r,h=mix(prof[q][0],prof[q+1][0],u),mix(prof[q][1],prof[q+1][1],u)
            for i2 in range(U+1):a=a0+2*math.pi/n*i2/U;R=r*(1+.035*math.sin(math.pi*i2/U));v.append((R*math.cos(a)*k,R*math.sin(a)*k,h*k))
        f=[(j*(U+1)+i2,j*(U+1)+i2+1,(j+1)*(U+1)+i2+1,(j+1)*(U+1)+i2) for j in range(V) for i2 in range(U)];o=link('ha',mesh(v,f),m(cols[i%len(cols)]),(x,y,z));s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=1
    for s in(-1,1):tube([(x+s*.10*k,y,z-.50*k),(x+s*.07*k,y,z-.70*k)],.006*k,m('#8a6458'))
    box((x,y,z-.77*k),(.19*k,.16*k,.15*k),m('#c98f5a'),.03*k)
def ferris(x,y,r=.9,cols=('#ff8f8a','#ffd166','#8fd0b4','#9fb4f0','#f7a8d0')):
    for s in(-1,1):tube([(x+s*r*.5,y+.1,0),(x,y+.05,r*1.18)],.035,m('#fff6ec'))
    for R in(r,r*.62):tube([(x+R*math.cos(a*math.pi/12),y,r*1.18+R*math.sin(a*math.pi/12)) for a in range(24)],.022,m('#fff6ec'),cyc=True)
    for i in range(10):a=i*math.pi/5+.15;X,Z=x+r*math.cos(a),r*1.18+r*math.sin(a);tube([(x,y,r*1.18),(X,y,Z)],.010,m('#fff6ec'));egg((X,y-.05,Z-.11),(.095,.08,.085),m(cols[i%5]),n=20);egg((X,y-.05,Z-.045),(.11,.09,.035),m('#fffaf2'),n=20)
    ball((x,y-.05,r*1.18),.08,m('#ffd166'),n=20)
def pyramid(x,y,w,h,c1,c2,n=7):
    for i in range(n):W=w*(1-i/n);box((x,y,h*(i+.5)/n),(W,W*.6,h/n*1.02),m([c1,c2][i%2],.9),.025,3)
def column_row(x0,n,st,y,h,c):[pillar(x0+i*st,y,h,.09,c) for i in range(n)];box((x0+(n-1)*st/2,y,h+.06),((n-1)*st+.36,.34,.14),m(c),.03)
def stall(x,y,i=0,**k):S=[(['#4bb3a6','#fff3e0'],'','boba','#f4c56b'),(['#ff9a4d','#fff3e0'],'','fruit','#e98a96'),(['#ee5f58','#fff3e0'],'','fruit','#8fc9d9'),(['#7d6bd0','#fff3e0'],'','bao','#f3b0a0')][i%4];return S
