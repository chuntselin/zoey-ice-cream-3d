# the pictures of the girl for the game: head, bunches, body, arms and legs apart, so the game can move them. python3 zoey.py [name ...] -> ../game/zoey.js
from toy import *
import cairocffi as cairo,json
C=dict(skin='#ffdfc6',hair='#a56f50',hair2='#8d5b42',wool='#fff3ea',pink='#f7a19c',shoe='#ffffff',sole='#f5b5ae',red='#e4483f',white='#ffffff',cloth='#cfcbd2',gold='#ffcf4d',mint='#58b59a')
YS=36                      # how far the head turns when she pushes the cart; the body turns more
# ---------- painted parts ----------
def paint(half,px,draw,path,soft=None):
    N=int(half*2*px);A=np.zeros((N,N,4),f32)
    for fn,bl in((soft,14*px),(draw,0)):
        if fn is None:continue
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,N,N);c=cairo.Context(s);c.scale(px,px);c.translate(half,half);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);fn(c);a=np.ndarray((N,N,4),np.uint8,s.get_data()).copy().astype(f32)/255
        if bl:a=cv2.GaussianBlur(a,(0,0),bl)
        A=a+A*(1-a[...,3:])
    q=A[...,3:];cv2.imwrite(path,(np.clip(np.dstack([A[...,:3]/np.maximum(q,1e-4),q]),0,1)*255+.5).astype(np.uint8));return path
def ink(c,h,a=1.):c.set_source_rgba(*[int(h[i:i+2],16)/255 for i in(1,3,5)],a)
def oval(c,x,y,rx,ry,h,a=1.):c.save();c.translate(x,y);c.scale(rx,ry);c.arc(0,0,1,0,7);c.restore();ink(c,h,a);c.fill()
def line(c,P,w,h):
    c.move_to(*P[0]);c.curve_to(*P[1],*P[2],*P[3]) if len(P)==4 else [c.line_to(*q) for q in P[1:]];ink(c,h);c.set_line_width(w);c.stroke()
def heart(c,x,y,s,h):c.move_to(x,y+s*.9);c.curve_to(x-s*1.5,y-s*.1,x-s*.8,y-s*1.1,x,y-s*.35);c.curve_to(x+s*.8,y-s*1.1,x+s*1.5,y-s*.1,x,y+s*.9);ink(c,h);c.fill()
def cone(c,k):
    def ed(h):ink(c,h);c.fill_preserve();ink(c,'#6b4433');c.set_line_width(5);c.stroke()
    c.save();c.scale(k,k);c.move_to(-26,0);c.line_to(26,0);c.curve_to(20,34,8,70,0,80);c.curve_to(-8,70,-20,34,-26,0);c.close_path();ed('#f0b266')
    for a,b in(((-14,4),(9,58)),((14,4),(-9,58))):line(c,[a,b],3,'#cf8a3c')
    P=[(-34,-8),(-36,-32),(-20,-54),(0,-60),(20,-54),(36,-32),(34,-8),(22,2),(10,-6),(-2,4),(-14,-6),(-24,2)];n=len(P);c.move_to(*P[0])
    for q in range(n):a,b,d,e=[P[(q+w)%n] for w in(-1,0,1,2)];c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    c.close_path();ed('#ff9fbd')
    for x,y,rx,ry,h in((0,-66,23,20,'#fff3f4'),(2,-90,9,9,'#e2574c')):c.save();c.translate(x,y);c.scale(rx,ry);c.arc(0,0,1,0,7);c.restore();ed(h)
    c.restore()
# ---------- the head ----------
def headsdf(p):return ell(p,(0,0,0),(1.97,1.78,1.94))
XH=np.array([-1.98,-1.22,-.52,.28,1.04,1.98]);zf=lambda x:.84-.74*(np.abs(x)/1.9)**2.2
def low(x):i=np.clip(np.searchsorted(XH,x)-1,0,4);t=np.clip((x-XH[i])/(XH[i+1]-XH[i]),0,1);return zf(np.clip(x,-1.98,1.98))+.07-.30*np.sin(np.pi*t)**.62
def hairsdf(p):
    x,y,z=p[...,0],p[...,1],p[...,2];d=ell(p,(0,.07,.12),(2.33,2.12,2.29));b=low(x)*(1-ss(-.30,.42,y))+(-1.52)*ss(-.30,.42,y);g=0.
    for xi in XH[1:5]:z0=zf(xi)+.02;t=np.clip((z-z0)/(1.95-z0),0,1);g=g+np.exp(-((x-xi*(1-.60*t**1.2))/.050)**2)*(z>z0-.3)*ss(1.,.72,t)
    g=g+np.exp(-(x/.05)**2)*ss(1.9,2.3,z);return smax(d+.045*g*(y<.6)+.05*np.exp(-(x/.045)**2)*(y>.6),(b-z)*.80,.13)
