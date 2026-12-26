# all the places of the game as toy sets. python3 scenes3d.py name[,name] outdir pxPerUnit samples   -> name_mid.png, name_far.png and scenes.json
from props2 import *
from strip import ortho,sun,UM
import json,os
PITCH14=math.radians(14)
P=8.4;TAU=2*math.pi
class S:
    @staticmethod
    def at(x,f,pad=1.6):
        for q in(-1,0,1):
            if -pad<x+q*P<P+pad:f(x+q*P)
    @staticmethod
    def row(n,f,off=0.,pad=1.6):[S.at((i+.5)*P/n+off,(lambda X,i=i:f(X,i)),pad) for i in range(n)]
def gnd(c1,c2,by=2.6,bump=.35,sc=3.2,fy=-7.,rough=.9,sheen=.3):
    """soft ground without a seam: the pattern is wound round a cylinder of one loop"""
    k=bpy.data.materials.new('g');k.use_nodes=True;n=k.node_tree;L=n.links.new;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Sheen Weight'].default_value=sheen;t=n.nodes.new('ShaderNodeTexCoord');s=n.nodes.new('ShaderNodeSeparateXYZ');L(t.outputs['Object'],s.inputs[0])
    def M(op,a,v):q=n.nodes.new('ShaderNodeMath');q.operation=op;L(a,q.inputs[0]);q.inputs[1].default_value=v;return q.outputs[0]
    a=M('MULTIPLY',s.outputs[0],TAU/P);c=n.nodes.new('ShaderNodeCombineXYZ');L(M('MULTIPLY',M('COSINE',a,0),P/TAU),c.inputs[0]);L(M('MULTIPLY',M('SINE',a,0),P/TAU),c.inputs[1]);L(s.outputs[1],c.inputs[2]);N=n.nodes.new('ShaderNodeTexNoise');N.inputs['Scale'].default_value=sc;N.inputs['Detail'].default_value=3;L(c.outputs[0],N.inputs['Vector']);r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.36;r.color_ramp.elements[1].position=.66;r.color_ramp.elements[0].color=hx(c1);r.color_ramp.elements[1].color=hx(c2);L(N.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color'])
    N2=n.nodes.new('ShaderNodeTexNoise');N2.inputs['Scale'].default_value=sc*5;L(c.outputs[0],N2.inputs['Vector']);q=n.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.04;L(N2.outputs[0],q.inputs['Height']);L(q.outputs[0],b.inputs['Normal']);link('floor',mesh([(-3,fy,0),(P+3,fy,0),(P+3,by,0),(-3,by,0)],[(0,1,2,3)]),k,smooth=False);S.by=max(S.by,by)
def slabs(c=('#f7dccb','#f0cdbb'),mo='#deb3a4',by=2.6,w=.84,h=.42,fy=-7.):
    import strip;o=strip.paving((c[0],c[1],c[0]),mo,(w,h),-fy);o.data.vertices[2].co.y=o.data.vertices[3].co.y=by;S.by=max(S.by,by)
def path(c='#f0d9b0',y0=-1.75,y1=-.42,z=.012,e=None,wob=.05):
    """the way she walks on"""
    n=84;v=[];x0,x1=-2.1,P+2.1
    for i in range(n+1):X=x0+(x1-x0)*i/n;a=X*TAU/P;v+=[(X,y0+wob*math.sin(a*5)+wob*.6*math.sin(a*8+1),z),(X,y1+wob*math.sin(a*4+2)+wob*.6*math.sin(a*9),z)]
    f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)];o=link('path',mesh(v,f),m(c,.95));s=o.modifiers.new('s','SOLIDIFY');s.thickness=.03;s.offset=1
    if e:S.row(34,lambda x,i:rock(x,y1+.05+.03*math.sin(i*2.1),.055+.02*(i%3),e,i)),S.row(30,lambda x,i:rock(x,y0-.05+.03*math.sin(i*1.7),.06+.02*(i%3),e,i+50))
