"""樂器遊戲（tune.js）的聲音：木琴、豎琴、馬林巴（樂團的伴奏）、鼓、餅乾鈸、沙鈴、鈴鐺、拍手，和積木（block.js）碰到積木的聲音。全部是 CC0 的真實錄音（VCSL）。

用法：python3 tune_s.py 輸出資料夾
有音高的都調到剛好的音（C D E G A 用最近的錄音變調，在遊戲裡做）；每一個聽起來一樣大聲。
木琴、豎琴、馬林巴的檔名比實際聽到的低八度。
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

HERE = Path(__file__).resolve().parent
D = HERE / "cache/cc0/vcsl"
SR = 44100


USED = {}


def find(name):
    r = [p for p in D.rglob("*.wav") if p.name.startswith(name)]
    assert len(r) == 1, (name, r)
    USED[r[0].relative_to(D.parent.parent / "cc0").as_posix()] = r[0]
    return r[0]


def raw(name):
    x, sr = sf.read(find(name), always_2d=True)
    x = x.mean(1) if abs(np.corrcoef(x[:, 0], x[:, -1])[0, 1]) > .3 else x[:, 0]
    if sr != SR:
        x = resample_poly(x, 147, 160)
    e = np.abs(x)
    a = np.flatnonzero(e > e.max() * .04)[0]
    return x[max(0, a - 40):] / e.max()


def play(x, r):
    """變速：r=2 高八度"""
    i = np.arange(0, len(x) - 2, r)
    k = i.astype(int)
    f = i - k
    return x[k] * (1 - f) + x[k + 1] * f


def f0(x, near):
    """near 附近最強的頻率，量到 1 音分左右"""
    y = x[:int(.7 * SR)]
    n = 1 << 19
    P = np.abs(np.fft.rfft(y * np.hanning(len(y)), n))
    f = np.fft.rfftfreq(n, 1 / SR)
    P[(f < near * .94) | (f > near * 1.06)] = 0
    k = int(P.argmax())
    a, b, c = np.log(P[k - 1:k + 2] + 1e-12)
    return (k + .5 * (a - c) / (a - 2 * b + c)) * SR / n


def die(x, t60):
    return x * 10 ** (-3 * np.arange(len(x)) / SR / t60)


def band(x, lo=0, hi=1e9, g=0.):
    """把 lo–hi 之間調 g 分貝（邊界平滑）"""
    X = np.fft.rfft(x, len(x) + 4096)
    f = np.fft.rfftfreq(len(x) + 4096, 1 / SR)
    w = 1 / (1 + np.exp(-(np.log2(np.maximum(f, 1)) - np.log2(max(lo, 1))) * 6)) * (1 / (1 + np.exp((np.log2(np.maximum(f, 1)) - np.log2(hi)) * 6)))
    return np.fft.irfft(X * 10 ** (g * w / 20))[:len(x)]


def aw(x):
    """A 加權：聽起來多大聲"""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-9
    a = 12194 ** 2 * f ** 4 / ((f ** 2 + 20.6 ** 2) * np.sqrt((f ** 2 + 107.7 ** 2) * (f ** 2 + 737.9 ** 2)) * (f ** 2 + 12194 ** 2)) * 1.2589
    return np.fft.irfft(X * a, len(x))


def loud(x):
    y = aw(x) ** 2
    w = int(.10 * SR)
    c = np.convolve(y, np.ones(w) / w, "valid") if len(y) > w else np.array([y.sum() / w])
    return 10 * np.log10(c.max() + 1e-12)


def done(x, sec, fo=.12, target=-25., top=-5.):
    x = x[:int(sec * SR)].copy()
    i, o = int(.0008 * SR), min(int(fo * SR), len(x) // 2)
    x[:i] *= np.linspace(0, 1, i)
    x[-o:] *= np.cos(np.linspace(0, np.pi, o)) * .5 + .5
    g = min(target - loud(x), top - 20 * np.log10(np.abs(x).max()))
    return x * 10 ** (g / 20)


def add(*L):
    n = max(len(a) for a, _ in L)
    y = np.zeros(n)
    for a, db in L:
        y[:len(a)] += a / np.abs(a).max() * 10 ** (db / 20)
    return y


HZ = lambda st: 523.2511 * 2 ** (st / 12)      # st：離 C5 幾個半音


def tuned(name, st):
    x = raw(name)
    return play(x, HZ(st) / f0(x, HZ(st)))


def make():
    S = {}
    for k, name, st in (("xy1", "Xylo_Medium_C4_pp", 0), ("xy2", "Xylo_Medium_G4_pp", 7), ("xy3", "Xylo_Medium_C5_pp", 12)):
        S[k] = done(band(tuned(name, st), 5000, 1e9, -5), 1.1, .35)
    for k, name, st in (("hp1", "EWHarp_Normal_C3_v2", -12), ("hp2", "EWHarp_Normal_E3_v2", -8), ("hp3", "EWHarp_Normal_G#3_v2", -4), ("hp4", "EWHarp_Normal_C4_v2", 0), ("hp5", "EWHarp_Normal_E4_v2", 4)):
        S[k] = done(tuned(name, st), 1.7, .8)
    for k, name, st in (("mb1", "Marimba_hit_Outrigger_C2_med", -24), ("mb2", "Marimba_hit_Outrigger_B2_med", -13), ("mb3", "Marimba_hit_Outrigger_C4_med", 0)):
        S[k] = done(tuned(name, st), 1.2, .5)
    # 平板的喇叭放不出很低的聲音：大鼓調高一點，疊一點邦哥鼓的皮聲
    S["dr0"] = done(add((play(raw("TomL_HitM_v3_rr1"), 1.45), 0), (play(raw("BDrumNew_hit_v3_rr1"), 1.5), -5), (play(raw("BongoL_Hit1_v2_rr1"), .72), -9)), .75, .35)
    S["dr1"] = done(add((play(raw("TomH_HitM_v3_rr1"), 1.9), -1), (play(raw("BongoL_Hit1_v2_rr1"), 1.05), -4)), .5, .25)
    S["dr2"] = done(band(die(add((raw("susCymb1_hit_bell_pp1"), 0), (play(raw("Fing_Cymb"), .5), -10)), 1.5), 6000, 1e9, -6), 1.1, .5, -28.)
    S["sk0"] = done(raw("Mid_ShakerDouble_Down_rr1"), .27, .06, -28.)
    S["sk1"] = done(raw("Mid_ShakerDouble_Up_rr1"), .14, .04, -29.)
    S["sk2"] = done(band(die(raw("Sleighbells_Hit_rr1"), 1.1), 7000, 1e9, -5), .55, .25, -28.)
    S["sk3"] = done(band(die(raw("sleighbell2_hit_2"), 1.1), 7000, 1e9, -5), .55, .25, -29.)
    S["clap"] = done(raw("Clap_rr1"), .30, .12, -28.)
    # 積木（block.js）：木頭碰木頭，小塊的高一點、大塊的低一點
    S["tk0"] = done(die(add((play(raw("wood_click_pp_rr1"), .62), 0), (play(raw("LogDrumHi_MedM_v1_rr1"), 2.0), -3)), .30), .22, .10, -26.)
    S["tk1"] = done(die(add((play(raw("wood_click_pp_rr1"), .45), -2), (play(raw("LogDrumHi_MedM_v1_rr1"), 1.35), 0)), .42), .30, .14, -26.)
    return S


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for k, x in make().items():
        w = out / f"x_{k}.wav"
        sf.write(w, x, SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-ac", "1", "-codec:a", "libmp3lame", "-b:a", "80k", out / f"x_{k}.mp3"], check=True)
        w.unlink()
        print(f"{k} {len(x) / SR:.2f}s peak {20 * np.log10(np.abs(x).max()):.1f} loud {loud(x):.1f} {(out / f'x_{k}.mp3').stat().st_size // 1024} KB")
