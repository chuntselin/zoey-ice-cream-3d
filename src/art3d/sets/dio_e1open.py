# the opening: one half of the stage curtain (the other one is its mirror), the draped cloth above it, and the front of the stage with its lamps
CU,CU2,GO_='#f27a9b','#e55f86',lambda:mat('#ffcf57',.38,coat=.35)
@toy('crtn',6.4,.05,4.0,light=SOFTL,pitch=0.,catch=False)
def _():
    n,q=520,8;v=[];W=6.5
    for j in range(q+1):
        z=.3-4.6*j/q
        for i in range(n+1):
            x=-W/2+W*i/n;p=x*2.05+.22*math.sin(x*1.7);v.append((x,-.23*math.cos(TAU*p*.62)-.05*math.sin(TAU*p*1.24+1),z))
    link('c',mesh(v,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(q) for i in range(n)]),m(CU,.82))
@toy('crtv',11.8,.12,2.05,light=SOFTL,pitch=2.,catch=False)
def _():
    K=6;w=11.8/K;C=m(CU2,.8)
    for k in range(K):
        xc=-5.9+w*(k+.5);n,q=60,56;v=[];R=[]
        for j in range(q+1):
            t=j/q
            for i in range(n+1):
                s=i/n*2-1;d=(.30+.98*(1-s*s)**.9);z=-t*d*1.12;y=-.30*(1-s*s)*math.sin(math.pi*min(1,t*1.05))-.055*math.sin(t*math.pi*9)*(1-abs(s)**3)-.10;v.append((xc+s*w*.505,y,z))
                if j==q:R.append((xc+s*w*.505,y-.02,z))
        link('s',mesh(v,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(q) for i in range(n)]),C);tube(R[::2],.055,GO_())
        for i in range(2,n-1,3):x,y,z=R[i];ball((x,y,z-.075),.045,GO_(),n=14)
    for k in range(K+1):
        x=-5.9+w*k;ball((x,-.30,-.20),.15,GO_(),n=30);cyl((x,-.30,-.44),.085,.34,GO_(),r2=.045,n=30,b=.02);[tube([(x+.05*math.cos(a),-.30+.05*math.sin(a),-.58),(x+.085*math.cos(a),-.30+.085*math.sin(a),-.92)],.020,GO_()) for a in[TAU*j/12 for j in range(12)]]
    tube([(-6,-.12,.02),(6,-.12,.02)],.10,GO_())
@toy('crtf',11.8,1.25,1.05,light=SOFTL,pitch=22.,catch=False)
def _():
    W=12.;n=24;st=W/n
    for i in range(n):box((-W/2+st*(i+.5),1.45,-.04),(st*.985,3.3,.10),m(['#eec08a','#e7b47a','#f2c993'][i%3],.72),.018)
    box((0,1.45,-.13),(W,3.3,.06),m('#cf9c66',.9),0)
    box((0,-.26,-.02),(W,.26,.20),m('#f6d3a4',.6),.07,5);box((0,-.18,-.75),(W,.12,1.30),m('#fff3e2',.8),.02)
    for i in range(15):
        x=-5.6+.8*i;cyl((x,-.27,-.52),.20,.08,GO_(),n=48,rot=(math.pi/2,0,0),b=.03);ball((x,-.33,-.52),.135,glow('#fff1b8',1.25),(1,.6,1),n=30)