from scipy.interpolate import PchipInterpolator as Pch
TP=np.array([(2.26,-.40,.15),(2.54,-.70,.38),(2.74,-1.18,.50),(2.77,-1.72,.41),(2.72,-2.16,.20),(2.68,-2.46,.05)]);TQ=np.stack([Pch(range(6),TP[:,i])(np.linspace(0,5,19)) for i in range(3)],1)
def tailsdf(p):
    x,y,z=p[...,0],p[...,1],p[...,2];q=np.stack([x,(y-.02)/.85,z],-1);d=None
    for a,b in zip(TQ,TQ[1:]):e=rod(q,(a[0],0,a[1]),(b[0],0,b[1]),a[2],b[2]);d=e if d is None else smin(d,e,.05)
    for k in(-.10,.17):d=d+.040*np.exp(-((x-np.interp(-z,[.4,.9,1.6,2.3],[2.34,2.62,2.76+k,2.72+k*.4]))/.045)**2)*(y<0)*ss(-.5,-.9,z)*ss(-2.35,-2.0,z)
    return d
flip=lambda m:(m[0]*np.array([-1,1,1],f32),m[1][:,::-1])
def head(yaw,see,eyes=False,mood='open'):
    """see: base, tailR (her right, picture left), tailL"""
    T=(rot('z',yaw),(0,0,0));b='base' in see
    def blush(c):[oval(c,m*132,100,33,21,'#ff9d92',.80) for m in(1,-1)]
    def brows(c):
        [line(c,[(m*69,-28),(m*82,-38),(m*100,-38),(m*112,-26)],6,C['hair2']) for m in(1,-1)]
        if eyes:facepaint(c,mood)
    D=paint(200,4,brows,'/tmp/zf%d.png'%os.getpid(),blush);h=solid('head',headsdf,(-2.1,-1.95,-2.1),(2.1,1.95,2.1),.04);v=h[0];sk=matte(C['skin']);hm=matte(C['hair'])
    add(h,matte(C['skin'],D),np.stack([v[:,0]/4+.5,np.where(v[:,1]<0,v[:,2]/4+.5,2)],1),T,b);add(solid('hair',hairsdf,(-2.5,-2.2,-1.75),(2.5,2.35,2.55)),hm,None,T,b);add(solid('nose',lambda p:ell(p,(0,-1.715,-.55),(.085,.055,.062)),(-.15,-1.85,-.7),(.15,-1.6,-.4),.010),matte('#f7a58d'),None,T,b)
    tl=solid('tail',tailsdf,(2.0,-.65,-2.6),(3.4,.65,-.2),.03);ti=solid('tie',lambda p:np.minimum(ell(p,(2.27,-.10,-.27),(.15,.15,.14)),ell(p,(2.35,-.13,-.50),(.15,.15,.14))),(2.0,-.4,-.75),(2.6,.2,-.05),.02);ear=solid('ear',lambda p:ell(p,(2.02,-.16,-.42),(.25,.15,.31)),(1.7,-.4,-.8),(2.35,.1,-.05),.02);ein=solid('earin',lambda p:ell(p,(2.05,-.285,-.42),(.12,.05,.17)),(1.9,-.38,-.65),(2.2,-.2,-.2),.012)
    for m,n in((1,'tailL'),(-1,'tailR')):
        f=(lambda q:q) if m>0 else flip;(b and n not in see) or add(f(tl),hm,None,T,n in see);b and add(f(ti),matte(C['red'],gloss=True),None,T,b);add(f(ear),sk,None,T,b);add(f(ein),matte('#f6bfa6'),None,T,b)
def facepaint(c,mood):
    """eyes and mouth painted on; the game draws its own, this is for icons and the family"""
    for m in(1,-1):
        c.save();c.translate(m*88,24)
        if mood=='happy':line(c,[(-29,11),(-18,-21),(18,-21),(29,11)],8.5,'#4a2a20')
        else:oval(c,0,0,29,33,'#3a2119');c.save();c.save();c.scale(26,30);c.arc(0,0,1,0,7);c.restore();c.clip();oval(c,0,31,27,20,'#9a5a30');c.restore();oval(c,-9,-12,9.5,10.5,'#ffffff');oval(c,10,13,4.5,4.5,'#ffffff')
        c.restore()
    c.save();c.translate(0,88);c.scale(.95,.95);f=lambda:(c.move_to(-37,-9),c.curve_to(-18,-1,18,-1,37,-9),c.curve_to(45,-11,46,-2,44,7),c.curve_to(39,38,20,51,0,51),c.curve_to(-20,51,-39,38,-44,7),c.curve_to(-46,-2,-45,-11,-37,-9),c.close_path())
    if mood=='smile':line(c,[(-23,-4),(-14,13),(14,13),(23,-4)],6.5,'#7a3f33')
    else:f();ink(c,'#a93c3c');c.fill();c.save();f();c.clip();oval(c,0,48,29,21,'#ff9a94');c.restore()
    c.restore()
def facemap(yaw):
    """where the game puts eyes and mouth: centre and the two half axes of each, in game px from the middle of the head"""
    R=rot('z',yaw);o={}
    for n,m in(('R',-1),('L',1)):
        q=np.array([.88*m/1.97**2,-1.577/1.78**2,-.24/1.94**2]);q/=np.linalg.norm(q);a=np.cross([0,0,1],q);a=a if a[0]>0 else -a;a/=np.linalg.norm(a);b=np.cross(a,q);b=b if b[2]>0 else -b;P=R@(np.array([.88*m,-1.577,-.24])+q*.05);A,B=R@a*.316,R@b*.33;o['e'+n]=[round(float(x),1) for x in(P[0]*PX,-P[2]*PX,A[0]*PX,-A[2]*PX,-B[0]*PX,B[2]*PX)]
    z=-1.03;y=-1.78*math.sqrt(1-(z/1.94)**2);q=np.array([0,y/1.78**2,z/1.94**2]);q/=np.linalg.norm(q);b=np.cross([1,0,0],q);b=b if b[2]>0 else -b;P=R@np.array([0,y,z]);A,B=R@np.array([1.,0,0]),R@b;o['m']=[round(float(x),4) for x in(P[0]*PX,-P[2]*PX,A[0]*PX/100,-A[2]*PX/100,-B[0]*PX/100,B[2]*PX/100)];return o
