"""多像真人在講話，1–5 分（UTMOS22 strong）。每行讀一個 wav 路徑，回一個分數。要用裝了 torch 的 python 跑，見 README.md。"""
import sys,os,torch,librosa;D=os.path.dirname(os.path.abspath(__file__));U=os.environ.get('UTMOS',D+'/utmos');sys.path.insert(0,U);torch.set_num_threads(1)
from speechmos.utmos22.strong.model import UTMOS22Strong
M=UTMOS22Strong();M.load_state_dict(torch.load(U+'/utmos22_strong_step7459_v1.pt',map_location='cpu'));M.eval();print('ready',flush=True)
for l in sys.stdin:
    y,o=librosa.load(l.strip(),sr=None,mono=True)
    with torch.no_grad():print('%.4f'%float(M(torch.from_numpy(y).unsqueeze(0),o)[0]),flush=True)
