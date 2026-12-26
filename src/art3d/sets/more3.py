def onz(z,fn):
    sc=bpy.context.scene.collection;a=set(sc.objects);fn()
    for o in list(sc.objects):
        if o not in a and o.parent is None:o.location.z+=z
# ---- 美國 ----
def f_():
    gnd('#d9cf7c','#e6de94',2.8,.3);path('#f4e2b4',e='#d9caa0');S.at(4.3,lambda x:barn(x,1.7,1.25));S.at(1.6,lambda x:silo_mill(x,1.7,1.95));S.at(2.7,lambda x:(hay(x,.6,1.3),hay(x+.5,.8,1.1)));S.at(6.9,lambda x:(house(x,1.8,1.3,.95,.8,'#fff6ea','gable',('#8fa9c4',),.5,dc='#d9785f',chim=True)));S.row(24,lambda x,i:[(tube([(x+j*.05,.10+.35*sr(i),0),(x+j*.07+.02,.10+.35*sr(i),.34+.08*sr(i+j))],.010,m('#e0bd5a')),egg((x+j*.07+.02,.10+.35*sr(i),.42+.08*sr(i+j)),(.022,.022,.06),m('#f0cf6a'),n=10)) for j in range(3)]);S.at(.4,lambda x:fence(x-.6,x+.6,.65));S.at(5.9,lambda x:fence(x-.45,x+.45,.65));S.row(14,lambda x,i:tuft(x,-2.-1.6*sr(i),'#d9c86a',.15,i))
scene('prairie',mid=f_,light=day,far=hills('#dcd490',(.4,.8),4,'#cfc87e'))
scene('canyon2',mid=canyon_('#d98a62','#f0b88f','#e6b084','#efc198','#f7deb8',lambda:(S.at(6.5,lambda x:pine(x,.8,1.2,'#7fae7a')),S.at(1.9,lambda x:pine(x,.7,1.0,'#8cb884')))),light=warm,far=lambda:S.row(6,lambda x,i:mesa(x,.8*(i%2),1.7+.5*sr(i),.9+.9*sr(i+2),['#e6a582','#e0997a'][i%2],'#f2c4a0',i,6),0,2.))
def sky_(x,y,w,h,c,lit=None,seed=1):
    box((x,y,h/2),(w,.7,h),m(c),.03);nz=int(h/.30);nx=max(2,int(w/.26))
    for i in range(nx):
        for j in range(1,nz):box((x-w/2+w*(i+.5)/nx,y-.36,.30*j+.12),(w/nx*.62,.03,.17),mat('#d9f0fa',.3,coat=.3) if not lit or sr(i*7+j*3+seed)<.4 else mat('#fff0c0',.5,emit=lit,power=1.3),.012,2)
    box((x,y,h+.04),(w*.7,.5,.10),m('#fffaf2'),.02)
def f_():
    slabs(('#dfe0e4','#d2d4da'),'#b5b8c2');S.row(6,lambda x,i:sky_(x,2.0+.25*(i%2),1.15+.15*(i%2),1.9+.7*sr(i+1),['#f2c4b0','#c4d6ec','#f0dcb4','#d3c9ec','#b9dcd6','#f0b9c0'][i],seed=i));S.at(1.7,lambda x:taxi(x,.45,1.15));S.at(6.6,lambda x:taxi(x,.55,1.05));S.at(4.1,lambda x:(shop(x,.55,1.05,['#ef6a6a','#fffaf0'],'#ffd98a',0,1.4),));S.row(4,lambda x,i:lamp(x+.55,.05,1.45,'#6a7a96'));S.at(3.0,lambda x:(cyl((x,.05,.16),.07,.30,m('#ef6a6a'),n=22),egg((x,.05,.33),(.08,.08,.06),m('#ef6a6a'),n=20),[cyl((x+s*.08,.05,.22),.035,.07,m('#ef6a6a'),n=14,rot=(0,math.pi/2,0)) for s in(-1,1)]));S.row(3,lambda x,i:planter(x+.35,.2,.95,seed=i,pc='#8fa9c4'))
def fa():
    S.row(12,lambda x,i:box((x,.5*(i%2),(.6+1.1*sr(i*3))/1),(.62,.5,1.2+2.2*sr(i*3)),m(['#c4cfe6','#d3cbe6','#b9c9e0'][i%3]),.03));S.at(2.2,lambda x:(box((x,-.5,.25),(.42,.4,.5),m('#d9cdb9'),.02),lathe((x,-.5,.5),[(.15,0),(.17,.15),(.11,.55),(.08,.70),(.09,.78),(.07,.90),(0,.95)],m('#9fd0b9'),n=26),tube([(x+.08,-.5,1.12),(x+.16,-.5,1.35),(x+.17,-.5,1.55)],.03,m('#9fd0b9')),egg((x+.17,-.5,1.62),(.05,.05,.08),glow('#ffd98a',1.5),n=14)))
scene('city',mid=f_,light=day,far=fa)
def f_():
    gnd('#94b09a','#a3bfa8',2.7,.35);path('#d3c6b0',e='#b0aa9e');S.row(8,lambda x,i:pine(x,2.2-.5*(i%2),2.1+.4*sr(i),['#4f8a7a','#5f9a86'][i%2],None,i,4));S.at(2.2,lambda x:(logcabin(x,1.1,1.45)));S.at(5.0,lambda x:fire(x,.5,1.15));S.at(6.4,lambda x:(tent(x,1.0,1.25,.95,('#ff9a5c','#ffe9b4')),point((x,.4,.4),4,'#ffcf8a',.1)));S.row(5,lambda x,i:(cyl((x+.55,.30,.14),.15,.28,m('#a9785a'),n=26),cyl((x+.55,.30,.285),.13,.012,m('#e6c49a'),n=26)));S.row(7,lambda x,i:mush(x+.2,.05,.15,['#ff8f7a','#ffd36a'][i%2]));S.row(9,lambda x,i:fern(x,-2.3-.8*sr(i),.32,('#7fae86','#8fbe94')));S.row(14,lambda x,i:ball((x,.6*sr(i),.4+1.1*sr(i+4)),.018,glow('#fff3a0',9.),n=8))
