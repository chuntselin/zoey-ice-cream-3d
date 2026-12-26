# makes a finished picture larger and crisper (the small Real-ESRGAN network, BSD-3, on the CPU). about 15 s for a million pixels.
# needs: pip install ncnn ; the two model files realesr-animevideov3-x2.param/.bin come out of the wheel of realesrgan-ncnn-py (pip download --no-deps --python-version 3.12 --only-binary=:all: --platform manylinux1_x86_64 realesrgan-ncnn-py) and lie next to this file or where SRMODEL says
import os,numpy as np,cv2
HERE=os.path.dirname(os.path.abspath(__file__));M=os.environ.get('SRMODEL',HERE+'/realesr-animevideov3-x2');net=None
def x2(rgb,busy,T=336,P=12):
    global net
    import ncnn
    if net is None:net=ncnn.Net();net.opt.use_vulkan_compute=False;net.opt.num_threads=2;net.opt.use_fp16_arithmetic=False;assert net.load_param(M+'.param')==0 and net.load_model(M+'.bin')==0,'model files are missing: '+M
    H,W=rgb.shape[:2];pad=cv2.copyMakeBorder(rgb,P,P,P,P,cv2.BORDER_REFLECT_101);O=cv2.resize(rgb,(W*2,H*2),interpolation=cv2.INTER_CUBIC)
    for y in range(0,H,T):
        for x in range(0,W,T):
            h,w=min(T,H-y),min(T,W-x)
            if not busy[max(0,y-6):y+h+6,max(0,x-6):x+w+6].any():continue
            t=np.ascontiguousarray(pad[y:y+h+2*P,x:x+w+2*P]);m=ncnn.Mat.from_pixels(t,ncnn.Mat.PixelType.PIXEL_RGB,t.shape[1],t.shape[0]);m.substract_mean_normalize([],[1/255.]*3);ex=net.create_extractor();ex.input('data',m);_,o=ex.extract('output');o=np.array(o).transpose(1,2,0);O[y*2:(y+h)*2,x*2:(x+w)*2]=np.clip(o[P*2:(P+h)*2,P*2:(P+w)*2]*255+.5,0,255).astype(np.uint8)
    return O
def near(v,ok):
    """v where ok, elsewhere the value of the nearest place that is ok"""
    _,lab=cv2.distanceTransformWithLabels((~ok).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);ys,xs=np.nonzero(ok);L=np.zeros(lab.max()+1,int);L[lab[ys,xs]]=np.arange(len(ys));q=L[lab];return v[ys[q],xs[q]]
def x2c(rgb,busy,w2,h2):
    """enlarged by the network, but with exactly the old colours: whatever it shifts over wide areas is put back"""
    R=cv2.resize(x2(rgb,busy),(w2,h2),interpolation=cv2.INTER_AREA).astype(np.float32);d=cv2.resize(rgb,(w2,h2),interpolation=cv2.INTER_LINEAR).astype(np.float32)-R;q=max(1,w2//4),max(1,h2//4)
    return np.clip(R+cv2.resize(cv2.GaussianBlur(cv2.resize(d,q,interpolation=cv2.INTER_AREA),(0,0),3),(w2,h2),interpolation=cv2.INTER_LINEAR),0,255)
def up(im,k,loop=False):
    """im: uint8 rgba. loop: the left and right edge meet. the thing itself by the network, with a slightly steeper outline; its soft shadow on the floor is only enlarged. put together again as thing over shadow"""
    im=np.asarray(im)
    if loop:q=up(np.concatenate([im[:,-16:],im,im[:,:16]],1),k);c=round(16*k);return q[:,c:c+round(im.shape[1]*k)]
    a=im[...,3];H,W=a.shape;w2,h2=round(W*k),round(H*k);rgb=np.ascontiguousarray(im[...,:3]);solid=(a>150)&((rgb.max(2)>=40)|(a>=250))      # black and not quite opaque is a deep shadow
    if a.min()>=250:return np.dstack([(x2c(rgb,a>3,w2,h2)+.5).astype(np.uint8),np.full((h2,w2),255,np.uint8)])
    R=x2c(near(rgb,solid).astype(np.uint8),cv2.dilate(solid.astype(np.uint8),np.ones((5,5),np.uint8))>0,w2,h2)
    free=cv2.dilate(solid.astype(np.uint8),np.ones((5,5),np.uint8))==0;s0=np.where(free,a,near(a,free)).astype(np.float32)/255 if free.any() else np.zeros((H,W),np.float32);sh=np.median(rgb[free&(a>12)],0) if (free&(a>12)).sum()>50 else np.zeros(3)
    c0=np.clip((a/255.-s0)/np.maximum(1-s0,.05),0,1).astype(np.float32);C=cv2.resize(cv2.GaussianBlur(c0,(0,0),.55),(w2,h2),interpolation=cv2.INTER_CUBIC);C=np.clip((C-.5)*1.75+.5,0,1);S=np.clip(cv2.resize(cv2.GaussianBlur(s0,(0,0),.8),(w2,h2),interpolation=cv2.INTER_CUBIC),0,1)*(1-C);A=C+S
    return np.dstack([np.clip((R*C[...,None]+sh[None,None]*S[...,None])/np.maximum(A,1e-3)[...,None]+.5,0,255).astype(np.uint8),(A*255+.5).astype(np.uint8)])
def crease(im):
    """the ink-like dark line where the path meets the grass becomes a soft shadow. only looks at the narrow band where that edge lies (0.655-0.72 of the height of a middle layer)"""
    im=np.array(im);H=im.shape[0];y0,y1=int(H*.655),int(H*.72);b=im[y0:y1,:,:3];n=max(9,round(H*.013))|1;C=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((n,1),np.uint8)).astype(np.float32);C=cv2.GaussianBlur(C,(0,0),1.5);d=(C-b).min(2);w=np.clip((d-10)/30,0,1)[...,None]*np.clip(np.minimum(np.arange(y1-y0),np.arange(y1-y0)[::-1])/6,0,1)[:,None,None]
    im[y0:y1,:,:3]=np.clip(b+np.maximum(C*.80-b,0)*w+.5,0,255).astype(np.uint8);return im