def grass(c1,c2,by=2.6,fl=('#ff9fbc','#ffd34d','#ffffff'),n=34,tc=None):
    gnd(c1,c2,by);tc=tc or(c1,c2);S.row(26,lambda x,i:tuft(x,-.30+.5*sr(i),tc[i%2],.12+.05*sr(i+3),i));S.row(22,lambda x,i:tuft(x,-1.95-2.2*sr(i+9),tc[i%2],.13,i))
    if fl:S.row(n,lambda x,i:flower(x+.1*sr(i+2),(-.33+.75*sr(i)) if i%2 else(-1.95-1.9*sr(i)),fl[i%len(fl)],.10+.06*sr(i+5),1.15))
def sr(i):v=math.sin(i*127.1+3.7)*43758.545;return v-math.floor(v)
def day():sky(((-1,'#f3e6d6'),(-.02,'#fff4e6'),(.05,'#eef6fb'),(1,'#d3e8f7')),.86);sun((.50,.62,-.72),2.35,'#fff0d6',14)
def warm():sky(((-1,'#eec9b0'),(-.02,'#ffe3c4'),(.05,'#ffd9c0'),(1,'#e6c9e0')),.84);sun((.55,.60,-.62),2.4,'#ffdcae',14)
def night(p=.74):sky(((-1,'#b39ad0'),(-.06,'#e6c4d8'),(.05,'#d3bde6'),(.5,'#a9a4ea'),(1,'#9aa0ea')),p);sun((.50,.62,-.72),1.75,'#ffe6cf',16);sun((-.6,.5,-.5),.35,'#b9c0ff',30)
def cool():sky(((-1,'#cfe0f2'),(0,'#e6f0fa'),(1,'#bcd6f0')),.74);sun((.52,.62,-.66),1.95,'#fff1de',14)
def deep():sky(((-1,'#7fc4d9'),(0,'#a9e3ee'),(1,'#d9f7fb')),.82);sun((.35,.45,-.95),1.7,'#e6fbff',20)
# ---- far away ----
def hills(c,h=(1.0,1.6),n=5,c2=None,sn=None):
    def f():
        for q in range(2):
            for i in range(n):S.at((i+.5*q)*P/n,lambda x,i=i,q=q:hill(x,2.2-1.4*q,P/n*1.75,mix(h[0],h[1],sr(i*3+q))*(1-.28*q),c if not q or not c2 else c2,.35),3.2)
    return f
def mounts(c,cap,n=4,h=(1.7,2.6),c2=None):
    def f():
        S.row(n,lambda x,i:peak(x,1.6,2.9,mix(h[0],h[1],sr(i*5+1)),c,cap,i),0,3.);S.row(n+1,lambda x,i:hill(x,.2,2.4,.55+.35*sr(i),c2 or c,.4),.4,3.)
    return f
def town(cols,rc,n=9,h=(1.1,2.3),lit=None,extra=None,roofs=('gable','flat')):
    def f():
        def one(x,i):
            w=P/n*(.80+.16*sr(i));H=mix(h[0],h[1],sr(i*7+2));box((x,.6*(i%2),H/2),(w,.8,H),m(cols[i%len(cols)]),.05,4);r=roofs[i%len(roofs)];y=.6*(i%2)
            if r=='gable':gable(x,y,H,w,.8,.42,rc[i%len(rc)],.07)
            elif r=='dome':egg((x,y,H),(w*.42,.36,w*.42),m(rc[i%len(rc)]),n=36)
            else:box((x,y,H+.04),(w+.08,.88,.10),m(rc[i%len(rc)]),.03)
            nz=max(1,int(H/.52))
            for a in(-1,1):
                for j in range(nz):win(x+a*w*.23,y-.4,H*(j+.55)/nz,w*.17,.22,lit if sr(i*9+j*2+a)>.35 else None)
        S.row(n,one)
        if extra:extra()
    return f
def dunes(c,n=4,extra=None):return lambda:(S.row(n,lambda x,i:dune(x,1.2+.6*(i%2),3.3,.8+.7*sr(i),c),0,3.),extra and extra())
def woods(cols,n=11,h=(1.5,2.2),kind='tree',base=None):
    def f():
        S.row(n,lambda x,i:(tree if kind=='tree' else pine)(x,.4*(i%2),mix(h[0],h[1],sr(i)),(cols if kind=='tree' else cols[i%len(cols)]),**({'seed':i} if kind=='tree' else {'snow':base,'seed':i})));S.row(8,lambda x,i:hill(x,-.2,1.9,.55+.2*sr(i),cols[i%2],.4),0,2.4)
    return f