scene('forest2',mid=f_,light=night,far=lambda:S.row(13,lambda x,i:pine(x,.4*(i%2),1.4+.7*sr(i),['#4f7a80','#5a868a'][i%2],None,i,4),0,2.),night=1)
def bigtop(x,y,w=1.8,h=1.5,c=('#ff8f8a','#fffaf2')):
    n=16
    for i in range(n):a0=TAU*i/n;a1=TAU*(i+1)/n;v=[(x+w/2*math.cos(a),y+w*.32*math.sin(a),z) for a in(a0,a1) for z in(0,h*.45)]+[(x,y,h)];o=link('b',mesh(v,[(0,2,3,1),(1,3,4)]),m(c[i%2]),smooth=False)
    [egg((x+w/2*1.0*math.cos(a),y+w*.32*math.sin(a),h*.45),(.07,.07,.07),m('#ffd34d'),n=12) for a in[math.pi+j*math.pi/9 for j in range(10)]];box((x,y-w*.32,h*.18),(w*.22,.05,h*.36),m('#c9606a'),.02);flagpole(x,y,h+.32,'#ffd34d')
def f_():
    grass('#c4dc8a','#d6e8a2',2.8,('#ff9fbc','#ffffff'),20);path('#f7e6c8',e='#e6d3b9');S.at(1.6,lambda x:ferris(x,2.1,.92));S.at(4.3,lambda x:carousel(x,1.35,1.15));S.at(7.0,lambda x:bigtop(x,1.7,1.9,1.75));S.at(2.9,lambda x:shop(x,.55,1.0,['#7fb8f0','#fffaf0'],'#ffd98a',3,1.35));S.at(5.7,lambda x:shop(x,.5,1.0,['#f79ab5','#fffaf0'],'#a9d6cf',0,1.35));C=['#ff8f8a','#ffd34d','#7fc9b0','#8fb0f0','#f7a0d0'];lines(P,.2,2.25,C,12,.14);S.at(.3,lambda x:balloons(x,.25,1.2,C,1.1,6));S.at(8.0,lambda x:gift(x,.3,.8,'#8fb0f0','#fff3df'))
scene('fair',mid=f_,light=day,far=lambda:(hills('#cfc6ea',(.4,.8),5,'#c0d6a4')(),S.at(5.6,lambda x:ferris(x,.2,.62))))
# ---- 摩洛哥 ----
def f_():
    slabs(('#f0c4a0','#e6b58f'),'#c9906c');S.row(5,lambda x,i:(box((x,2.0,1.15),(1.72,.5,2.3),m(['#eeb08c','#e6a27c'][i%2]),.04),arch(x,1.72,.84,.80,.13,'#fbe3cc',.1),door(x,1.77,.84,.89,'#a9604f'),[box((x+a,1.72,2.05),(.12,.04,.12),m('#5fb0b0'),.01) for a in(-.5,-.25,0,.25,.5)]));S.at(1.5,lambda x:[spice(x+(j-1.5)*.40,.55,c,1.15) for j,c in enumerate(('#ffb020','#e0503a','#8fae3a','#c97a4a'))]);S.at(4.2,lambda x:(awn(x,1.0,1.8,1.6,['#5fb0b0','#fff3df']),box((x,1.1,.36),(1.6,.5,.7),m('#d9925f'),.03),[onz(.71,lambda j=j,c=c:pot(x+(j-2)*.32,.98,.75,c,'#fff3df')) for j,c in enumerate(('#e0605a','#5fb0b0','#ffc24a','#6f8fd0','#e0805f'))]));S.at(6.9,lambda x:[carpet(x+(j-1)*.60,1.1,.52,1.2,[('#d9584f','#ffe0a0','#5f8fb8'),('#5fa08f','#fff0d9','#e0785a'),('#e0a040','#fff3df','#b5506a')][j]) for j in range(3)]);lampions(.35,2.0,8);S.at(2.8,lambda x:(pot(x,.35,1.2,'#d9785f','#ffe0a0'),pot(x+.36,.4,.85,'#6f8fd0','#fff3df')));S.at(5.6,lambda x:pot(x,.35,1.1,'#5fb0b0','#fff3df'))
scene('souk',mid=f_,light=warm,far=town(('#eab08c','#e2a07c','#f0c09c'),('#d9906f',),9,(.8,1.4),None,lambda:S.at(3.,lambda x:(box((x,.0,.95),(.42,.42,1.9),m('#e6a27c'),.03),box((x,.0,2.0),(.26,.26,.3),m('#fbe3cc'),.02),onion(x,.0,2.15,.13,.2,'#5fb0b0')))))
def f_():
    slabs(('#cfe0f4','#bfd4ee'),'#94b3dc');B=['#7fa9e6','#9cc0f0','#6f9ade','#b5d3f6','#8ab3ea']
    def h(x,i):
        H=1.35+.5*sr(i);box((x,1.9,H/2),(1.42,.8,H),m(B[i%5]),.06,5);box((x,1.9,H+.03),(1.46,.84,.08),m('#ffffff'),.03);box((x,1.52,.20),(1.40,.05,.40),m(B[(i+2)%5]),.03);door(x-.32,1.49,.34,.66,['#4f7fd0','#5f8fdc'][i%2]);win(x+.32,1.49,.72,.24,.30,None,'#ffffff',True);[planter(x+a,1.25,.62,('#ff8fab','#ffd34d','#ffffff'),i+j,'#ffffff') for j,a in enumerate((-.02,.32,.58))]
        for j in range(3):box((x-.32,1.38-.12*j,.10-.03*j),(.52,.13,.20-.06*j),m('#e6f0fb'),.015)
    S.row(6,h);S.row(3,lambda x,i:(lathe((x,.35,0),[(.12,0),(.16,.24),(.17,.27),(.13,.27)],m(['#ff9a6a','#ffd34d','#ff8fab'][i]),n=28),lobes(x,.35,.42,.17,['#8fcf7e','#7cc070'],i,5)));S.at(4.2,lambda x:arch(x,.95,.9,.95,.18,'#a9c9f2',.35));S.row(4,lambda x,i:lamp(x+.7,.05,1.2,'#5f7fb5'))
