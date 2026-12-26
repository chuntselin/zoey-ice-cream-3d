# the night market at dusk: ground, stalls, lanterns, houses, her cart. python3 market.py out.png width samples
from kit import *
import numpy as np
try:from zoeymesh import girl      # 只有單獨畫夜市那張圖才需要
except Exception:girl=None
R=random.Random(4);CO,CR='#ee5f58','#fff3e0'
def ground():
    o=box((0,8,-.05),(40,40,.1),mat('#b98f86'),.0);m=bpy.data.materials.new('pave');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];t=n.nodes.new('ShaderNodeTexCoord');k=n.nodes.new('ShaderNodeTexBrick');k.offset=.5;k.inputs['Scale'].default_value=1.;k.inputs['Mortar Size'].default_value=.012;k.inputs['Mortar Smooth'].default_value=.6;k.inputs['Brick Width'].default_value=.46;k.inputs['Row Height'].default_value=.30;k.inputs['Color1'].default_value=hx('#e6b79f');k.inputs['Color2'].default_value=hx('#d79c93');k.inputs['Mortar'].default_value=hx('#9c6a70');n.links.new(t.outputs['Object'],k.inputs['Vector']);z=n.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=3.;z.inputs['Detail'].default_value=6;n.links.new(t.outputs['Object'],z.inputs['Vector']);x=n.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='SOFT_LIGHT';x.inputs[0].default_value=.55;n.links.new(k.outputs['Color'],x.inputs[6]);n.links.new(z.outputs['Color'],x.inputs[7]);n.links.new(x.outputs[2],b.inputs['Base Color']);u=n.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.55;u.inputs['Distance'].default_value=.012;u.invert=True;n.links.new(k.outputs['Fac'],u.inputs['Height']);n.links.new(u.outputs['Normal'],b.inputs['Normal']);r=n.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.35;r.inputs[2].default_value=.65;r.inputs[3].default_value=.22;r.inputs[4].default_value=.52;n.links.new(z.outputs['Fac'],r.inputs[0]);n.links.new(r.outputs[0],b.inputs['Roughness']);o.data.materials.clear();o.data.materials.append(m)
def emp(c,rot=0.,sc=1.):e=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(e);e.location=c;e.rotation_euler=(0,0,rot);e.scale=(sc,)*3;return e
def bulb(c,p,pw=5.):tube([c,(c[0],c[1],c[2]+.10)],.004,mat('#5a3b33'),parent=p);ball(c,.030,mat('#fff0c8',.3,emit='#ffd98a',power=9.),parent=p,n=16)
def goods(kind,w,z,p):
    n=int(w/.17)
    if kind=='boba':
        for i in range(n):
            x=-w/2+.12+i*.17;c=R.choice(['#c98a5a','#f3b6c4','#a9cf8b','#e9c79a']);lathe((x,-.13,z),[(.036,0),(.048,.13)],mat(c,.25,.2,coat=.6),n=24,parent=p,sub=0);ball((x,-.13,z+.13),.048,mat('#ffffff',.2,coat=.5),(1,1,.55),n=20,parent=p);tube([(x,-.13,z+.10),(x+.015,-.13,z+.23)],.008,mat(R.choice(['#ff6f8d','#4fb6c9','#ffcf4d'])),parent=p)
            for k in range(5):ball((x+.026*math.cos(k*1.3),-.13-.036,z+.02+.012*(k%2)),.009,mat('#2c1a18',.3),n=10,parent=p)
    elif kind=='fruit':
        for i in range(int(w/.30)):
            x=-w/2+.18+i*.30;c,s=[('#ffb320',(1.15,.9,.85)),('#ef3f4c',(1,1,1)),('#8fc44a',(1,1,1)),('#ff8a3c',(1,1,1))][i%4];box((x,-.12,z+.035),(.27,.24,.07),mat('#c98650',.7),.012,parent=p)
            for a,b,d in((-.08,-.05,0),(0,-.06,0),(.08,-.05,0),(-.08,.05,0),(0,.05,0),(.08,.05,0),(-.04,0,.055),(.04,0,.055),(0,0,.10)):ball((x+a,-.12+b,z+.085+d),.045,mat(c,.35,.25,coat=.3),s,(0,.4,R.random()*3),20,p)
    elif kind=='bao':
        for i in range(int(w/.34)):
            x=-w/2+.2+i*.34
            for k in range(2+i%2):lathe((x,-.10,z+k*.085),[(.125,0),(.13,.01),(.13,.07),(.12,.08)],mat('#d9a566',.7),n=32,parent=p,sub=0)
            t=z+(2+i%2)*.085
            for a in range(3):lathe((x+.055*math.cos(a*2.1),-.10+.055*math.sin(a*2.1),t),[(.0,0),(.045,.004),(.05,.03),(.03,.055),(.008,.066),(0,.068)],mat('#fff5ea',.55,.4),n=20,parent=p)
    elif kind=='candy':
        box((0,-.10,z+.05),(w*.8,.2,.10),mat('#f7d9a8',.8),.03,parent=p)
        for i in range(int(w/.11)):
            x=-w*.36+i*.105;a=R.uniform(-.14,.14);y=-.10+R.uniform(-.05,.05);tube([(x,y,z+.08),(x+a*.30,y-.03,z+.42)],.005,mat('#d9b27c'),parent=p)
            for k in range(4):q=.42+k*.18;ball((x+a*.30*q,y-.03*q,z+.08+.34*q),.027,mat('#e02a35',.12,.2,coat=1.),n=18,parent=p)
