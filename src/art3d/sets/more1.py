# ---- 日本 ----
def snowfloor(by=2.6,p='#e6eef6',pe='#cfd9e6'):
    gnd('#dfeaf6','#eef5fc',by,.25,2.4);p and path(p,e=pe);S.row(9,lambda x,i:egg((x,-2.2-1.6*sr(i),0),(.5,.3,.05),m('#ffffff')))
def f_():
    snowfloor(2.6,'#d9cfc4','#c9bfb6');S.at(4.2,lambda x:(cyl((x,.75,.06),1.25,.12,mat('#86d6e0',.12,coat=.6),n=60,b=0),setattr(bpy.context.scene.collection.objects[-1],'scale',(1,.44,1)),[rock(x+1.35*math.cos(a),.75+.55*math.sin(a),.20+.05*sr(j),['#b9aea6','#a99e98'][j%2],j) for j,a in enumerate([k*TAU/15 for k in range(15)])],[egg((x+(j-2)*.42,.7+.1*(j%2),.45+.22*(j%3)),(.16,.10,.13),m('#ffffff'),n=18) for j in range(5)]))
    S.at(1.4,lambda x:(house(x,1.6,1.7,1.0,.9,'#c98f66','tiles',('#7f8aa6','#737e9a'),.45,'#ffe0a0','#8a5a44',wins=2),[egg((x+(j-3)*.27,1.35,1.42),(.18,.2,.07),m('#ffffff'),n=16) for j in range(7)]));S.at(7.0,lambda x:[bamboo(x+(j-3)*.18,1.5,1.15,'#c9b27a',.075,j) for j in range(7)]);S.at(6.3,lambda x:(box((x,.4,.40),(.24,.24,.16),glow('#ffe0a0',1.),.02),cyl((x,.4,.16),.07,.32,m('#b5aca6')),cone(x,.4,.48,.24,.18,m('#a59c98'))));S.row(3,lambda x,i:pine(x+.2,2.2,1.6,'#7fb59a','#ffffff',i),.1)
scene('onsen',mid=f_,light=cool,far=mounts('#b9cbe0','#ffffff',4,(1.4,2.1),'#e9f1f8'))
def f_():
    grass('#c4e09a','#d6ecb0',2.6,('#ffd0dc','#ffffff'));path('#f6e6d4',e='#e6d9cc');S.row(4,lambda x,i:tree(x,1.3+.5*(i%2),2.0,('#ffc4d8','#ffb3cb','#ffd6e4'),i));S.at(4.2,lambda x:torii(x,.75,1.55,1.65));S.at(6.5,lambda x:pagoda(x,2.1,1.0,3,'#fff0e4','#d9736a'));S.row(4,lambda x,i:(box((x+.5,.25,.38),(.2,.2,.14),glow('#ffe6b0',.8),.02),cyl((x+.5,.25,.16),.06,.32,m('#c9c3bb')),cone(x+.5,.25,.45,.2,.15,m('#b9b3ab'))));S.row(46,lambda x,i:egg((x+.1*sr(i),-.4-3.2*sr(i*3+1),.022),(.035,.028,.008),m(['#ffc4d8','#ffb3cb'][i%2]),n=10))
scene('sakura',mid=f_,light=day,far=lambda:(S.at(2.2,lambda x:peak(x,1.6,4.6,2.0,'#a9c0e4','#ffffff',3,.60),3.4),S.row(7,lambda x,i:hill(x,.3,2.0,.42+.2*sr(i),['#f9cfdc','#d3e6b0'][i%2],.4),0,2.4)))
def f_():
    snowfloor();[S.at(q,lambda x,h=h,y=y:pine(x,y,h,'#79b09a','#ffffff',int(h*10))) for q,h,y in((.55,1.75,1.5),(3.75,1.95,1.6),(4.9,1.6,1.9),(8.1,1.55,2.1))]
    def g(x):
        box((x,1.4,.4),(1.35,.9,.8),m('#c99a72'),.03);o=link('r',mesh([(x-.88,.8,.72),(x+.88,.8,.72),(x+.88,2.0,.72),(x-.88,2.0,.72),(x-.72,1.4,1.75),(x+.72,1.4,1.75)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(0,3,2,1)]),m('#ffffff'),smooth=False);bev(o,.07,4);door(x-.2,.94,.3,.5,'#8a5f48');win(x+.32,.94,.42,.26,.24,'#ffdf9a')
    S.at(2.2,g);S.at(6.4,g);S.at(4.4,lambda x:snowman(x,.35,1.15));S.row(5,lambda x,i:egg((x+.5,.5,0),(.4,.3,.16),m('#ffffff')));S.at(5.2,lambda x:fence(x-.5,x+.5,.35,'#d9b08a'))