scene('bluecity',mid=f_,light=day,far=lambda:(mounts('#a9bfe0','#e6eefa',4,(1.3,1.9),'#9ab5de')(),))
# ---- 紐西蘭 ----
def sheep(x,y,k=1.,f=1):
    [egg((x+a*k,y-b*k,z*k),(r*k,r*k,r*k),m('#ffffff'),n=18) for a,b,z,r in((0,0,.24,.15),(-.13,.02,.25,.12),(.13,.02,.25,.12),(-.06,.05,.33,.11),(.07,.05,.33,.11),(0,.06,.18,.12))];egg((x+.24*f*k,y-.05*k,.29*k),(.075*k,.065*k,.085*k),m('#5a4f5f'),n=18);[cyl((x+a*k,y,.06*k),.022*k,.12*k,m('#5a4f5f'),n=10) for a in(-.10,.10)];[ball((x+(.24*f+s*.028)*k,y-.115*k,.31*k),.012*k,m('#ffffff'),n=8) for s in(-1,1)]
def f_():
    grass('#a0d86c','#b9e886',2.8);path('#f6e6c0',e='#d9d6c4');S.row(5,lambda x,i:hill(x,2.5,2.8,.45+.3*sr(i),['#97d164','#a9dc78'][i%2],.35),0,2.4);S.row(6,lambda x,i:sheep(x+.2*sr(i),.45+.8*sr(i+3),1.25,1 if i%2 else -1));S.at(1.6,lambda x:barn(x,2.1,.85,'#e0705f'));S.row(3,lambda x,i:fence(x-.9,x+.5,1.55),.6);S.row(3,lambda x,i:tree(x+1.2,2.3,1.5,('#7cc460','#90d274'),i));S.at(6.2,lambda x:[sheep(x+.3,1.9,.7),sheep(x-.4,2.1,.6,-1)])
scene('meadow',mid=f_,light=day,far=mounts('#a9c4d9','#ffffff',4,(1.3,1.9),'#b0dc98'))
def f_():
    grass('#8fc46a','#a5d480',2.7,('#ffffff','#ffd9f0'),16);path('#e6d8ae',e='#c9c4a4');S.row(6,lambda x,i:treefern(x-.1,1.5-.4*(i%2),1.15+.3*sr(i),1.0));S.row(9,lambda x,i:fern(x+.3,.45,.75+.2*sr(i),(['#5fa866','#74bb78'],['#7cc06a','#92d080'])[i%2]));S.row(9,lambda x,i:fern(x,.02,.42,('#8fd07a','#a5de90')))
    def koru(x,i):tube([(x,.25,0),(x,.25,.32)]+[(x+(.13-.018*j)*math.cos(a),.25,.42+(.13-.018*j)*math.sin(a)) for j,a in enumerate([math.pi-.7*k for k in range(7)])],.026,m('#a5d66a'))
    S.row(5,lambda x,i:koru(x+.75,i));S.row(4,lambda x,i:tree(x+.6,2.4,2.0,('#6fb268','#84c47a'),i));S.at(4.2,lambda x:rock(x,.55,.28,'#a9b59a',2))
scene('fern',mid=f_,light=day,far=woods(('#9fd096','#b3dea8'),11,(1.3,1.9)))
def f_():
    sea('#5fc0e4',.35,5.4,1);gnd('#f0e2be','#f8ecd0',.42,.2,4.);path('#fbf2da',e='#d9d2c0');S.at(1.8,lambda x:(house(x,.95,1.0,.7,.8,'#e8786a','gable',('#fff6ea',),.42,dc='#ffffff',wins=1,fl=False),[cyl((x+a,.5,.0),.04,.5,m('#b98a68'),n=12) for a in(-.4,.4)]));S.at(4.6,lambda x:bark(x,1.6,1.1,'#6fa8d9','#fff3df',('#ffffff','#ffd34d')));S.at(7.2,lambda x:bark(x,2.9,.9,'#e8786a'));S.row(4,lambda x,i:tree(x+.2,.02,1.5,('#8cc86f','#a0d884'),i,'#ff6a5a'));S.at(3.2,lambda x:(box((x,1.0,.14),(.5,1.5,.06),m('#d9b08a'),.01),[cyl((x+a,.4+b,.05),.03,.35,m('#b98a68'),n=10) for a in(-.2,.2) for b in(0,.9)]));S.row(8,lambda x,i:rock(x+.3,-2.1-.6*sr(i),.08,'#d9d2c4',i))
scene('bay',mid=f_,light=day,far=mounts('#a9bfe0','#ffffff',4,(1.3,2.0),'#a9d3a4'))
def f_():
    grass('#a5d96c','#bde886',2.8,None);path('#f4e3b9',e='#d9d2b9');C=['#ffd34d','#6fb7d9','#ef7f6a','#7fc97f'];S.row(4,lambda x,i:hobbit(x,1.35+.3*(i%2),1.15,C[i],['#93d062','#a3da74'][i%2]));S.row(4,lambda x,i:fence(x+.65,x+1.35,.75,'#e6c49a'));S.row(44,lambda x,i:flower(x+.05*sr(i),(.12+.45*sr(i)) if i%3 else -2.0-1.4*sr(i),['#ff8fab','#ffd34d','#ffffff','#b58af0'][i%4],.13,1.5));S.row(3,lambda x,i:tree(x+.35,2.4,1.6,('#7cc45c','#92d272'),i,'#ff7a6a'));S.at(5.3,lambda x:(barrel(x,.5),));S.row(4,lambda x,i:lamp(x+.95,.10,.75,'#9a7a5a',p=1.))
