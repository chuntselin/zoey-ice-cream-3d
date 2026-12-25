"""量每個取樣本身的音差，寫到 tune.json（voice.py 播放時扣掉）。

做法：不校正，用取樣的原音高播一次，在基音與第二泛音附近找頻譜峰，按能量加權算出偏差。
"""
import json
import sys

import numpy as np

import voice
from voice import SR, note, opts

INST = {"ukulele": (8, 24), "nylon": (0, 24), "glock": (0, 9), "musicbox": (0, 10), "celesta": (0, 8),
        "marimba": (0, 12), "xylo": (0, 13), "pizz": (0, 45), "harp": (0, 46), "bass": (0, 32),
        "recorder": (0, 74), "flute": (0, 73), "whistle": (0, 78), "ocarina": (0, 79), "clarinet": (0, 71),
        "strings": (0, 49), "horns": (0, 60), "bassoon": (0, 70), "enghorn": (0, 69), "choir": (0, 52), "ooh": (0, 53),
        "kalimba": (0, 108), "vibes": (0, 11), "panflute": (0, 75), "trumpet": (0, 56), "piccolo": (0, 72),
        "accordion": (0, 21), "harmonica": (0, 22), "timpani": (0, 47), "mutetpt": (0, 59)}
SHORT = {"pizz", "marimba", "xylo", "kalimba", "glock", "musicbox", "celesta"}


def hz(k):
    return 440 * 2 ** ((k - 69) / 12)


def cents_off(x, f, span=90):
    """x 的音高比 f 高幾音分。

    合奏、抖音的取樣頻譜峰很寬，取最高點會跳來跳去；改取基音、第二、第三泛音附近的能量重心
    （等於平均瞬時頻率），反覆幾次讓視窗對準。
    """
    n = len(x)
    N = 1 << 18
    P = np.abs(np.fft.rfft((x - x.mean()) * np.hanning(n), N)) ** 2
    c = 0.0
    for w in (span, 70, 60, 60, 60):
        num = den = 0
        for h in (1, 2, 3):
            g = f * h * 2 ** (c / 1200)
            lo, hi = (int(g * 2 ** (s * w / 1200) * N / SR) for s in (-1, 1))
            if hi >= len(P) - 2 or hi - lo < 4:
                continue
            p, i = P[lo:hi + 1], np.arange(lo, hi + 1)
            e = p.sum()
            if e < P.sum() * .01:
                continue
            num += np.sqrt(e) * 1200 * np.log2((p * i).sum() / e * SR / N / (f * h))
            den += np.sqrt(e)
        if not den:
            return None
        c = num / den
    return c


def main():
    voice._tune = {}
    out = {}
    for nm, (b, p) in INST.items():
        for z in voice.font().zones(b, p):
            if not (z["vels"][0] <= 96 <= z["vels"][1]) or z["keys"][1] < 33 or z["keys"][0] > 100:
                continue
            k = min(max(z["rootKey"], z["keys"][0]), z["keys"][1])
            a, e = (.03, .45) if nm in SHORT else (.12, 1.2)
            x, _ = voice._zone({**z}, k, 96, e + .1, {})
            x = x[int(a * SR):int(e * SR)]
            if len(x) < 4000 or np.abs(x).max() < 1e-6:
                continue
            c = cents_off(x, hz(k))
            if c is not None:
                out[f'{z["name"]}|{z["rootKey"]}'] = round(float(c), 1)
    (voice.HERE / "tune.json").write_text(json.dumps(out, ensure_ascii=False, indent=0, sort_keys=True))
    big = {k: v for k, v in out.items() if abs(v) > 12}
    print(len(out), "個取樣；偏差超過 12 音分的有", len(big), "個")


if __name__ == "__main__":
    sys.exit(main())
