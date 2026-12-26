"""錄音樂器：CC0（公眾領域）的真實錄音，跟音色庫的樂器用同一套發聲方式。

來源是 VCSL、VSCO-2-CE、Sonic Pi 三個 CC0 取樣集，要用到的檔案逐一列在 cc0.txt，由 fetch.sh 下載到 cache/cc0/。
inst=("real", 名稱)。有音高的：每個檔案一個音，彈奏時選最近的那個變調；敲擊的：key 就是第幾個檔案。
"""
import re
from functools import lru_cache
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
DIR = HERE / "cache/cc0"
NOTE = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}

# 名稱：（檔名樣式, 不用的檔案, 音準搜尋範圍 音分, 最長秒數）
SETS = {
    "strum": ("vcsl/Chordophones/*/Strumstick/Finger/*_vl2_*.wav", "F#2", 60, 5),
    "harmonica": ("vcsl/Aerophones/*/Harmonica-Hohner-Special20-F/Sustains/HandVib/*.wav", "F6", 60, 4),
    "vibes": ("vcsl/Idiophones/*/Vibraphone/**/Vibes_soft_*_v2_*.wav", "A2", 60, 6),
    "chimes": ("vcsl/Idiophones/*/Hand Chimes/sus_*.wav", "", 60, 6),
    "altrec": ("vcsl/Aerophones/*/Baroque Alto Recorder/SusVib/*.wav", "", 60, 5),
    "organ": ("vcsl/Aerophones/*/Renaissance Organ/8'/*.wav", "", 60, 5),
    "harp": ("vcsl/Chordophones/*/Folk Harp/EWHarp_Normal_*_v2_*.wav", "", 60, 6),
    "kalimba": ("vcsl/Idiophones/*/Kalimba, Kenya/*.wav", "", 90, 3),
}
HITS = {
    "wood": ("vcsl/Idiophones/*/Woodblock/%s.wav", ["wood_click_mp", "wood_click_pp_rr1", "wood_click_pp_rr3", "wood_click3_vl1", "wood_click2_mp", "wood_click_f_rr1"]),
    "log": ("vcsl/Idiophones/*/Slit Drum/%s.wav", ["LogDrumLo_MedM_v1_rr1_Sum", "LogDrumHi_MedM_v1_rr1_Sum"]),
    "clave": ("vcsl/Idiophones/*/Claves/**/%s.wav", ["claves_pp1", "claves_mf_2", "claves_mp"]),
}


def _onset(m, sr):
    w = max(int(.004 * sr), 1)
    e = np.sqrt(np.convolve(m ** 2, np.ones(w) / w, "same"))
    return max(int(np.flatnonzero(e > e.max() * .06)[0] - .004 * sr), 0), e


def _cents(x, sr, f, span):
    """能量重心法量音差（同 tuner.py），只看基音，太弱時看第二泛音。"""
    n = 1 << 18
    P = np.abs(np.fft.rfft((x - x.mean()) * np.hanning(len(x)), n)) ** 2
    c, w = 0.0, span
    for _ in range(5):
        num = den = 0
        for h in (1, 2):
            g = f * h * 2 ** (c / 1200)
            a, b = (int(g * 2 ** (s * w / 1200) * n / sr) for s in (-1, 1))
            p, i = P[a:b + 1], np.arange(a, b + 1)
            e = p.sum()
            if e > P.max() * .02:
                num += np.sqrt(e) * 1200 * np.log2((p * i).sum() / e * sr / n / (f * h))
                den += np.sqrt(e)
        if not den:
            return 0.0
        c, w = num / den, max(w * .7, 45)
    return c


@lru_cache(None)
def load(name):
    """回傳 (pcm int16, 分區清單)。每個檔案左右聲道各一區；音量先拉到滿，彈奏時再由 calib() 對齊響度。"""
    pcm, zones, pos = [], [], 0
    hit = name in HITS
    if hit:
        pat, names = HITS[name]
        files = [next(DIR.glob(pat % n)) for n in names]
    else:
        pat, skip, span, sec = SETS[name]
        files = [p for p in sorted(DIR.glob(pat)) if not (skip and re.search(rf"_{re.escape(skip)}[_.]", p.name))]
    if not files:
        raise FileNotFoundError(f"沒有 {name} 的錄音，先跑 fetch.sh")
    for i, p in enumerate(files):
        x, sr = sf.read(p, always_2d=True)
        m = x.mean(1)
        a, e = _onset(m, sr)
        end = np.flatnonzero(e > e.max() * 10 ** (-66 / 20))[-1]
        x = x[a:min(end, a + int((3 if hit else sec) * sr))]
        k = min(int(.15 * sr), len(x) // 4)
        x[-k:] *= np.linspace(1, 0, k)[:, None]
        if hit:
            root = float(i)
        else:
            q = re.search(r"_([A-G]#?)(\d)(?:_|\.)", p.name)
            nom = NOTE[q[1]] + 12 * (int(q[2]) + 2)          # 檔名比實際低一個八度
            y = m[a + int(.06 * sr):a + int(.8 * sr)]
            root = nom + _cents(y, sr, 440 * 2 ** ((nom - 69) / 12), span) / 100
        x = x / np.abs(x).max() * .9
        for ch, pan in ((0, -500), (x.shape[1] - 1, 500)):
            v = np.concatenate([np.zeros(32), x[:, ch], np.zeros(32)])
            pcm.append((v * 32767).astype("<i2"))
            zones.append(dict(name=p.stem, rate=sr, s0=pos + 32, s1=pos + 32 + len(x), l0=0, l1=1, loop=False, rootKey=root,
                              corr=0, scale=100, pan=pan, fc=13500, vAttack=-12000, vHold=-12000, vDecay=-12000, vSustain=0, vRelease=-1500))
            pos += len(v)
    pcm = np.concatenate(pcm)
    for z in zones:
        z["pcm"] = pcm
        z["lib"] = name
    return pcm, zones


def pick(name, key, vel):
    """最近的那個檔案（左右兩區）。力度小聲音就暗一點，跟真的樂器一樣。"""
    z = load(name)[1]
    r = min({q["rootKey"] for q in z}, key=lambda v: abs(v - key))
    fc = min(12700 + (vel - 90) * 40, 13500)
    return [{**q, "fc": fc} for q in z if q["rootKey"] == r]


def used():
    """用到的所有檔案（相對於 cache/cc0/），做 cc0.txt 用。"""
    out = set()
    for pat, skip, *_ in SETS.values():
        out |= {p for p in DIR.glob(pat) if not (skip and re.search(rf"_{re.escape(skip)}[_.]", p.name))}
    for pat, names in HITS.values():
        out |= {next(DIR.glob(pat % n)) for n in names}
    import touch
    touch.build()
    return sorted({str(p.relative_to(DIR)) for p in out} | touch.USED)


if __name__ == "__main__":
    import sys
    if "list" in sys.argv:                         # 改了用到的錄音之後：python3 real.py list > cc0.txt
        import hashlib
        for p in used():
            lib, _, q = p.partition("/")
            print(hashlib.sha256((DIR / p).read_bytes()).hexdigest(), lib, q, sep="\t")
        sys.exit()
    for n in [*SETS, *HITS]:
        z = load(n)[1][::2]
        print(n, " ".join(f'{q["rootKey"]:.2f}({(q["s1"] - q["s0"]) / q["rate"]:.1f}s)' for q in sorted(z, key=lambda q: q["rootKey"])))