scene('hobbit',mid=f_,light=day,far=hills('#bfe08a',(.7,1.3),5,'#aed678'))
def f_():
    grass('#a5da78','#bbe890',2.8,None);path('#f7e8c6',e='#dcd6c0');R=[['#ff6f7f','#ff8fa0'],['#ffd34d','#ffe07a'],['#ff9fd0','#ffb9dc'],['#ffffff','#fff3df'],['#b58af0','#c9a5f7'],['#ff9a5c','#ffb27f']]
    for r in range(6):S.row(21,lambda x,i,r=r:[(tube([(x+(j-.5)*.19,.05+.40*r,0),(x+(j-.5)*.19,.05+.40*r,.22)],.010,m('#6fae4e')),egg((x+(j-.5)*.19,.05+.40*r,.28),(.055,.05,.075),m(R[r][(i+j)%2]),n=14)) for j in range(2)])
    S.at(6.3,lambda x:windmill(x,2.6,1.5));S.at(1.8,lambda x:[(box((x+a,.0-.05,.20),(.30,.26,.30),m('#ffe9a8'),.02),box((x+a,-.05,.39),(.36,.32,.06),m('#fffaf0'),.02),box((x+a,-.19,.12),(.14,.02,.03),m('#8a6a4a'),.004)) for a in(-.22,.26)])
scene('flowerf',mid=f_,light=day,far=hills('#c0dfa0',(.6,1.1),5,'#cfc4ec'))
# ---- 英國 ----
def f_():
    slabs(('#e6e0d9','#d9d3cc'),'#bdb5ae');S.at(1.9,lambda x:bigben(x,2.1,2.02));S.at(4.6,lambda x:bus(x,1.05,k=1.25));S.at(7.2,lambda x:haus(x,1.95,1.6,1.40,'#e0a088','#7f8fae'));S.at(3.2,lambda x:phonebox(x,.35,1.15));S.at(.3,lambda x:haus(x,1.95,1.3,1.40,'#f0d9c0','#7f8fae'));S.row(3,lambda x,i:lamp(x-.1,.0,1.45,'#4f6a7f'));S.at(6.0,lambda x:(bench(x,.35,'#8fb58a'),));S.row(4,lambda x,i:tree(x+.9,2.3,1.5,('#94c884','#a8d698'),i) if i%2 else None);S.row(5,lambda x,i:planter(x+.4,.15 if i%2 else .25,.85,('#ff8f9f','#ffffff','#8fb0f0'),i,'#5f7f9a'))
scene('london',mid=f_,light=day,far=town(('#c4cfe0','#d3cfe0','#e0d3cf'),('#a9b5cc','#b9bfd3'),10,(.7,1.2)))
def f_():
    gnd('#d6c670','#e2d488',2.8,.35);path('#f6e2bd',e='#dcc49a');A=(('#ffb04a','#ffc46a'),('#f08a4a','#f7a05f'),('#ffd34d','#ffde7a'),('#e8705a','#f0866f'));S.row(6,lambda x,i:tree(x,2.0-.6*(i%2),1.9+.3*sr(i),A[i%4],i));S.at(4.2,lambda x:(cyl((x,.9,.015),.95,.04,mat('#8fcbdc',.12,coat=.6),n=56,b=0),setattr(bpy.context.scene.collection.objects[-1],'scale',(1,.45,1)),[rock(x+1.0*math.cos(a),.9+.46*math.sin(a),.10+.04*sr(j),'#cfc4b4',j) for j,a in enumerate([k*TAU/18 for k in range(18)])]));S.at(2.2,lambda x:bench(x,.35));S.at(6.4,lambda x:bench(x,.35));S.row(4,lambda x,i:lamp(x+1.05,.0,1.35,'#6a7a6a'));S.row(60,lambda x,i:egg((x+.05,(.05+1.2*sr(i)) if i%2 else -.4-3.*sr(i),.02),(.045,.03,.012),m(A[i%4][0]),(0,0,i),10))
scene('park2',mid=f_,light=warm,far=woods(('#e6b87a','#eec98f'),11,(1.2,1.7)))
def f_():
    grass('#a9d880','#bee698',2.8);path('#f3e6d3',e='#d9d3cc');S.at(4.2,lambda x:castle(x,1.9,1.10,'#efe6e6',('#7f9fd9','#8fb0e6')));S.row(2,lambda x,i:tree(x+1.35 if i else x-1.2,2.0,1.6,('#7fc070','#94d084'),i));S.at(1.9,lambda x:(lathe((x,.8,0),[(.03,0),(.32,.0),(.34,.25),(.26,.60),(.12,.9),(0,1.0)],m('#7fbf6f'),n=36),));S.at(6.5,lambda x:lathe((x,.8,0),[(.03,0),(.32,.0),(.34,.25),(.26,.60),(.12,.9),(0,1.0)],m('#7fbf6f'),n=36));S.row(4,lambda x,i:flagpole(x+.55-.4*(i==1),.35,1.3,['#7f9fd9','#ff8f8a'][i%2]));S.row(8,lambda x,i:bush(x+.3,.30,.17,('#8cc87a','#a0d88e'),['#ff9fbc','#ffffff'],i))