scene('snowy',mid=f_,light=cool,far=mounts('#bcd3ea','#ffffff',4,(1.4,2.2),'#edf4fa'))
def f_():
    gnd('#a294c4','#b0a2d0',2.6,.3);path('#d9c9dc',e='#b9a9cc')
    def yag(x):
        [cyl((x+a,1.4+b,.55),.05,1.1,m('#e8695a'),n=18) for a in(-.5,.5) for b in(-.28,.28)];box((x,1.4,.95),(1.3,.75,.10),m('#e8695a'),.02);[box((x+(j-3)*.19,1.03,1.06),(.10,.03,.20),m(['#ffffff','#e8695a'][j%2]),.01) for j in range(7)];gable(x,1.4,1.60,1.35,.75,.34,'#7f7ac0',.12);[cyl((x+a,1.4,1.3),.035,.62,m('#e8695a'),n=14) for a in(-.55,.55)];cyl((x,1.2,1.24),.17,.24,m('#ffe0b0'),n=30,rot=(math.pi/2,0,0));cyl((x,1.075,1.24),.125,.012,m('#e8695a'),n=30,rot=(math.pi/2,0,0),b=0);[box((x+(j-2)*.21,1.02,.50),(.205,.03,.72),m(['#fff6ea','#e8695a'][j%2]),.01) for j in range(5)]
    S.at(4.2,yag);S.at(1.6,lambda x:shop(x,1.0,1.5,['#ef6a6a','#fff3e0'],'#f2b98a',0));S.at(6.8,lambda x:shop(x,1.0,1.5,['#5f8fd9','#fff3e0'],'#e0a0b8',3,seed=3));S.at(.2,lambda x:torii(x,1.6,1.35,1.5));lines(P,.6,2.30,['#ff7a6a','#ffc46a','#ff9fae'],7,.16,'lan');lines(P,1.9,2.5,['#ffc46a','#ff7a6a'],6,.16,'lan',P/3);S.row(4,lambda x,i:planter(x+.4,.12,.8,('#fff','#a9c4ff'),i,'#8f86c0'))
scene('hanabi',mid=f_,light=night,far=lambda:(hills('#6a64a4',(.7,1.2),5,'#5f5a98')(),S.at(6.,lambda x:pagoda(x,.4,.8,4,'#8a82bd','#6a64a4','#ffdf9a',.42))),night=1)
# ---- 巴西 ----
def jungle_(fl):
    grass('#9fd07a','#b5dd90',2.5,fl,20);path('#e9d3a4',e='#cfc0a0');S.row(6,lambda x,i:tree(x+.2,2.1-.4*(i%2),2.2+.3*sr(i),('#5fae66','#74c078','#4f9f5a'),i,None,'#9a7052'));S.row(5,lambda x,i:palm(x-.4,1.3,1.7+.4*sr(i),.2-.4*(i%2),i,nuts=False));S.row(9,lambda x,i:bigleaf(x,.55+.25*sr(i),.9+.3*sr(i+2),(['#5fae6a','#7cc47a'],['#4fa07a','#6fbf90'])[i%2],6,i));S.row(7,lambda x,i:fern(x+.5,.10,.55,('#7cc470','#96d684')));S.row(5,lambda x,i:tube([(x-.8,1.0,2.6),(x-.3,1.0,2.1),(x+.3,1.0,2.1),(x+.8,1.0,2.6)],.022,m('#6fa85a')))
    S.row(6,lambda x,i:(tube([(x+.3,.2,0),(x+.32,.2,.4)],.012,m('#5a9a5a')),[egg((x+.32+.08*math.cos(a),.18,.44+.08*math.sin(a)),(.065,.025,.035),m(fl[i%len(fl)]),(0,-a,0),12) for a in[j*TAU/6 for j in range(6)]],ball((x+.32,.14,.44),.035,m('#ffd34d'),n=12)))
scene('jungle',mid=lambda:jungle_(['#ff8fa8','#ffb45a','#c79af0']),light=day,far=woods(('#8fcf8a','#a5dc9c'),10,(1.5,2.2)))
def f_():
    sea('#7fd6ec',.30,2.4);gnd('#a9d686','#bde39a',.36);path('#f0dfb4',e='#d9cdb4')
    def cl(x,i):
        w=2.2;box((x,3.0,1.05),(w,1.2,2.1),m('#a9b49a',.9),.14,5);egg((x,2.75,2.10),(w*.53,.6,.16),m('#8fcf78'),n=40);fall(x,2.42,.95 if i!=1 else 1.3,2.05);[rock(x+a,2.15,.24,'#c0c4b4',j) for j,a in enumerate((-.9,.9))]
    S.row(4,cl,0,2.);S.row(5,lambda x,i:bigleaf(x+.1,.05,.75,seed=i));S.row(5,lambda x,i:lily(x,1.1,.18,'#ff9fc4'));S.row(4,lambda x,i:palm(x+1.0,2.0,1.6,.2,i))