def stall(c,rot,w,cols,label,kind,body,sign='#fff4dc',ink='#c8323a',animal=None,h=1.62):
    p=emp(c,rot);wood=mat('#b06f45',.55);box((0,0,.40),(w,.56,.74),mat(body,.6),.03,parent=p);n=int(w/.19)
    for i in range(n):box((-w/2+w*(i+.5)/n,-.285,.40),(w/n-.02,.02,.62),mat(body,.55),.008,parent=p)
    box((0,-.02,.79),(w+.10,.68,.045),wood,.016,parent=p)
    for sx in(-1,1):
        for y in(-.30,.28):cyl((sx*(w/2-.03),y,1.18),.016,.82,mat('#fff6e8',.4),n=16,b=.0,parent=p)
    awning((0,-.12,h+.05),w+.24,.90,.20,cols,int((w+.24)/.155),.12,p);box((0,.30,1.16),(w,.02,.74),mat('#7a3f4e',.7),.005,parent=p);box((0,.24,1.20),(w*.9,.14,.02),wood,.006,parent=p)
    for i in range(int(w/.14)):
        x=-w*.42+i*.14;lathe((x,.23,1.21),[(.030,0),(.036,.02),(.036,.085),(.020,.10),(.020,.12)],mat(R.choice(['#ff9fb2','#ffd166','#8ad1c2','#b9a5ec','#fff0dd']),.3,coat=.5),n=20,parent=p,sub=0)
    goods(kind,w-.1,.812,p);[bulb((x,-.22,1.36),p) for x in(-w*.3,0,w*.3)];sb=len(label)*.215+.12;box((0,-.42,h+.205),(sb,.07,.27),mat(sign,.4,emit=sign,power=1.1),.03,parent=p);box((0,-.40,h+.205),(sb+.05,.06,.32),mat(cols[0],.4),.035,parent=p);text(label,(0,-.460,h+.20),.20,mat(ink,.4),parent=p,d=.006)
    a=math.cos(rot),math.sin(rot);point((c[0]+a[1]*.10,c[1]-a[0]*.10,c[2]+1.32),9.,'#ffcf8a',.12)
    if animal:
        col,ear=animal;q=emp((w*.12,.10,0),0,1);q.parent=p;m=mat(col,.75,.1,sheen=.4);ball((0,.05,.92),.20,m,(1,.85,1.1),parent=q);ball((0,.0,1.20),.17,m,(1.08,.95,.95),parent=q);[ball((s*.062,-.150,1.215),.022,mat('#20120f',.1,coat=1.),n=14,parent=q) for s in(-1,1)];ball((0,-.158,1.165),.045,mat('#fff2e2',.7),(1.3,.6,.9),n=18,parent=q);ball((0,-.190,1.180),.014,mat('#5a2c2a',.3),(1.3,1,.9),n=12,parent=q)
        for s in(-1,1):
            if ear=='cat':cyl((s*.10,.0,1.36),.055,.12,m,.004,24,(0,s*.35,0),.0,q)
            else:ball((s*.115,.0,1.335),.052,m,n=18,parent=q)
        box((0,-.10,.98),(.20,.12,.24),mat('#fff7ec',.8),.05,parent=q)
    return p