scene('castle',mid=f_,light=day,far=hills('#b0d49c',(.7,1.3),5,'#a0c88a'))
def f_():
    grass('#aedb84','#c2e89c',2.8);path('#f3e8d9',e='#e0d6cc');S.row(9,lambda x,i:box((x,1.5,.36),(P/9+.02,.42,.72),m(['#86c274','#92cc80'][i%2]),.12,5));S.at(1.7,lambda x:arch(x,1.05,.8,.95,.12,'#ffffff',.18));S.row(3,lambda x,i:[egg((1.7+i*2.8+a,.95,z),(.05,.04,.05),m(['#ff7f9f','#ffb0c4'][j%2]),n=12) for j,(a,z) in enumerate(())])
    def rose(x):[(egg((x+.52*math.cos(a),.92,.95+.52*math.sin(a)),(.075,.06,.075),m(['#ff7f9f','#ffb0c4','#ffffff'][j%3]),n=16)) for j,a in enumerate([k*math.pi/12 for k in range(13)])]
    S.at(1.7,rose);S.at(5.4,lambda x:(box((x,2.3,.60),(1.6,.8,1.2),mat('#dff3f0',.2,coat=.5),.03),gable(x,2.3,1.2,1.6,.8,.45,'#eaf7f4',.04),[box((x+(j-3)*.26,1.89,.6),(.03,.03,1.2),m('#ffffff'),.005) for j in range(7)],box((x,1.89,.95),(1.6,.03,.03),m('#ffffff'),.005)));S.at(3.6,lambda x:lathe((x,.55,0),[(.17,0),(.07,.06),(.06,.42),(.24,.50),(.26,.56),(.20,.55),(0,.52)],m('#f0e6dc'),n=36));S.at(7.5,lambda x:tree(x,1.0,1.6,('#8cc87a','#a0d88e'),3,'#ff9fbc'));S.row(6,lambda x,i:planter(x+.35,.20,.95,('#ff8fab','#fff','#c4a5f7'),i,'#7fa9c9'));S.row(2,lambda x,i:fence(x-.6,x+.6,.30,'#ffffff'))
scene('garden2',mid=f_,light=day,far=woods(('#b9dcb0','#cbe8be'),11,(1.1,1.6)))
def f_():
    gnd('#f3cdf0','#fbe0f4',2.8,.35,2.);path('#fff0fa',e='#e0c4f0');S.row(5,lambda x,i:candytree(x-.2,1.2+.5*(i%2),1.4+.3*sr(i),[('#ffb0d0','#fff3fa'),('#b9c9ff','#f3f6ff'),('#ffe0a0','#fffbe9')][i%3],i));S.at(4.2,lambda x:rainbow(x,2.4,1.75));S.at(4.2,lambda x:castle(x,2.9,.72,'#fff0fa',('#c4b0ff','#ffb0d0')));S.row(8,lambda x,i:cloudb(x+.2,.6+.3*(i%2),.06,.75,['#ffffff','#fff0fb'][i%2],i));S.row(6,lambda x,i:crystal(x+.6,.30,.55,['#ffc4e8','#c4d3ff','#fff0b0'][i%3],4,i,.35))
    def st(x,i):y=.4+.8*sr(i);z=1.6+.6*sr(i+2);[egg((x+.07*math.cos(a),y,z+.07*math.sin(a)),(.075,.03,.035),glow('#fff0a0',1.4),(0,-a,0),12) for a in[j*TAU/5+math.pi/2 for j in range(5)]]
    S.row(9,st);S.row(10,lambda x,i:cloudb(x,-2.4-.7*sr(i),.02,.42,'#ffffff',i))
scene('dream',mid=f_,light=night,far=lambda:S.row(8,lambda x,i:cloudb(x,.3*(i%2),.35,2.0+.6*sr(i),['#d9c4f2','#e6cff5'][i%2],i),0,2.),night=1,ex=.12)
# ---- 印度 ----
def f_():
    grass('#a5cf84','#bade9c',2.8,('#ff9fbc','#ffd34d'));path('#f7ead9',e='#e6d3c0');S.at(4.2,lambda x:taj(x,2.3,1.35));S.at(4.2,lambda x:(box((x,.75,.02),(1.5,1.3,.05),m('#f4e4d4'),.02),box((x,.75,.045),(1.25,1.12,.02),mat('#8fd6e6',.1,coat=.6),.01)));S.row(6,lambda x,i:cypress(x-.0,1.2,1.15,'#6fae78') if abs((x%P)-4.2)>1 else None);S.row(6,lambda x,i:planter(x+.3,.2,.95,('#ff9a3c','#ffd34d','#ff8fab'),i));S.at(1.2,lambda x:(pillar(x,2.0,1.2,.1,'#fff3e6'),onion(x,2.0,1.2,.22,.35,'#fff3e6')));S.at(7.2,lambda x:(pillar(x,2.0,1.2,.1,'#fff3e6'),onion(x,2.0,1.2,.22,.35,'#fff3e6')))
scene('taj',mid=f_,light=warm,far=woods(('#c4d6b0','#d3e2be'),11,(.9,1.4)))
def garland(P,y,z,h):
    def one(x,i):
        for j in range(15):t=(j+.5)/15;ball((x-.7+1.4*t,y,z-.55*t*(1-t)),.045,m(['#ff9a2e','#ffc93c'][j%2]),n=12)
        [ball((x-.7,y,z-.06-.075*k),.042,m(['#ff9a2e','#ffc93c'][k%2]),n=12) for k in range(6)]
    S.row(6,one)
