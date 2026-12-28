"""檢查每個字念哪個音，錄音之前跑（rec_tw.py 也會自己叫它，有沒看過的就先不錄）。

python3 voice/readings.py          # 跟字典不一樣、又還沒看過的字
python3 voice/readings.py new      # 還沒錄的句子：列出每個破音字我們念什麼（字典也可能一起錯，要自己看一遍）
python3 voice/readings.py ok       # 上面列出來的都看過、沒問題：記進 readings_ok.json

為什麼要有這個：pypinyin 的詞典只有簡體字，繁體的詞查不到，就一個字一個字拿第一個讀音，「睡覺」念成「睡決」、「切」念成「竊」。
這裡先換成簡體再查三本詞典來比。台灣的讀音本來就有些跟字典不同（企鵝、和、椰子），看過沒問題的記在 readings_ok.json。要改讀音就改 ../twg2p.py 的 W。
要 pip install opencc-python-reimplemented pypinyin-dict
"""
import sys,json,re,importlib,collections,os
H=os.path.dirname(os.path.abspath(__file__));SRC=os.path.dirname(H);sys.path.insert(0,SRC);OKF=H+'/readings_ok.json'
from twg2p import sylls
from opencc import OpenCC
from pypinyin import pinyin,Style
from pypinyin.contrib.tone_convert import to_tone3
import pypinyin.phrases_dict as PD
CC=OpenCC('t2s');HAN=r'[\u4e00-\u9fff]'
D=[importlib.import_module('pypinyin_dict.phrase_pinyin_data.cc_cedict').phrases_dict,PD.phrases_dict,importlib.import_module('pypinyin_dict.phrase_pinyin_data.large_pinyin').phrases_dict]
t3=lambda p:to_tone3(p,neutral_tone_with_five=True)
simp=lambda s:''.join((lambda q:q if len(q)==1 else c)(CC.convert(c)) for c in s)
het=lambda c:{t3(x) for x in pinyin(simp(c),style=Style.TONE,heteronym=True)[0]}
def ref(s):
    """每個字：字典的讀音、是從哪個詞查到的"""
    z=simp(s);out=[None]*len(s);i=0
    while i<len(s):
        if not re.match(HAN,s[i]):i+=1;continue
        for n in range(6,1,-1):
            w=z[i:i+n]
            if len(w)<n or not re.fullmatch(HAN+'+',w):continue
            d=next((d[w] for d in D if w in d),None)
            if d and len(d)==n:
                for k in range(n):out[i+k]=(t3(d[k][0]),s[i:i+n])
                i+=n;break
        else:out[i]=(t3(pinyin(z[i],style=Style.TONE)[0][0]),s[i]);i+=1
    return out
def look(spoken):
    """(跟字典不同的 {(字, 我們, 字典, 詞): [前後文]}, 破音字 {字: {讀音: [前後文]}})"""
    diff=collections.defaultdict(list);many=collections.defaultdict(lambda:collections.defaultdict(list))
    for s in dict.fromkeys(spoken):
        q=re.sub(r'[～~]','',s);o=[]
        for w,p in sylls(s):o+=[(w,None)] if p is None else list(zip(w,p))
        R=ref(q)
        for i,(c,y) in enumerate(o):
            if not y:continue
            r=R[i];ctx=q[max(0,i-3):i]+'['+c+']'+q[i+1:i+4]
            if len(het(c))>1:many[c][y].append(ctx)
            if c in '一不':continue                                   # 變調另外算
            if r and r[0]!=y and not(r[0][:-1]==y[:-1] and '5' in(r[0][-1],y[-1])):diff[(c,y,r[0],r[1] if len(r[1])>1 else '')].append(ctx)
    return diff,many
known=lambda:{tuple(x) for x in json.load(open(OKF))} if os.path.exists(OKF) else set()
def unseen(spoken):
    k=known();return {a:b for a,b in look(spoken)[0].items() if a not in k}
def show(U):
    for (c,y,r,w),v in sorted(U.items(),key=lambda a:-len(a[1])):print(f'{c} 我們念 {y}，字典 {r}{"（"+w+"）" if w else ""} ×{len(v)}：'+'  '.join(list(dict.fromkeys(v))[:6]))
if __name__=='__main__':
    os.chdir(SRC);from spk import spk
    L=json.load(open('lines.json'));m=sys.argv[1] if len(sys.argv)>1 else ''
    if m=='new':
        V=json.loads(open('data/voice-zh.js').read().split('window.VZH=')[1].rstrip().rstrip(';'));N=[spk(t) for t in L if t not in V];print(len(N),'句還沒錄')
        for c,d in sorted(look(N)[1].items()):print(c,'｜'.join(y+' '+'  '.join(dict.fromkeys(v)) for y,v in d.items()))
    U=unseen([spk(t) for t in L])
    if m=='ok':
        json.dump(sorted(map(list,known()|set(U))),open(OKF,'w'),ensure_ascii=False,indent=0);print('記下',len(U),'種');sys.exit()
    show(U);print(len(L),'句，沒看過的',len(U),'種');sys.exit(bool(U))
