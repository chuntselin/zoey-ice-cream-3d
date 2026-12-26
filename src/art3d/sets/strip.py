# one loop of a street, seen straight from the front by a camera without perspective, so that it can scroll for ever. python3 strip.py market out.png pxPerUnit samples [quick]
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from kit import *
import market as M,numpy as np
UM=200.                      # game units in a metre
PITCH=math.radians(14)
def ortho(x0,w,up,down,pitch=PITCH,feet=-.9):
    """the point (x, feet, 0) lies on the ground line; up and down in game units"""
    c=bpy.data.cameras.new('c');c.type='ORTHO';o=link('c',c);h=up+down;W=w/UM;H=h/UM;c.ortho_scale=max(W,H);d=Vector((0,math.cos(pitch),-math.sin(pitch)));u=Vector((0,math.sin(pitch),math.cos(pitch)));p=Vector((x0+W/2,feet,0))+u*((up-down)/2/UM);o.location=p-d*14;o.rotation_euler=(math.pi/2-pitch,0,0);c.clip_end=60;bpy.context.scene.camera=o;return o
def sun(d,power,col,ang=12):
    l=bpy.data.lights.new('s','SUN');l.energy=power;l.color=hx(col)[:3];l.angle=math.radians(ang);o=link('s',l);o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();return o
def paving(cols=('#f7dccb','#f0cdbb','#f9e4d4'),mortar='#deb3a4',size=(.92,.46),depth=9.):
    """staggered slabs, real relief"""
    m=bpy.data.materials.new('pave');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.62;t=n.nodes.new('ShaderNodeTexCoord');k=n.nodes.new('ShaderNodeTexBrick');k.offset=.5;k.inputs['Scale'].default_value=1.;k.inputs['Mortar Size'].default_value=.011;k.inputs['Mortar Smooth'].default_value=.35;k.inputs['Brick Width'].default_value=size[0];k.inputs['Row Height'].default_value=size[1];k.inputs['Color1'].default_value=hx(cols[0]);k.inputs['Color2'].default_value=hx(cols[1]);k.inputs['Mortar'].default_value=hx(mortar);k.inputs['Bias'].default_value=-.2
    n.links.new(t.outputs['Object'],k.inputs['Vector']);n.links.new(k.outputs['Color'],b.inputs['Base Color']);q=n.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=.55;q.inputs['Distance'].default_value=.02;q.invert=True;n.links.new(k.outputs['Fac'],q.inputs['Height']);n.links.new(q.outputs[0],b.inputs['Normal'])
    o=link('floor',mesh([(-40,-depth,0),(40,-depth,0),(40,3.2,0),(-40,3.2,0)],[(0,1,2,3)]),m,smooth=False);return o
def plant(x,y,k,R):
    lathe((x,y,0),[(.10*k,0),(.13*k,.18*k),(.145*k,.19*k),(.145*k,.22*k)],mat('#e07a5f',.6),n=36,sub=0)
    for i in range(16):a=i*2.4;t=.35+.65*R.random();ball((x+.09*k*math.cos(a)*t,y+.09*k*math.sin(a)*t,(.30+.16*R.random())*k),.085*k,mat(R.choice(['#5fae5d','#7cc36a','#4f9c5a']),.55,.15),(.55,.25,1.25),(R.uniform(-.7,.7),R.uniform(-.7,.7),a),18)
    for i in range(5):a=i*1.3;ball((x+.10*k*math.cos(a),y+.10*k*math.sin(a),.47*k),.026*k,mat(R.choice(['#ff8fab','#ffd166','#ffffff']),.5,.2),n=14)
def market_mid(P):
    S=[(0,['#4bb3a6','#fff3e0'],'珍珠奶茶','boba','#f4c56b','#a8482f',('#c99663','cat')),(1,['#ff9a4d','#fff3e0'],'糖葫蘆','candy','#e98a96','#d0303a',('#f2ddc0','bear')),(2,['#ee5f58','#fff3e0'],'芒果冰','fruit','#8fc9d9','#e07a10',('#8d6b58','bear')),(3,['#7d6bd0','#fff3e0'],'小籠包','bao','#f3b0a0','#5a47b0',('#e8b06a','cat'))]
    R=random.Random(4)
    for q in(-1,0,1):
        M.R=random.Random(4)
        for i,cols,label,kind,body,ink,an in S:
            x=q*P+(i+.5)*P/4
            if x<-1.8 or x>P+1.8:continue
            M.stall((x,.35+(i%2)*.22,0),0,1.72,cols,label,kind,body,ink=ink,animal=an)
        for i in range(4):
            x=q*P+i*P/4
            if -1<x<P+1:plant(x+.04,-.05,.95+.15*(i%2),random.Random(i))
        for a,b,y,z,sag,n,r in((0,P/2,-.55,2.42,.16,5,.088),(P/2,P,-.55,2.42,.16,5,.088),(P/4,P*3/4,.9,2.78,.18,6,.082),(-P/4,P/4,.9,2.78,.18,6,.082)):
            pts=cat((q*P+a,y,z),(q*P+b,y,z),sag,n*2);tube(pts,.0045,mat('#6b3f3a'));C=[('#f0503f','#ff5a35'),('#ffc04a','#ff9a30'),('#ff8f8a','#ff7a6a')]
            for i in range(n):v=pts[i*2+1];c=C[(i+int(a*3))%3];lantern((v[0],v[1],v[2]-.05-r*.86),r*1.25,c[0],c[1],.85)
        for a,y,z in((0,-.35,2.30),(P/2,.5,2.62)):
            for v in cat((q*P+a,y,z),(q*P+a+P/2,y,z),.24,26)+cat((q*P+a+P/2,y,z),(q*P+a+P,y,z),.24,26):ball(tuple(v),.013,mat('#fff2c4',.4,emit='#ffe39a',power=12.),n=8)