def f_():
    slabs(('#f0cd98','#e6be86'),'#c99a66');S.row(5,lambda x,i:house(x,2.0,1.45,1.5+.4*sr(i),.8,['#f79a7a','#ffc95c','#7fc9bc','#f08fb0','#9fb0ec'][i],'flat',('#fff3df',),.2,wins=2,arch=True,seed=i));S.at(1.5,lambda x:shop(x,.8,1.6,['#ff8f5c','#fff3df'],'#e0705f',2));S.at(4.3,lambda x:shop(x,.8,1.6,['#e86aa0','#fff3df'],'#6fb0c9',0,seed=2));S.at(7.0,lambda x:shop(x,.8,1.6,['#5fb09a','#fff3df'],'#ffb84d',1,seed=1));garland(P,.25,2.15,0);S.at(2.9,lambda x:[spice(x+(j-.5)*.40,.30,c) for j,c in enumerate(('#ffb020','#e0503a'))]);S.at(5.7,lambda x:[spice(x+(j-.5)*.40,.30,c) for j,c in enumerate(('#8a5fc0','#5fae5a'))])
scene('bazaar2',mid=f_,light=warm,far=town(('#f2c48f','#e9b07c','#f7d6a5'),('#e08a6a','#7fb7a8'),9,(.8,1.4),None,lambda:S.at(5.,lambda x:onion(x,.0,1.2,.35,.6,'#ffe0b0')),('dome','flat')))
def f_():
    sea('#7fc4c0',.32,3.2);gnd('#c4c878','#d3d78e',.38);path('#f0e0b4',e='#d3c9a4');S.row(7,lambda x,i:hill(x,3.8,2.4,.40+.2*sr(i),['#b9cf84','#c9dc98'][i%2],.35),0,2.4)
    def ban(x):
        [tube([(x+a,3.3,0),(x+a*.5,3.3,.7),(x+a*.2,3.3,1.15)],.07,m('#b58a68')) for a in(-.35,-.12,.12,.35)];lobes(x,3.3,1.45,.62,['#8fbf6a','#a3cf7e'],3,8,.7);[tube([(x+a,3.1,1.25),(x+a+.02,3.1,.55+.2*sr(j))],.014,m('#a9805f')) for j,a in enumerate((-.44,-.28,.30,.46))]
    S.at(1.9,ban);S.at(6.5,ban);S.row(8,lambda x,i:lily(x,.9+1.4*sr(i),.22,['#ff8fc0','#fff0f6'][i%2]));S.row(9,lambda x,i:reeds(x+.2,.42,.8,6,i,'#94b35c'));S.row(5,lambda x,i:rock(x+.5,.05,.13,'#c9bda4',i))
scene('river2',mid=f_,light=day,far=hills('#bccc9a',(.7,1.2),5,'#afc08a'))
def f_():
    slabs(('#c49ab5','#b88cab'),'#9a7093');S.at(4.2,lambda x:mosque(x,2.0,1.35,'#ecc4c9','#c97aa0','#ffd98a'));S.at(.5,lambda x:(cyl((x,2.0,.8),.40,1.6,m('#e6b5c0'),n=40),onion(x,2.0,1.6,.45,.7,'#d98ab0'),[win(x+a,1.62,.9,.14,.26,'#ffd98a',arch=True) for a in(-.18,.18)]));S.at(7.9,lambda x:None);S.row(8,lambda x,i:(lathe((x,.25,0),[(.05,0),(.11,.02),(.12,.05),(.09,.05)],m('#d98a5f'),n=24),egg((x,.25,.10),(.03,.03,.06),glow('#ffc860',6.),n=12)));S.row(6,lambda x,i:planter(x+.6,.45,.95,('#ff9a3c','#ffd34d','#ff8fab'),i,'#8f6a9f'));lines(P,.5,2.2,['#ffb06a','#ff8fb0','#ffd98a'],8,.15,'lan');S.at(4.2,lambda x:fountain(x,.75,.8,'#e6cfe0'))
scene('palace2',mid=f_,light=night,far=town(('#8a5f94','#7f5590','#966a9c'),('#a06a90','#75487f'),9,(.8,1.4),'#ffdf9a',None,('dome','flat')),night=1)
def f_():
    gnd('#f0dc9c','#f8e8b8',2.8,.3);path('#fff3d9',e='#e6d3a9');C=['#ff7fa9','#ffd34d','#6fd0c0','#a58af0','#ff9a5c','#7fc4f7'];S.row(5,lambda x,i:house(x,1.9,1.4,1.2+.3*sr(i),.8,['#ffc4d3','#ffe9a8','#c4ecdf','#d6ccfa','#ffd6b8'][i],'flat',('#ffffff',),.2,wins=2,arch=True,seed=i));S.row(9,lambda x,i:spice(x,.35+.25*(i%2),C[i%6],1.2));S.row(90,lambda x,i:egg((x+.1*sr(i),(.0+1.*sr(i*3)) if i%2 else -.35-3.4*sr(i*3),.015),(.05+.06*sr(i),.035+.03*sr(i),.008),m(C[i%6]),(0,0,i),10));lines(P,.6,2.2,C,12,.13);S.at(4.2,lambda x:[cloudb(x+(j-1)*.62,1.0,1.55+.2*(j%2),.55,C[j*2],j) for j in range(3)]);S.at(1.2,lambda x:balloons(x,.4,1.25,C,1.1,6));S.at(6.9,lambda x:balloons(x,.4,1.25,C[::-1],1.1,6))
