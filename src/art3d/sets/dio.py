# single toys on a see-through floor: the three stages of the home page, buildings, the cart, floating islands.
# python3 dio.py name,name|all outdir scale samples    writes name.png and dio.json (metres: width, up, down)
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from scenes3d import *
import props;WIN0=props.win
D={}
def toy(name,w,up,down=.35,light=None,pitch=12.,catch=True,feet=0.,ex=0.):
    def q(f):D[name]=dict(f=f,w=w,up=up,down=down,light=light or toyl,pitch=pitch,catch=catch,feet=feet,ex=ex);return f
    return q
def toyl():sky(((-1,'#f6dccb'),(-.02,'#fff0e4'),(.05,'#f3f3fb'),(1,'#dfe9f7')),.72);sun((.46,.66,-.74),1.95,'#ffefd6',11);sun((-.7,.5,-.3),.30,'#ffd9ec',30)
def podium(r,c1,c2,top,h=.30,trim='#fffaf2',bulbs=None):
    """two round steps like a cake stand"""
    cyl((0,0,.065),r*1.13,.13,m(trim),n=110,b=.035,seg=5);cyl((0,0,.10+h/2),r*1.0,h,m(c1),n=110,b=.05,seg=6)
    n=28
    for i in range(n):a=TAU*i/n;egg((r*.985*math.cos(a),r*.985*math.sin(a),.10+h*.80),(r*.112,r*.112,.085),m([c2,trim][i%2]),n=18)
    k=22
    for i in range(k):a=TAU*(i+.5)/k;ball((r*1.125*math.cos(a),r*1.125*math.sin(a),.07),.028,glow(bulbs or '#ffe49a',2.2),n=12)
    lathe((0,0,.12+h-.035),[(r*.965,0),(r*.955,.05),(r*.90,.075),(0,.08)],m(top,.92),n=96);return .12+h+.045
def on(z,fn):
    """builds fn on a floor z higher"""
    sc=bpy.context.scene.collection;a=set(sc.objects);fn()
    for o in list(sc.objects):
        if o not in a and o.parent is None:o.location.z+=z
def garden_(r,n=16,c=('#8fd07a','#a5de90'),fl=('#ff8fab','#ffd34d','#ffffff','#c4a5f7'),front=True,seed=1):
    for i in range(n):
        a=TAU*(i+.5)/n;X,Y=r*.84*math.cos(a),r*.84*math.sin(a)
        if Y<0 and not front and abs(X)<r*.55:continue
        bush(X,Y,.105+.03*sr(i+seed),c,fl[i%len(fl):i%len(fl)+1],i)
LW='#ffcf6a'
def win(x,y,z,w,h,lit=None,frame='#fff6ec',arch=False,p=None):
    if lit!='W' and lit!='#fff0b8':return WIN0(x,y,z,w,h,lit,frame,arch,p)
    g=mat('#ffd98f',.35,emit='#ffc25a',power=.42,coat=.3);box((x,y,z),(w+.06,.05,h+.06),m(frame),.02,3);box((x,y-.02,z),(w,.04,h),g,.02,3)
    if arch:cyl((x,y+.004,z+h/2),w/2+.03,.05,m(frame),n=30,rot=(math.pi/2,0,0),b=.0);cyl((x,y-.017,z+h/2),w/2,.04,g,n=30,rot=(math.pi/2,0,0),b=.0)
    if w>.2:box((x,y-.046,z),(.022,.02,h),m(frame),.004,2);box((x,y-.046,z),(w,.02,.022),m(frame),.004,2)