# ---------- clothes ----------
rz=lambda z:np.interp(z,[-4.3,-4.0,-3.5,-3.0,-2.5,-2.1,-1.8,-1.5],[1.24,1.215,1.09,.95,.80,.66,.52,.40]).astype(f32)
def dress(p,k=1.,hem=-4.12,rib=1.):x,y,z=p[...,0],p[...,1],p[...,2];d=(np.sqrt(x*x+(y/.82)**2)-rz(z)*k-.035*rib*ss(-3.80,-3.90,z)+.030*rib*np.exp(-((z+3.84)/.035)**2))*.84;return smax(smax(d,hem-z,.16),z+1.55,.2)
gz=lambda z,w:np.interp(z,[-5.0,-4.75,-4.3,-3.8,-3.35,-3.0,-2.78,-2.5,-2.15,-1.85,-1.5],[1.80*w,1.76*w,1.63*w,1.36*w,1.02,.76,.66,.68,.66,.52,.36]).astype(f32)
def gown(p,w=1.):
    x,y,z=p[...,0],p[...,1],p[...,2];a=np.arctan2(x,-y/.86);pl=np.cos(a*13);k=ss(-2.95,-4.2,z);d=(np.sqrt(x*x+(y/.86)**2)-gz(z,w)*(1+.042*pl*k))*(.80-.18*k);return smax(smax(d,(-4.78-.055*np.abs(np.cos(a*13/2))-z)*.9,.07),z+1.62,.18)
def ring(z0,z1,w,out=.035):
    def f(p):x,y,z=p[...,0],p[...,1],p[...,2];a=np.arctan2(x,-y/.86);k=ss(-2.95,-4.2,z);r=np.sqrt(x*x+(y/.86)**2);R=gz(z,w)*(1+.042*np.cos(a*13)*k)+out;return smax(np.abs(r-R+.05)*(.80-.18*k)-.055,np.maximum(z0-z,z-z1),.05)
    return f
def shoe(p):return smax(ell(p,(.06,-.24,-5.04),(.52,.74,.42)),-5.27-p[...,2],.07)
def sole(p):return smax(smax(ell(p,(.06,-.24,-5.04),(.555,.775,.44)),-5.28-p[...,2],.05),p[...,2]+5.13,.05)
def leg(m,col,shoe_='shoe',ang=0.,lift=0.,T=None,see=True,mk=None):
    """one leg about the hip; ang swings it forward"""
    A=rot('x',-ang);hip=np.array([0,0,-3.9],f32);sh=np.array([.50*m,0,lift],f32);R0,t0=(np.eye(3,dtype=f32),np.zeros(3,f32)) if T is None else (np.asarray(T[0],f32),np.asarray(T[1],f32));B=R0@A;t=R0@(hip-A@hip+sh)+t0;f=(lambda q:q) if m>0 else flip
    for k,fn,lo,hi,h,cc in(('leg',lambda p:rod(p,(0,0,-3.9),(0,0,-4.85),.30,.30),(-.4,-.4,-5.2),(.4,.4,-3.5),.03,col),('shoe',shoe,(-.6,-1.1,-5.4),(.7,.65,-4.5),.028,C['shoe']),('sole',sole,(-.65,-1.12,-5.4),(.75,.68,-5.0),.028,C['sole'])):add(f(solid(k,fn,lo,hi,h)),matte(cc,mask=mk),None,(B,t),see)
def fist(c,r=(.35,.33,.31)):return lambda p:ell(p,c,r)+.022*sum(np.exp(-((p[...,2]-c[2]-z)/.030)**2) for z in(-.10,.02))*ss(c[1]-.15,c[1]-.28,p[...,1])
def palm(o,turn,side,tilt=0.):
    """an open hand; side: +1 thumb to the picture's right"""
    R=rot('y',turn)@rot('x',tilt);o=np.array(o,f32)
    def f(p):q=(p-o)@R;x,y,z=q[...,0]*side,q[...,1],q[...,2];q=np.stack([x,y,z],-1);d=smin(ell(q,(0,0,0),(.37,.22,.40)),ell(q,(0,0,.16),(.35,.20,.32)),.10);g=sum(np.exp(-((x-k*(1+.25*(z-.1)))/.028)**2) for k in(-.155,.0,.155))*ss(.10,.24,z);return smin(d+.050*g,rod(q,(.20,-.02,-.12),(.50,-.06,.06),.135,.115),.05)
    return f