def isles(c,g,n=3):return lambda:S.row(n,lambda x,i:(hill(x,.5,1.5+.8*sr(i),.45+.35*sr(i+4),g,.4),rock(x+.6,.1,.22,c,i)),0,2.4)
def none():S.at(1,lambda x:hill(x,0,.4,.02,'#ffffff'))
def sea(c,y0=.0,by=6.,shore=None,foam=True):
    o=water(-3,P+3,y0,by,c);S.by=max(S.by,by)
    if foam:S.row(26,lambda x,i:waves(x-.05,x+.05,y0+.5+sr(i)*(by-y0-1.2),1,i))
    if shore:S.row(40,lambda x,i:egg((x,y0+.02*math.sin(i*1.9),.012),(.16,.055,.02),m('#ffffff'),n=12))
def quay(c1,c2,mo,y=.0,edge='#fff1df'):slabs((c1,c2),mo,y);box((P/2,y,.03),(P+5,.14,.10),m(edge),.03)
K={}
def scene(name,**q):K[name]=q
# ---- 台灣 ----
def f_():
    gnd('#a9d391','#bfe0a0');path('#efe0bd',e='#d9d2c4');S.row(15,lambda x,i:bamboo(x+.1*sr(i),1.35+.9*sr(i+5),3.4,['#93cf80','#a5d98f'][i%2],.052,i));S.row(9,lambda x,i:bamboo(x+.2*sr(i),.35+.5*sr(i+7),3.4,'#7cc06a',.062,i+20));S.row(7,lambda x,i:cone(x,.0+.3*sr(i),0,.075,.22+.12*sr(i),m('#c99a68')))
    S.row(6,lambda x,i:bush(x,.95,.24,('#8acb74','#9ed988'),None,i));S.row(4,lambda x,i:mush(x+.5,-.2,.17));S.at(2.2,lambda x:(box((x,.55,.32),(.26,.26,.14),m('#c9c3bb'),.03),cyl((x,.55,.13),.07,.26,m('#c9c3bb')),box((x,.55,.46),(.17,.17,.16),glow('#ffe6a8',.9),.02),cone(x,.55,.54,.22,.16,m('#b5afa8'))));S.row(20,lambda x,i:tuft(x,-2.0-1.6*sr(i),'#9ccf80',.12,i))
scene('bamboo',mid=f_,light=day,far=woods(('#a9d99a','#bfe5ac'),13,(1.7,2.6)))
def f_():
    grass('#a5d77f','#bfe59a',2.4);path('#f3dfb8',e='#e6dccb')
    for r in range(4):S.row(15,lambda x,i,r=r:teabush(x+(r%2)*.28,.35+r*.55,.27,(['#6fb565','#80c274'],['#7cc070','#8fcd80'],['#8acb7c','#9ed98d'],['#9bd68b','#aee29c'])[r],i))
    S.at(6.3,lambda x:house(x,1.55,1.25,.85,.8,'#fbe6cb','thatch',('#c99a68','#b98a5a'),.5,dc='#b9774f'));S.at(1.7,lambda x:tree(x,1.2,2.0,('#ffc4d6','#ffb0c8'),3));S.at(3.9,lambda x:(cyl((x,-.12,.06),.05,.12,m('#c99a68')),lathe((x,-.12,.10),[(.08,0),(.16,.12),(.17,.14),(.15,.14)],m('#e0b46a')),lobes(x,-.12,.27,.08,['#7cc070'],2,4)))