def light_dusk():
    sky(((-1,'#e0a8a0'),(-.06,'#ffd9b8'),(.05,'#ffc9b8'),(.2,'#e6b4d8'),(.5,'#b7a6ea'),(1,'#a8a4ea')),.78);sun((.50,.62,-.72),2.1,'#ffe0bd',16);sun((-.6,.5,-.5),.30,'#c9baff',30)
def house2(x,w,h,col,roof,seed,y=0,lit='#ffe0a0'):
    r=random.Random(seed);box((x,y,h/2),(w,1.1,h),mat(col,.75),.09,5);nx,nz=max(2,int(w/.52)),max(2,int(h/.58));on=mat('#fff0c4',.5,emit=lit,power=1.5);off=mat('#a99ad6',.5)
    if roof=='gable':o=link('r',mesh([(x-w/2-.12,y-.62,h),(x+w/2+.12,y-.62,h),(x+w/2+.12,y+.62,h),(x-w/2-.12,y+.62,h),(x-w*.18,y,h+.62),(x+w*.18,y,h+.62)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(0,3,2,1)]),mat('#d98a92',.75),smooth=False);bev(o,.05,3)
    elif roof=='flat':box((x,y,h+.05),(w+.12,1.2,.12),mat('#fff1e6',.7),.04);box((x+w*.2,y,h+.3),(w*.24,.5,.42),mat(col,.75),.06)
    else:o=ball((x,y,h),w*.5,mat('#e8a0a8',.75),(1,.55,.62),n=40)
    for i in range(nx):
        for j in range(nz):
            z=h*(j+.55)/nz;X=x-w/2+w*(i+.5)/nx;box((X,y-.55,z),(.25,.05,.31),on if r.random()<.6 else off,.05,4);box((X,y-.57,z-.19),(.31,.09,.035),mat('#fff4ea',.7),.012)
def market_far(P):
    r=random.Random(7);C=['#e9b6c4','#c3b2ea','#f2c9ab','#b4bdf0','#e6a9bd','#cfb0e6'];x=0;i=0
    while x<P-.2:
        w=.95+r.random()*.75;h=1.5+r.random()*2.0;w=min(w,P-x)
        for q in(-P,0,P):house2(x+w/2+q,w-.10,h,C[i%6],['flat','gable','flat','dome'][i%4],i,(i%2)*1.0)
        x+=w;i+=1
    for q in(-P,0,P):
        k=.62;m=mat('#a9dcd8',.5,emit='#9fe6dc',power=.10);g=mat('#ffe9b4',.4,emit='#ffdc8a',power=1.2);c=P*.64+q;box((c,3.2,.55),(1.5*k,1.5*k,1.1),m,.05)
        for a in range(8):z=1.02+a*.33;o=lathe((c,3.2,z),[(.50*k,0),(.70*k,.29),(.70*k,.325)],m,n=4,rot=(0,0,math.pi/4),sub=0);o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons));bev(o,.03,2);box((c,3.2,z+.32),(1.02*k,1.02*k,.03),g,.01)
        box((c,3.2,3.78),(.46*k,.46*k,.24),m,.03);cyl((c,3.2,4.2),.03,.75,g,r2=.008,b=0)
SETS=dict(market=dict(P=8.4,Pf=9.0,far=market_far,mid=market_mid,light=light_dusk,floor=paving))
def far(k,out,px,spp):
    q=SETS[k];s=reset();q['far'](q['Pf']);q['light']();up,down=920,20;ortho(0,q['Pf']*UM*.8,up,down,math.radians(3),0);bpy.context.scene.camera.data.ortho_scale/=.8;w,h=int(q['Pf']*UM*.8*px),int((up+down)*px);render(out,w,h,spp,view='Standard',look='None',ex=q.get('ex',.1),film=True)
if __name__=='__main__' and sys.argv[1].startswith('far:'):far(sys.argv[1][4:],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]));sys.exit()
if __name__=='__main__':
    k,out,px,spp=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]);q=SETS[k];s=reset();s.render.film_transparent=True;q['floor']();q['mid'](q['P']);q['light']();up,down=600,300;ortho(0,q['P']*UM,up,down);print('objects',len(bpy.data.objects),flush=True)
    w,h=int(q['P']*UM*px),int((up+down)*px);render(out,w,h,spp,view='Standard',look='None',ex=q.get('ex',.0),film=True)