scene('falls',mid=f_,light=day,far=woods(('#a5d8a0','#b9e4b0'),10,(1.2,1.8)))
def f_():
    sea('#5fcbe4',.35,6.,1);gnd('#fbe3b0','#fdedc6',.42,.2,4.);S.row(3,lambda x,i:palm(x+.9,.05,2.2,.35-.7*(i%2),i));C=[('#ff8f8a','#fff6ec'),('#ffd34d','#fff6ec'),('#6fc9b0','#fff6ec'),('#f7a0d0','#fff6ec')]
    S.row(4,lambda x,i:(umbrella(x,.0,C[i],1.05,.46),box((x+.32,-.08,.12),(.55,.22,.05),m(C[i][0]),.02),box((x+.62,-.08,.22),(.05,.22,.24),m(C[i][0]),.02)));S.at(3.2,lambda x:ball((x,-.25,.14),.14,m('#ffffff'),n=26));S.at(5.3,lambda x:[box((x+j*.17,.1,.42),(.13,.05,.84),m(['#ff9a5c','#6fb7f0','#ffd34d'][j]),.06) for j in range(3)]);S.at(6.9,lambda x:bark(x,2.4,1.))
scene('beach',mid=f_,light=day,far=lambda:(S.at(2.6,lambda x:(egg((x,.8,0),(.62,.5,1.5),m('#a9cfa0'),n=44),egg((x+.8,.7,0),(.7,.5,.75),m('#b9dcae'),n=40))),isles('#cfc4b4','#a9d6b4',3)()))
def f_():
    grass('#c0d088','#d2de9c',2.7,('#ffb45a','#ffffff'));path('#efdcb0',e='#d9c9a4')
    def t(x):
        for j in range(5):box((x,1.8,.17+.30*j),(2.0-.34*j,1.1-.15*j,.32),m(['#dccfb4','#cfc1a4'][j%2],.9),.03)
        [box((x,1.02+.105*j,.075+.15*j),(.46,.30,.15),m(['#efe3ca','#e0d2b4'][j%2],.9),.02) for j in range(10)];box((x,1.75,1.78),(.62,.4,.40),m('#dccfb4',.9),.03);box((x,1.54,1.74),(.2,.04,.28),m('#8f8468'),.01);[bush(x+a,1.2,.16,seed=j) for j,a in enumerate((-.85,.8))]
    S.at(4.2,t);S.row(4,lambda x,i:(pillar(x-.35,.75,[1.2,.55,.9,1.3][i],.12,'#e0d4ba'),egg((x-.35,.68,[1.2,.55,.9,1.3][i]),(.14,.10,.05),m('#8fc46a'),n=16)));S.row(5,lambda x,i:tree(x+.7,2.3,1.9,('#7cb868','#90c87a'),i));S.row(6,lambda x,i:rock(x+.6,.2+.2*sr(i),.13,'#d9ccb0',i))
scene('ruins',mid=f_,light=warm,far=woods(('#a5c888','#b9d89a'),10,(1.2,1.8)))
def f_():
    slabs(('#cdb6dc','#c0a8d3'),'#a48cc0');C=['#ff8fae','#ffd34d','#6fd0c0','#b58af0','#ff9a5c']
    S.row(5,lambda x,i:house(x,1.7,1.35,1.35+.4*sr(i),.8,['#f7a0b8','#ffcf6a','#7fcfc4','#b99af0','#ff9f7a'][i],'flat',('#fff3e0',),.2,'#ffe6a0','#7a5a9a',wins=2,arch=True,seed=i))
    def fan(x,i):
        c=[C,C[2:]+C[:2]][i%2];cyl((x,.45,.30),.20,.6,m(c[0]),n=30);[egg((x+.36*math.sin(a),.50,.72+.36*math.cos(a)),(.075,.03,.30),m(c[(j)%5]),(0,a,0),18) for j,a in enumerate([(k-4)*.32 for k in range(9)])];ball((x,.40,.68),.13,m('#ffe9a0'),n=22)
    S.at(2.1,lambda x:fan(x,0));S.at(6.3,lambda x:fan(x,1));S.at(4.2,lambda x:[(cyl((x+(j-1)*.42,.35,.20),.17,.36,m(C[j]),n=30),cyl((x+(j-1)*.42,.35,.39),.18,.04,m('#fff6ea'),n=30)) for j in range(3)]);lines(P,.75,2.30,C,9,.16);lines(P,1.2,2.5,['#ffd98a'],9,.2,'bulb',P/3);S.at(.3,lambda x:balloons(x,.4,1.35,C,1.2,6));S.row(60,lambda x,i:egg((x+.1*sr(i),-.3-3.4*sr(i*3),.02),(.03,.02,.006),m(C[i%5]),(0,0,i),8))
