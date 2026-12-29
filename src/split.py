# data/voice*.js (masters) -> game/v00.js (shared) + one voice file per island, so the game can start before all speech is downloaded
import re,json,glob,os
E=json.loads(open('data/voice.js').read().split('window.VOICE=')[1].rstrip().rstrip(';'));V=json.loads(open('data/voice-zh.js').read().split('window.VZH=')[1].rstrip().rstrip(';'))
s=open('game/index.html').read();L=re.findall(r"\{a:'(\w+)',\s*name:'([^']+)'(.*?)\]\]\}",s,re.S);N=(len(L)+4)//5;e={};z={}
for i,(a,n,b) in enumerate(L):
    e.setdefault(a,i//5+1);z[n+'！叮叮，搖鈴鐺！']=i//5+1
    for t in re.findall(r"(?:want|yum):'([^']+)'",b):z.setdefault(t,i//5+1)
core=open('base.html').read()+open('scenes.js').read()+open('map.js').read()+open('rounds.js').read()+open('road.js').read()+open('gather.js').read()
home=open('princess.js').read()+open('clinic.js').read()+open('clinic2.js').read()+open('castle.js').read()+open('code.js').read()+open('play.js').read()+open('travel.js').read()+open('sleep.js').read()+open('play2.js').read()+open('toss.js').read()+open('juice.js').read()+open('paint.js').read()+open('race.js').read()+open('tune.js').read()+open('block.js').read()
# princess, clinic, castle, park, crossing and bedroom speech goes in its own file (N+1), fetched right after the shared one
pack='\n'.join(open(x).read() for x in glob.glob('isl/*.js'))
for k in E:
    if k not in e and not re.search(rf"\b{k}\b",pack) and re.search(rf"'{k}'",home) and not re.search(rf"['\"]{k}['\"]",core):e[k]=N+1
for k in V:
    if k not in z and "'"+k+"'" in home and k not in core:z[k]=N+1
# outfit names travel with their island
for b,row in re.findall(r"^ (\d+):\[(\[.*\])\]",open('wear.js').read(),re.M):
    for i in re.findall(r"\['(\w+)','#",row):
        for x in 'dcw':e[x+'_'+i]=int(b)+1
for q,f in enumerate(sorted(glob.glob('isl/*.js'))[1:]):
    t=open(f).read()
    for k in E:
        if k not in e and re.search(rf"'{k}'",t) and not re.search(rf"\b{k}\b",core):e[k]=q+4
    for k in V:
        if k not in z and "'"+k+"'" in t:z[k]=q+4
# gathering on the first level of an island (gather2.js): its lines and words go with that island
_g=open('gather2.js').read();_t={}
for lv,k in re.findall(r"(\d+):'(\w+)'",_g[_g.index('Object.assign(GATH,{'):].split('})')[0]):
    m=re.search(rf"^GA\.{k}=.*?(?=^GA\.|\Z|^/\*)",_g,re.S|re.M)[0]
    for q in re.findall(r"'([^']+)'",m):_t.setdefault(q,[]).append(int(lv)//5+1)
for q,b in _t.items():
    if q in V and "'"+q+"'" not in core and q not in z:z[q]=b[0] if len(set(b))==1 else 0
    if q in E and q not in e and not re.search(rf"\b{q}\b",core):e[q]=b[0] if len(set(b))==1 else 0
# words the clinic shares with an island: every child visits the clinic, so do not wait for that island's file
for k in E:
    if e.get(k) not in(None,N+1) and re.search(rf"'{k}'",open('clinic2.js').read()):e[k]=N+1
# every animal's call (cry/mp3) goes where its name is
import base64
for f in glob.glob('cry/mp3/*.mp3'):
    k=os.path.basename(f)[:-4];E['c_'+k]='data:audio/mpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode();e['c_'+k]=e[k]
for f in glob.glob('game/v*.js'):os.remove(f)
for b in range(N+2):
    A={k:E[k] for k in sorted(E) if e.get(k,0)==b};B={k:V[k] for k in sorted(V) if z.get(k,0)==b}
    open(f'game/v{b:02d}.js','w').write('VADD('+json.dumps(A,indent=0)+','+json.dumps(B,indent=0,ensure_ascii=False)+f',{b});\n')
print('voice files',N+2,[os.path.getsize(f'game/v{b:02d}.js')//1024 for b in range(N+2)],'KB')
