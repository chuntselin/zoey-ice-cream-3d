# puts mid over far over a sky for a quick look: sheet.py dir out.jpg names... 
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import sys,json
from PIL import Image,ImageDraw
d,out,names=sys.argv[1],sys.argv[2],sys.argv[3:];META=json.load(open(HERE+'/meta.json'));PAL=json.load(open(HERE+'/pal.json'));T=[];cols=2;Wd=900
for k in names:
    try:m=Image.open(f'{d}/{k}_mid.png').convert('RGBA');f=Image.open(f'{d}/{k}_far.png').convert('RGBA')
    except Exception as e:print('no',k);continue
    px=m.width/1680;W=int(1680*px);H=int(720*px);gy=int(540*px);c=[tuple(int((x if len(x)==7 else '#'+x[1]*2+x[2]*2+x[3]*2)[i:i+2],16) for i in(1,3,5)) for x in (PAL.get(k) or ['#8fd0ee','#cdebea','#fff1cc'])];S=Image.new('RGB',(W,H))
    for y in range(H):t=min(1,y/gy)*2;a,b=(c[0],c[1]) if t<1 else (c[1],c[2]);t%=1.0001;S.paste(tuple(int(a[j]+(b[j]-a[j])*(t if t<=1 else 1)) for j in range(3)),(0,y,W,y+1))
    hz=((META.get(k,{}).get('by',2.6))+.9)*.2419*200;fs=.72;f=f.resize((int(W*fs),int(f.height*fs*(W/f.width))));y=int(gy-(hz-16)*px-620*px*fs)
    for x in(0,f.width):S.paste(f,(x,y),f)
    S.paste(m,(0,gy-int(600*px)),m);ImageDraw.Draw(S).text((6,4),k,fill='black');T.append(S.resize((Wd,int(H*Wd/W)),Image.LANCZOS))
h=T[0].height;O=Image.new('RGB',(Wd*cols,h*(-(-len(T)//cols))),'white')
for i,t in enumerate(T):O.paste(t,(i%cols*Wd,i//cols*h))
O.save(out,quality=88);print(O.size)