scene('tea',mid=f_,light=day,far=lambda:(mounts('#a5cfc0','#dff2ea',4,(1.5,2.3),'#b5dcae')(),S.at(4.2,lambda x:train(x,-.75,.62,3))))
def f_():
    sea('#7fd3e8',.35,6.2,1);gnd('#f7dfae','#fbe9c2',.42,.2,4.);S.row(3,lambda x,i:palm(x-.4,.02,2.3,.3-.6*(i%2),i));S.at(2.3,lambda x:umbrella(x,-.12,('#ff8f8a','#fff6ec'),1.0,.46));S.at(5.0,lambda x:umbrella(x,-.10,('#7fb8f0','#fff6ec'),1.05,.46))
    S.at(3.5,lambda x:bark(x,1.9,1.15));S.at(7.2,lambda x:bark(x,3.0,.95,'#e8a56a','#fff3df',('#ffe08a','#ffffff')));S.at(5.9,lambda x:(rock(x,1.3,.42,'#cfc6bc',1),rock(x+.4,1.2,.26,'#d9d1c7',2),lighthouse(x,1.45,1.75)));S.row(9,lambda x,i:egg((x,-2.1-1.4*sr(i),.02),(.05,.04,.02),m(['#ffb0a0','#fff3e0','#ffd9a0'][i%3]),n=12));S.at(1.3,lambda x:ball((x,-.28,.12),.12,mat('#ffd34d',.4,coat=.3)))
    S.at(4.2,lambda x:(lathe((x,-.30,0),[(.08,0),(.11,.17),(.10,.17)],m('#7fb8f0'),n=24),cone(x+.24,-.30,0,.12,.13,m('#f2d294'))))
scene('sea',mid=f_,light=day,far=lambda:(isles('#c9bdb0','#9fcfae',3)(),town(('#d9e2f2','#e6d9ee','#f2e2d9'),('#ffffff','#f6eef6'),12,(.35,.9),None,None,('flat',))()),fo=None)
def f_():
    gnd('#8a93c4','#9aa3cf',2.6,.3);path('#b5abd0',e='#a59fc4');S.row(3,lambda x,i:house(x,1.35,1.35,.95,.8,['#d9b9cf','#c9bfe6','#e0c4b9'][i],'tiles',(['#c97f92','#b97088'],['#8f86c9','#8078bd'],['#c98a78','#b97c6c'])[i],.5,'#ffd98a','#a9789a',seed=i,chim=i==1));S.row(7,lambda x,i:tree(x+.45,2.0+.3*(i%2),1.7+.4*sr(i),('#6fa59f','#7fb5a8'),i,None,'#7a6a8a'));S.row(8,lambda x,i:bush(x,.35,.22,('#6fa08f','#7fb09c'),['#ffd9f0','#ffe9a0'],i))
    S.row(3,lambda x,i:lamp(x-1.1,.12,1.35,'#6a6f9f'));lines(P,.75,2.35,['#ff8a70','#ffc46a','#ff9fae'],6,.15,'lan');S.row(16,lambda x,i:ball((x,.5*sr(i),.5+1.2*sr(i+4)),.018,glow('#fff3a0',9.),n=8));S.row(18,lambda x,i:tuft(x,-2.-1.6*sr(i),'#8fa0c9',.12,i))
scene('night',mid=f_,light=night,far=mounts('#6f6fae','#8f8fc9',5,(1.4,2.3),'#6a72a8'),night=1)
# ---- 義大利 ----
def f_():
    slabs(('#f6e0c0','#efd3ae'),'#d9b68f',2.8);S.at(4.2,lambda x:fountain(x,.75,1.05));S.at(1.3,lambda x:house(x,1.9,1.7,1.75,.9,'#f7b594','tiles',('#d9785a','#cc6c4f'),.45,wins=2,up=1,arch=True));S.at(6.9,lambda x:house(x,1.9,1.75,1.55,.9,'#ffdf9c','tiles',('#d9785a','#cc6c4f'),.45,dc='#6fa58c',wins=2,up=1,arch=True));S.row(4,lambda x,i:cypress(x-.15,2.3,2.0),.0)
    S.at(2.75,lambda x:cafe(x,.12));S.at(5.75,lambda x:cafe(x,.12,('#8fc9b0','#fff6ec')));S.row(6,lambda x,i:planter(x,.25 if i%2 else 1.25,.9,seed=i),.4);lines(P,.9,2.35,['#ff8f8a','#fff3df','#8fc9b0'],8,.14)
