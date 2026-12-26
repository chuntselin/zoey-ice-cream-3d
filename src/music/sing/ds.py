"""歌手：DiffSinger 的聲庫「绮萱」唱我們的譜。sing(句號, …) 回傳 44.1 kHz 單聲道，時間軸跟主題曲一樣。

聲庫和聲碼器不放進 repo，自己下載（見 README），用環境變數指位置：
QIXUAN=解壓縮後的資料夾  VOCODER=pc_nsf_hifigan_44.1k_hop512_128bin_2025.02.onnx  KOKORO=放 kokoro-v1.0.onnx 和 voices-v1.0.bin 的資料夾
做法：每句一段。時長、音高、氣聲都由聲庫自己的模型預測，子音在拍子前面、母音剛好在拍子上。
"""
import sys,json,os,numpy as np,onnxruntime as ort
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE,os.path.dirname(HERE)]
Q=os.environ['QIXUAN'].rstrip('/')+'/';VO=os.environ['VOCODER']
SR,HOP=44100,512;FR=SR/HOP;_s={}
PY=dict(小='x iao',羽='y0 v',的='d e',冰='b ing',淇='q i',淋='l in',車='ch e',推='t ui',呀='y ia',一='y i',起='q i',走='z ou',動='d ong',物='w u',朋='p eng',友='y iu',吃='ch ir',口='k ou',座='z uo',島='d ao',兩='l iang',球='q iu',疊='d ie',高='g ao',跟='g en',著='zh e',拍='p ai',手='sh ou')
def S(p):
    if p not in _s:
        o=ort.SessionOptions();o.intra_op_num_threads=2;_s[p]=ort.InferenceSession(p,o,providers=['CPUExecutionProvider'])
    return _s[p]
def ids(kind,ph):
    f={'ac':'0101_qixuan_muon1_acoustic.phonemes.json','dur':'dsdur/0102_qixuan_newdict_dur.phonemes.json','pit':'dspitch/0102_qixuan_muon1_pitch.phonemes.json','var':'dsvariance/0102_qixuan_muon1_multivar.phonemes.json'}[kind]
    m=json.load(open(Q+f));return np.array([[m[p] for p in ph]],'i8'),np.array([[3 if '/' in p else 0 for p in ph]],'i8')
def notes(lines):
    import score;from mix import Song
    s=Song(score.BPM,score.BEATS,swing=score.SWING);return [dict(t=s.sec(b),e=s.sec(b+d),k=k,d=d,ch=ch,ln=ln) for b,k,d,ch,ln,_ in score.melody() if ln in lines],s.sec(score.BEATS)
