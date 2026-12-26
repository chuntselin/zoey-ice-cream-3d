# the round font (Huninn, SIL OFL): takes only the characters that the game writes on the screen and puts them into one small file.
# python3 mkfont.py folder-of-@fontsource/huninn/files    (after build.py)   ->  font/huninn.woff2
import sys,re,glob,os,tempfile
from fontTools.ttLib import TTFont
from fontTools import subset,merge
d=sys.argv[1];here=os.path.dirname(os.path.abspath(__file__));s=open(here+'/../chk.js').read();s=re.sub(r'/\*.*?\*/','',s,flags=re.S);s=re.sub(r"say\('[^']*'\)",'',s)
C=set(re.findall(r'[\u3000-\u9fff\uff00-\uffef]',s))|set(chr(i) for i in range(32,127))|set('・…～—！？，。：✓');have=set();T=[];tmp=tempfile.mkdtemp()
for f in sorted(glob.glob(d+'/huninn-*-400-normal*.woff2')):
    t=TTFont(f);m={c for c in C-have if ord(c) in t.getBestCmap()}
    if not m:continue
    have|=m;o=subset.Options();o.layout_features=[];o.name_IDs=[1,2];o.notdef_outline=True;o.hinting=False;q=subset.Subsetter(o);q.populate(unicodes=[ord(c) for c in m]);q.subset(t);t.flavor=None
    for k in('GSUB','GPOS','GDEF','vhea','vmtx','DSIG','BASE'):
        if k in t:del t[k]
    p=f'{tmp}/{len(T)}.ttf';t.save(p);T.append(p)
m=merge.Merger();f=m.merge(T);f.flavor='woff2';f.save(here+'/huninn.woff2');print(len(have),'characters, missing',''.join(sorted(C-have))[:80],os.path.getsize(here+'/huninn.woff2')//1024,'KB from',len(T),'parts')
