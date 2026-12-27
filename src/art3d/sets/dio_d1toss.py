# the throwing booth: striped roof, counter, puppet stage, pole, four ice cream tubs, and its stand for the menu
BP,BC_='#ff9fb5','#fff8ef'
@toy('awng',11.8,.10,1.62,light=SOFTL,pitch=4.,catch=False)
def _():
    awning((0,0,0),11.4,1.0,.72,[BP,BC_],n=14,lip=.62,thick=.05,sag=.05);tube([(-5.8,.52,.0),(5.8,.52,.0)],.07,m('#ffd45e',.45,coat=.3))
    for i in range(14):ball((-5.7+11.4*(i+.5)/14,-.56,-1.36),.075,mat('#ffd45e',.35,coat=.4),n=22)
@toy('cntr',11.8,.42,2.35,light=SOFTL,pitch=14.,catch=False)
def _():
    n=19;W=11.4;st=W/n;box((0,.26,.10),(W+.3,1.06,.20),m('#e9b77f',.7),.07,5);tube([(-W/2-.12,-.28,.10),(W/2+.12,-.28,.10)],.085,m('#f6d3a4',.6))
    for i in range(n):box((-W/2+st*(i+.5),-.10,-1.32),(st*.995,.10,2.66),m(['#fff6ea','#ffd3dd'][i%2],.8),.030)
    for x in(-4.8,-2.4,0,2.4,4.8):heart3(x,-.235,-.66,.25,'#ff7f9b')
@toy('stge',11.8,.36,3.35,light=SOFTL,pitch=10.,catch=False)
def _():
    n=31;W=11.5;st=W/n;box((0,.10,.06),(W+.2,.80,.18),m('#e9b77f',.7),.06,5);tube([(-W/2-.1,-.31,.06),(W/2+.1,-.31,.06)],.078,m('#f6d3a4',.6))
    # a cloth with soft folds hangs in front
    v=[];f=[];N=n*8
    for j,z in enumerate((-.06,-.5,-1.2,-2.2,-3.5)):
        for i in range(N+1):x=-W/2+W*i/N;v.append((x,-.10-.050*math.cos(TAU*i/8)*(.55+.45*min(1,-z)),z))
    for j in range(4):f+=[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for i in range(N)]
    o=link('cl',mesh(v,f),m('#c9ecdf',.9));o.data.materials.append(m('#f2fbf5',.9));[setattr(p,'material_index',(k%N)//8%2) for k,p in enumerate(o.data.polygons)]
    for i in range(3,31,4):heart3(-W/2+st*(i+.5),-.245,-.42,.10,'#ffb3c4' if i%8==7 else '#ffd98a')
@toy('bpol',.62,9.2,.0,light=SOFTL,pitch=0.,catch=False)
def _():
    n,q,h,r=40,300,9.4,.17;v=[(r*math.cos(TAU*(i/n-j/q*h*1.15)),r*math.sin(TAU*(i/n-j/q*h*1.15)),-.1+h*j/q) for j in range(q+1) for i in range(n)];f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(q) for i in range(n)]
    o=link('p',mesh(v,f),m('#fffaf2',.5,coat=.25));o.data.materials.append(m('#ff8fa8',.5,coat=.25))
    for k,p in enumerate(o.data.polygons):p.material_index=int(k%n<18)
def tub_(c,c2):
    r0,r1,h,n,k=.335,.435,.66,14,6;C=[m(c,.6,coat=.15),m('#fffaf2',.6,coat=.15)]
    for i in range(n):
        a=TAU*i/n;st=TAU/n;v=[]
        for z,r in((0,r0),(h*.5,(r0+r1)/2+.006),(h,r1)):v+=[(r*math.cos(a+st*j/k),r*math.sin(a+st*j/k),z) for j in range(k+1)]
        link('w',mesh(v,[(q*(k+1)+j,q*(k+1)+j+1,(q+1)*(k+1)+j+1,(q+1)*(k+1)+j) for q in range(2) for j in range(k)]),C[i%2])
    cyl((0,0,h+.035),r1+.045,.13,m(c2,.5,coat=.25),n=60,b=.04,seg=5);cyl((0,0,h+.11),r1-.05,.05,m(c2,.5,coat=.25),n=60,b=.02);tube([(r0*1.02*math.cos(a),r0*1.02*math.sin(a),.03) for a in[TAU*j/40 for j in range(40)]],.03,m(c2),cyc=True)
    egg((0,-.385,.34),(.185,.045,.185),m('#fffdf7'),(-.15,0,0),36);heart3(0,-.425,.335,.135,c2)
TUBC=(('#ff9fb5','#ff6f8f'),('#9fdcc4','#4fbf9c'),('#ffdf8c','#f7b53c'),('#c9b2f7','#9a7fe6'))
for k_,(a_,b_) in enumerate(TUBC):toy('tub%d'%k_,1.2,1.0,.16,light=SOFTL,pitch=9.,catch=False)(lambda a_=a_,b_=b_:tub_(a_,b_))
@toy('st_toss',2.72,2.62,.34)
def _():
    z=podium(1.,'#ffdca6','#ffb95c','#b5e69a')
    def f():
        P=m('#fffaf2',.5,coat=.2)
        for s in(-1,1):
            cyl((s*.80,.12,.94),.045,1.86,P,n=24)
            for j in range(8):cyl((s*.80,.12,.14+.22*j),.049,.08,m('#ff8fa8',.5),n=24,rot=(.25,0,0))
        awning((0,.02,1.98),1.78,.62,.24,[BP,BC_],n=8,lip=.17,thick=.018,sag=.02)
        box((0,.16,.86),(1.62,.30,.07),m('#e9b77f'),.02)
        for i in range(10):box((-.72+.16*i,.04,.52),(.155,.03,.64),m(['#c9ecdf','#f2fbf5'][i%2],.9),.01)
        box((0,-.22,.52),(1.72,.36,.08),m('#e9b77f'),.025)
        for i in range(9):box((-.72+.18*i,-.36,.28),(.176,.04,.46),m(['#ffd3dd','#fff6ea'][i%2]),.012)
        for x,c in((-.24,0),(.0,1),(.24,2)):place(.25,x,.14,.895,0,lambda c=c:tub_(*TUBC[c]))
        for x,c in((-.12,3),(.12,0)):place(.25,x,.14,1.10,0,lambda c=c:tub_(*TUBC[c]))
        for x,c,c2 in((-.42,'#ffd166','#f5b93f'),(.0,'#ff8fab','#f7708a'),(.42,'#a9dd8a','#8cc96c')):scoop3(x,-.24,.66,.70,c,c2)
        garden_(1.,16,front=False)
    on(z,f)