import props2;props.win=props2.win=win
def princess():
    c='#ffd3e2';d='#ffeaf2'
    # keep, wall, gate house
    tower(0,.42,.56,1.55,d,'#a98af0','#ffd34d','W');tower(-.40,.22,.40,1.12,c,'#ff8fb4','#7fd0e6','W');tower(.42,.24,.40,1.20,c,'#ff8fb4','#7fd0a8','W')
    box((0,.10,.36),(1.24,.46,.72),m(c),.03);[box((-.54+.18*i,-.10,.765),(.105,.10,.11),m(d),.02) for i in range(7)];box((0,-.125,.70),(1.26,.03,.05),m('#ffc4d9'),.012)
    for s in(-1,1):tower(s*.70,-.02,.32,.80,d,'#c9a5f7','#ffb35c' if s<0 else '#ff8fab','W')
    arch(0,-.16,.34,.30,.07,'#ffffff',.10);door(0,-.135,.33,.46,'#c97fa6');[box((k*.055,-.172,.23),(.012,.012,.40),m('#a9608a'),.003) for k in(-1,0,1)]
    for s in(-1,1):win(s*.36,-.135,.42,.14,.17,'W',arch=True)
    # heart over the gate
    for s in(-1,1):egg((s*.042,-.15,.665),(.052,.03,.052),mat('#ff5f86',.35,coat=.3),(0,s*.5,0),18)
    o=cone(0,-.15,.655,.082,.10,mat('#ff5f86',.35,coat=.3));o.rotation_euler=(math.pi,0,0);o.scale=(1,.32,1)
@toy('st_castle',2.72,3.05,.34)
def _():
    z=podium(1.,'#d9c4fa','#b99af0','#a9e08e')
    def f():
        princess();garden_(1.,18,front=False)
        for i in range(9):t=i/8;box((.02*math.sin(i*2),-.24-.62*t,.012),(.30+.10*t,.075,.03),m(['#fff0d9','#f7e0c4'][i%2]),.012,3)
        for s in(-1,1):[flower(s*(.28+.11*j),-.50-.13*(j%2)-.05*j,['#ff8fab','#ffd34d','#ffffff'][j%3],.13,1.3) for j in range(4)];lathe((s*.86,-.20,0),[(.02,0),(.10,.0),(.105,.10),(.07,.26),(0,.36)],m('#7cc97a'),n=24)
    on(z,f)
@toy('st_cart',2.72,2.62,.34)
def _():
    z=podium(1.,'#ffb0a0','#ff8f86','#ffe9c4')
    def f():
        # a big half round sign with rays behind the cart
        R=.98;n=14
        for i in range(n):
            a0=math.pi*i/n;v=[(0,.62,.42)]+[(R*math.cos(a0+math.pi/n*j/5),.62,.42+R*math.sin(a0+math.pi/n*j/5)) for j in range(6)];o=link('r',mesh(v,[(0,j+1,j+2) for j in range(5)]),m(['#fff6e4','#ffd9a0'][i%2]),smooth=False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.05
        tube([(R*math.cos(a),.60,.42+R*math.sin(a)) for a in[math.pi*j/30 for j in range(31)]],.055,m('#ff9f94'));[ball((R*math.cos(a),.545,.42+R*math.sin(a)),.030,glow('#fff0b0',3.),n=12) for a in[math.pi*(j+.5)/15 for j in range(15)]]
        box((0,.62,.21),(1.90,.05,.44),m('#ffe4b4'),.01);[box((s*.98,.62,.22),(.13,.12,.44),m('#ff9f94'),.03) for s in(-1,1)];
        for s in(-1,1):planter(s*.80,.10,1.15,('#ff8fab','#ffd166','#ffffff'),3+s,'#7fc4b4')
        for i in range(26):a=i*2.4;ball((.86*math.sqrt(sr(i))*math.cos(a),-.2+.55*math.sqrt(sr(i))*math.sin(a)-.1,.0),.018,m(['#ffb0a0','#fff','#ffcf8a'][i%3]),n=8)
    on(z,f)
def slide3(x,y,k=1.,c='#ff7fa0'):
    for a in(-1,1):
        for b in(0,1):cyl((x+a*.13*k,y+b*.24*k,.45*k),.022*k,.9*k,m('#7fc4e6'),n=14)
    [tube([(x-.13*k,y-.01,z*k),(x+.13*k,y-.01,z*k)],.014*k,m('#fff6ea')) for z in(.14,.28,.42,.56)];box((x,y+.12*k,.66*k),(.34*k,.32*k,.04*k),m('#ffd34d'),.012);cone(x,y+.12*k,.90*k,.30*k,.26*k,m('#ffb35c'),n=4)
    pts=[(x+.17*k,y+.05*k,.68*k),(x+.34*k,y+.02*k,.62*k),(x+.52*k,y,.36*k),(x+.70*k,y-.02,.15*k),(x+.90*k,y-.03,.11*k)];n=30;P2=[];import mathutils
    from mathutils.geometry import interpolate_bezier
    Q=[Vector(p) for p in pts];C=[]
    for i in range(n+1):
        t=i/n*(len(Q)-1);j=min(int(t),len(Q)-2);u=t-j;p0,p1,p2,p3=Q[max(j-1,0)],Q[j],Q[j+1],Q[min(j+2,len(Q)-1)];C.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3))
    v=[];f=[];w=.10*k;H=.06*k
    for q in C:v+=[(q.x,q.y-w,q.z+H),(q.x,q.y-w*.8,q.z),(q.x,q.y+w*.8,q.z),(q.x,q.y+w,q.z+H)]
    for i in range(n):f+=[(4*i+a,4*i+4+a,4*i+5+a,4*i+1+a) for a in range(3)]
    o=link('sl',mesh(v,f),m(c,.45,coat=.3));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.028*k;[tube([(C[i].x,C[i].y+s*w,C[i].z+H) for i in range(0,n+1,2)],.018*k,m('#ffd9e4')) for s in(-1,1)]