def box(P,r=.6):P=np.array(P,float);return tuple(P.min(0)-r),tuple(P.max(0)+r)
def arm(key,P,r,col,T=None,see=True,mk=None,r2=None):lo,hi=box(P,.45);add(solid(('arm',key,r,r2),limb(P,r,r2),lo,hi,.03),matte(col,mask=mk),None,T,see)
def hand(key,fn,c,T=None,see=True,mk=None):lo,hi=box([c],.85);add(solid(('hand',key),fn,lo,hi,.022),matte(C['skin'],mask=mk),None,T,see)
# the arms: shoulder, two bends, wrist; then the hand. x is for her left arm (picture right), mirrored for the other
UP=[(.40,0,-2.26),(1.10,-.10,-2.60),(1.82,-.30,-2.50),(2.00,-.40,-1.98)];UPH=(2.08,-.46,-1.66)
RS=[(.40,0,-2.28),(1.02,-.10,-2.52),(1.22,-.55,-2.84),(1.04,-.92,-2.86)];RSH=(1.00,-1.10,-2.90)
HG=[(.40,0,-2.28),(.95,-.25,-2.50),(1.45,-.55,-2.45),(1.95,-.75,-2.28)];HGH=(2.22,-.85,-2.18)
FW=[(.42,0,-2.28),(.62,-.55,-2.72),(.58,-1.15,-2.78),(.46,-1.62,-2.58)];FWH=(.42,-1.88,-2.52)
mir=lambda P:[(-x,y,z) for x,y,z in P]
def sleeve(outfit):return dict(sweater=(C['wool'],.275,None),coat=(C['white'],.275,None),gown=(C['skin'],.175,.165))[outfit]
def arms(outfit,kind,which='LR',T=None,see=True,mk=None):
    col,r,r2=sleeve(outfit)
    for s in which:
        m=1 if s=='L' else -1;f=(lambda P:P) if m>0 else mir;P,H=dict(up=(UP,UPH),rest=(RS,RSH),fwd=(FW,FWH))[kind];P=f(P);H=f([H])[0];arm((kind,s,outfit=='gown'),P,r,col,T,see,mk,r2)
        if kind=='up':hand(('up',s),palm(H,12*m,-m),H,T,see,mk)
        elif kind=='fwd':hand(('fwd',s),fist(H),H,T,see,mk)
def torso(outfit,T=None,see=True,part=None,w=1.):
    """part: None for the picture; a, b for the cut-outs of cloth and trimming"""
    mk=lambda k:None if part is None else (1. if part==k else 0.)
    if outfit=='sweater':
        d=solid('dress',dress,(-1.45,-1.2,-4.35),(1.45,1.2,-1.4));v=d[0];ice=paint(40,8,lambda c:(c.translate(0,2),cone(c,.42)),'/tmp/zi%d.png'%os.getpid());add(d,matte(C['wool'],ice),np.stack([v[:,0]/.8+.5,np.where(v[:,1]<0,(v[:,2]+3.0)/.8+.5,3)],1),T,see)
    elif outfit=='coat':
        add(solid('inner',lambda p:dress(p,.90,-3.95,0.),(-1.35,-1.1,-4.2),(1.35,1.1,-1.4)),matte(C['pink']),None,T,see)
        def coat(p):x,y,z=p[...,0],p[...,1],p[...,2];return smax(dress(p,1.03,-4.16,.6),np.where(y<.1,(.17+.10*ss(-2.6,-4.1,z)+.16*ss(-2.5,-1.9,z)-np.abs(x)),-1.).astype(f32)*.9,.05)
        d=solid('coat',coat,(-1.5,-1.25,-4.4),(1.5,1.25,-1.4));v=d[0]
        def pk(c):
            for m in(-1,1):
                c.save();c.translate(m*66,64);c.move_to(-22,-20);c.line_to(22,-20);c.line_to(20,18);c.curve_to(19,24,-19,24,-20,18);c.close_path();ink(c,'#eef4f7');c.fill_preserve();ink(c,'#c8d6de');c.set_line_width(3);c.stroke();heart(c,0,0,9,'#ef5a62') if m<0 else [line(c,q,6.5,'#ef5a62') for q in([(-9,0),(9,0)],[(0,-9),(0,9)])];c.restore()
        add(d,matte(C['white'],paint(130,6,pk,'/tmp/zp%d.png'%os.getpid())),np.stack([v[:,0]/2.6+.5,np.where(v[:,1]<0,(v[:,2]+2.95)/2.6+.5,3)],1),T,see)
        st=[(-.42,-.30,-1.86),(-.52,-.86,-2.35),(-.30,-.98,-2.75),(-.06,-1.0,-2.80)];s2=[(.42,-.30,-1.86),(.56,-.84,-2.3),(.52,-.98,-2.75),(.36,-1.02,-3.0)]
        for k,P in(('s1',st),('s2',s2)):arm(('st',k),P,.052,C['mint'],T,see)
        add(solid('disc',lambda p:ell(p,(.36,-1.05,-3.08),(.15,.07,.15)),(.1,-1.25,-3.35),(.65,-.85,-2.8),.012),matte('#d9e3ea',gloss=True),None,T,see)
    else:
        W=str(w);add(solid('gown'+W,lambda p:gown(p,w),(-2.0*w-.2,-1.8*w-.2,-5.0),(2.0*w+.2,1.8*w+.2,-1.5),.030),matte(C['cloth'],mask=mk('a')),None,T,see)
        tr=matte(C['cloth'],mask=mk('b'));add(solid('hem'+W,ring(-4.62,-4.34,w),(-2.1*w-.2,-2.0,-4.8),(2.1*w+.2,2.0,-4.2),.026),tr,None,T,see);add(solid('sash',ring(-2.92,-2.70,w),(-1,-1,-3.1),(1,1,-2.5),.022),tr,None,T,see)
        def bow(p):x=np.abs(p[...,0]);q=np.stack([x,p[...,1],p[...,2]],-1);d=smin(ell(q,(.24,-.70,-2.80),(.20,.10,.14)),ell(q,(0,-.72,-2.81),(.09,.10,.09)),.03);return smin(d,rod(q,(.05,-.70,-2.88),(.17,-.86,-3.22),.05,.085),.04)
        add(solid('bow',bow,(-.55,-1.1,-3.45),(.55,-.4,-2.5),.016),tr,None,T,see)
        puff=lambda p:ell(p,(.70,-.02,-2.24),(.36,.35,.32))+.018*np.cos(np.arctan2(p[...,1],p[...,0]-.7)*9);pf=solid('puff',puff,(.2,-.5,-2.7),(1.2,.5,-1.8),.022)
        for f in((lambda q:q),flip):add(f(pf),matte(C['cloth'],mask=mk('a')),None,T,see)
        hs=lambda p:smin(ell(p,(.055,-.66,-2.17),(.075,.05,.075)),smin(ell(p,(-.055,-.66,-2.17),(.075,.05,.075)),ell(p,(0,-.665,-2.235),(.065,.045,.085)),.03),.03);add(solid('jewel',hs,(-.2,-.8,-2.4),(.2,-.5,-2.0),.010),matte(C['gold'],gloss=True,mask=None if part is None else 0.),None,T,see)