scene('carnival',mid=f_,light=night,far=town(('#8a5fae','#7a529f','#9a6fb8'),('#6a4590','#7f569f'),10,(.8,1.5),'#ffe09a'),night=1)
# ---- 冰雪 ----
def ice(x,y,w,h,c='#cfe9f7',seed=1):o=box((x,y,h/2-.04),(w,w*.7,h),mat(c,.32,.0,coat=.35),min(w,h)*.16,3,(0,0,.3*sr(seed)-.15));return o
def berg(x,y,k,seed=1):
    q=RG(seed)
    for i in range(4):o=lathe((x+(i-1.5)*.34*k,y+.10*(i%2),-.05),[(.34*k,0),(.30*k,.35*k*(1+q.random()*.6)),(.06*k,.72*k*(1+q.random()*.7))],mat(['#d9effa','#c4e3f5'][i%2],.35,coat=.3),n=6,rot=(0,0,q.random()),sub=0);o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons));bev(o,.03*k,3)
def f_():
    snowfloor(2.6,'#dceaf5','#c9dceb');S.row(7,lambda x,i:berg(x,1.9,1.15+.5*sr(i),i));S.row(5,lambda x,i:ice(x+.4,.9,.5+.2*sr(i),.45+.3*sr(i+3),['#cfe9f7','#bfe0f3'][i%2],i));S.row(6,lambda x,i:egg((x,.25,0),(.45,.25,.13),m('#ffffff')));S.at(4.2,lambda x:arch(x,1.25,1.0,.75,.26,'#d3ebf8',.4));S.row(3,lambda x,i:crystal(x-.5,.35,.75,'#bfe6ff',4,i,.12))
scene('glacier',mid=f_,light=cool,far=mounts('#c4dcf0','#ffffff',4,(1.5,2.3),'#e3f0f9'))
def f_():
    grass('#a5d078','#b9de90',.75,('#ffffff','#ffb0c8','#ffd34d'));sea_=water(-3,P+3,.6,6.4,'#6fbfe0');S.by=6.4;path('#efdcb4',e='#d3cabb');S.row(22,lambda x,i:waves(x,x+.1,2.+3.*sr(i),1,i));S.row(9,lambda x,i:rock(x,.85,.32+.1*sr(i),['#b9b2aa','#c6bfb6'][i%2],i,.7))
    def stack(x,y,w,h,seed):
        lathe((x,y,-.05),[(w*1.12,0),(w*1.02,h*.18),(w*.90,h*.40),(w*.96,h*.62),(w*.86,h*.86),(w*.82,h),(0,h)],m('#bcb4ab',.9),n=54,sc=(1,.72,1),wave=lambda a,t:1+.07*math.sin(a*4+seed)+.05*math.sin(a*7+seed*2));lathe((x,y,h-.09),[(w*.80,0),(w*.90,.04),(w*.88,.12),(w*.60,.19),(0,.21)],m('#a5d27a'),n=54,sc=(1,.72,1),wave=lambda a,t:1+.07*math.sin(a*4+seed)+.05*math.sin(a*7+seed*2));[lathe((x+w*(-.5+.33*j),y-w*.60,h-.05),[(.0,-.16-.06*sr(j+seed)),(.05,-.08),(.07,.03),(0,.06)],m('#a5d27a'),n=16) for j in range(4)]
    S.at(1.9,lambda x:stack(x,2.5,.80,1.15,1));S.at(6.3,lambda x:(stack(x,2.3,.72,.75,4),lighthouse(x,2.3,1.95)));S.at(4.2,lambda x:stack(x,3.7,.60,.85,7))
    S.row(5,lambda x,i:(egg((x+.5,.25,.0),(.32,.22,.24),m('#a9d27e'),n=26),cyl((x+.5,.06,.09),.085,.06,m('#6a5a50'),n=22,rot=(math.pi/2,0,0),b=0)))
scene('cliff',mid=f_,light=day,far=isles('#b5b0aa','#a5cf98',4))
def f_():
    sea('#74c6e4',.25,5.6,None);gnd('#dfeaf6','#eef5fc',.34,.2,2.4);path('#e1edf7',e='#cfdfee');S.row(9,lambda x,i:(cyl((x+.2*sr(i),1.3+3.3*((i*4)%9)/9,.05+.004*i),.34+.18*sr(i),.12,m('#f7fbff'),n=30,b=.05,seg=4)));S.row(3,lambda x,i:berg(x+.6,4.4,1.1,i+3));S.at(2.6,lambda x:igloo(x,.10,.62));S.at(5.9,lambda x:(cyl((x,-.1,.012),.30,.02,mat('#5fb6d9',.15,coat=.5),n=40,b=0),lathe((x,-.1,0),[(.30,0),(.34,.04),(.38,.0)],m('#ffffff'),n=40)));S.row(4,lambda x,i:egg((x,.05,0),(.3,.18,.10),m('#ffffff')))
