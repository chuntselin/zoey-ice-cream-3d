# small workshop for matte toy figures: smooth solids in Blender (pip install bpy), one light, straight camera, cut out and packed as webp
# one unit = 100 px of the first sketch. x right, y away from the viewer, z up; the floor is z = FL
import bpy,math,io,base64,time,os,sys
import numpy as np,cv2
from skimage import measure
from PIL import Image
FL=-5.28;PX=121.                    # picture px per unit; the game draws a figure of 925 px at .285
S=.144;f32=np.float32
def hx(h,a=1.):c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return(*[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c],a)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k):return -smin(-a,-b,k)
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def ell(p,c,r):q=p-np.asarray(c,f32);r=np.asarray(r,f32);a=np.sqrt(((q/r)**2).sum(-1));b=np.sqrt(((q/(r*r))**2).sum(-1));return a*(a-1)/np.maximum(b,1e-6)
def rod(p,a,b,ra,rb=None):a,b=np.asarray(a,f32),np.asarray(b,f32);d=b-a;t=np.clip(((p-a)@d)/max(float(d@d),1e-9),0,1);rb=ra if rb is None else rb;return np.sqrt(((p-a-t[...,None]*d)**2).sum(-1))-(ra+(rb-ra)*t)
def bez(P,n=10):P=[np.array(q,float) for q in P];return [tuple((1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]) for t in np.linspace(0,1,n)]
def limb(P,r,r2=None):
    Q=bez(P);r2=r if r2 is None else r2;n=len(Q)-1
    def f(p):
        d=None
        for i in range(n):e=rod(p,Q[i],Q[i+1],r+(r2-r)*i/n,r+(r2-r)*(i+1)/n);d=e if d is None else np.minimum(d,e)
        return d
    return f
def rot(axis,deg):a=math.radians(deg);c,s=math.cos(a),math.sin(a);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[axis],f32)
CACHE={}
def solid(key,fn,lo,hi,h=.035):
    """the surface of a shape given as a distance; remembered by its key"""
    if key in CACHE:return CACHE[key]
    ax=[np.arange(a,b+h,h,dtype=f32) for a,b in zip(lo,hi)];o=np.empty([len(a) for a in ax],f32)
    for i in range(0,len(ax[0]),24):o[i:i+24]=fn(np.stack(np.meshgrid(ax[0][i:i+24],ax[1],ax[2],indexing='ij'),-1))
    v,f,_,_=measure.marching_cubes(o,0.,spacing=(h,)*3);v=(v+np.asarray(lo)).astype(f32);CACHE[key]=(v,f.astype(np.int32));return CACHE[key]
MATS={}
def matte(col,tex=None,mask=None,gloss=False):
    """mask: None for the picture itself, else 0 or 1 for the cut-out passes"""
    k=(col,tex,mask,gloss)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new(col);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF']
    if mask is not None:
        n.nodes.clear();e=n.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(mask,mask,mask,1);o=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(e.outputs[0],o.inputs[0]);MATS[k]=m;return m
    I=b.inputs;I['Base Color'].default_value=hx(col);I['Roughness'].default_value=.30 if gloss else .72;I['Coat Weight'].default_value=.3 if gloss else 0;I['Sheen Weight'].default_value=0 if gloss else .25;I['Subsurface Weight'].default_value=.10;I['Subsurface Radius'].default_value=(1.,.5,.35);I['Subsurface Scale'].default_value=.012
    if tex:
        t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(tex,check_existing=False);t.extension='CLIP';u=n.nodes.new('ShaderNodeUVMap');u.uv_map='uv';n.links.new(u.outputs[0],t.inputs[0]);x=n.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=hx(col);n.links.new(t.outputs[0],x.inputs[7]);n.links.new(t.outputs[1],x.inputs[0]);n.links.new(x.outputs[2],I['Base Color'])
    MATS[k]=m;return m
def add(mesh,m,uv=None,xf=None,see=True):
    """xf: 3x3 turn and a shift, in units"""
    v,f=mesh;v=np.asarray(v,f32);w=v if xf is None else v@np.asarray(xf[0],f32).T+np.asarray(xf[1],f32);f=np.asarray(f);me=bpy.data.meshes.new('m');me.vertices.add(len(w));me.vertices.foreach_set('co',((w-np.array([0,0,FL],f32))*S).astype(f32).ravel());c=f.shape[1];F=f[:,::-1];me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,c,dtype=np.int32));me.update();me.validate()
    if uv is not None:me.uv_layers.new(name='uv').data.foreach_set('uv',np.asarray(uv,f32)[F.ravel()].ravel())
    o=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(o);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o.visible_camera=see;return o
