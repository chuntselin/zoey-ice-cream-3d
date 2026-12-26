# python3 run.py names|all outdir pxPerUnit samples [mid|far|both]
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import sys,os,json,time
from scenes3d import *
import glob
for f in sorted(glob.glob(HERE+'/more*.py')):exec(open(f).read())
names,out,px,spp=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]);what=sys.argv[5] if len(sys.argv)>5 else 'both';os.makedirs(out,exist_ok=True)
META=HERE+'/meta.json'
for k in (list(K) if names=='all' else names.split(',')):
    q=K[k];t=time.time()
    try:
        for w in('mid','far'):
            if what not in('both',w):continue
            s=reset();S.by=.0;q[w]();n=len(bpy.data.objects);(q.get('farlight') or q['light'] if w=='far' else q['light'])()
            up,down=(600,300) if w=='mid' else (620,20);ortho(0,P*UM,up,down,*((PITCH14,) if w=='mid' else (math.radians(3),0)));W,H=int(P*UM*px),int((up+down)*px);sys.stdout.flush()
            render(f'{out}/{k}_{w}.png',W,H,spp,view='Standard',look='None',ex=q.get('ex',0.),film=True)
            if w=='mid':
                d=json.load(open(META)) if os.path.exists(META) else {};d[k]=dict(by=round(S.by,2),night=q.get('night',0),n=n);json.dump(d,open(META,'w'))
        print('OK',k,round(time.time()-t,1),'s',flush=True)
    except Exception as e:
        import traceback;print('BAD',k,repr(e)[:300]);traceback.print_exc(limit=-3)