scene('floe',mid=f_,light=cool,far=mounts('#cfe3f3','#ffffff',5,(1.0,1.6),'#e9f4fb'))
def ornament(x,y,h):
    pine(x,y,h,'#5f9f86','#ffffff',1);q=RG(3)
    for i in range(14):t=.22+.6*i/14;a=i*2.4;r=h*.27*(1.02-t);X=x+r*math.sin(a)*1.0;ball((X,y-r*1.02,h*t),.042,glow(['#ff7a7a','#ffd36a','#7fd0ff','#ffa0d0'][i%4],1.3),n=14)
    for a in range(5):t=a*TAU/5+math.pi/2;egg((x+.05*math.cos(t),y-.03,h+.05*math.sin(t)),(.055,.025,.03),glow('#ffe08a',2.),(0,-t,0),12)
def logcabin(x,y,w=1.6,lit='#ffd98a'):
    for j in range(7):[cyl((x,y+s*.42,.09+.15*j),.082,w+.2,m(['#c98f62','#b98056'][j%2]),n=20,rot=(0,math.pi/2,0),b=.01) for s in(-1,1)]
    box((x,y,.55),(w-.05,.8,1.1),m('#b98056'),.02);o=gable(x,y,1.06,w,.95,.62,'#ffffff',.16);door(x-.25,y-.50,.34,.60,'#e0705f');win(x+.38,y-.50,.55,.32,.30,lit);box((x+.5,y+.1,1.55),(.2,.2,.45),m('#d98f7a'),.02);[egg((x+.5+k*.05,y,1.85+k*.17),(.08+.035*k,)*3,m('#ffffff'),n=16) for k in range(3)]
def f_():
    snowfloor(2.6,'#cfd9ea','#b9c6dc');S.at(2.4,lambda x:logcabin(x,1.35));S.at(4.4,lambda x:ornament(x,.95,1.9));S.at(6.6,lambda x:logcabin(x,1.7,1.35));S.row(5,lambda x,i:pine(x+.2,2.4,1.7,'#5f8f90','#f4f8ff',i));S.at(5.1,lambda x:(gift(x,.4,1.,'#ef6a6a','#ffe08a'),gift(x+.28,.35,.75,'#6fa8e8','#ffffff')));S.at(3.7,lambda x:gift(x,.42,.9,'#6fbf8a','#ffd9e6'));S.at(.5,lambda x:snowman(x,.35,1.1));S.at(7.8,lambda x:lamp(x,.15,1.35,'#6a6f9f'));lines(P,.7,2.2,['#ff8a7a','#ffd36a','#7fd0ff','#ffa0d0'],11,.14,'bulb')
scene('cabin',mid=f_,light=night,far=mounts('#8fa3cf','#e6eefc',4,(1.4,2.1),'#a9bbe0'),night=1)
def f_():
    snowfloor(2.6,'#b9cbe6','#a5b9da');S.at(2.2,lambda x:(igloo(x,1.2,.78),point((x,.35,.3),9,'#ffcf7a',.1)));S.at(6.2,lambda x:(igloo(x,1.5,.62),point((x,.75,.3),7,'#ffcf7a',.1)));S.row(6,lambda x,i:pine(x+.1,2.2-.6*(i%2),1.4+.4*sr(i),'#5f8fa8','#eef6ff',i));S.at(4.3,lambda x:fire(x,.55,1.1));S.at(5.2,lambda x:snowman(x,.4,1.));S.row(6,lambda x,i:egg((x+.4,.3,0),(.4,.25,.13),m('#ffffff')));S.at(7.7,lambda x:crystal(x,.45,.9,'#a5e0ff',5,2,.6));S.at(3.4,lambda x:crystal(x,.7,.7,'#c4b0ff',4,3,.6))
scene('aurora',mid=f_,light=night,far=mounts('#7f93cf','#dfe9ff',4,(1.4,2.2),'#8fa3d6'),night=1)
# ---- 墨西哥 ----
def agave(x,y,k=1.,c=('#8fc4a0','#a5d4b0')):[tube([(x,y,.02),(x+.10*k*math.sin(a),y,.16*k),(x+.26*k*math.sin(a),y-.02,(.34*math.cos(a)*.9+.05)*k)],.026*k,m(c[i%2])) for i,a in enumerate([(j-4)*.36 for j in range(9)])]
def adobe(x,y,w=1.3,h=1.0,c='#f0b98a',lit=None,seed=1):
    box((x,y,h/2),(w,.85,h),m(c),.09,6);box((x+w*.18,y+.1,h*1.22),(w*.5,.6,h*.5),m(c),.08,6);[cyl((x-w/2+.16+j*(w-.3)/4,y-.46,h*.86),.032,.16,m('#a9714a'),n=12,rot=(math.pi/2,0,0)) for j in range(5)];door(x-w*.2,y-.43,.3,.55,'#6fb0b8');win(x+w*.24,y-.43,h*.52,.24,.24,lit)
