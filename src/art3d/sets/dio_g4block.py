# building blocks: one unit is a metre, the origin is the middle of the bottom edge; and the stand for the menu
def BK(name,w,up,down=.02):return toy('bk_'+name,w,up,down,light=SOFTL,pitch=4.,catch=False)
def face(P,c,z=0,y=-.5):slab(P,.05,m(c),.018,y=y-.012)
def cube_(c,P,w='#fff8f0'):slab(rrect(.985,.985,.11),1.,m(c),.07);face(P,w)
def circ(x,z,r,n=40):return arc(x,z,r,0,TAU*(n-1)/n,n-1)
@BK('ba',1.04,1.10)
def _():cube_('#ff96a8',heartP(.27,.47))
@BK('bb',1.04,1.10)
def _():cube_('#ffd166',starP(.31,.48))
@BK('bc',1.04,1.10)
def _():cube_('#8fc6f7',circ(0,.49,.25))
def plank(c):slab(rrect(1.985,.485,.11),1.,m(c),.07);[face(circ(x,.245,.10,20),'#fff8f0') for x in(-.62,0,.62)]
@BK('bl',2.04,.60)
def _():plank('#a5dda0')
@BK('bm',2.04,.60)
def _():plank('#ffb98f')
def room(c,rim='#fff8f0'):
    n=96;R=[]
    for i in range(n):
        a=TAU*i/n;co,s=math.cos(a),math.sin(a);q=(abs(co)**8+abs(s)**8)**(-1/8)*.9925;R.append((q*co,.9925+q*s))
    H=[(.74*math.cos(TAU*i/n),1.0+.74*math.sin(TAU*i/n)) for i in range(n)];slab(R,1.,m(c),.07,hole=H);tube([(.75*math.cos(TAU*i/60),-.50,1.0+.75*math.sin(TAU*i/60)) for i in range(60)],.055,m(rim),cyc=True)
    for sx in(-1,1):
        for z in(.16,1.84):ball((sx*.83,-.50,z),.055,m(rim),(1,.5,1),n=16)
@BK('bw',2.04,2.10)
def _():room('#cdb4f6')
@BK('bx',2.04,2.10)
def _():room('#9ed8f2')
@BK('br',2.04,1.10)
def _():
    P=[(.9925,.0),(.9925,.9925),(-.9925,.9925),(-.9925,.0)]+[(-.52,.0)]+arc(0,.10,.52,math.pi,0,24,.60)+[(.52,.0)];slab(P,1.,m('#ffb37a'),.06);face(heartP(.10,.84),'#fff8f0')
@BK('bt',2.04,1.16)
def _():
    slab(arc(.80,.12,.12,-math.pi/2,math.pi*.27,6)+arc(0,.98,.12,math.pi*.27,math.pi*.73,6)+arc(-.80,.12,.12,math.pi*.73,math.pi*1.5,6),1.,m('#ff7f8f'),.07);face(circ(0,.42,.17,24),'#fff8f0')
def scoop(c,sp):
    for i in range(9):a=TAU*i/9;ball((.38*math.cos(a),.38*math.sin(a),.11),.15,GL(c,.5),n=24)
    ball((0,0,.30),.48,GL(c,.5),n=60);ball((0,-.02,.86),.12,GL('#f0475c',.3),n=30)
    for i in range(26):a=i*2.4;t=.2+1.15*((i+.5)/26);egg((.482*math.sin(t)*math.cos(a),.482*math.sin(t)*math.sin(a),.30+.482*math.cos(t)),(.017,.017,.048),m(sp[i%4]),(i*1.3,i*.7,i),10)
@BK('bd',1.12,1.0,.06)
def _():scoop('#ffb3cc',['#fff6ea','#ffd24a','#7fd0e6','#a7e08a'])
@BK('be',1.12,1.0,.06)
def _():scoop('#b4e6cf',['#fff6ea','#ff8fa8','#ffd24a','#9a86ee'])
@BK('by',1.04,1.10)
def _():
    lathe((0,0,0),[(0,0),(.43,0),(.47,.03),(.47,.95),(.44,.985),(0,.985)],m('#f2c078'),n=70)
    for i in range(13):a=TAU*i/13;[tube([(.474*math.cos(a+s*t*.9),.474*math.sin(a+s*t*.9),.05+.88*t) for t in[k/8 for k in range(9)]],.014,m('#d99a4e')) for s in(-1,1)]
@BK('bf',1.04,1.34)
def _():
    cyl((0,0,.05),.20,.10,m('#fff8f0'),n=40,b=.03);tube([(0,0,.05),(0,0,1.22)],.035,m('#fff8f0'));ball((0,0,1.24),.065,GL('#ffd24a'));slab([(.04,.70),(.46,.92),(.04,1.16)],.05,m('#ff7388'),.02)
# ---- its stand: a small castle of blocks
@toy('st_block',2.72,2.62,.34)
def _():
    z=podium(1.,'#a8e0b0','#66bf80','#ffe39a')
    def f():
        k=.40
        def P(x,zz,fn,y=0.):
            def g_():fn()
            place(k,x*k,y,zz*k,0,g_)
        P(-1.5,0,lambda:cube_('#ff96a8',heartP(.27,.47)));P(1.5,0,lambda:cube_('#ffd166',starP(.31,.48)))
        P(0,0,lambda:slab([(.9925,.0),(.9925,.9925),(-.9925,.9925),(-.9925,.0),(-.52,.0)]+arc(0,.10,.52,math.pi,0,24,.60)+[(.52,.0)],1.,m('#ffb37a'),.06))
        P(-1.,1.,lambda:plank('#a5dda0'));P(1.,1.,lambda:plank('#a5dda0'));P(0,1.5,lambda:room('#cdb4f6'));P(-1.5,1.5,lambda:cube_('#8fc6f7',circ(0,.49,.25)))
        P(1.5,1.5,lambda:lathe((0,0,0),[(0,0),(.43,0),(.47,.03),(.47,.95),(.44,.985),(0,.985)],m('#f2c078'),n=50));P(1.5,2.5,lambda:scoop('#ffb3cc',['#fff6ea','#ffd24a','#7fd0e6','#a7e08a']))
        P(0,3.5,lambda:slab(arc(.80,.12,.12,-math.pi/2,math.pi*.27,6)+arc(0,.98,.12,math.pi*.27,math.pi*.73,6)+arc(-.80,.12,.12,math.pi*.73,math.pi*1.5,6),1.,m('#ff7f8f'),.07))
        garden_(1.,16,front=False)
    on(z,f)