# ---------- the pictures ----------
OUT={};POS={};LAST={}
def keep(name,a,bx,tn=True,q=88):
    p,(x0,x1,y0,y1),o=trim(a,bx)
    OUT[name]=webp(tone(p) if tn else p,q);POS[name]=o;LAST.update(p=p,q=q);return (y0,y1,x0,x1)
def shotof(name,build,bx,masks=None,q=88):
    t=time.time();begin();build(None);a=shoot(bx);w=keep(name,a,bx,q=q);y0,y1,x0,x1=w
    cloth=0
    for k in masks or():
        begin();build(k);m=shoot(bx,mask=True)[y0:y1,x0:x1];cloth=cloth+np.clip(m[...,0],0,1)*(m[...,3]>.02);m=cv2.resize(np.dstack([np.ones(m.shape[:2]+(3,),f32),np.clip(m[...,0],0,1)*(m[...,3]>.02)]).astype(f32),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);m[...,:3]=1;OUT[name+'_'+k]=webp(m,80)
    if masks:      # cloth: only light and shade stay, the brightest folds are white
        p=LAST['p'];c=np.clip(cloth,0,1)[...,None];l=(p[...,:3]@np.array([.3,.59,.11],f32))[...,None];k=np.percentile(l[c>.9],90);g=np.clip((l/k)**1.15,0,1)*np.array([1.,.985,.99],f32);p[...,:3]=p[...,:3]*(1-c)+g*c;OUT[name]=webp(p*1. if 0 else np.dstack([tone(p)[...,:3]*(1-c)+g*c,p[...,3]]),LAST['q'])
    print(name,POS[name],(x1-x0,y1-y0),round(time.time()-t,1),'s',flush=True)
def ghost(yaw=0,b=None):head(yaw,())        # there for its shadow only
def lone(fn):
    """only one kind of parts is seen; the rest throws its shadow"""
    return fn
JOBS={}
def job(n):
    def d(f):JOBS[n]=f;return f
    return d
Y=54;TS=(rot('z',Y),(0,0,0))
@job('head')
def j():
    b=(-2.75,2.75,-2.15,2.55)
    for n,y in(('hf',0),('hs',YS)):shotof(n,lambda k,y=y:head(y,('base',)),b,q=90)
    for n,y,w in(('tfR',0,'tailR'),('tfL',0,'tailL'),('tsN',YS,'tailR'),('tsF',YS,'tailL')):shotof(n,lambda k,y=y,w=w:head(y,(w,)),(-3.6,3.6,-2.75,.1))
    POS['face']={'f':facemap(0),'s':facemap(YS)}
@job('sweater')
def j():
    b=(-1.7,1.7,-5.4,-1.4);shotof('sf',lambda k:(ghost(),torso('sweater'),[leg(m,C['pink']) for m in(1,-1)]),b)
    shotof('ss',lambda k:(ghost(YS),torso('sweater',TS),arms('sweater','fwd','LR',TS)),(-1.8,2.9,-4.4,-1.4))
    legs('p',C['pink']);armset('s','sweater')
def legs(n,col):
    # one leg from the side, its hip in the middle; the game swings it
    shotof('l'+n,lambda k:leg(1,col,T=(rot('z',Y)@np.eye(3,dtype=f32),rot('z',Y)@np.array([-.5,0,0],f32))),(-1.2,1.5,-5.4,-3.4))
def armset(n,o):
    for s,sx in(('R',-1),('L',1)):shotof(n+'u'+s,lambda k,s=s:arms(o,'up',s),(-2.6,0,-3.1,-.9) if sx<0 else (0,2.6,-3.1,-.9))
    for s,sx in(('R',-1),('L',1)):shotof(n+'r'+s,lambda k,s=s:arms(o,'rest',s),(-1.8,0,-3.4,-1.8) if sx<0 else (0,1.8,-3.4,-1.8))