def fa():
    town(('#f2cfae','#efc4a4','#f7dfc0'),('#dba088','#e6b39a'),8,(.7,1.2))()
    S.at(1.2,lambda x:([box((x+(i-2.5)*.44,1.70,.62),(.10,.30,1.24),m('#efd3b0'),.02) for i in range(6)],[box((x,1.70,.62*j+.575),(2.36,.34,.10),m('#e6c49c'),.02) for j in range(2)],[tube([(x+(i-2)*.44+.17*math.cos(math.pi*k/12),1.60,.62*j+.33+.17*math.sin(math.pi*k/12)) for k in range(13)],.035,m('#efd3b0')) for i in range(5) for j in range(2)]))
scene('piazza',mid=f_,light=day,far=fa)
def f_():
    sea('#6fc4d0',.18,3.4);quay('#f6e4cc','#efd6b8','#dcbc9c',.2)
    def h(x,i):house(x,2.35+.2*(i%2),1.25,1.9+.4*sr(i),.8,['#f7b5a5','#ffd9a0','#f2a9b5','#fbe6c8','#cfb9e0','#f7c39a'][i],['tiles','flat'][i%2],('#d9785a','#cc6c4f'),.4,wins=2,up=2,arch=True,seed=i,dc=['#6fa5b8','#b97f6a'][i%2])
    S.row(6,h);S.at(2.0,lambda x:gondola(x,.85,1.15));S.at(6.6,lambda x:gondola(x,1.15,1.,'#5a4f7a','#ffb65a'));S.at(4.3,lambda x:abridge(x,1.3,1.9,.62,'#f4dcc0',.6));S.row(8,lambda x,i:pole(x+.2,.42,1.05,(['#ef6a6a','#5f8fd0'][i%2],'#ffffff')));S.row(4,lambda x,i:planter(x,.02,.85,seed=i),.5);S.row(2,lambda x,i:lamp(x+1.,-.02,1.45,'#6a7a96'))
scene('venice',mid=f_,light=warm,far=town(('#e9b9b9','#f0cdb0','#d9b5cc'),('#d99a8a','#e0a898'),10,(.8,1.5),None,lambda:S.at(3.3,lambda x:(cyl((x,.9,.9),.16,1.8,m('#e6a898'),n=24),cone(x,.9,1.8,.19,.5,m('#d9a08a')),egg((x+3.2,.9,1.0),(.45,.4,.5),m('#d9c4d0'),n=36))),('flat','gable')))
def f_():
    grass('#b9d670','#cde38a',2.8);path('#f0d9a5',e='#e6d3ae');S.row(4,lambda x,i:hill(x,2.4,3.2,.55+.2*(i%2),['#a9cf68','#bcdb7c'][i%2],.35),0,2.6);S.at(2.3,lambda x:house(x,1.7,1.5,1.0,.9,'#ffdfa8','tiles',('#d9785a','#cc6c4f'),.48,chim=True));S.at(6.4,lambda x:[cypress(x+(i-2)*.52,2.0-.12*abs(i-2),1.6+.3*sr(i)) for i in range(5)]);S.at(.2,lambda x:cypress(x+.35,1.3,1.7))
    def sun_(x,i):
        h=.55+.2*sr(i);y=.15+.35*sr(i+3);tube([(x,y,0),(x+.02,y,h)],.016,m('#6fa04e'));[egg((x+.10*math.cos(a),y-.03,h+.10*math.sin(a)),(.055,.018,.035),m('#ffc93a'),(0,-a,0),12) for a in[k*math.pi/6 for k in range(12)]];egg((x,y-.045,h),(.065,.03,.065),m('#8a5a35'),n=18);egg((x+.06,y,h*.5),(.07,.02,.035),m('#7cb85c'),(0,-.5,0),12)
    S.row(17,sun_);S.at(4.4,lambda x:(hay(x,.55,1.1),hay(x+.42,.75,1.)));S.at(5.3,lambda x:fence(x-.6,x+.6,.95,'#e0b98a'))