def begin():bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear()
def _lamp(loc,to,size,power,col,gl=True):
    from mathutils import Vector
    l=bpy.data.lights.new('a','AREA');l.energy=power;l.color=hx(col)[:3];l.size=size;o=bpy.data.objects.new('a',l);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_glossy=gl
def shoot(box,spp=16,mask=False,scale=1.):
    """box: x0,x1,z0,z1 in units. returns rgba, straight alpha, 0..1"""
    s=bpy.context.scene;x0,x1,z0,z1=box;w,h=int(round((x1-x0)*PX*scale)),int(round((z1-z0)*PX*scale));wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;n=wd.node_tree;bg=n.nodes['Background']
    if mask:bg.inputs[1].default_value=0
    else:
        t=n.nodes.new('ShaderNodeTexCoord');sp=n.nodes.new('ShaderNodeSeparateXYZ');mr=n.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1;mr.inputs[2].default_value=1;r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=hx('#fff0e4');r.color_ramp.elements[1].color=hx('#ffffff');n.links.new(t.outputs['Generated'],sp.inputs[0]);n.links.new(sp.outputs['Z'],mr.inputs[0]);n.links.new(mr.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.70
        _lamp((-2.0,-3.0,2.8),(0,0,.6),2.4,120,'#fff6ea');_lamp((2.6,-1.6,1.4),(0,0,.6),2.0,24,'#ffe9f0',False);_lamp((1.4,2.2,2.2),(0,0,.8),1.2,55,'#fff0e0')
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(x1-x0,z1-z0)*S;o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=((x0+x1)/2*S,-6,((z0+z1)/2-FL)*S);o.rotation_euler=(math.pi/2,0,0);s.camera=o
    s.render.engine='CYCLES';y=s.cycles;y.device='CPU';y.samples=1 if mask else spp;y.use_adaptive_sampling=not mask;y.adaptive_threshold=.03;y.use_denoising=not mask
    if not mask:y.denoiser='OPENIMAGEDENOISE'
    y.max_bounces=4;y.diffuse_bounces=3;y.glossy_bounces=2;y.transparent_max_bounces=6;y.sample_clamp_indirect=4;y.filter_width=1.5;R=s.render;R.resolution_x,R.resolution_y,R.resolution_percentage=w,h,100;R.film_transparent=True;R.image_settings.file_format='PNG';R.image_settings.color_mode='RGBA';R.image_settings.color_depth='16';s.view_settings.view_transform='Raw' if mask else 'Standard';s.view_settings.look='None';R.filepath='/tmp/toy_%d.png'%os.getpid()
    if mask:y.samples=16
    bpy.ops.render.render(write_still=True);a=cv2.imread(R.filepath,-1).astype(f32)/65535;return a[...,[2,1,0,3]]
def tone(a,sat=1.06,gam=.94):q=np.clip(a[...,:3],0,1)**gam;m=q@np.array([.299,.587,.114],f32);return np.dstack([np.clip(m[...,None]+(q-m[...,None])*sat,0,1),a[...,3]])
def trim(a,box,pad=2):
    """cut to what is there; returns the picture and its left and top edge in game px (feet at 250,925)"""
    ys,xs=np.where(a[...,3]>.01);h,w=a.shape[:2];x0,x1,y0,y1=max(xs.min()-pad,0),min(xs.max()+pad+1,w),max(ys.min()-pad,0),min(ys.max()+pad+1,h);return a[y0:y1,x0:x1],(x0,x1,y0,y1),[int(round(250+box[0]*PX+x0)),int(round(925-(box[3]-FL)*PX+y0))]
def webp(a,q=88):
    a=a.copy();e=a[...,3]>.003;rgb=(np.clip(a[...,:3],0,1)*255+.5).astype(np.uint8);k=(e*255).astype(np.uint8)
    for _ in range(3):b=cv2.blur(rgb.astype(f32)*(k[...,None]>0),(3,3));c=cv2.blur((k>0).astype(f32),(3,3));t=(k==0)&(c>0);rgb[t]=np.clip(b[t]/c[t][:,None],0,255);k[t]=255
    o=io.BytesIO();Image.fromarray(np.dstack([rgb,(np.clip(a[...,3],0,1)*255+.5).astype(np.uint8)])).save(o,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