scene('holi',mid=f_,light=day,far=hills('#dcc9ec',(.6,1.1),5,'#f2dc9f'))
# ---- 秘魯 ----
def f_():
    grass('#a0cb70','#b5da88',2.4,('#ffd34d','#ff9fbc'));path('#efe0bc',e='#c9c0b0')
    for r in range(3):
        y=1.0+.5*r;z=.26*r;box((P/2,y+.75,z+.16),(P+6,1.4,.32),m(['#94c468','#a3d078'][r%2]),.05);S.row(30,lambda x,i,r=r,y=y,z=z:box((x+(r%2)*.14,y+.03,z+.15),(.265,.10,.28),m(['#cfc6ba','#bfb6aa','#d9d0c4'][(i*7+r)%3],.9),.035,3))
    def ho(x,z,y,k=1.):box((x,y,z+.28*k),(.75*k,.5*k,.56*k),m('#cfc4b6',.9),.03);gable(x,y,z+.55*k,.75*k,.5*k,.36*k,'#d9b06a',.08);box((x,y-.26*k,z+.2*k),(.18*k,.03,.36*k),m('#7a6a5a'),.01)
    S.at(2.0,lambda x:ho(x,.84,2.3,.95));S.at(4.9,lambda x:ho(x,.84,2.4,1.0));S.at(7.2,lambda x:ho(x,.58,1.7,.85));S.at(3.3,lambda x:ho(x,.32,1.2,.8))
    def lla(x,y,k,c='#fff3e2'):egg((x,y,.30*k),(.20*k,.12*k,.13*k),m(c),n=22);tube([(x+.15*k,y,.34*k),(x+.20*k,y,.55*k)],.055*k,m(c));egg((x+.23*k,y-.01,.60*k),(.085*k,.06*k,.06*k),m(c),n=18);[cone(x+(.19+a)*k,y,.64*k,.018*k,.08*k,m(c)) for a in(-.0,.05)];[cyl((x+a*k,y,.10*k),.026*k,.22*k,m(c),n=12) for a in(-.12,.12)];box((x,y,.40*k),(.18*k,.25*k,.05*k),m('#ef6a8a'),.015);ball((x+.27*k,y-.06*k,.62*k),.010*k,m('#3a2a2a'),n=8)
    S.at(1.2,lambda x:lla(x,.45,1.2));S.at(5.7,lambda x:lla(x,.5,1.3,'#d9b08a'));S.at(6.4,lambda x:lla(x,.6,1.0))
scene('machu',mid=f_,light=day,far=lambda:(S.at(5.0,lambda x:peak(x,1.0,2.4,2.3,'#94b884',None,2),3.),mounts('#a3c49a','#dfeee0',4,(1.3,1.8),'#b0cf98')()))
def f_():
    slabs(('#ecc9a2','#e2ba90'),'#c4956c');S.row(4,lambda x,i:adobe(x-.6,2.0,1.4,1.15,['#f2b98a','#f7cf9a','#e8a58a','#f0c0a0'][i],None,i));S.at(1.6,lambda x:(shop(x,.75,1.7,['#ef5f7f','#ffe9c0'],'#c98a6a',3),));S.at(6.8,lambda x:shop(x,.75,1.7,['#5f8fd9','#ffe9c0'],'#d99a5f',0,seed=2));S.at(4.2,lambda x:[carpet(x+(j-1.5)*.52,.85,.46,1.15,[('#ef5f7f','#ffd34d','#5fb0b0'),('#7a5fc9','#ffb35c','#fff3df'),('#5fb08a','#ffe08a','#ef5f7f'),('#ff8f4a','#fff0c0','#7a5fc9')][j]) for j in range(4)]);C=['#ef5f7f','#ffd34d','#5fb0b0','#ff8f4a','#8a6fe0'];lines(P,.35,2.2,C,13,.13);S.at(3.0,lambda x:(lathe((x,.3,0),[(.15,0),(.20,.18),(.19,.22),(.0,.22)],m('#e0b46a'),n=30),[ball((x+a,.3+b,.27),.06,m(['#c97a5a','#e6c06a','#8a5a8a'][j%3]),n=14) for j,(a,b) in enumerate(((-.08,0),(.08,0),(0,-.08),(0,.08)))]));S.at(5.5,lambda x:(pot(x,.3,1.1,'#d9785f','#ffe0a0'),pot(x+.35,.35,.85,'#5fb0b0','#fff3df')))
scene('market3',mid=f_,light=day,far=mounts('#b5a9cf','#ffffff',4,(1.3,2.0),'#d3b9a5'))
scene('canyon3',mid=canyon_('#c99c78','#dab391','#d3b57c','#e0c592','#f2e0ba',lambda:(S.row(5,lambda x,i:agave(x+.2,.3,.85)),S.at(2.4,lambda x:cactus(x,.6,1.1)))),light=day,far=lambda:(mounts('#c4a48c','#fff6ec',4,(1.3,1.9),'#d3b89c')(),))
def f_():
    grass('#9ccb7a','#b0d990',2.6,('#ff9fd0','#ffffff','#ffb35c'),40);path('#e9dfba',e='#c4c9b0')
    def mt(x,i):
        tree(x,1.7-.5*(i%2),2.1,('#6fae7c','#84c090'),i,None,'#8a7460');[egg((x+(j-1)*.06,1.62-.5*(i%2),.35+.28*j),(.07,.03,.06),m('#a9d07a'),n=12) for j in range(4)];[(tube([(x+a,1.3-.5*(i%2),1.75),(x+a+.01,1.3-.5*(i%2),1.2+.2*sr(j))],.012,m('#94c494'))) for j,a in enumerate((-.4,-.2,.25,.42))];[egg((x+.10,1.60-.5*(i%2)-.05,.75),(.045,.02,.045),m('#ff9fd0'),n=12)]
    S.row(6,mt);S.row(7,lambda x,i:bigleaf(x+.6,.45,.7,('#74b98a','#8fcfa0'),6,i));S.row(8,lambda x,i:fern(x+.1,.1,.45,('#8ccf94','#a3dea8')));S.row(7,lambda x,i:cloudb(x+.3,2.3,.55+.3*sr(i),1.0,'#f4fbf7',i));S.at(4.2,lambda x:abridge(x,.95,1.8,.4,'#c9a07c',.45))