@job('icon')
def j():shotof('si',lambda k:(torso('sweater'),arms('sweater','rest')),(-1.7,1.7,-4.4,-1.4))      # the everyday sweater in the wardrobe
# ---------- mother and father ----------
def grown(who):
    dad=who=='dad';hc='#3a2f2c' if dad else '#6b4632';F0=-6.75;sk=matte(C['skin']);hm=matte(hc)
    def face(c):
        [oval(c,m*132,100,30,18,'#ff9d92',.45 if dad else .75) for m in(1,-1)]
    def marks(c):
        for m in(1,-1):
            line(c,[(m*62,-30),(m*78,-42),(m*98,-42),(m*114,-28)],9 if dad else 6,hc);c.save();c.translate(m*84,24);c.scale(.80,.80);oval(c,0,0,29,33,'#3a2119');c.save();c.save();c.scale(26,30);c.arc(0,0,1,0,7);c.restore();c.clip();oval(c,0,31,27,20,'#7a4a2c');c.restore();oval(c,-9,-12,9.5,10.5,'#ffffff');oval(c,10,13,4.5,4.5,'#ffffff');c.restore()
        c.save();c.translate(0,96);line(c,[(-24,-4),(-14,13),(14,13),(24,-4)],6.5,'#7a3f33');c.restore()
    D=paint(200,4,marks,'/tmp/zg%d.png'%os.getpid(),face);h=solid('head',headsdf,(-2.1,-1.95,-2.1),(2.1,1.95,2.1),.04);v=h[0];K=.86;T=(np.eye(3,dtype=f32)*K,(0,0,0));add(h,matte(C['skin'],D),np.stack([v[:,0]/4+.5,np.where(v[:,1]<0,v[:,2]/4+.5,2)],1),T);add(solid('nose',lambda p:ell(p,(0,-1.715,-.55),(.085,.055,.062)),(-.15,-1.85,-.7),(.15,-1.6,-.4),.010),matte('#f7a58d'),None,T)
    if dad:
        X=np.array([-1.9,-1.1,-.35,.45,1.2,1.9])
        def hr(p):
            x,y,z=p[...,0],p[...,1],p[...,2];i=np.clip(np.searchsorted(X,x)-1,0,4);t=np.clip((x-X[i])/(X[i+1]-X[i]),0,1);lo=1.18-.62*(np.abs(x)/1.9)**2.6-.16*np.sin(np.pi*t)**.7;b=lo*(1-ss(-.4,.4,y))+(-1.1)*ss(-.4,.5,y);d=ell(p,(.05,.08,.20),(2.13,1.98,2.16));g=sum(np.exp(-((x-xi*(1-.35*ss(1.,2.,z))-.16*ss(1.,2.2,z))/.06)**2) for xi in X[1:5])*(y<.5);return smax(d+.05*g,(b-z)*.8,.11)
        add(solid('dhair',hr,(-2.4,-2.2,-1.4),(2.4,2.3,2.6)),hm,None,T)
    else:
        def hr(p):
            x,y,z=p[...,0],p[...,1],p[...,2];ax=np.abs(x-.12);lo=1.30-1.75*np.clip((ax-.05)/1.75,0,1)**1.5;b=lo*(1-ss(-.55,.05,y))+(-9.)*ss(-.55,.05,y);b=np.where(ax>1.86,-9.,b);w=2.26+.10*ss(-.6,-2.,z);r=np.sqrt((x/w)**2+((y-.07)/2.06)**2+(np.maximum(z-.05,0)/2.30)**2);d=(r-1)*1.9;g=sum(np.exp(-((ax-k*(1+.10*ss(1.,-2.,z)))/.05)**2) for k in(1.95,1.62))*(z<.6)+np.exp(-((x-.12)/.05)**2)*ss(1.4,2.,z)*(y<.6);d=smax(d,-2.75+.16*np.abs(np.sin(np.arctan2(x,y)*5))-z,.12);d=smax(d,-(ell(p,(0,-1.3,-1.3),(1.62,1.9,2.35))),.10)*1.;return smax(d+.04*g,(b-z)*.7,.10)
        add(solid('mhair',hr,(-2.7,-2.2,-3.1),(2.7,2.4,2.6),.04),hm,None,T)
    ear=solid('ear',lambda p:ell(p,(2.02,-.16,-.42),(.25,.15,.31)),(1.7,-.4,-.8),(2.35,.1,-.05),.02)
    if dad:
        for f in((lambda q:q),flip):add(f(ear),sk,None,T)
    gm=matte('#4a4247' if dad else '#b98a5a',gloss=True)
    for m in(1,-1):
        q=np.array([.84*m/1.97**2,-1.60/1.78**2,-.24/1.94**2]);q/=np.linalg.norm(q);a=np.cross([0,0,1],q);a/=np.linalg.norm(a);b=np.cross(a,q);c0=np.array([.84*m,-1.60,-.24])+q*.10;R=np.stack([a,b,q]).astype(f32)
        add(solid(('glass',m,who),lambda p,R=R,c0=c0:(lambda z:np.sqrt((np.hypot(z[...,0],z[...,1]*(1.12 if dad else 1.))-.43)**2+z[...,2]**2)-(.036 if dad else .024))((p-c0.astype(f32))@R.T),tuple(c0-.65),tuple(c0+.65),.016),gm,None,T);add(solid(('temple',m,who),lambda p,m=m:rod(p,(m*1.26,-1.45,-.22),(m*2.0,-.2,-.24),.028),(min(m*1.1,m*2.15),-1.6,-.4),(max(m*1.1,m*2.15),0,-.05),.016),gm,None,T)
    add(solid(('bridge',who),limb([(-.42,-1.86,-.20),(-.15,-1.93,-.12),(.15,-1.93,-.12),(.42,-1.86,-.20)],.028),(-.6,-2.1,-.4),(.6,-1.7,0),.016),gm,None,T)
    wool,leg_,shoe_=(('#4a5680','#8f929c','#a97b55') if dad else ('#fff0df','#6f8fc4','#ffffff'));tw=lambda z:np.interp(z,[-4.5,-4.2,-3.2,-2.5,-2.05,-1.7,-1.4],[.98,1.0,.97,.96,.78,.50,.36]).astype(f32)*(1 if dad else .88)
    add(solid(('top',who),lambda p:smax(smax((np.sqrt(p[...,0]**2+(p[...,1]/.80)**2)-tw(p[...,2])-.03*ss(-4.0,-4.08,p[...,2]))*.88,-4.28-p[...,2],.14),p[...,2]+1.35,.2),(-1.25,-1.,-4.5),(1.25,1.,-1.2)),matte(wool))
    for m in(1,-1):
        x=m*.46*(1 if dad else .88);add(solid(('trous',who,m),lambda p,x=x:rod(p,(x,0,-4.1),(x*1.05,0,-6.2),.40 if dad else .34,.36 if dad else .30),(x-.6,-.6,-6.7),(x+.6,.6,-3.6)),matte(leg_));add(solid(('gsh',who,m),lambda p,x=x:smax(ell(p,(x*1.12,-.22,-6.50),(.46,.72,.38)),-6.74-p[...,2],.06),(x*1.12-.6,-1.1,-6.9),(x*1.12+.6,.65,-6.0),.028),matte(shoe_))
    s0=1 if dad else -1;P=[(s0*.62,0,-2.25),(s0*1.15,-.05,-2.55),(s0*1.55,-.15,-2.85),(s0*1.62,-.2,-3.02)];H=(s0*1.72,-.24,-3.22);arm((who,'in'),P,.27,wool);hand((who,'in'),fist(H,(.32,.29,.30)),H)
    P=[(-s0*.62,0,-2.25),(-s0*1.05,0,-2.7),(-s0*1.30,-.1,-3.4),(-s0*1.32,-.15,-3.72)];H=(-s0*1.34,-.18,-4.0);arm((who,'out'),P,.27,wool);hand((who,'out'),fist(H,(.31,.29,.31)),H)
    if dad:
        X=-1.62;def_=lambda p:np.maximum(np.maximum(np.abs(p[...,0]-X)-.62,np.abs(p[...,1]+.1)-.32),np.abs(p[...,2]+5.55)-.95);rb=lambda p:(lambda q:np.sqrt((np.maximum(q,0)**2).sum(-1))+np.minimum(q.max(-1),0)-.18)(np.stack([np.abs(p[...,0]-X)-.52,np.abs(p[...,1]+.1)-.22,np.abs(p[...,2]+5.55)-.80],-1))+.02*sum(np.exp(-((p[...,0]-X-k)/.035)**2) for k in(-.3,0,.3))
        add(solid('case',rb,(X-.9,-.7,-6.7),(X+.9,.5,-4.4),.03),matte('#f78f9c'));gr=matte('#c9ced6')
        for dx in(-.26,.26):add(solid(('pole',dx),lambda p,dx=dx:rod(p,(X+dx,-.1,-4.6),(X+dx+(.06 if dx<0 else 0),-.1,-4.05),.045),(X+dx-.2,-.3,-4.8),(X+dx+.2,.1,-3.9),.02),gr);add(solid(('wheel',dx),lambda p,dx=dx:ell(p,(X+dx*1.5,-.1,-6.62),(.13,.10,.13)),(X+dx*1.5-.2,-.3,-6.8),(X+dx*1.5+.2,.1,-6.4),.018),matte('#5a5560'))
        add(solid('grip',lambda p:rod(p,(X-.24,-.1,-4.04),(X+.28,-.1,-4.04),.07),(X-.45,-.3,-4.2),(X+.5,.1,-3.85),.02),gr)
    else:
        br='#a9724a';add(solid('strap',limb([(-.52,-.52,-1.95),(-.1,-.98,-2.7),(.5,-.95,-3.5),(.98,-.55,-4.2)],.055),(-.8,-1.2,-4.5),(1.3,-.2,-1.7),.018),matte(br));add(solid('bag',lambda p:(lambda q:np.sqrt((np.maximum(q,0)**2).sum(-1))+np.minimum(q.max(-1),0)-.14)(np.stack([np.abs(p[...,0]-1.12)-.30,np.abs(p[...,1]+.42)-.10,np.abs(p[...,2]+4.45)-.24],-1)),(.5,-.8,-5.0),(1.8,0,-3.9),.025),matte(br))