def cart(c,rot=0.,sc=1.):
    p=emp(c,rot,sc);wood=mat('#b5683a',.45,coat=.25);cream=mat('#ffe7c4',.42,.05,coat=.2);mint=mat('#6cc7a6',.42,coat=.2);red=mat(CO,.4,coat=.3);gold=mat('#f2b632',.22,metal=.85)
    box((0,0,.52),(1.02,.52,.40),cream,.05,6,parent=p);box((0,0,.335),(1.06,.56,.12),mint,.03,parent=p);box((0,0,.395),(1.065,.565,.018),mat('#ffffff',.4),.006,parent=p)
    box((0,-.268,.565),(.60,.03,.20),mat('#ffffff',.35,coat=.4),.055,6,parent=p);box((0,-.262,.565),(.645,.024,.245),red,.07,6,parent=p);text('Zoey',(0,-.292,.560),.175,red,parent=p,d=.008,bevel=.004)
    for s in(-1,1):ball((s*.41,-.262,.565),.034,red,(1,.35,1),n=20,parent=p)
    box((0,0,.745),(1.14,.63,.05),wood,.02,parent=p)
    for sx in(-1,1):
        for y in(-.25,.25):cyl((sx*.50,y,1.13),.016,.75,mat('#fff8ec',.35,coat=.3),n=18,b=0,parent=p);ball((sx*.50,y,.785),.028,gold,n=18,parent=p)
    awning((0,-.02,1.60),1.30,.86,.17,[CO,CR],8,.13,p,thick=.014);tube([(-.66,.41,1.60),(.66,.41,1.60)],.016,mat('#fff8ec',.4),parent=p)
    for i in range(3):box((0,-.20+i*.2,1.53-.0*i),(1.0,.014,.014),wood,.003,parent=p)
    for sx in(-1,1):
        for y in(-.315,.315):
            q=emp((sx*.33,y,.205));q.parent=p;tube([(.172*math.cos(a),0,.172*math.sin(a)) for a in[i*2*math.pi/16 for i in range(16)]],.026,mat('#8a3b34',.4,coat=.3),q,True);tube([(.150*math.cos(a),-.004,.150*math.sin(a)) for a in[i*2*math.pi/16 for i in range(16)]],.012,mat('#fff1dc',.4),q,True)
            for i in range(8):a=i*math.pi/4;tube([(.03*math.cos(a),0,.03*math.sin(a)),(.155*math.cos(a),0,.155*math.sin(a))],.009,mat('#fff1dc',.4),q)
            cyl((0,0,0),.036,.055,gold,rot=(math.pi/2,0,0),parent=q)
    tube([(-.52,-.20,.70),(-.66,-.20,.74),(-.76,-.20,.86),(-.78,-.20,.88)],.018,wood,p);tube([(-.52,.20,.70),(-.66,.20,.74),(-.76,.20,.86),(-.78,.20,.88)],.018,wood,p);tube([(-.78,-.23,.88),(-.78,.23,.88)],.022,red,p)
    for i,(c_,l) in enumerate((('#ef4b77','#ffd0dc'),('#ffae1f','#ffe6b0'),('#7db84a','#dff0c4'))):
        x=-.36+i*.20;lathe((x,-.14,.772),[(.060,0),(.071,.012),(.074,.08),(.070,.135),(.052,.158),(.052,.172)],mat(c_,.12,.15,coat=1.),n=40,parent=p);lathe((x,-.14,.944),[(.060,0),(.060,.022),(.020,.034),(.014,.052),(0,.056)],mat('#fff8ee',.35,coat=.4),n=32,parent=p);cyl((x,-.217,.852),.036,.006,mat('#fffdf7',.5),rot=(math.pi/2,0,0),parent=p,b=.002);ball((x,-.222,.852),.020,mat(c_,.3),(1,.3,1),n=16,parent=p);tube([(x+.070,-.14,.895),(x+.108,-.14,.880),(x+.108,-.14,.825),(x+.070,-.14,.812)],.009,mat(l,.2,coat=.6),p)
    for i,c_ in enumerate(('#f8a8c6','#fff1cf','#a8dcc0')):
        x=.20+i*.0;x=.215+i*.155-.0;
        if i<2:
            cyl((x,-.10,.805),.070,.07,mat('#d9dee3',.18,metal=.9),r2=.076,parent=p)
            for k in range(6):a=k*1.05;ball((x+.034*math.cos(a),-.10+.034*math.sin(a),.850),.032,mat(c_,.5,.4),n=20,parent=p)
            ball((x,-.10,.875),.040,mat(c_,.5,.4),n=22,parent=p)
    q=emp((.44,-.33,1.26));q.parent=p;lathe((0,0,0),[(.075,0),(.066,.012),(.046,.05),(.040,.09),(.022,.112),(0,.118)],gold,n=36,parent=q);ball((0,0,-.006),.017,mat('#c9861c',.3,metal=.8),n=16,parent=q);tube([(0,0,.115),(0,0,.165)],.006,mat('#d9433f'),q);return p
