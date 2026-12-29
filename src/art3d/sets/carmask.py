# what of the car may be painted: its white body.  python3 carmask.py /tmp/o   (after dio.py pt_car)
import sys,json,os
import numpy as np
from PIL import Image,ImageFilter
o=sys.argv[1];A=np.asarray(Image.open(o+'/pt_car.png').convert('RGBA')).astype(float);mx=A[...,:3].max(-1);mn=A[...,:3].min(-1);sat=(mx-mn)/np.maximum(mx,1);m=np.clip((.33-sat)/.06,0,1)*A[...,3]
im=Image.fromarray(m.astype('uint8')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1.));P=np.zeros(A.shape,'uint8')+255;P[...,3]=np.minimum(np.asarray(im),A[...,3]);Image.fromarray(P).save(o+'/pt_carm.png')
J=os.path.dirname(os.path.abspath(__file__))+'/dio.json';d=json.load(open(J));d['pt_carm']=d['pt_car'];json.dump(d,open(J,'w'))
