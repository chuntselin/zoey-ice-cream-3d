# ZipVoice with a Taiwanese reference voice. every syllable gets its own placeholder character, so pronunciation is fully under our control
import os,sys,json,re,numpy as np,soundfile as sf,sherpa_onnx
sys.path.insert(0,'.');from twg2p import g2p,toks,PU
M='tts/zv/m/sherpa-onnx-zipvoice-distill-int8-zh-en-emilia'
def said(t):
    """what the model is given. 好好吃 written with its spoken tones (hao2 hao3) comes out like 好好睡覺, low then high: 30 of 44 lines. with both as third tones it is right"""
    g=g2p(t);return [(c,'hao3') if c=='好' and y=='hao2' and i+1<len(g) and g[i+1][0]=='好' else (c,y) for i,(c,y) in enumerate(g)]
class Z:
    def __init__(s,texts,model=M,enc='encoder.int8.onnx',dec='decoder.int8.onnx',tshift=.5,guid=1.0,extra=()):
        S=sorted({y for t in texts for c,y in said(t) if y}|set(extra));s.m={y:chr(0x4e00+i) for i,y in enumerate(S)};os.makedirs('tts/work',exist_ok=True)
        s.lex=f'tts/work/lex{os.getpid()}.txt';open(s.lex,'w').write(''.join(f"{c} {' '.join(toks(y))}\n" for y,c in s.m.items()))
        z=sherpa_onnx.OfflineTtsZipvoiceModelConfig(tokens=model+'/tokens.txt',encoder=f'{model}/{enc}',decoder=f'{model}/{dec}',vocoder='tts/zv/vocos_24khz.onnx',data_dir=model+'/espeak-ng-data',lexicon=s.lex,feat_scale=.1,t_shift=tshift,target_rms=.1,guidance_scale=guid)
        c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(zipvoice=z,num_threads=int(os.environ.get("ZT","2")),provider='cpu'));assert c.validate();s.t=sherpa_onnx.OfflineTts(c)
    def enc(s,t):return ''.join(s.m[y] if y else PU.get(c,'') for c,y in said(t))
    def say(s,t,ptext,pwav,sr,speed=1.,steps=4):
        g=sherpa_onnx.GenerationConfig();g.reference_audio=pwav.astype('f4').tolist();g.reference_sample_rate=sr;g.reference_text=s.enc(ptext);g.speed=speed;g.num_steps=steps;a=s.t.generate(s.enc(t),g);return np.array(a.samples,'f4'),a.sample_rate
