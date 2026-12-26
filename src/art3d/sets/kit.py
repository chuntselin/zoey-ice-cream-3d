# building blocks for the game's 3D sets, in metres; the look is soft toy-like shapes with rounded edges
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import bpy,math,random,time,sys,os
from mathutils import Vector,Matrix
def hx(h,a=1.):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return(*[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c],a)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear();return bpy.context.scene
MATS={}
def mat(col,rough=.5,sss=.0,metal=0.,coat=0.,emit=None,power=0.,trans=0.,ior=1.45,bump=None,alpha=1.,sheen=0.):
    key=(col,rough,sss,metal,coat,emit,power,trans,bump,alpha,sheen)
    if key in MATS:return MATS[key]
    m=bpy.data.materials.new(str(len(MATS)));m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];I=b.inputs;I['Base Color'].default_value=hx(col);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['IOR'].default_value=ior
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.05,.025,.018);I['Subsurface Scale'].default_value=1.
    if coat:I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.12
    if emit:I['Emission Color'].default_value=hx(emit);I['Emission Strength'].default_value=power
    if trans:I['Transmission Weight'].default_value=trans
    if sheen:I['Sheen Weight'].default_value=sheen
    if alpha<1:I['Alpha'].default_value=alpha
    if bump:
        t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bump[0];t.inputs['Detail'].default_value=5;q=n.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump[1];q.inputs['Distance'].default_value=.01;c=n.nodes.new('ShaderNodeTexCoord');n.links.new(c.outputs['Object'],t.inputs['Vector']);n.links.new(t.outputs['Fac'],q.inputs['Height']);n.links.new(q.outputs['Normal'],I['Normal'])
    if power:m.cycles.emission_sampling='NONE' if power<30 else 'AUTO'
    MATS[key]=m;return m
def link(name,me,m=None,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1),parent=None,smooth=True):
    o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=sc
    if m is not None and hasattr(me,'materials'):
        me.materials.clear();me.materials.append(m)
    if smooth and hasattr(me,'polygons'):me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if parent:o.parent=parent
    return o
def mesh(v,f,name='m'):me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.update();return me
def bev(o,w=.02,s=3,ang=40):b=o.modifiers.new('b','BEVEL');b.width=w;b.segments=s;b.limit_method='ANGLE';b.angle_limit=math.radians(ang);b.harden_normals=False;return o
def box(c,s,m,r=.02,seg=4,rot=(0,0,0),parent=None):
    x,y,z=[k/2 for k in s];o=link('box',mesh([(a*x,b*y,d*z) for a in(-1,1) for b in(-1,1) for d in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]),m,c,rot,parent=parent);return bev(o,min(r,min(s)*.49),seg)
def cyl(c,r,h,m,r2=None,n=40,rot=(0,0,0),b=.008,parent=None,seg=3):
    r2=r if r2 is None else r2;v=[];f=[]
    for k,(R,z) in enumerate(((r,-h/2),(r2,h/2))):v+=[(R*math.cos(2*math.pi*i/n),R*math.sin(2*math.pi*i/n),z) for i in range(n)]
    f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))];o=link('cyl',mesh(v,f),m,c,rot,parent=parent)
    if b:bev(o,b,seg,50)
    return o
def ball(c,r,m,sc=(1,1,1),rot=(0,0,0),n=32,parent=None):
    v=[(0,0,r)];k=n//2
    for j in range(1,k):v+=[(r*math.sin(math.pi*j/k)*math.cos(2*math.pi*i/n),r*math.sin(math.pi*j/k)*math.sin(2*math.pi*i/n),r*math.cos(math.pi*j/k)) for i in range(n)]
    v.append((0,0,-r));f=[(0,1+i,1+(i+1)%n) for i in range(n)]
    for j in range(k-2):a=1+j*n;f+=[(a+i,a+n+i,a+n+(i+1)%n,a+(i+1)%n) for i in range(n)]
    a=1+(k-2)*n;f+=[(a+i,len(v)-1,a+(i+1)%n) for i in range(n)];return link('ball',mesh(v,f),m,c,rot,sc,parent)
def lathe(c,prof,m,n=48,rot=(0,0,0),sc=(1,1,1),parent=None,sub=1,wave=None):
    """prof: (radius, height) from bottom to top. wave(angle, t) scales the radius"""
    v=[];f=[];P=len(prof)
    for j,(r,z) in enumerate(prof):
        for i in range(n):a=2*math.pi*i/n;R=r*(wave(a,j/(P-1)) if wave else 1);v.append((R*math.cos(a),R*math.sin(a),z))
    for j in range(P-1):f+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
    if prof[0][0]>1e-4:f.append(tuple(range(n-1,-1,-1)))
    if prof[-1][0]>1e-4:f.append(tuple((P-1)*n+i for i in range(n)))
    o=link('lathe',mesh(v,f),m,c,rot,sc,parent)
    if sub:s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=sub
    return o
