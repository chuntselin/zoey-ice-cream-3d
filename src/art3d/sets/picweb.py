# png -> webp for the game, with a table of sizes. python3 picweb.py fromdir todir [names]   sets: name_mid.png/name_far.png -> sm_name.webp, sf_name.webp ; toys: name.png -> p_name.webp
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import sys,os,json,glob
FADE=('clinic','cartb')
# pictures that the iPad shows larger than they were rendered: enlarged with sharp.py, much cheaper than rendering them larger. every middle layer of a place by 1.5, the far one of the first island by 1.3
FARUP=('bamboo','tea','sea','night','venice')
UP=dict(homeL=1.3,homeP=1.3,valan=1.4,rug=1.4,stargold=1.4,stargrey=1.4,fr_mango=1.3,**{'r_'+k:1.35 for k in('recepL','recepP','examP','dentP','pharmP','wardP','ballP','hallP','boudP')},**{k:1.6 for k in('dlamp','b_exam','b_dent','b_ward','b_pharm','thwb','tsc0','tsc1','tsc2','tsc3','tsc4','sink','ttbg','board','tbpb','tneb','thwc','tprb','thwf','tplm','tste','tbrs','tcup','tbel','tbun','tbpc','tbpg')})
try:from sharp import up,crease
except Exception as e:up=None;print('without sharp.py:',e)
from PIL import Image
def soft(im):      # a shadow that runs into the edge of the picture fades out instead of ending in a straight line; solid things are left alone
    import numpy as np
    A=np.asarray(im).copy();a=A[...,3].astype(float);H,W=a.shape;w=np.clip((165-a)/40,0,1);R=np.ones((H,W))
    for ax,rev,N in((1,0,W),(1,1,W),(0,0,H),(0,1,H)):
        L=a.take(-1 if rev else 0,ax);L=L[L<150]
        if not len(L) or L.max()<8:continue
        e=max(6,int(N*(.10 if ax else .07)));r=np.clip(np.arange(N)/e,0,1);r=r*r*(3-2*r);r=r[::-1] if rev else r;R*=r[None,:] if ax else r[:,None]
    A[...,3]=(a*(1-w*(1-R))).astype('uint8');return Image.fromarray(A)
a,b=sys.argv[1:3];only=sys.argv[3].split(',') if len(sys.argv)>3 else None;os.makedirs(b,exist_ok=True);T=b+'/pics.json';d=json.load(open(T)) if os.path.exists(T) else dict(p={},s={});D=json.load(open(HERE+'/dio.json'));M=json.load(open(HERE+'/meta.json'));n=0
for f in sorted(glob.glob(a+'/*.png')):
    k=os.path.basename(f)[:-4];z=b+'/'+('s'+k[-3]+'_'+k[:-4] if k.endswith(('_mid','_far')) else 'p_'+k)+'.webp'
    if not only and os.path.exists(z) and os.path.getmtime(z)>os.path.getmtime(f):continue      # already done
    im=Image.open(f).convert('RGBA')
    if k.endswith('_mid') or k.endswith('_far'):
        q,w=k[:-4],k[-3:]
        if only and q not in only or q not in M:continue
        if up and(w=='mid' or q in FARUP):im=Image.fromarray(up(im,1.5 if w=='mid' else 1.3,True))
        if up and w=='mid':im=Image.fromarray(crease(im))
        im.save(f'{b}/s{w[0]}_{q}.webp',quality=78 if w=='mid' else 76,alpha_quality=88,method=6);d['s'][q]=[M[q]['by'],M[q].get('night',0)]
    else:
        if only and k not in only or k not in D:continue
        if k.startswith('st_') or k in FADE:
            import numpy as np;A=np.asarray(im).copy();H,W=A.shape[:2];e=max(4,int(W*.085));x=np.arange(W);r=np.clip(np.minimum(x,W-1-x)/e,0,1);r=r*r*(3-2*r);y=np.arange(H);q=np.clip((H-1-y)/max(3,int(H*.03)),0,1);A[...,3]=(A[...,3]*r[None]*q[:,None]).astype('uint8');im=Image.fromarray(A)
        else:im=soft(im)
        if up and k in UP:im=Image.fromarray(up(im,UP[k],k=='valan'))
        im.save(f'{b}/p_{k}.webp',quality=88,alpha_quality=90,method=6);d['p'][k]=D[k]
    n+=1
json.dump(d,open(T,'w'),separators=(',',':'));print(n,'pictures',round(sum(os.path.getsize(x) for x in glob.glob(b+'/*.webp'))/1e6,2),'MB')