def tower(c,h):
    p=emp(c);k=h/10.;m=mat('#6fb3b8',.35,emit='#7fd6d0',power=.10);g=mat('#ffe3a0',.4,emit='#ffd27a',power=2.2);box((0,0,.9*k),(2.0*k,2.0*k,1.8*k),m,.05*k,parent=p)
    for i in range(8):
        z=(1.8+i*.78)*k
        o=lathe((0,0,z),[(.70*k,0),(.94*k,.70*k),(.94*k,.76*k)],m,n=4,rot=(0,0,math.pi/4),parent=p,sub=0);o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons));bev(o,.03*k,2);box((0,0,z+.74*k),(1.36*k,1.36*k,.05*k),g,.01*k,parent=p)
    box((0,0,8.25*k),(.62*k,.62*k,.5*k),m,.04*k,parent=p);box((0,0,8.7*k),(.36*k,.36*k,.5*k),m,.04*k,parent=p);cyl((0,0,9.4*k),.05*k,1.2*k,g,r2=.015*k,parent=p,b=0)
def house(c,s,col,seed):
    r=random.Random(seed);box((c[0],c[1],s[2]/2),s,mat(col,.7),.08);nx,nz=max(2,int(s[0]/.55)),max(2,int(s[2]/.62));on=mat('#ffe2a0',.5,emit='#ffcf78',power=3.2);off=mat('#8f86c4',.35)
    for i in range(nx):
        for j in range(nz):
            if j==0:continue
            x=c[0]-s[0]/2+s[0]*(i+.5)/nx;z=s[2]*(j+.5)/nz;box((x,c[1]-s[1]/2,z),(.27,.04,.34),on if r.random()<.62 else off,.02);box((x,c[1]-s[1]/2-.01,z-.20),(.34,.09,.035),mat('#fff1e0',.6),.01)
def cloud(c,k,seed):
    r=random.Random(seed);m=mat('#ffd9d6',.9,.3)
    for i in range(9):t=i/8-.5;ball((c[0]+t*2.6*k,c[1]+r.uniform(-.2,.2),c[2]+r.uniform(-.05,.05)*k),k*(.55*(1-1.5*t*t)+.10*r.random()+.12),m,(1.1,.8,.8),n=24)