def tube(pts,r,m,parent=None,cyc=False,n=6):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=n;cu.use_fill_caps=True;s=cu.splines.new('NURBS' if len(pts)>3 else 'POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_cyclic_u=cyc
    if len(pts)>3:s.order_u=3;s.use_endpoint_u=not cyc;s.resolution_u=8
    return link('tube',cu,m,parent=parent)
FONT=None
def text(t,c,size,m,rot=(math.pi/2,0,0),d=.012,parent=None,bevel=.003):
    global FONT
    FONT=bpy.data.fonts.load(HERE+'/tc.otf') if FONT is None or FONT.name not in bpy.data.fonts else FONT;cu=bpy.data.curves.new('x','FONT');cu.body=t;cu.font=FONT;cu.size=size;cu.extrude=d;cu.bevel_depth=bevel;cu.align_x='CENTER';cu.align_y='CENTER';return link('text',cu,m,c,rot,parent=parent)
def awning(c,w,d,drop,cols,n=8,lip=.13,parent=None,rot=0.,thick=.012,sag=.03):
    """a striped cloth roof, high at the back, with a scalloped edge in front (towards -y)"""
    e=bpy.data.objects.new('aw',None);bpy.context.scene.collection.objects.link(e);e.location=c;e.rotation_euler=(0,0,rot)
    if parent:e.parent=parent
    st=w/n
    for i in range(n):
        x0=-w/2+i*st;v=[];f=[];U,V=8,7
        for j in range(V+1):
            t=j/V;y=d/2-d*t;z=-drop*t-sag*math.sin(math.pi*t)
            for k in range(U+1):s=k/U;v.append((x0+st*s,y,z+.012*math.sin(math.pi*s)))
        L=V+1;Q=8
        for j in range(1,Q+1):
            t=j/Q
            for k in range(U+1):
                s=k/U*2-1;low=lip*(.45+.55*math.sqrt(max(0,1-s*s)));v.append((x0+st*k/U,-d/2-.012*math.sin(t*2.2),-drop-low*t+.012*math.sin(math.pi*k/U)*(1-t)))
        R=V+1+Q
        for j in range(R-1):f+=[(j*(U+1)+k,j*(U+1)+k+1,(j+1)*(U+1)+k+1,(j+1)*(U+1)+k) for k in range(U)]
        o=link('st',mesh(v,f),mat(cols[i%len(cols)],.75,sheen=.3),parent=e);s=o.modifiers.new('s','SOLIDIFY');s.thickness=thick;s.offset=0;q=o.modifiers.new('q','SUBSURF');q.levels=q.render_levels=1
    return e
def lantern(c,r=.085,col='#e8392f',glow='#ff7a3c',power=2.6,parent=None,squash=.86):
    e=bpy.data.objects.new('lan',None);bpy.context.scene.collection.objects.link(e);e.location=c
    if parent:e.parent=parent
    prof=[(r*math.sin(math.pi*t)**.62*1.0+.0,-r*squash*math.cos(math.pi*t)) for t in[.12+.76*i/16 for i in range(17)]];o=lathe((0,0,0),prof,mat(col,.45,.3,emit=glow,power=power),n=60,parent=e,wave=lambda a,t:1+.030*abs(math.sin(a*7)))
    g=mat('#f0b83c',.35,metal=.5);zt=r*squash*math.cos(math.pi*.12);cyl((0,0,zt+.008),r*.44,.026,g,parent=e);cyl((0,0,-zt-.008),r*.44,.026,g,parent=e);tube([(0,0,zt),(0,0,zt+.05)],.0025,g,parent=e)
    for k in range(7):a=k*.9;tube([(math.cos(a)*r*.14,math.sin(a)*r*.14,-zt-.02),(math.cos(a)*r*.20,math.sin(a)*r*.20,-zt-.075)],.0035,mat('#f6c64a',.6),parent=e)
    return e
def cat(a,b,sag,n):
    a,b=Vector(a),Vector(b);return [a.lerp(b,i/n)+Vector((0,0,-sag*4*(i/n)*(1-i/n))) for i in range(n+1)]
def area(loc,to,size,power,col='#ffffff',size_y=None,shape='RECTANGLE'):
    l=bpy.data.lights.new('a','AREA');l.energy=power;l.color=hx(col)[:3];l.shape=shape;l.size=size;l.size_y=size_y or size;o=link('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def point(loc,power,col='#ffd9a0',r=.05):l=bpy.data.lights.new('p','POINT');l.energy=power;l.color=hx(col)[:3];l.shadow_soft_size=r;o=link('p',l);o.location=loc;return o
def camera(loc,to,lens,focus=None,fstop=2.8):
    c=bpy.data.cameras.new('c');c.lens=lens;o=link('c',c);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o
    if focus:c.dof.use_dof=True;c.dof.focus_distance=focus;c.dof.aperture_fstop=fstop
    return o
def sky(stops,power=1.,cam=None):
    """world colour by height: stops are (height -1..1, colour)"""
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;n=w.node_tree;bg=n.nodes['Background'];t=n.nodes.new('ShaderNodeTexCoord');s=n.nodes.new('ShaderNodeSeparateXYZ');r=n.nodes.new('ShaderNodeValToRGB');m=n.nodes.new('ShaderNodeMapRange');m.inputs[1].default_value=-1;m.inputs[2].default_value=1;n.links.new(t.outputs['Generated'],s.inputs[0]);n.links.new(s.outputs['Z'],m.inputs[0]);n.links.new(m.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=power;e=r.color_ramp.elements
    while len(e)>1:e.remove(e[-1])
    for i,(h,c) in enumerate(stops):
        q=e[0] if i==0 else e.new((h+1)/2);q.position=(h+1)/2;q.color=hx(c)
def render(path,w,h,spp=32,view='AgX',look='AgX - Medium High Contrast',ex=0.,film=False,bounces=5):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=bounces;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=6;c.transparent_max_bounces=8;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=4;c.sample_clamp_direct=0;s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.render.film_transparent=film;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if film else 'RGB';s.render.image_settings.color_depth='16';s.view_settings.view_transform=view
    try:s.view_settings.look=look
    except TypeError:s.view_settings.look='None'
    s.view_settings.exposure=ex;s.render.threads_mode='AUTO';s.render.filepath=path;t=time.time();bpy.ops.render.render(write_still=True);print('render',w,h,spp,round(time.time()-t,1),'s',flush=True)
