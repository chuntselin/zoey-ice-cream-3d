# ---- 澳洲 ----
def gumtree(x,y,h=1.9,seed=1,c=('#9cc79a','#b0d6a8')):
    q=RG(seed);tube([(x,y,-.03),(x+.06,y,h*.4),(x-.05,y,h*.75)],.07,m('#f4ece0'));[egg((x+.03*math.sin(z*9),y-.055,h*z),(.03,.012,.06),m('#d9c4ae'),n=10) for z in(.12,.25,.38,.5)];tube([(x+.02,y,h*.45),(x+.25,y,h*.62),(x+.38,y,h*.76)],.035,m('#f4ece0'))
    for i,(a,b,r) in enumerate(((-.05,.86,.34),(.36,.80,.24),(-.38,.76,.24),(.12,1.0,.26))):egg((x+a,y+.02*i,h*b),(r,r*.8,r*.66),m(c[i%2]),n=26)
def f_():
    gnd('#e8a070','#efb184',2.9,.3);path('#f7cfa4',e='#d98f62');S.row(18,lambda x,i:tuft(x,(.05+.9*sr(i)) if i%2 else -2.-1.7*sr(i),['#d9c878','#c9c06a'][i%2],.20,i));S.row(4,lambda x,i:gumtree(x-.2,1.6+.4*(i%2),1.8,i));S.row(6,lambda x,i:rock(x+.5,.4+.4*sr(i),.16+.1*sr(i),'#d9895c',i));S.row(5,lambda x,i:bush(x+.2,.9,.2,('#b5c47a','#c4d08a'),['#ff7a6a'],i))
scene('uluru',mid=f_,light=warm,far=lambda:(S.at(4.2,lambda x:lathe((x,1.,0),[(2.1,0),(2.0,.35),(1.75,.85),(1.35,1.12),(.8,1.20),(0,1.22)],m('#dd7f55',.9),n=70,sc=(1,.4,1),wave=lambda a,t:1+.03*math.sin(a*13)+.03*math.sin(a*5)),3.),S.row(5,lambda x,i:hill(x,.1,2.6,.22+.1*sr(i),'#eab084',.3),0,2.8)))
def f_():
    grass('#b5d68a','#c9e39f',2.6,('#fff3c0','#ffffff'));path('#f0dfba',e='#d9d0b8');S.row(7,lambda x,i:gumtree(x,1.9-.7*(i%2),2.1+.2*sr(i),i));S.row(7,lambda x,i:fern(x+.5,.2,.5,('#8cc47a','#a2d48c')));S.row(4,lambda x,i:bush(x+.8,.8,.24,('#a5cc7f','#b7da90'),['#ffd34d'],i));S.at(4.6,lambda x:(cyl((x,.35,.14),.14,.95,m('#d9c4ae'),n=26,rot=(0,math.pi/2,.15)),mush(x+.3,.12,.15)))
scene('gum',mid=f_,light=day,far=woods(('#b5d9b0','#c6e4bc'),11,(1.3,1.9)))
def f_():
    sea('#7fd0dc',.32,2.6);gnd('#b9da90','#cbe6a4',.38);path('#efdcb4',e='#d9d2c4');S.row(9,lambda x,i:hill(x,3.2,2.0,.5+.2*sr(i),['#a9d18a','#badc9a'][i%2],.4),0,2.2);S.row(5,lambda x,i:gumtree(x,3.0,1.7,i));S.row(9,lambda x,i:reeds(x,.45,.75,6,i));S.row(8,lambda x,i:rock(x+.4,.32,.15+.06*sr(i),'#c9c0b4',i));S.at(4.2,lambda x:abridge(x,1.3,2.0,.4,'#d9b08a',.5));S.row(6,lambda x,i:lily(x+.2,1.4+.5*sr(i),.17,['#fff3f8','#ff9fc4'][i%2]))