def line(N,gender=.0,expr=1.,steps=30,seed=1,lead=.75,tail=.6,breath=.38,key=0,vel=1.,cut=.06,vib=14.,cents=0.,wander=0.,late=0.,info=False):
    """one line as one phrase: silence, breath, the syllables (consonant before the beat, vowel on the beat), silence"""
    t0=N[0]['t']-lead;F=lambda t:int(round((t-t0)*FR));rng=np.random.default_rng(seed)
    ph=['SP','AP'];words=[[0],[1]];mid=[N[0]['k']]*2;W0=[0,F(N[0]['t']-breath-.02)]
    for q in N:
        c,v=['zh/'+x for x in PY[q['ch']].split()];words[-1].append(len(ph));ph.append(c);mid.append(q['k']);words.append([len(ph)]);ph.append(v);mid.append(q['k']);W0.append(F(q['t']))
    end=N[-1]['e']-cut;words.append([len(ph)]);ph.append('SP');mid.append(N[-1]['k']);W0.append(F(end));T=F(end+tail);wd=np.diff(W0+[T]);mid=np.array(mid)+key
    tk,lg=ids('dur',ph);enc,mk=S(Q+'dsdur/0102_qixuan_newdict_dur.qixuan.linguistic.onnx').run(None,dict(tokens=tk,languages=lg,word_div=np.array([[len(w) for w in words]],'i8'),word_dur=wd[None].astype('i8')))
    dp=S(Q+'dsdur/0102_qixuan_newdict_dur.qixuan.dur.onnx').run(None,dict(encoder_out=enc,x_masks=mk,ph_midi=mid[None].astype('i8')))[0][0]
    pd=np.zeros(len(ph));
    for w,(ix,d) in enumerate(zip(words,wd)):
        p=np.maximum(dp[ix],1e-3)
        if w<2 and len(ix)>1:c=min(p[1:].sum(),d*.55);p=np.r_[d-c,p[1:]*c/p[1:].sum()]     # the breath takes what is left, the consonant keeps its own length
        elif w<2:p=np.array([d],float)
        pd[ix]=p*d/p.sum()
    cs=np.round(np.cumsum(pd)).astype(int);pd=np.diff(np.r_[0,cs]);pd=np.maximum(pd,1);pd[-1]+=T-pd.sum();assert pd.sum()==T and pd.min()>0
    D=pd[None].astype('i8');st=np.array(steps,'i8')
    # pitch
    tk,lg=ids('pit',ph);enc,_=S(Q+'dspitch/0102_qixuan_muon1_pitch.qixuan.linguistic.onnx').run(None,dict(tokens=tk,languages=lg,ph_dur=D))
    nb=[0]+[F(q['t']) for q in N]+[F(end),T];nm=np.array([N[0]['k']]+[q['k'] for q in N]+[N[-1]['k']],'f4')+key;nr=np.array([1]+[0]*len(N)+[1],bool)
    pit=S(Q+'dspitch/0102_qixuan_muon1_pitch.qixuan.pitch.onnx').run(None,dict(encoder_out=enc,ph_dur=D,note_midi=nm[None],note_rest=nr[None],note_dur=np.diff(nb)[None].astype('i8'),pitch=np.full((1,T),60,'f4'),expr=np.full((1,T),expr,'f4'),retake=np.ones((1,T),bool),steps=st))[0]
    tt=np.arange(T)/FR+t0;rn=np.random.default_rng(seed+100);on=np.zeros(T)
    for q in N:                                                     # long notes: a light vibrato that starts late
        L=q['e']-q['t']
        if vib and L>.9:
            u=tt-q['t']-.38;w=np.clip(u/.3,0,1)*np.clip((end-tt)/.15,0,1)*(u>0);on+=vib/100*w*np.sin(2*np.pi*(5.3+rn.normal()*.15)*u)
    pit=pit+(on+cents/100+np.interp(tt,np.linspace(tt[0],tt[-1],12),rn.normal(size=12))*wander/100)[None].astype('f4')
    # breath and voice amounts
    tk,lg=ids('var',ph);enc,_=S(Q+'dsvariance/0102_qixuan_muon1_multivar.qixuan.linguistic.onnx').run(None,dict(tokens=tk,languages=lg,ph_dur=D))
    br,vo=S(Q+'dsvariance/0102_qixuan_muon1_multivar.qixuan.variance.onnx').run(None,dict(encoder_out=enc,ph_dur=D,pitch=pit,breathiness=np.zeros((1,T),'f4'),voicing=np.zeros((1,T),'f4'),retake=np.ones((1,T,2),bool),steps=st))
    f0=(440*2**((pit-69)/12)).astype('f4');tk,lg=ids('ac',ph)
    mel=S(Q+'0101_qixuan_muon1_acoustic.qixuan.onnx').run(None,dict(tokens=tk,languages=lg,durations=D,f0=f0,breathiness=br,voicing=vo,gender=np.full((1,T),gender,'f4'),velocity=np.full((1,T),vel,'f4'),depth=np.array(.6,'f4'),steps=st))[0]
    y=S(VO).run(None,dict(mel=mel,f0=f0))[0][0]
    t0+=late
    return (t0,y,dict(ph=ph,dur=pd/FR,pit=pit[0],br=br[0],vo=vo[0])) if info else (t0,y)
def sing(lines,**k):
    N,total=notes(lines);out=np.zeros(int((total+1)*SR))
    for l in sorted({q['ln'] for q in N}):
        t0,y=line([q for q in N if q['ln']==l],**{**k,**({'cut':.21} if l==5 else {'breath':.17} if l==6 else {})});      # line 6 follows line 5 without a rest: one short breath between them
        a=int(round(t0*SR));out[a:a+len(y)]+=y
    return out,N
