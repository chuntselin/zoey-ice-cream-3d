# the instruments: eight ice lollies for a xylophone and its frame, two drums made of ice-cream tubs, a cookie for a cymbal, a wide harp, two maracas that are cones, small ones for the band, and the stand for the menu
def TN(name,w,up,down=.1,pitch=4.):return toy('tn_'+name,w,up,down,light=SOFTL,pitch=pitch,catch=False)
TNC=['#ff7388','#ff9f52','#ffd24a','#93d46e','#52c4a4','#62aef2','#9a86ee','#f38cc6']
def lolly(c,h=1.72):
    r=.42;P=arc(0,h,r,0,math.pi,18)+arc(-r+.12,.12,.12,math.pi,math.pi*1.5,6)+arc(r-.12,.12,.12,-math.pi/2,0,6);slab(P,.36,GL(c),.12,seg=6)
    for s in(-1,1):slab(rrect(.085,h-.47,.04,.38),.05,GL(c,.5),.02,y=-.175).location.x=s*.17
    slab(rrect(.20,.62,.09,-.50),.10,m('#eac592'),.03)
for i_,c_ in enumerate(TNC):
    @TN('l%d'%i_,1.0,2.2,.62)
    def _(c_=c_):lolly(c_)
# ---- drums: a tub with stripes, and a skin that looks like ice cream
def tub(a,b,rim,r=.86,h=1.0):
    n=16;q=r/.86
    for i in range(n):
        a0,a1=TAU*i/n,TAU*(i+1)/n;v=[(rr_*math.cos(t),rr_*math.sin(t),z) for rr_,z in((.76*q,.10),(.86*q,h)) for t in[a0+(a1-a0)*k/4 for k in range(5)]];link('c',mesh(v,[(k,k+1,6+k,5+k) for k in range(4)]),GL([a,b][i%2],.5))
    for z,k,c in((h,.885*q,rim),(.10,.80*q,rim)):tube([(k*math.cos(TAU*i/60),k*math.sin(TAU*i/60),z) for i in range(60)],.062,GL(c),cyc=True)
    lathe((0,0,h-.01),[(.86*q,0),(.70*q,.045),(.35*q,.07),(0,.078)],m('#fffaf2'),n=80)
@TN('drum',2.1,1.62,.42,20.)
def _():tub('#ff8fa8','#fff6ea','#ffd24a')
@TN('tom',1.8,1.42,.38,20.)
def _():tub('#7cc7f4','#fff6ea','#ff9fc0',.70,.86)
def cookie(r=.80):
    lathe((0,0,0),[(0,-.06),(r*.80,-.06),(r*.97,-.02),(r,.03),(r*.93,.085),(r*.55,.125),(0,.14)],m('#e3ab66'),n=80)
    for i in range(17):
        a=i*2.4;t=r*.86*math.sqrt((i+.6)/17);egg((t*math.cos(a),t*math.sin(a),.105+.03*(1-t/r)),(.082,.074,.052),m(['#6b4335','#5a382d','#ff8fa8'][i%3]),(.2*math.sin(i),.2*math.cos(i),i),14)
@TN('cook',2.0,.62,.42,24.)
def _():cookie()
@TN('stand',1.3,1.65,.30,20.)
def _():
    cyl((0,0,.80),.05,1.56,m('#eac592'),n=30);ball((0,0,1.60),.085,GL('#ff7388'),n=30)
    for i in range(3):a=TAU*i/3-math.pi/2;tube([(0,0,.42),(.22*math.cos(a),.22*math.sin(a),.24),(.46*math.cos(a),.46*math.sin(a),.03)],.045,m('#eac592'));ball((.47*math.cos(a),.47*math.sin(a),.04),.07,GL('#ffd24a'),n=20)
@TN('stk',.62,1.7,.1)
def _():tube([(0,0,0),(0,0,1.30)],.05,m('#eac592'));ball((0,0,1.40),.20,GL('#ff7388'),n=40)
# ---- a wide harp: the strings are drawn by the game, so that they can swing
HN=[(-1.52,2.42),(-1.24,2.58),(-.92,2.50),(-.52,2.24),(-.08,2.02),(.40,1.94),(.86,2.00),(1.24,1.98),(1.50,1.76)]
@TN('harp',3.7,2.92,.14)
def _():
    g=GL('#ffd98a',.34);tube([(-1.50,0,.18),(-1.56,0,.9),(-1.60,0,1.7),(-1.52,0,2.42)],.125,g,n=14);tube([(x,0,z) for x,z in HN],.13,g,n=12)
    tube([(-1.50,0,.20),(-.60,0,.34),(.40,0,.82),(1.10,0,1.32),(1.50,0,1.76)],.17,g,n=12);box((-.80,0,.08),(1.90,.52,.17),g,.075,5);ball((-1.515,0,2.42),.135,g,n=40);slab(heartP(.27,2.66),.14,GL('#ff7388'),.035).location.x=-1.40
    for x,z,c in((1.52,1.78,'#ff9fc0'),(-1.50,.20,'#ffd24a')):ball((x,0,z),.20,GL(c),n=40)