scene('tuscany',mid=f_,light=day,far=hills('#c4dd96',(.9,1.5),5,'#b0d080'))
def f_():
    sea('#58b9e0',.35,5.6);quay('#fbe9cc','#f4dbb6','#dfc096',.36)
    def cl(x):
        for i in range(9):r=i//3;c=i%3;house(x+(c-1)*.72+(r%2)*.2,2.6+r*.45+.014*c,.70,.62+r*.62,.5,['#f7b594','#ffe0a0','#fff3e0','#f2a0a0','#ffd0b8'][i%5],'flat',('#fff6ea',),.2,wins=2,fl=False,seed=i,frame='#ffffff')
        hill(x,3.6,3.0,1.0,'#b9cf98',.4)
    S.at(1.9,cl);S.at(5.0,lambda x:bark(x,1.6,1.05,'#e8875f','#fff3df',('#ffffff','#ffd166')));S.at(7.3,lambda x:bark(x,2.9,.85));S.row(3,lambda x,i:tree(x-.2,.05,1.75,('#6fb068','#82c078'),i,'#ffdc3c'));S.row(5,lambda x,i:planter(x+.3,.10,.85,('#ff8fab','#ffffff'),i,'#fffaf2'));S.at(4.1,lambda x:cafe(x,-.05,('#7fb8f0','#ffffff')))
scene('amalfi',mid=f_,light=day,far=isles('#cfc0ae','#a9cdb8',4))
def f_():
    gnd('#a695b4','#b5a4c0',2.6,.3);path('#dcc8cc',e='#b9a6bd');S.row(3,lambda x,i:house(x,1.4,1.4,1.0,.85,['#e6b9a5','#d9a9b9','#f0ceae'][i],'tiles',('#a8627a','#985670'),.45,'#ffd488','#8f6a8a',seed=i));S.row(6,lambda x,i:cypress(x-.15,1.9-.3*(i%2),1.7+.4*sr(i),'#5f7f86'));S.row(7,lambda x,i:rock(x,.3+.3*sr(i),.20+.1*sr(i+2),'#7a6a90',i));S.row(6,lambda x,i:bush(x+.6,.35,.2,('#7f9f7a','#8fae88'),['#ffb0a0','#ffe0a0'],i));lines(P,.7,2.3,['#ff9a5c','#ffd98a'],7,.16,'bulb')
def fa():
    S.at(4.2,lambda x:(peak(x,1.6,4.4,2.3,'#8f719f','#f4e6f2',2,.72),[tube([(x+a,1.6-.10-.45*t,2.3-.02-1.25*t) if 0 else (x+a*(1+1.6*t),1.6-.12-1.02*t,2.22-1.02*t) for t in(0,.25,.5,.75,1.)],.055*(1-.2*abs(a)),glow('#ff8a4a',1.6)) for a in(-.16,.03,.2)],egg((x,1.5,2.24),(.24,.16,.10),glow('#ffb35c',1.8),n=26),[cloudb(x+.12*i,1.4,2.50+.30*i,.5+.22*i,'#e6c0cc',i) for i in range(3)]),3.2);S.row(6,lambda x,i:hill(x,.2,2.3,.45+.3*sr(i),'#6f5c8c',.4),0,2.8)
scene('etna',mid=f_,light=night,far=fa,night=1)
# ---- 肯亞 ----
def wild(c1,c2,pc,tc,n=5,h=(1.7,2.4),bc=None,extra=None):
    def f():
        gnd(c1,c2,2.8,.3);path(pc,e='#d9c09a');S.row(n,lambda x,i:acacia(x,1.4+.8*(i%2),mix(h[0],h[1],sr(i))*.82-.2*(i%2),tc,i));S.row(16,lambda x,i:tuft(x,.1+.9*sr(i),['#e0bd6a','#d2ac58'][i%2],.30,i));S.row(16,lambda x,i:tuft(x,-2.-1.8*sr(i),['#e6c878','#d9b864'][i%2],.17,i));S.row(5,lambda x,i:rock(x,.35+.4*sr(i),.17+.12*sr(i+2),'#d9b48f',i),.5)
        if bc:S.row(6,lambda x,i:bush(x+.3,.7,.24,bc,None,i))
        extra and extra()
    return f
