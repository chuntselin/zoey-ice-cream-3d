# contact sheet of toys on a sky colour: tsheet.py dir out.jpg cols cell name,name
import sys
from PIL import Image,ImageDraw
d,o,c,z,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5].split(',')
R=-(-len(N)//c);S=Image.new('RGB',(c*z,R*z),(150,205,235));D=ImageDraw.Draw(S)
for i,k in enumerate(N):
    try:im=Image.open(f'{d}/{k}.png').convert('RGBA')
    except Exception:continue
    r=min(z/im.width,z/im.height)*.97;im=im.resize((max(1,int(im.width*r)),max(1,int(im.height*r))),Image.LANCZOS);x=i%c*z+(z-im.width)//2;y=i//c*z+(z-im.height)//2;S.paste(im,(x,y),im);D.text((i%c*z+4,i//c*z+2),k,fill=(20,30,60))
S.save(o,quality=90)