scene('creek',mid=f_,light=day,far=woods(('#b0d9ae','#c0e4ba'),10,(1.2,1.7)))
def f_():
    gnd('#e2a074','#ecb288',2.8,.3);path('#f6d0a8',e='#d4906a');S.at(1.6,lambda x:silo_mill(x,1.2,2.1));S.at(4.6,lambda x:(house(x,1.5,1.7,.85,.9,'#f4d9b4','gable',('#c9d3d9',),.42,dc='#8fb0b8',fl=False),[pillar(x+a,.72,.72,.035,'#fff3e2') for a in(-.8,-.27,.27,.8)],box((x,.85,.76),(1.85,.55,.05),m('#c9d3d9'),.015)));S.at(6.9,lambda x:(cyl((x,1.3,.95),.36,.62,m('#b9c9d3'),n=36),cone(x,1.3,1.26,.40,.2,m('#a5b5c0')),[cyl((x+a,1.3+b,.32),.03,.65,m('#b98a68'),n=12) for a in(-.25,.25) for b in(-.2,.2)]));S.at(2.9,lambda x:fence(x-1.,x+1.,.55,'#d9a878'));S.row(16,lambda x,i:tuft(x,(.1+.4*sr(i)) if i%2 else -2.-1.6*sr(i),'#d9b86a',.16,i));S.at(7.8,lambda x:gumtree(x,.9,1.7,4))
scene('outback',mid=f_,light=warm,far=hills('#e2a27c',(.4,.9),5,'#d8946e'))
def f_():
    gnd('#f2e0b4','#f9ebc8',2.8,.35,2.6);S.row(9,lambda x,i:coral(x,.35+.55*sr(i),1.+.5*sr(i+2),['#ff8fa0','#ffb35c','#c79af0','#ff9fd0','#ffd34d'][i%5],i%3,i));S.row(8,lambda x,i:weed(x+.45,1.1+.5*sr(i),1.0+.7*sr(i+1),['#6fc49a','#8fd48a'][i%2],i));S.row(5,lambda x,i:rock(x,1.9,.55+.25*sr(i),['#8fb5cf','#a5c4d9'][i%2],i,1.1),0,2.);S.row(6,lambda x,i:coral(x+.3,1.7,1.7,['#ff9fb0','#b5a0f0','#ffc07a'][i%3],0,i+9))
    def star5(x,y,c):[egg((x+.055*math.cos(a),y+.05*math.sin(a),.03),(.065,.028,.022),m(c),(0,0,a),14) for a in[j*TAU/5+.3 for j in range(5)]]
    S.row(6,lambda x,i:star5(x,-.35-.1*(i%2) if i%2 else -2.2,['#ff9a5c','#ff8fa8','#ffd34d'][i%3]));S.row(5,lambda x,i:(lathe((x+.6,-.2,.0),[(.02,0),(.09,.03),(.10,.09),(.03,.15),(0,.16)],m('#ffd9d0'),n=20)));S.at(4.2,lambda x:(barrel(x,.55,1.),box((x+.5,.5,.16),(.46,.32,.30),m('#c98f5a'),.03),box((x+.5,.33,.24),(.08,.02,.10),mat('#f2c14e',.3,metal=.5),.01)))
scene('reef',mid=f_,light=deep,far=lambda:(S.row(6,lambda x,i:rock(x,.4*(i%2),.8,'#8fc4dc',i,1.1+.5*sr(i)),0,2.),S.row(9,lambda x,i:weed(x,-.4,1.3+.6*sr(i),'#8fd0c4',i))))
# ---- 埃及 ----
pyr3=lambda:S.at(5.2,lambda x:[pyramid(x+a,1.+b,w,w*.72,'#efd29a','#e6c588',9) for a,b,w in((0,0,2.4),(-1.9,.4,1.7),(1.6,.6,1.2))],3.)
def f_():
    sea('#6cc0d6',.32,4.4);gnd('#d9d08a','#e6dda0',.38);path('#f6e6bd',e='#e0cfa4');S.at(2.4,lambda x:bark(x,1.5,1.2,'#d99a62','#fff3df',('#fffaf0','#fffaf0')));S.at(6.4,lambda x:bark(x,2.7,1.,'#c98a5a','#fff3df',('#ffe9c0','#ffe9c0')));S.row(7,lambda x,i:hill(x,4.4,2.6,.25+.12*sr(i),'#c4d68a',.3),0,2.6);S.row(5,lambda x,i:palm(x,4.2,1.35,.12,i));S.row(3,lambda x,i:palm(x+1.,.05,2.1,.3-.6*(i%2),i))
    def pap(x,i):[(tube([(x+(j-2)*.06,.35,0),(x+(j-2)*.10,.35,.75+.1*(j%2))],.011,m('#7fb468')),[tube([(x+(j-2)*.10,.35,.75+.1*(j%2)),(x+(j-2)*.10+.11*math.sin(a),.35,.86+.1*(j%2)+.05*math.cos(a))],.007,m('#9acb7c')) for a in[(k-3)*.4 for k in range(7)]]) for j in range(5)]
    S.row(6,pap)
