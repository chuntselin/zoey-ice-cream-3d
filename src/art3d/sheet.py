# sheet.py out.jpg name...: the parts laid out to look at; "a+b+c" puts parts on top of one another at their places
import json,sys,io,base64,os
from PIL import Image
J=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/zoey.json'));I=lambda k:Image.open(io.BytesIO(base64.b64decode(J['img'][k].split(',')[1]))).convert('RGBA')
L=[]
for n in sys.argv[2:] or J['img']:
    P=n.split('+');S=Image.new('RGBA',(1150,960),(214,228,240,255))
    for k in P:i=I(k);S.alpha_composite(i,(J['pos'].get(k,[0,0])[0]+330,max(0,J['pos'].get(k,[0,0])[1]+18)))
    L.append(S.convert('RGB'))
c=5;k=.36;w,h=int(1150*k),int(960*k);S=Image.new('RGB',(w*c,h*(-(-len(L)//c))));[S.paste(x.resize((w,h),Image.LANCZOS),(i%c*w,i//c*h)) for i,x in enumerate(L)];S.save(sys.argv[1],quality=88);print(S.size)