def f_():
    gnd('#f0c988','#f7d89e',2.8,.3);path('#fae6bf',e='#e0bf90');S.row(5,lambda x,i:cactus(x-.3,1.0+.5*(i%2),1.0+.5*sr(i),['#6fb57c','#82c48c'][i%2],['#ff8fab','#ffd34d'][i%2]));S.at(2.1,lambda x:mesa(x,2.6,1.8,1.2,'#e6a070','#efb486',2,4));S.at(5.2,lambda x:adobe(x,1.5));S.row(6,lambda x,i:agave(x+.4,.35,.8));S.row(5,lambda x,i:rock(x,.25,.13,'#e0b48a',i));S.at(6.5,lambda x:(barrel(x,.45),pot(x+.4,.4,1.,'#e0805f','#fff3df')));S.at(3.5,lambda x:fence(x-.6,x+.6,.75,'#d9a878'))
scene('desert',mid=f_,light=day,far=lambda:S.row(5,lambda x,i:mesa(x,.8*(i%2),1.5+.6*sr(i),.9+.7*sr(i+2),'#eab98c','#f0c79c',i,4),0,2.))
def f_():
    gnd('#d9c67c','#e4d490',2.8,.3);path('#f4e2b4',e='#d9c49a')
    def t(x):
        for j in range(6):W=2.7-.40*j;box((x,1.9,.15+.27*j),(W,W*.45,.29),m(['#e9d0a0','#dfc290'][j%2],.9),.025)
        o=box((x,1.35,.78),(.50,.95,1.62),m('#f0dcb4',.9),.02);box((x,1.9,1.84),(.72,.42,.36),m('#e9d0a0',.9),.03);box((x,1.68,1.80),(.24,.04,.26),m('#8f7a5a'),.01);[box((x,1.33-.05*j-.4,.12+.17*j),(.40,.12,.05),m('#dcc394'),.01) for j in range(9)]
    S.at(4.2,t);S.row(4,lambda x,i:cactus(x-.2,1.1,1.+.4*sr(i),'#72b680',['#ff8fab','#ffd34d'][i%2]));S.row(7,lambda x,i:agave(x,.35,.8));C=['#ff8f6a','#ffd34d','#5fb8b0','#e86aa0'];S.at(1.3,lambda x:[box((x,.5,.15+.12*j),(.6,.36,.12),m(C[j]),.03) for j in range(4)]);S.at(6.9,lambda x:(pot(x,.45,1.2,'#e0805f','#5fb8b0'),pot(x+.42,.5,.9,'#d9b45f','#e86aa0')))
scene('pyramid',mid=f_,light=day,far=hills('#cfc98a',(.7,1.2),5,'#c0be7c'))
def canyon_(c1,c2,g1,g2,p,extra=None):
    def f():
        gnd(g1,g2,2.8,.3);path(p,e=c2);S.row(4,lambda x,i:mesa(x,2.1+.5*(i%2),1.5+.4*sr(i),1.3+.7*sr(i+3),c1,c2,i,6));S.at(4.2,lambda x:arch(x,1.05,1.05,.65,.34,c2,.45));S.row(6,lambda x,i:rock(x+.4,.45+.3*sr(i),.17+.1*sr(i),c2,i));S.row(4,lambda x,i:cactus(x+.1,.75,.7+.3*sr(i)));S.row(10,lambda x,i:tuft(x,.0+.4*sr(i),'#b9b86a',.14,i))
        extra and extra()
    return f