scene('nile',mid=f_,light=day,far=lambda:(dunes('#f0d8a4',4)(),pyr3()))
def tentm(x,y,w=1.5,h=1.1,c=('#e0605a','#fff3df')):
    n=8
    for i in range(n):a=w/n;X=x-w/2+a*(i+.5);box((X,y,h*.36),(a*1.02,.8,h*.72),m(c[i%2]),.012)
    for i in range(n):
        X0=x-w/2-.06+(w+.12)*i/n;X1=x-w/2-.06+(w+.12)*(i+1)/n;t=lambda X:h*(.70+.42*(1-abs((X-x)/(w/2+.06))));o=link('t',mesh([(X0,y-.48,t(X0)-.0),(X1,y-.48,t(X1)),(X1,y+.45,t(X1)),(X0,y+.45,t(X0))],[(0,1,2,3)]),m(c[(i+1)%2]),smooth=False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.03
    o=link('gb',mesh([(x-w/2,y-.40,h*.71),(x+w/2,y-.40,h*.71),(x,y-.40,h*1.10)],[(0,1,2)]),m(c[1]),smooth=False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.03;door(x,y-.40,w*.30,h*.64,'#a9606a');cyl((x,y-.43,h*.88),h*.075,.03,m(c[0]),n=26,rot=(math.pi/2,0,0),b=.005)
def f_():
    gnd('#f2d596','#f9e3b0',2.9,.35,2.2);path('#fdf0cd',e='#e6cc98');S.row(4,lambda x,i:dune(x,2.5,2.8,.55+.35*sr(i),['#f0cf8e','#f6dba2'][i%2]),0,2.4);S.at(2.2,lambda x:tentm(x,1.1));S.at(5.8,lambda x:(palm(x,1.1,1.9,.25,2),palm(x+.45,1.3,1.5,-.2,3)));S.at(4.0,lambda x:(pot(x,.45,1.2,'#d98a5f','#fff3df'),pot(x+.4,.4,.9,'#6fb0b8','#fff3df')));S.row(6,lambda x,i:rock(x+.3,.25,.10+.05*sr(i),'#e6c48f',i));S.at(7.5,lambda x:cactus(x,.7,.8,'#8fbf7a',None))
scene('dunes',mid=f_,light=warm,far=lambda:(dunes('#f4dca6',4)(),pyr3()))
def f_():
    gnd('#efd89c','#f7e6b4',2.8,.3,2.4);path('#fcf0cc',e='#e6cfa0');S.at(4.2,lambda x:(cyl((x,1.05,.02),1.5,.05,mat('#6fd0d6',.1,coat=.6),n=64,b=0),setattr(bpy.context.scene.collection.objects[-1],'scale',(1,.52,1)),[rock(x+1.6*math.cos(a),1.05+.82*math.sin(a),.15+.07*sr(j),'#e0c9a0',j) for j,a in enumerate([k*TAU/20 for k in range(20)])],[lily(x+a,.9+b,.16,'#ff9fc4') for a,b in((-.7,.1),(.5,.3),(.9,-.1))]));S.row(5,lambda x,i:palm(x-.2,1.9-.3*(i%2),1.9+.2*sr(i),.25-.5*(i%2),i));S.at(1.3,lambda x:tentm(x,1.2,1.4,1.05,('#5f9fb8','#fff3df')));S.at(7.1,lambda x:tentm(x,1.2,1.3,1.,('#e6a04a','#fff3df')));S.row(7,lambda x,i:tuft(x+.3,.2,'#8fc47a',.22,i))
scene('oasis',mid=f_,light=day,far=dunes('#f2dca8',4))
def f_():
    slabs(('#ecc994','#e4bd85'),'#c99c66',1.9);box((P/2,2.0,1.6),(P+5,.2,3.4),m('#d9ab74',.9),.0);S.row(14,lambda x,i:[box((x,1.89,.22+.42*j),(.56,.05,.38),m(['#ebc48c','#e0b67c'][(i+j)%2],.9),.02) for j in range(7)])
    def col(x,i):lathe((x,1.2,0),[(.26,0),(.26,.08),(.19,.12),(.20,1.55),(.30,1.95),(.34,2.05),(.34,2.12)],m('#e6c08a'),n=36);[cyl((x,1.2,z),.212,.05,m(c),n=36,b=.006) for z,c in((.35,'#4fa0a8'),(.45,'#d9694f'),(1.35,'#4fa0a8'),(1.45,'#e8b04a'))]
    S.row(5,col);S.row(5,lambda x,i:torch(x+.84,1.72,1.35))
    def sar(x):box((x,.65,.14),(.72,1.0,.26),m('#4f7fa0'),.04);[egg((x,.62,z),(w,.16,h),mat('#f2c14e',.35,metal=.35),n=36) for z,w,h in((.85,.26,.62),)];egg((x,.50,1.28),(.17,.13,.19),mat('#f7cf6a',.4,metal=.2),n=28);[box((x+s*.17,.55,1.22),(.10,.10,.34),m('#4f7fa0'),.03) for s in(-1,1)];[egg((x+s*.06,.385,1.30),(.026,.015,.022),m('#3a2a2a'),n=10) for s in(-1,1)];[cyl((x,.62,z),.262 if z<1 else .2,.035,m('#4f7fa0'),n=34,b=.005) for z in(.55,.72,.88)]
    S.at(2.52,sar);S.at(5.9,sar);S.at(4.2,lambda x:[pot(x+a,.55+.1*abs(a),k,c,'#f2c14e') for a,k,c in((0,1.3,'#d98a5f'),(-.45,.95,'#4fa0a8'),(.45,.95,'#d9694f'))]);S.at(.2,lambda x:(box((x,.6,.18),(.62,.4,.34),m('#c98f4a'),.03),[ball((x+(j-3)*.08,.45,.40),.05,mat('#f7cf6a',.3,metal=.4),n=14) for j in range(7)]))
def lt():sky(((-1,'#d9a878'),(0,'#ffe0b8'),(1,'#f0c9a0')),.80);sun((.40,.62,-.75),1.7,'#ffe8c8',16)
scene('tomb',mid=f_,light=lt,far=none,night=1)
def f_():
    gnd('#a894bd','#b8a4ca',2.8,.3,2.4);path('#cbb9d6',e='#a08cb5');S.at(1.9,lambda x:(tentm(x,1.2,1.6,1.15,('#c96a7a','#ffe9d0')),point((x,.4,.5),6,'#ffd08a',.1)));S.at(6.4,lambda x:(tentm(x,1.3,1.4,1.05,('#6f8fc9','#ffe9d0')),point((x,.6,.5),5,'#ffd08a',.1)));S.at(4.2,lambda x:(fire(x,.5,1.15),[carpet(x+s*.75,.75,.01,.01,('#c96a7a','#ffe9d0','#6f8fc9')) for s in()],[egg((x+s*.62,.42,.07),(.20,.15,.07),m(['#e08aa0','#8fa9e0'][s>0]),n=20) for s in(-1,1)]));S.row(4,lambda x,i:palm(x+.9,1.9,1.9,.25-.5*(i%2),i,('#5f9f8a','#74b39c')));S.at(3.1,lambda x:pot(x,.35,1.,'#c97a6a','#ffe9d0'));S.row(6,lambda x,i:lamp(x+.4,.12,.55,'#8a7a9a',p=2.6));lines(P,.7,2.2,['#ffd98a'],8,.18,'bulb')
scene('starry',mid=f_,light=night,far=lambda:(dunes('#9686b8',4)(),S.at(5.2,lambda x:[pyramid(x+a,1.+b,w,w*.72,'#a594c4','#9886b8',9) for a,b,w in((0,0,2.2),(-1.8,.4,1.5))],3.)),night=1)
# ---- 法國 ----
def haus(x,y,w,h,c,rc='#8fa3bd',lit=None,seed=1,shopc=None):
    box((x,y,h/2),(w,.8,h),m(c),.03);a,b,e,f,H=w/2+.03,.43,w/2-.10,.26,.36;o=link('mr',mesh([(x-a,y-b,h),(x+a,y-b,h),(x+a,y+b,h),(x-a,y+b,h),(x-e,y-f,h+H),(x+e,y-f,h+H),(x+e,y+f,h+H),(x-e,y+f,h+H)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)]),m(rc),smooth=False);bev(o,.03,3);box((x,y-.02,h),(w+.10,.92,.06),m('#fffaf0'),.02);nz=max(1,int((h-.62)/.52))
    for k in(-1,1):box((x+k*w*.24,y-.36,h+.17),(.24,.20,.25),m('#fffaf0'),.02);win(x+k*w*.24,y-.46,h+.17,.13,.15,lit);cyl((x+k*w*.24,y-.36,h+.295),.13,.22,m(rc),n=24,rot=(math.pi/2,0,0),b=.01)
    for a in(-1,0,1):
        for j in range(nz):Z=.86+.52*j;win(x+a*w*.30,y-.41,Z,.17,.28,lit,arch=False);box((x+a*w*.30,y-.46,Z-.19),(.24,.07,.05),m('#6a7a8f'),.01)
    if shopc:box((x,y-.42,.30),(w*.82,.05,.52),mat('#d9eef6',.25,coat=.4),.02);awning((x,y-.62,.72),w*.92,.42,.12,[shopc,'#fffaf0'],7,.08)
    else:door(x,y-.41,.28,.48,'#7f9fb0');[win(x+a*w*.30,y-.41,.33,.17,.26,lit) for a in(-1,1)]
def f_():
    slabs(('#f2e2d4','#eadaca'),'#d2bda9');S.at(1.2,lambda x:haus(x,1.8,1.7,1.40,'#f7ead6',shopc='#ff9fb0'));S.at(7.1,lambda x:haus(x,1.8,1.75,1.40,'#fbe3d2',shopc='#8fc4c9'));S.at(4.2,lambda x:eiffel(x,2.3,2.0,'#d3a88f'));S.row(4,lambda x,i:tree(x+1.0,1.5,1.55,('#9ccf8a','#b0dc9c'),i) if i in(0,2) else None);S.at(2.9,lambda x:cafe(x,.25,('#ff9fb0','#fffaf0')));S.at(5.6,lambda x:cafe(x,.25,('#8fc4c9','#fffaf0')));S.at(4.2,lambda x:(bench(x,.45,'#a9c49a'),planter(x-.75,.45,.9,seed=2),planter(x+.75,.45,.9,seed=3)));S.row(2,lambda x,i:lamp(x-2.05,.0,1.45,'#5f7a7f'))
scene('paris',mid=f_,light=day,far=town(('#e6d9dc','#dccfda','#f0e2d9'),('#b5c0d6','#a9b5cf'),10,(.7,1.2)))
def f_():
    grass('#cbdc84','#dbe89a',2.7,('#ff8f8a','#ffffff','#ffd34d'));path('#f6e4bd',e='#e0d0ae');S.at(1.5,lambda x:house(x,1.6,1.5,.95,.9,'#fff0d6','thatch',('#d9a868','#cc9a5a'),.6,dc='#7fa9c9',chim=True));S.at(4.5,lambda x:windmill(x,2.0,1.6));S.at(6.8,lambda x:barn(x,1.7,.95,'#d9785f'));S.at(3.2,lambda x:(hay(x,.6,1.2),hay(x+.45,.75,1.),hay(x+.2,.62,.8)));S.at(5.6,lambda x:fence(x-.55,x+.55,.6));S.row(4,lambda x,i:tree(x+.1,2.4,1.4,('#a9cc74','#bcd988'),i,'#ff7a6a' if i%2 else None));S.at(7.9,lambda x:(house(x,.55,.42,.38,.36,'#e6a878','gable',('#d9785f',),.24,wins=0)))
scene('village',mid=f_,light=warm,far=hills('#d2dd9c',(.7,1.2),5,'#c4d28a'))
def willow(x,y,h=2.0):
    tube([(x,y,0),(x+.06,y,h*.35),(x-.02,y,h*.70)],.095,m('#a9825f'));lobes(x,y,h*.92,.46,['#a9d98a','#bce39d'],4,9,.62)
    for i in range(22):
        a=TAU*i/22;X=x+.66*math.cos(a);Y=y+.40*math.sin(a);L=(.50+.32*sr(i))*(1. if abs(math.cos(a))>.35 else .55);Z=h*.86
        [egg((X+.05*math.cos(a)*j/5+.012*math.sin(j*2),Y+.03*math.sin(a)*j/5,Z-L*(j+.4)/6),(.050,.040,L*.115),m(['#a5d686','#b9e09a','#93ca76'][(i+j//3)%3]),n=12) for j in range(6)]
def f_():
    sea('#7fcbe0',.35,3.0);gnd('#b5dc88','#c9e8a0',.40);path('#f3e2ba',e='#d9d4c4');S.row(8,lambda x,i:hill(x,3.6,2.3,.45+.2*sr(i),['#a9d48a','#bbe09c'][i%2],.35),0,2.4);S.at(1.4,lambda x:willow(x,3.0,1.7));S.at(6.6,lambda x:willow(x,3.1,1.6));S.row(9,lambda x,i:lily(x,.9+1.3*sr(i),.20,['#ff9fc4','#fff3f8',None][i%3]));S.row(8,lambda x,i:reeds(x+.3,.45,.7,5,i));S.at(4.2,lambda x:(box((x,1.6,.10),(.9,.7,.08),m('#d9a878'),.02),house(x,1.65,.62,.42,.5,'#fff3df','gable',('#e8695a',),.34,wins=0)));S.row(6,lambda x,i:bush(x+.6,-.05,.17,('#94c87a','#a8d68c'),['#ffb0c8','#ffffff'],i));S.at(4.2,lambda x:abridge(x+2.0,1.0,1.3,.35,'#fff3e2',.45))
scene('pond',mid=f_,light=day,far=woods(('#b9dfae','#c9e8bc'),10,(1.1,1.6)))
def f_():
    slabs(('#f0cfa2','#e8c393'),'#cfa06c',1.5,1.68,.30);shelfwall(P)
    def cab(x,i):
        box((x,1.15,.42),(1.30,.55,.84),m(['#a9d6cf','#ffd9c4','#b9cfee'][i%3]),.04);box((x,1.13,.87),(1.36,.62,.07),m('#fffaf2'),.025);[box((x+a,.86,.42),(.56,.03,.62),m(['#bfe3dc','#ffe6d6','#cbdcf4'][i%3]),.03) for a in(-.31,.31)];[ball((x+a,.84,.55),.03,mat('#f2c14e',.3,metal=.5),n=12) for a in(-.08,.08)]
    S.row(5,cab);S.row(5,lambda x,i:(box((x,1.36,1.78),(1.35,.24,.05),m('#d9a26c'),.015),[(pot(x+(j-2)*.24,1.34,.0+.45,['#ff9f8a','#ffd166','#8fd0b4','#a9b9f0','#f7a8d0'][(i+j)%5]),setattr(bpy.context.scene.collection.objects[-1],'location',(x+(j-2)*.24,1.34,1.80))) for j in range(5)]))
    def oven(x):box((x,1.05,.45),(.95,.62,.90),m('#ff9f94'),.06,5);box((x,.73,.42),(.66,.03,.40),mat('#ffd9a0',.3,emit='#ffb45a',power=.9),.04);[cyl((x+(j-1.5)*.18,.72,.76),.045,.05,m('#fffaf2'),n=20,rot=(math.pi/2,0,0)) for j in range(4)];lathe((x-.2,1.0,.92),[(.16,0),(.19,.04),(.19,.22),(.17,.22)],mat('#8fb9d9',.35,coat=.4),n=32);[egg((x-.2+k*.05,1.0,1.28+k*.16),(.06+.03*k,)*3,m('#ffffff'),n=14) for k in range(3)]
    S.at(4.2,oven);S.at(1.7,lambda x:cake(x,.98,.42) or setattr(bpy.context.scene.collection.objects[-1],'location',bpy.context.scene.collection.objects[-1].location));S.at(4.2,lambda x:cone(x,1.35,1.55,.55,.55,m('#c9d9df')))
    for q in(1.7,6.8):
        n0=len(bpy.data.objects);S.at(q,lambda x:[(cyl((x,1.02,.90+.10*j+.05),.22-.06*j,.11,m(['#ffd9e6','#fff6ea','#ffc4d6'][j]),n=36,b=.02)) for j in range(3)]);S.at(q,lambda x:ball((x,1.02,1.27),.045,m('#ef4f69'),n=16))
    lines(P,.95,2.35,['#ff9f8a','#ffd166','#8fd0b4'],11,.10)
scene('kitchen',mid=f_,light=day,far=none)
def f_():
    grass('#c4cf94','#d4dea8',2.8,None);path('#f4e4c4',e='#e0d2c0')
    for r in range(5):S.row(15,lambda x,i,r=r:[(tube([(x+(j-1.5)*.10,.10+.52*r,0),(x+(j-1.5)*.13,.10+.52*r,.26)],.008,m('#9cb87a')),egg((x+(j-1.5)*.13,.10+.52*r,.34),(.050,.045,.115),m(['#a58ae0','#b79cf0','#957ad4'][(i+j+r)%3]),n=12)) for j in range(4)])
    S.at(6.4,lambda x:house(x,2.5,1.4,.9,.8,'#f7e2c4','tiles',('#d98a6a','#cc7c5c'),.42,dc='#8f9fd0'));S.at(1.9,lambda x:[cypress(x+(j-1)*.42,2.6,1.5+.2*(j%2)) for j in range(3)]);S.row(12,lambda x,i:bush(x,-2.3,.14,('#a58ae0','#b79cf0'),None,i))
scene('lavender',mid=f_,light=warm,far=hills('#c4b0e6',(.6,1.1),5,'#b5a0dc'))
# ---- 泰國 ----
def chedi(x,y,k=1.,c='#f7cf6a'):M=mat(c,.4,metal=.25);[box((x,y,(.08+.13*j)*k),((1.1-.18*j)*k,(1.1-.18*j)*.7*k,.14*k),m('#fff3e2'),.02) for j in range(3)];lathe((x,y,.42*k),[(.40*k,0),(.42*k,.08*k),(.36*k,.30*k),(.20*k,.50*k),(.12*k,.60*k),(.13*k,.66*k),(.08*k,.72*k),(.05*k,1.05*k),(.015*k,1.45*k),(0,1.5*k)],M,n=44)
def wat(x,y,k=1.,lit=None):
    box((x,y,.10*k),(2.1*k,1.1*k,.20*k),m('#fff3e2'),.02);box((x,y,.55*k),(1.5*k,.8*k,.75*k),m('#fffaf0'),.02);[pillar(x+a*k,y-.52*k,.90*k,.045*k,'#f7cf6a') for a in(-.75,-.45,.45,.75)];door(x,y-.41*k,.3*k,.55*k,'#d9584f');[win(x+a*.52*k,y-.41*k,.62*k,.16*k,.26*k,lit,'#f7cf6a') for a in(-1,1)]
    for j,(w,z,h) in enumerate(((2.0,.98,.42),(1.45,1.25,.48))):gable(x,y,z*k,w*k,1.0*k-.2*j,h*k,['#e8785a','#5fae8a'][j],.10);[tube([(x+s*w*.40*k,y-.0,(z+h)*k),(x+s*w*.44*k,y,(z+h+.10)*k),(x+s*w*.42*k,y,(z+h+.22)*k)],.022*k,mat('#f7cf6a',.4,metal=.25)) for s in(-1,1)]
def f_():
    grass('#b9d684','#cbe29a',2.8,('#ff9fc4','#ffd34d','#ffffff'));path('#f7e6bd',e='#e0d2ae');S.at(4.2,lambda x:wat(x,1.7,1.1));S.at(1.5,lambda x:chedi(x,1.9,1.05));S.at(6.9,lambda x:chedi(x,1.9,1.05));S.row(4,lambda x,i:palm(x-.05,2.4,1.9,.2-.4*(i%2),i));S.row(6,lambda x,i:(lathe((x,.25,0),[(.12,0),(.20,.12),(.20,.22),(.17,.22)],m('#7fb0b8'),n=30),lily(x,.25,.15,'#ff9fc4'),setattr(bpy.context.scene.collection.objects[-1],'location',bpy.context.scene.collection.objects[-1].location)));S.row(6,lambda x,i:flower(x+.02,.25,'#ff8fc0',.36,2.2));S.row(5,lambda x,i:bush(x+.8,.75,.2,('#8cc274','#a0d088'),['#ff9fc4'],i))
scene('temple',mid=f_,light=day,far=hills('#b9d69c',(.8,1.4),5,'#a9ca8c'))
def f_():
    sea('#5fd0d4',.35,6.,1);gnd('#fbe9bf','#fdf2d4',.42,.2,4.);S.at(1.6,lambda x:karst(x,3.6,1.35,1.15,seed=1));S.at(3.5,lambda x:karst(x,4.6,1.0,.95,seed=2));S.at(6.5,lambda x:karst(x,4.0,1.4,1.30,seed=4))
    def tail_(x,y,k=1.):gondola(x,y,k,'#c98a5a','#ffd34d');[tube([(x+.92*k+.02*j,y-.02,.56*k),(x+.95*k+.03*j,y-.04,.34*k)],.014*k,m(c)) for j,c in enumerate(('#ff7a8a','#ffd34d','#6fd0b0'))]
    S.at(4.3,lambda x:tail_(x,1.4,1.15));S.at(.3,lambda x:tail_(x,2.4,.9));S.row(3,lambda x,i:palm(x-.7,.05,2.2,.35-.7*(i%2),i));S.at(2.4,lambda x:umbrella(x,-.05,('#ffb35c','#fff6ec'),1.0,.46));S.at(6.0,lambda x:(umbrella(x,-.05,('#6fd0b0','#fff6ec'),1.0,.46),egg((x+.5,-.2,.10),(.12,.12,.11),m('#8fbf57'),n=20)));S.row(7,lambda x,i:egg((x,-2.2-1.2*sr(i),.02),(.05,.04,.02),m(['#ffb0a0','#fff3e0'][i%2]),n=12))
scene('beachth',mid=f_,light=day,far=isles('#c9c0b0','#9fd0a8',4))
def fboat(x,y,k,goods,seed=1):gondola(x,y,k,'#b97f52','#ffd9a0');[ball((x+(j-3)*.13*k,y-.02+.04*(j%2),.26*k),.075*k,m(goods[(j+seed)%len(goods)],.5),n=16) for j in range(7)]
def f_():
    sea('#79c4b0',.30,2.6);quay('#e6bf8f','#dcb282','#b98a5a',.34,'#d9a56f');C=['#ff9f3a','#ef5468','#8fbf57','#ffd34d']
    def st(x,i):[cyl((x+a,2.5+b,.25),.045,.6,m('#a9785a'),n=14) for a in(-.7,.7) for b in(-.3,.3)];box((x,2.5,.50),(1.7,.9,.08),m('#c98f62'),.02);house(x,2.6,1.4,.75,.6,['#ffd9a0','#a9d6cf','#f7b5a5','#d9c4f0'][i%4],'gable',(['#d9785a','#5fa08f','#c97a8a','#8a7ac0'][i%4],),.5,seed=i);bpy.context.scene.collection.objects
    n=5
    for i in range(n):
        def one(x,i=i):
            before=set(bpy.data.objects);st(x,i)
        S.at((i+.5)*P/n,one)
    S.at(1.9,lambda x:fboat(x,.85,1.05,C,0));S.at(4.9,lambda x:fboat(x,1.15,1.0,C,1));S.at(7.4,lambda x:fboat(x,.75,.95,C,2));S.row(5,lambda x,i:umbrella(x+.5,.02,(C[i%4],'#fff6ec'),1.15,.42));S.row(5,lambda x,i:(box((x-.35,.05,.14),(.42,.3,.26),m('#d9a56f'),.02),[ball((x-.35+a,-.02+b,.31),.075,m(C[(i+1)%4],.5),n=16) for a,b in((-.1,0),(.1,0),(0,.08))]));lines(P,.35,2.3,['#ff9f8a','#ffd166','#8fd0b4'],8,.14)
scene('market2',mid=f_,light=day,far=woods(('#a9d89a','#bbe3ac'),11,(1.2,1.8)))
def krath(x,y,k=1.):[egg((x+.10*k*math.cos(a),y+.07*k*math.sin(a),.05*k),(.075*k,.04*k,.045*k),m(['#8fcf8a','#ff9fc4'][j%2]),(0,.5,a),12) for j,a in enumerate([q*TAU/8 for q in range(8)])];cyl((x,y,.10*k),.02*k,.12*k,m('#fff3e0'),n=12);egg((x,y,.20*k),(.028*k,.028*k,.05*k),glow('#ffc860',6.),n=12)
def f_():
    sea('#6a70b0',.30,2.9);gnd('#a598c4','#b3a6d0',.36,.3);path('#d3c3d6',e='#b0a0c4');S.row(16,lambda x,i:krath(x+.1*sr(i),.55+2.1*sr(i*3+1),1.3));S.at(4.2,lambda x:(wat(x,3.4,.98,'#ffdf9a'),));S.at(1.3,lambda x:chedi(x,3.4,.95,'#e6b95a'));S.at(7.2,lambda x:chedi(x,3.4,.95,'#e6b95a'));S.row(3,lambda x,i:palm(x-.6,.0,2.1,.3-.6*(i%2),i,('#4f8a80','#5f9f92')));S.row(5,lambda x,i:bush(x+.4,.02,.18,('#6f9a92','#7fab9f'),['#ff9fc4','#ffd98a'],i));lines(P,.15,2.2,['#ffb06a','#ff8fa0'],7,.15,'lan')
scene('lantern2',mid=f_,light=night,far=hills('#6f68a8',(.6,1.1),5,'#645d9c'),night=1)