def cornbox3(x,y,k=1.):
    n=12
    for i in range(n):
        a0,a1=TAU*i/n,TAU*(i+1)/n;r0,r1=.17*k,.24*k;v=[(x+r*math.cos(a),y+r*math.sin(a),h) for r,h in((r0,0),(r1,.42*k)) for a in(a0,(a0+a1)/2,a1)];link('c',mesh(v,[(0,1,4,3),(1,2,5,4)]),m(['#ff6a66','#fffaf2'][i%2]))
    q=RG(5)
    for i in range(34):a=i*2.4;t=math.sqrt((i+.5)/34);r=.23*k*t;c=(x+r*math.cos(a),y+r*math.sin(a),(.44+.12*(1-t*t)+.02*q.random())*k);[ball((c[0]+q.uniform(-.03,.03)*k,c[1]+q.uniform(-.03,.03)*k,c[2]+q.uniform(-.015,.03)*k),.038*k,m(['#fffaf0','#fff0cf','#ffe6b0'][(i+j)%3]),n=12) for j in range(3)]
@toy('st_park',2.72,2.62,.34)
def _():
    z=podium(1.,'#a9e0d3','#7fc9b8','#b5e69a')
    def f():
        ferris(-.16,.42,.70);slide3(-.72,-.20,1.0);cornbox3(.55,-.30,1.12)
        for i,(X,Y,Z,c) in enumerate(((.62,.30,1.35,'#ff7f8f'),(.84,.26,1.12,'#ffd34d'),(.46,.34,1.62,'#8fb0f7'),(.80,.36,1.60,'#7fd0a8'))):egg((X,Y,Z),(.145,.145,.175),mat(c,.32,coat=.4),n=30);tube([(X,Y,Z-.17),(.66,.16,.55),(.66,.10,.04)],.006,m('#8a6458'));cone(X,Y,Z-.205,.03,.035,m(c))
        garden_(1.,18,front=False);[flower(-.10+.13*j,-.62-.06*(j%2),['#ff8fab','#ffd34d','#ffffff'][j%3],.12,1.3) for j in range(4)]
    on(z,f)