scene('canyon',mid=canyon_('#e08a5f','#eda377','#eaae74','#f2bf88','#f9dcb0'),light=warm,far=lambda:S.row(5,lambda x,i:mesa(x,.8*(i%2),1.7+.6*sr(i),1.0+.8*sr(i+2),'#eda07a','#f4b28c',i,5),0,2.))
def f_():
    slabs(('#d9b4bf','#cda6b4'),'#ad869f');S.row(5,lambda x,i:adobe(x,1.75,1.4,1.05+.2*sr(i),['#f09a8a','#ffc96a','#6fc4bc','#e88ab0','#f7b07a'][i],'#ffe09a',i));C=['#ff7aa0','#ffd34d','#5fd0c0','#a58af0','#ff9a5c'];lines(P,.8,2.25,C,12,.12);lines(P,1.2,2.5,['#ffd98a'],9,.18,'bulb',P/3)
    def pin(x):
        [cone(x+.30*math.cos(a),.7,1.35+.30*math.sin(a),.09,.26,m(C[j%5])) for j,a in enumerate(())];ball((x,.7,1.42),.20,m('#ff7aa0'),n=28);[(lambda o:setattr(o,'rotation_euler',(0,math.pi/2-a,0)))(cone(x+.17*math.cos(a),.7,1.42+.17*math.sin(a),.09,.28,m(C[j%5]))) for j,a in enumerate([k*TAU/7+.2 for k in range(7)])];tube([(x,.7,1.6),(x,.7,2.4)],.008,m('#fff'))
    S.at(4.2,pin);S.row(9,lambda x,i:planter(x,.15 if i%2 else .55,.85,('#ff9a3c','#ffb84d'),i));S.at(1.6,lambda x:(cyl((x,.5,.22),.20,.42,m('#5fd0c0'),n=30),cyl((x,.5,.44),.21,.04,m('#fff6ea'),n=30),cyl((x+.42,.45,.17),.16,.32,m('#ffd34d'),n=30)));S.at(6.8,lambda x:cactus(x,.6,1.1))
scene('fiesta',mid=f_,light=night,far=town(('#8f5f94','#a06a8f','#7f5590'),('#75487f','#87568a'),9,(.7,1.2),'#ffdf9a',None,('flat','dome')),night=1)
# ---- 土耳其 ----
def f_():
    gnd('#efcf9a','#f6dcae',2.8,.3);path('#fbe9cb',e='#dfc096');S.row(7,lambda x,i:fairy(x,1.9-.7*(i%2),1.1+.7*sr(i),.42+.14*sr(i+2),['#f4d6b0','#eccaa0'][i%2],['#d0a080','#c49272'][i%2]));S.at(3.7,lambda x:(fairy(x,1.0,1.35,.85,'#f4d6b0','#c99a78'),door(x,.58,.26,.42,'#b9785a'),win(x+.02,.68,.80,.16,.18)));S.row(6,lambda x,i:bush(x+.5,.35,.18,('#a9c078','#bace8a'),['#ffb0a0'],i));S.at(6.6,lambda x:(pot(x,.4,1.2,'#c9785a','#6fb7d6'),pot(x+.4,.45,.9,'#6fb7d6','#fff3df')));S.at(1.4,lambda x:hotair(x,2.4,1.42,.62,('#ff8f8a','#fff3df')));S.at(5.6,lambda x:hotair(x,2.6,1.62,.55,('#6fb7d6','#fff3df')))
scene('balloons',mid=f_,light=warm,far=lambda:(S.row(8,lambda x,i:fairy(x,.6*(i%2),.7+.5*sr(i),.5,'#f2d4b4','#e0b898')),S.row(3,lambda x,i:hotair(x+.4,-.4,1.35+.3*(i%2),.55,[('#ffb35c','#fff3df'),('#8fc9b0','#fff3df'),('#f7a0c0','#fff3df')][i]))))
def lampions(y=.7,z=2.1,n=10):
    C=['#ff7a5c','#5fb8d9','#ffc93c','#8a7af0','#5fc99a']
    def one(x,i):Z=z+.18*(i%3);tube([(x,y,Z),(x,y,2.95)],.006,m('#b98a4a'));egg((x,y,Z-.10),(.105,.105,.12),mat(C[i%5],.35,emit=C[i%5],power=.7,coat=.3),n=26);[ball((x+.10*math.cos(a),y-.08,Z-.10+.05*math.sin(a*3)),.018,glow('#fff3c0',2.),n=8) for a in(.3,1.2,2.1,2.9)];cyl((x,y,Z+.02),.05,.03,mat('#e0a94a',.35,metal=.4),n=18)
    S.row(n,one)
def f_():
    slabs(('#f0d3ac','#e8c69a'),'#cda67c');S.at(1.4,lambda x:shop(x,.95,1.8,['#e0605a','#fff3df'],'#c98a6a',1));S.at(4.2,lambda x:[carpet(x+(j-1)*.66,1.0,.56,1.25,[('#d9584f','#ffd98a','#5f8fb8'),('#5f8fb8','#fff0d9','#e0785a'),('#6fae8a','#ffe9c0','#d9584f')][j]) for j in range(3)]);S.at(7.0,lambda x:shop(x,.95,1.8,['#5f9fc9','#fff3df'],'#d9a56a',2));S.row(5,lambda x,i:(box((x,2.0,1.1),(1.72,.5,2.2),m(['#f2d6b4','#ecc9a2'][i%2]),.03),arch(x,1.72,.8,.75,.14,'#fff0dc',.1),door(x,1.76,.80,.84,'#b9866a')));lampions(.35,2.05,9);S.at(2.75,lambda x:(pot(x,.35,1.2,'#e0805f','#fff3df'),pot(x-.35,.4,.9,'#5fb8b0','#fff3df')));S.at(5.6,lambda x:(barrel(x,.4),pot(x+.36,.35,.9,'#ffc24a','#d9584f')))