@job('fam')
def j():
    for n in('dad','mom'):shotof(n,lambda k,n=n:grown(n),(-2.7,2.7,-7.0,2.6))
@job('hands')
def j():
    def f(k):
        for m in(1,-1):q=palm((RSH[0]*m,RSH[1],RSH[2]),0,-m,72);hand(('rest',m),q,(RSH[0]*m,RSH[1],RSH[2]))
    shotof('ih',f,(-1.7,1.7,-3.5,-2.3))
@job('gown')
def j():
    b=(-2.1,2.1,-5.4,-1.4);shotof('gf',lambda k:(ghost(),torso('gown',part=k),[leg(m,C['white'],mk=None if k is None else 0.) for m in(1,-1)]),b,'ab');shotof('gs',lambda k:(ghost(YS),torso('gown',TS,part=k),arms('gown','fwd','LR',TS,mk=None if k is None else 0.)),(-2.2,2.9,-5.0,-1.4),'ab');shotof('gt',lambda k:(ghost(),torso('gown',part=k,w=1.24),[leg(m,C['white'],mk=None if k is None else 0.) for m in(1,-1)]),(-2.7,2.7,-5.4,-1.4),'ab');shotof('ic',lambda k:torso('gown',part=k),b,'ab');legs('w',C['white']);armset('g','gown')