scene('cloudf',mid=f_,light=day,far=lambda:(mounts('#b0d0c4','#eaf5f0',4,(1.2,1.8),'#a9cfb4')(),S.row(5,lambda x,i:cloudb(x,-.4,.5,1.7,'#f7fcfa',i),0,2.)))
# ---- 馬達加斯加 ----
def f_():
    gnd('#e6a96a','#efbb82',2.8,.3);path('#f7d9ae',e='#d99a66');S.row(5,lambda x,i:baobab(x-.1,1.9-.7*(i%2),1.95+.15*sr(i),i));S.row(8,lambda x,i:tuft(x+.3,.35+.3*sr(i),['#d9c46a','#c9b45c'][i%2],.26,i));S.row(5,lambda x,i:bush(x+.75,.65,.2,('#a9b85f','#bac974'),['#ff8f6a'],i));S.at(4.1,lambda x:(house(x+.7,2.3,1.0,.6,.7,'#e0a070','thatch',('#d9b06a','#cba05a'),.5,wins=1)));S.row(14,lambda x,i:tuft(x,-2.-1.6*sr(i),'#d9b96a',.15,i))
scene('baobab',mid=f_,light=warm,far=lambda:(hills('#e8b07c',(.4,.8),4,'#dda070')(),S.row(6,lambda x,i:baobab(x,-.3,1.1+.3*sr(i),i))))
# ---- 南極 ----
def f_():
    snowfloor(2.6,'#d3e6f6','#bcd6ec');M=lambda c:mat(c,.32,coat=.35)
    def tw(x,y,w,h,c):lathe((x,y,0),[(w*.55,0),(w*.5,.05),(w*.46,h),(w*.56,h+.04),(w*.56,h+.14)],M(c),n=8,sub=0);cone(x,y,h+.12,w*.56,w*1.3,M('#b5dcf7'));[win(x+a*w*.2,y-w*.45,h*.6,w*.16,w*.26,'#bfe9ff',arch=True) for a in(0,)]
    S.at(4.2,lambda x:(box((x,1.9,.55),(2.6,.7,1.1),M('#d9effc'),.05),tw(x-1.2,1.7,.72,1.35,'#cfe9fa'),tw(x+1.2,1.7,.72,1.35,'#cfe9fa'),tw(x,2.0,.85,1.65,'#e0f3fd'),box((x,1.52,.42),(.50,.05,.84),M('#8fc4ec'),.02),arch(x,1.50,.50,.62,.10,'#ffffff',.10)));S.row(5,lambda x,i:(crystal(x+.3,.6,1.1,['#bfe6ff','#d9d0ff'][i%2],5,i,.15)));S.row(3,lambda x,i:berg(x,2.4,1.1,i) if i!=1 else None);S.row(4,lambda x,i:(pillar(x-.4,.45,.95,.09,'#e6f4fd'),ball((x-.4,.45,1.05),.12,M('#a9d9f7'),n=26)));S.row(6,lambda x,i:egg((x+.6,.25,0),(.35,.2,.11),m('#ffffff')))
scene('icep',mid=f_,light=cool,far=mounts('#c0daf0','#ffffff',4,(1.3,2.0),'#e0eefa'))
def f_():
    snowfloor(2.6,'#c4cbec','#b0b8e0');C=['#ff8fae','#ffd34d','#7fd8d0','#b59af7','#ff9a6a'];S.at(4.2,lambda x:(cake(x,1.05,1.25),point((x,.1,1.7),8,'#ffd08a',.1)));S.row(4,lambda x,i:balloons(x+1.05,.9,1.55,C[i%5:]+C[:i%5],1.25,7,i));lines(P,.75,2.3,C,12,.15);lines(P,1.5,2.5,['#ffd98a','#ffc0e0'],10,.18,'bulb',P/3);S.row(7,lambda x,i:gift(x+.1,.35+.2*(i%2),.8+.4*sr(i),C[i%5],['#fff3df','#ffe08a'][i%2]) if abs((x%P)-4.2)>.8 else None);S.at(1.3,lambda x:snowman(x,.7,1.3));S.at(7.1,lambda x:igloo(x,1.6,.65));S.row(4,lambda x,i:pine(x-.3,2.3,1.5,'#7f9fd0','#f4f6ff',i));S.row(60,lambda x,i:egg((x,-.35-3.3*sr(i*3),.02),(.03,.02,.006),m(C[i%5]),(0,0,i),8))
scene('party100',mid=f_,light=night,far=mounts('#8a80c9','#e6e4ff',4,(1.3,2.0),'#9a92d6'),night=1)
# ---- 城堡 ----
def f_():
    grass('#a5dc84','#bbea9c',2.8,('#ff9fbc','#ffd34d','#ffffff','#c4a5f7'),60);path('#f9ecd3',e='#e6d9c9');S.at(4.2,lambda x:fountain(x,1.1,1.05,'#fff3ea'));S.row(4,lambda x,i:tree(x-.05,2.1,1.6,[('#ffc4d8','#ffb3cb'),('#94d27c','#a9e092')][i%2],i,None if i%2==0 else '#ff8fab'));S.at(1.5,lambda x:arch(x,1.0,.85,.95,.13,'#ffffff',.18));S.at(6.9,lambda x:arch(x,1.0,.85,.95,.13,'#ffffff',.18));S.row(2,lambda x,i:[(egg((x+.6+.55*math.cos(a)-2.1+.0,.88,.95+.55*math.sin(a)),(.07,.05,.07),m(['#ff8fab','#ffffff'][j%2]),n=14)) for j,a in enumerate(())]);S.row(3,lambda x,i:fence(x-.5,x+.5,.5,'#ffffff'));S.row(8,lambda x,i:bush(x,1.55,.24,('#8fcf7a','#a3de8e'),['#ff9fbc','#ffffff','#ffd34d'],i));S.at(2.9,lambda x:mush(x,.2,.24));S.at(5.6,lambda x:(bench(x,.55,'#ffb9cc')))
scene('garden',mid=f_,light=day,far=lambda:(hills('#bfe4ac',(.6,1.0),5,'#aedc98')(),S.at(4.2,lambda x:castle(x,.6,.95,'#fff0f6'))))