# ---- maracas
def cone_(top,sp):
    lathe((0,0,.0),[(.05,0),(.10,.02),(.34,1.05),(.36,1.12),(.30,1.14),(0,1.14)],m('#e9b36c'),n=48)
    for s in(-1,1):
        for i in range(7):
            a0=TAU*i/7;tube([((.075+.265*t)*math.cos(a0+s*t*2.),(.075+.265*t)*math.sin(a0+s*t*2.),.06+1.0*t) for t in[k/12 for k in range(13)]],.012,m('#c98f4a'))
    ball((0,0,1.46),.46,GL(top,.5),n=50)
    for i in range(10):a=TAU*i/10;ball((.36*math.cos(a),.36*math.sin(a),1.17),.12,GL(top,.5),n=20)
    for i in range(30):
        a=i*2.4;t=.25+1.35*((i+.5)/30);egg((.462*math.sin(t)*math.cos(a),.462*math.sin(t)*math.sin(a),1.46+.462*math.cos(t)),(.018,.018,.05),m(sp[i%4]),(i*1.3,i*.7,i),10)
@TN('mr0',1.1,2.1,.1)
def _():cone_('#ff9fbe',['#fff6ea','#ffd24a','#7fd0e6','#a7e08a'])
@TN('mr1',1.1,2.1,.1)
def _():cone_('#a5e3c8',['#fff6ea','#ff8fa8','#ffd24a','#9a86ee'])
# ---- for the band: a small xylophone on legs, and a small harp with strings
def frame_():
    for z,y in((.86,.20),(.86,-.24)):tube([(-1.02,y,z),(1.02,y,z)],.05,m('#eac592'))
    for x in(-.96,.96):
        for y in(-.24,.20):tube([(x,y,.86),(x*1.05,y*1.3,.03)],.05,m('#eac592'))
@TN('xys',2.5,1.42,.26,26.)
def _():
    frame_()
    for i,c in enumerate(TNC):
        L=.96-.06*i;o=box((-.875+.25*i,-.02,.95),(.215,L,.10),GL(c),.045,5)
@TN('hps',1.9,2.42,.12)
def _():
    g=GL('#ffd98a',.34);tube([(-.70,0,.16),(-.74,0,1.0),(-.76,0,1.8),(-.62,0,2.12),(-.36,0,2.16),(-.08,0,1.90),(.22,0,1.62),(.56,0,1.60),(.76,0,1.38)],.10,g,n=10);tube([(-.70,0,.16),(-.26,0,.28),(.30,0,.78),(.76,0,1.38)],.14,g,n=10);box((-.24,0,.08),(1.2,.44,.16),g,.07,5);slab(heartP(.18,2.20),.12,GL('#ff7388'),.03).location.x=-.74;ball((.77,0,1.385),.155,GL('#ff9fc0'),n=36)
    for i,c in enumerate(TNC[:6]):
        x=-.50+.195*i;tube([(x,-.02,[.24,.36,.52,.68,.88,1.10][i]),(x,-.02,[2.10,1.92,1.70,1.60,1.60,1.54][i])],.028,GL(c))
# ---- its stand: a round stage with a xylophone, a drum and a harp
@toy('st_tune',2.72,2.62,.34)
def _():
    z=podium(1.,'#d3c2fb','#a48bf0','#ffe39a')
    def f():
        place(.44,-.02,-.44,.0,0,lambda:(frame_(),[box((-.875+.25*i,-.02,.95),(.215,.96-.06*i,.10),GL(c),.045,5) for i,c in enumerate(TNC)]))
        place(.36,-.52,.16,.0,0,lambda:tub('#ff8fa8','#fff6ea','#ffd24a'))
        def hp():
            g=GL('#ffd98a',.34);tube([(-.70,0,.16),(-.74,0,1.0),(-.76,0,1.8),(-.62,0,2.12),(-.36,0,2.16),(-.08,0,1.90),(.22,0,1.62),(.56,0,1.60),(.76,0,1.38)],.10,g,n=10);tube([(-.70,0,.16),(-.26,0,.28),(.30,0,.78),(.76,0,1.38)],.14,g,n=10)
            for i,c in enumerate(TNC[:6]):x=-.50+.195*i;tube([(x,-.02,[.24,.36,.52,.68,.88,1.10][i]),(x,-.02,[2.10,1.92,1.70,1.60,1.60,1.54][i])],.034,GL(c))
        place(.50,.44,.22,.0,0,hp)
        # two notes above
        for x,z_,c in((-.86,1.10,'#ff7388'),(-.40,1.36,'#62aef2')):
            for d in(0,.26):egg((x+d,0,z_+d*.18),(.085,.05,.066),GL(c),(0,-.3,0),24);tube([(x+d+.075,0,z_+d*.18+.02),(x+d+.075,0,z_+d*.18+.36)],.018,GL(c))
            slab([(x+.057,z_+.33),(x+.353,z_+.377),(x+.353,z_+.445),(x+.057,z_+.398)],.04,GL(c),.01)
        garden_(1.,16,front=False)
    on(z,f)