scene('savanna',mid=wild('#ecc873','#f4d98c','#f7e4b4',('#93b85a','#a8c96c'),5,extra=lambda:(S.at(3.1,lambda x:[cone(x+a,.95,0,.17*k,.62*k,m('#d99f6a')) for a,k in((0,1.2),(.24,.8),(-.2,.65))]),S.at(6.6,lambda x:[house(x+a,1.5,.72,.42,.7,'#e6b98a','thatch',('#c99f62','#b98e54'),.55,wins=0) for a in(-.5,.5)]))),light=warm,far=hills('#ecd293',(.6,1.0),4,'#e4c680'))
scene('kili',mid=wild('#c2d47c','#d2e092','#efdcae',('#7cb060','#90c272'),4,(1.5,2.3),bc=('#8fbf68','#a2cf7c')),light=day,far=lambda:(S.at(4.2,lambda x:peak(x,1.8,6.2,2.5,'#a5b5d6','#ffffff',4,.58),3.6),S.row(6,lambda x,i:hill(x,.2,2.4,.35+.2*sr(i),'#b9d08c',.4),0,2.8)))
def f_():
    wild('#e6ae5c','#eebf70','#f7d79a',('#9a9f48','#aeb258'),4,(1.6,2.3))()
    S.at(4.15,lambda x:(rock(x-.42,2.0,.62,'#c98658',1,.8),rock(x+.22,1.9,.74,'#d69566',2,.75),lathe((x+.32,1.8,.64),[(.46,0),(.52,.07),(.50,.17),(.25,.22)],m('#dda074'),n=30,rot=(0,-.16,0),sc=(1.6,.8,1))));S.at(8.35,lambda x:(rock(x,1.6,.42,'#c98658',5,.8),))
scene('pride',mid=f_,light=warm,far=hills('#e8a870',(.7,1.3),4,'#dd9862'))
def f_():
    sea('#6cc3d2',.30,4.6);gnd('#d9c07c','#e6d090',.38,.3);path('#f2dfae',e='#dcc79a');S.row(8,lambda x,i:reeds(x,.42,.85,6,i));S.row(7,lambda x,i:lily(x+.3,1.0+1.3*sr(i),.20,['#ff9fc4','#fff3f8'][i%2]));S.at(2.4,lambda x:(egg((x,1.9,.05),(.42,.3,.20),m('#a99ab8')),egg((x-.42,1.75,.09),(.24,.2,.16),m('#b5a6c4')),[egg((x-.42+a,1.72,.24),(.05,.04,.05),m('#a99ab8'),n=14) for a in(-.12,.12)]));S.at(5.6,lambda x:rock(x,2.0,.4,'#c9b9a0',2));S.row(7,lambda x,i:hill(x,4.7,2.6,.30+.15*sr(i),'#b9d68c',.3),0,2.6);S.row(3,lambda x,i:acacia(x-.4,4.5,1.15,('#8fb85e','#a4ca70'),i));S.row(6,lambda x,i:bush(x+.5,-.05,.2,('#94c06c','#a6d07e'),['#ffd34d'],i))
scene('river',mid=f_,light=day,far=hills('#b5d49a',(.7,1.2),5,'#a5c88a'))
def f_():
    gnd('#a394b4','#b1a2bf',2.6,.3);path('#d3c1c9',e='#b5a5bb');S.at(2.0,lambda x:tent(x,1.1,1.45,1.05,('#ffb35c','#ffe9b4')));S.at(6.3,lambda x:tent(x,1.2,1.35,.95,('#7fb8d9','#ffe9b4')));S.at(4.2,lambda x:fire(x,.45,1.3));S.at(3.45,lambda x:cyl((x,.35,.1),.10,.5,m('#a9785a'),n=20,rot=(0,math.pi/2,.4)));S.at(5.0,lambda x:cyl((x,.35,.1),.10,.5,m('#a9785a'),n=20,rot=(0,math.pi/2,-.4)));S.row(4,lambda x,i:acacia(x-.1,2.2,1.55,('#5f8f86','#6f9f94'),i));S.row(3,lambda x,i:lamp(x+.9,.15,.85,'#6f6590'));S.row(18,lambda x,i:tuft(x,(.7*sr(i)) if i%2 else -2.-1.5*sr(i),'#8f9f8f',.18,i));S.at(7.5,lambda x:(barrel(x,.3,.9),))
scene('camp',mid=f_,light=night,far=hills('#5f5590',(.7,1.3),5,'#564d86'),night=1)
