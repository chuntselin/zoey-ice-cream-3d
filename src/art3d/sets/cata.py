from props import *
from strip import ortho,sun
reset();link('fl',mesh([(-20,-9,0),(20,-9,0),(20,9,0),(-20,9,0)],[(0,1,2,3)]),m('#e9dccb'),smooth=False)
R1=[lambda x,y:tree(x,y,1.7,fruit='#ff7a6a'),lambda x,y:pine(x,y,1.7),lambda x,y:pine(x,y,1.6,'#8fb8a6','#ffffff'),lambda x,y:palm(x,y),lambda x,y:acacia(x,y),lambda x,y:cypress(x,y),lambda x,y:cactus(x,y),lambda x,y:[bamboo(x+k*.13,y,2.2,seed=k) for k in range(3)],lambda x,y:baobab(x,y,1.9),lambda x,y:bush(x,y,fl=['#ff8fab','#ffffff']),lambda x,y:flowers(x-.3,x+.3,y-.2,y+.2,9,['#ff9fbc','#ffd34d','#ffffff']),lambda x,y:mush(x,y,.4)]
R2=[lambda x,y:peak(x,y,1.5,1.5,'#9fb0d0','#ffffff'),lambda x,y:mesa(x,y,1.3,1.1,'#d98a5e','#e6a274'),lambda x,y:dune(x,y,1.5,.6,'#f0cf8a'),lambda x,y:bark(x,y,1.),lambda x,y:house(x,y,chim=True),lambda x,y:house(x,y,1.,1.3,.8,'#fff3e2','dome',('#7fb0e0','#ffffff'),.5,arch=True),lambda x,y:house(x,y,1.1,.8,.8,'#ffe6c4','thatch',('#e0b46a','#d3a357'),.6),lambda x,y:pagoda(x,y,1.1,3),lambda x,y:torii(x,y),lambda x,y:igloo(x,y),lambda x,y:snowman(x,y),lambda x,y:tent(x,y)]
R3=[lambda x,y:fire(x,y),lambda x,y:hotair(x,y,1.1),lambda x,y:ferris(x,y,.65),lambda x,y:pyramid(x,y,1.3,.95,'#efcf8f','#e6c07c'),lambda x,y:[pillar(x+k*.3,y,1.2) for k in(-1,0,1)],lambda x,y:onion(x,y,0,.35,.8,'#7fc4c9'),lambda x,y:lamp(x,y),lambda x,y:bench(x,y),lambda x,y:[barrel(x-.2,y),pot(x+.2,y,1.,c2='#fff3df')],lambda x,y:fence(x-.45,x+.45,y),lambda x,y:arch(x,y,.6,.6,.2,'#f2d2ac'),lambda x,y:balloons(x,y,1.,['#ff8f8a','#ffd166','#8fd0b4','#9fb4f0'])]
for r,y in((R1,-.2),(R2,3.2),(R3,-3.8)):
    for i,f in enumerate(r):f(.8+i*1.55,y)
sky(((-1,'#e8dccf'),(0,'#fff3e6'),(1,'#dfeefa')),.9);sun((.50,.62,-.72),2.3,'#fff0d8',16);ortho(-.1,19*UM_ if 0 else 3800,1000,1150,math.radians(24),0)
render('/tmp/cata.png',1710,968,10,view='Standard',look='None',ex=0.)