@toy('clinic',2.9,2.30,.22)
def _():
    box((0,.15,.62),(2.0,1.1,1.24),m('#fff0dd'),.05,5);box((0,.13,.07),(2.10,1.2,.14),m('#f2cdb4'),.03)
    o=link('r',mesh([(-1.22,-.60,1.20),(1.22,-.60,1.20),(1.22,.86,1.20),(-1.22,.86,1.20),(-.84,.13,1.80),(.84,.13,1.80)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(0,3,2,1)]),m('#6fcbb6'),smooth=False);bev(o,.06,5)
    for r in range(4):t=(r+.5)/4;y=-.62+.73*t;z=1.235+.58*t;w=1.18-.36*t;[egg((-w+(2*w)*(i+.5)/12,y-.012,z),(w/12*1.04,.10,.045),m(['#7ed6c2','#6cc9b4'][(i+r)%2]),(-.62,0,0),16) for i in range(12)]
    n=11
    for i in range(n):X=-1.16+2.32*(i+.5)/n;a=box((X,-.74,1.10),(2.32/n,.34,.035),m(['#fffaf2','#7fd3c0'][i%2]),.012);a.rotation_euler=(.36,0,0);egg((X,-.905,1.015),(2.32/n/2,.03,.062),m(['#fffaf2','#7fd3c0'][i%2]),n=16)
    arch(0,-.43,.46,.50,.07,'#ffffff',.10);door(0,-.40,.45,.72,'#ff9a88');win(0,-.44,.56,.24,.18,'#fff0b8',arch=True)
    for s in(-1,1):win(s*.62,-.405,.60,.46,.42,'#fff0b8');box((s*.62,-.50,.34),(.60,.16,.11),m('#ffb0c4'),.03);on(.36,lambda s=s:[bush(s*.62+(j-1)*.17,-.50,.085,('#7cc070','#94d484'),['#ff8fab','#ffd34d','#ffffff'][j:j+1],j) for j in range(3)])
    # round sign with a heart and a cross
    cyl((0,-.36,1.80),.33,.12,m('#fffaf2'),n=56,rot=(math.pi/2,0,0),b=.03);tube([(.33*math.cos(a),-.40,1.80+.33*math.sin(a)) for a in[j*TAU/40 for j in range(40)]],.032,m('#ff9fb4'),cyc=True);R=mat('#ff5f86',.35,coat=.35)
    for s in(-1,1):egg((s*.085,-.43,1.845),(.108,.05,.108),R,(0,s*.5,0),26)
    o=cone(0,-.43,1.85,.182,.235,R,n=40);o.rotation_euler=(math.pi,0,0);o.scale=(1,.27,1);box((0,-.488,1.80),(.15,.02,.052),m('#ffffff'),.008);box((0,-.489,1.80),(.052,.022,.15),m('#ffffff'),.008)
    for s in(-1,1):planter(s*.40,-.66,1.05,('#ff8fab','#ffd166','#ffffff'),5+s,'#7fc4e6')
    for i in range(3):box((0,-.62-.10*i,.045-.012*i),(.62+.10*i,.14,.06),m('#ffe9d3'),.02)
if __name__=='__main__':
    names,out,sc,spp=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]);os.makedirs(out,exist_ok=True);J=HERE+'/dio.json'
    import glob
    for g_ in sorted(glob.glob(HERE+'/dio_*.py')):exec(open(g_).read())
    for k in(list(D) if names=='all' else names.split(',')):
        q=D[k];t=time.time()
        try:
            reset();S.by=0;q['f']();q['light']()
            if q['catch']:
                o=link('sc',mesh([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]),m('#ffffff'),smooth=False);o.is_shadow_catcher=True
            ortho(-q['w']/2,q['w']*UM,q['up']*UM,q['down']*UM,math.radians(q['pitch']),q['feet']);W,H=int(q['w']*UM*sc),int((q['up']+q['down'])*UM*sc);sys.stdout.flush();render(f'{out}/{k}.png',W,H,spp,view='Standard',look='None',ex=q['ex'],film=True)
            d=json.load(open(J)) if os.path.exists(J) else {};d[k]=[q['w'],q['up'],q['down']];json.dump(d,open(J,'w'));print('OK',k,round(time.time()-t,1),'s',flush=True)
        except Exception as e:
            import traceback;print('BAD',k,repr(e)[:300]);traceback.print_exc(limit=-3)