@job('coat')
def j():
    b=(-1.75,1.75,-5.4,-1.4);shotof('cf',lambda k:(ghost(),torso('coat'),[leg(m,C['pink']) for m in(1,-1)]),b);armset('c','coat')
    col,r,_=sleeve('coat')
    def far(k):arm('hgL',HG,r,col);hand('hgL',palm(HGH,62,-1),HGH)
    def near(k):arm('hgR',[(-.60,-.10,-2.34),(-.34,-.70,-2.84),(.55,-1.10,-2.86),(1.15,-1.20,-2.64)],r,col);H=(1.45,-1.26,-2.54);hand('hgR',palm(H,66,1),H)
    shotof('chL',far,(-.2,3.0,-3.4,-1.5));shotof('chR',near,(-1.2,2.4,-3.4,-1.5))
@job('stage')
def j():
    """the dress on a wooden stand, twice as large, for the painting game: /tmp/o/pt_dress.png and pt_dressm.png (what may be painted)"""
    b=(-2.3,2.3,-5.56,-1.06);wood='#eebd82'
    def stand(mk=None):
        add(solid('snk',lambda p:smin(rod(p,(0,0,-1.95),(0,0,-1.74),.36,.34),ell(p,(0,0,-1.24),(.17,.17,.17)),.05),(-.5,-.5,-2.1),(.5,.5,-1.0),.022),matte(wood,mask=mk),None,None)
        add(solid('spo',lambda p:rod(p,(0,0,-4.4),(0,0,-5.2),.12),(-.3,-.3,-5.4),(.3,.3,-4.2),.022),matte(wood,mask=mk),None,None)
        add(solid('sba',lambda p:ell(p,(0,0,-5.22),(1.05,1.0,.17)),(-1.2,-1.2,-5.5),(1.2,1.2,-4.95),.026),matte(wood,mask=mk),None,None)
    begin();stand();torso('gown');a=shoot(b,spp=26,scale=2.);cloth=0
    for k in'ab':begin();stand(0.);torso('gown',part=k);q=shoot(b,mask=True,scale=2.);cloth=cloth+np.clip(q[...,0],0,1)*(q[...,3]>.02)
    c=np.clip(cloth,0,1)[...,None];l=(a[...,:3]@np.array([.3,.59,.11],f32))[...,None];k=np.percentile(l[c>.9],90);g=np.clip((l/k)**1.15,0,1)*np.array([1.,.985,.99],f32);p=np.dstack([tone(a)[...,:3]*(1-c)+g*c,a[...,3]]);os.makedirs('/tmp/o',exist_ok=True);u8=lambda q:(np.clip(q,0,1)*255+.5).astype(np.uint8)
    e=p[...,3]>.003;Image.fromarray(u8(p)).save('/tmp/o/pt_dress.png');Image.fromarray(u8(np.dstack([np.ones(p.shape[:2]+(3,),f32),c[...,0]*p[...,3]]))).save('/tmp/o/pt_dressm.png')
    J=os.path.dirname(os.path.abspath(__file__))+'/sets/dio.json';d=json.load(open(J));w,up,dn=(b[1]-b[0])*PX/100,(b[3]-FL)*PX/100,-(b[2]-FL)*PX/100;d['pt_dress']=d['pt_dressm']=[round(w,3),round(up,3),round(dn,3)];json.dump(d,open(J,'w'));print('stage',d['pt_dress'],p.shape)
if __name__=='__main__':
    t=time.time();F=os.path.dirname(os.path.abspath(__file__));J=F+'/zoey.json';old=json.load(open(J)) if os.path.exists(J) else {'img':{},'pos':{}}
    for n in sys.argv[1:] or JOBS:JOBS[n]()
    old['img'].update(OUT);old['pos'].update(POS);json.dump(old,open(J,'w'));open(F+'/../game/zoey.js','w').write('/* 小羽：頭、辮子、身體、手、腳分開的公仔圖，由 art3d/zoey.py 算出來 */\nwindow.ZART='+json.dumps(old['img'])+';\nwindow.ZPOS='+json.dumps(old['pos'])+';\n');print(len(old['img']),'pictures',sum(map(len,old['img'].values()))//1024,'KB',round(time.time()-t,1),'s')