scene('bazaar',mid=f_,light=day,far=town(('#f0d6b8','#e9caa8'),('#7fb7c9','#d9a080'),9,(.8,1.4),None,lambda:S.at(5.,lambda x:mosque(x,.0,.95)),('dome','flat')))
def f_():
    grass('#a9d98a','#bfe6a2',2.7,('#ff7a7a','#ffb0c8','#ffe08a'),60);path('#f6ead6',e='#e0d6c6');S.at(4.2,lambda x:mosque(x,2.0,1.2));S.at(1.5,lambda x:fountain(x,.8,.85,'#eef3f4'));S.at(6.9,lambda x:fountain(x,.8,.85,'#eef3f4'));S.row(6,lambda x,i:cypress(x+.1,1.7,1.35,'#6fae7a'));S.row(30,lambda x,i:(tube([(x,.05,0),(x,.05,.2)],.010,m('#6fae5a')),egg((x,.04,.25),(.045,.045,.06),m(['#ff6a6a','#ffd34d','#ff9fc4'][i%3]),n=14)))
scene('palace',mid=f_,light=day,far=lambda:(hills('#b9d6c9',(.6,1.0),5,'#a9ccc0')(),S.at(1.4,lambda x:mosque(x,.2,.75,'#dfe9ef','#9fc6da'))))
def f_():
    gnd('#e3ecf1','#eef4f7',2.8,.15,2.);path('#f4e6d3',e='#dcd6cc');W=mat('#7fdfe6',.1,coat=.6)
    for r in range(4):
        def t(x,i,r=r):
            z=.10+.30*r+.045*(i%3);y=.55+.55*r;R=.60+.10*sr(i+r*7);lathe((x,y,z-.35),[(R*1.12,0),(R*1.08,.20),(R*1.02,.33),(R*1.04,.37),(R*.92,.37),(R*.90,.31),(0,.31)],m('#f1f5f8'),n=44,sc=(1,.62,1),wave=lambda a,t:1+.05*math.sin(a*5+i+r));cyl((x,y,z-.005),R*.90,.02,W,n=44,b=0);o=bpy.context.scene.collection.objects[-1];o.scale=(1,.62,1)
        S.row(7,t,.3*(r%2))
    S.at(1.2,lambda x:column_row(x-.6,4,.4,1.35 if 0 else .28,1.05,'#fff6ea'));S.at(6.,lambda x:(pillar(x,.25,.8,.10,'#fff6ea'),pillar(x+.45,.3,.45,.10,'#fff6ea')));S.row(5,lambda x,i:planter(x+.6,.0,.75,seed=i,pc='#8fc4d0'))
scene('marble',mid=f_,light=cool,far=hills('#dbe8ee',(.9,1.4),5,'#cfe0e8'))
def cave_(g1,g2,p,rk,cr,extra=None):
    def f():
        gnd(g1,g2,2.6,.4);path(p,e=rk[0]);S.row(9,lambda x,i:rock(x,2.2,.75+.25*sr(i),rk[i%2],i,1.5+.6*sr(i+1)),0,2.);S.row(7,lambda x,i:(lambda o:setattr(o,'rotation_euler',(math.pi,0,0)))(cone(x+.2,1.2,2.95,.26+.1*sr(i),.7+.5*sr(i+2),m(rk[1]))),0,2.);S.row(8,lambda x,i:crystal(x,.55+.4*sr(i),.8+.4*sr(i+4),cr[i%len(cr)],5,i,.9));S.row(6,lambda x,i:mush(x+.5,.15,.22+.1*sr(i),['#7fd0e0','#ff9fc4'][i%2]));S.row(3,lambda x,i:lamp(x-.7,.10,.95,'#8a6a5a',p=3.))
        extra and extra()
    return f
scene('cave',mid=cave_('#b3937c','#c0a18a','#d9bfa4',('#a08494','#8f7488'),('#8fd6ff','#ffb0e0','#c4a5ff'),lambda:S.at(4.2,lambda x:(box((x,.55,.30),(.72,.42,.36),m('#a9785a'),.03),[cyl((x+a,.33,.10),.10,.07,m('#6a5a66'),n=24,rot=(math.pi/2,0,0)) for a in(-.22,.22)],[crystal(x+a,.55,.45,c,3,j,.8) for j,(a,c) in enumerate(((-.18,'#ffd36a'),(.06,'#8fd6ff'),(.24,'#ffb0e0')))]))),light=night,far=lambda:S.row(7,lambda x,i:rock(x,0,.9,'#7a6488',i,1.6+.5*sr(i)),0,2.),night=1)