def build(quick=False):
    s=reset();ground()
    stall((-2.55,2.15,0),.20,1.75,['#4bb3a6','#fff3e0'],'珍珠奶茶','boba','#f4c56b',ink='#a8482f',animal=('#c99663','cat'));stall((-.10,3.55,0),.02,1.85,['#ff9a4d','#fff3e0'],'糖葫蘆','candy','#e98a96',ink='#d0303a',animal=('#f2ddc0','bear'))
    stall((2.06,3.35,0),-.08,1.85,['#ee5f58','#fff3e0'],'芒果冰','fruit','#8fc9d9',ink='#e07a10',animal=('#8d6b58','bear'));stall((3.15,1.95,0),-.26,1.75,['#7d6bd0','#fff3e0'],'小籠包','bao','#f3b0a0',ink='#5a47b0',animal=('#e8b06a','cat'))
    for (x,y,w,h,col,sd) in((-6.4,8.5,2.6,4.4,'#f3b7a6',1),(-3.9,10.5,2.4,5.2,'#a9a6df',2),(-1.6,12.5,2.2,3.9,'#f7cf9a',3),(5.9,8.5,2.8,4.8,'#f0a7b5',4),(3.7,11.5,2.4,3.8,'#9fc7dc',5),(8.8,10,3,6,'#b7a3dd',6),(-9.6,10,3.2,5.6,'#9fc7dc',7)):house((x,y,0),(w,1.6,h),col,sd)
    tower((2.0,34,0),9.2);cloud((-7.5,38,8.2),1.6,3);cloud((9.5,40,9.4),1.9,5);cloud((-1.5,44,10.6),1.2,8);ball((-4.6,46,10.4),1.15,mat('#fff3c8',.6,emit='#ffeeb8',power=1.5),n=40)
    cart((-.86,.50,0),.10)
    for a,b,sag,n,r in(((-2.7,.95,2.06),(3.1,.85,2.10),.17,9,.080),((-3.3,2.3,2.42),(3.7,2.3,2.46),.20,10,.085),((-4,4.4,2.95),(4.4,4.4,3.0),.25,11,.09)):
        P=cat(a,b,sag,n*2);tube(P,.0045,mat('#6b3f3a'));cols=[('#e8392f','#ff6a35'),('#ffb52e','#ffae3a'),('#e8392f','#ff6a35'),('#ff8fa3','#ff8a8f')]
        for i in range(n):q=P[i*2+1];c_=cols[i%4];lantern((q[0],q[1],q[2]-.05-r*.86),r,c_[0],c_[1],2.1)
    for a,b in(((-3.4,1.5,2.2),(3.6,1.5,2.24)),((-4,3.2,2.7),(4.2,3.2,2.75))):
        for q in cat(a,b,.28,34):ball(tuple(q),.012,mat('#fff2c4',.4,emit='#ffe39a',power=14.),n=8)
    # plants and a little bench at the sides
    for x,y,k in((-1.72,.10,1.),(1.98,.55,1.1)):
        lathe((x,y,0),[(.10*k,0),(.13*k,.18*k),(.145*k,.19*k),(.145*k,.22*k)],mat('#e07a5f',.6),n=36,sub=0)
        for i in range(16):a=i*2.4;t=.35+.65*R.random();o=ball((x+.09*k*math.cos(a)*t,y+.09*k*math.sin(a)*t,(.30+.16*R.random())*k),.085*k,mat(R.choice(['#5fae5d','#7cc36a','#4f9c5a']),.55,.15),(.55,.25,1.25),(R.uniform(-.7,.7),R.uniform(-.7,.7),a),18)
        for i in range(5):a=i*1.3;ball((x+.10*k*math.cos(a),y+.10*k*math.sin(a),.47*k),.026*k,mat(R.choice(['#ff8fab','#ffd166','#ffffff']),.5,.2),n=14)
    from zoey3 import zoey
    if GIRL:zoey((ZP[0],ZP[1],0),yaw=19,pitch=3,roll=-5,byaw=14,hair=GIRL,fuzz=GIRL,k=.2523*1.12)
    from critter import bear
    if BEAR:bear((BP[0],BP[1],0),BR,.90,BEAR)
    sky(((-1,'#c98a8a'),(-.06,'#ffcf9e'),(.03,'#ffbf9b'),(.085,'#f79fb1'),(.16,'#b98ad2'),(.27,'#7568c0'),(.6,'#3d3f8f'),(1,'#2b2d6e')),.72)
    area((-3.0,-3.4,3.7),(.1,.2,.6),1.9,440,'#ffdcb0');area((3.6,-2.6,2.4),(.3,.5,.6),2.2,46,'#c9b8ff').visible_glossy=False;area((2.6,3.0,3.4),(.2,.2,.7),1.5,230,'#ff9a6a')
    return camera(CAM,TO,LENS,focus=(Vector(TO)-Vector(CAM)).length-.05,fstop=2.2)
def hide(o):o.visible_camera=False
ZP=(-.05,-.05,0);BP=(.83,-.04);BR=-.46;CAM=(.06,-5.05,.92);TO=(.06,0,.80);LENS=52;BEAR=160000;GIRL=1.
if __name__=='__main__':
    import numpy as np;out,w,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);t=time.time();c=build();print('built',round(time.time()-t,1),'s',len(bpy.data.objects),flush=True);h=round(w*1488/2266)
    from bpy_extras.object_utils import world_to_camera_view as W;s=bpy.context.scene;s.render.resolution_x=w;s.render.resolution_y=h;bpy.context.view_layer.update()
    for n,p in(('zoey feet',(*ZP[:2],0)),('zoey top',(*ZP[:2],1.10)),('bear feet',(*BP,0)),('bear top',(*BP,1.12))):q=W(s,c,Vector(p));print(n,round(q.x,4),round(1-q.y,4))
    render(out,w,h,spp,ex=.05)
