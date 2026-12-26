"""發聲：一個音 → 立體聲波形。

取樣用加窗 sinc 內插變調（往上移調時一併降低截止頻率，不會有混疊），音量包絡照 SoundFont 規格，
另外加上：柔化的起音、收尾、抖音、滑音、力度，以及每個取樣的音準校正（tune.json）。
"""
import json
import zlib
from functools import lru_cache
from pathlib import Path

import numpy as np
from numba import njit
from scipy.signal import lfilter

import real
from sf2 import Font

SR = 44100
HERE = Path(__file__).resolve().parent
_font = None
_tune = None


def font():
    global _font
    if _font is None:
        _font = Font()
    return _font


def tune():
    """取樣本身的音差（音分），由 tuner.py 量出來。"""
    global _tune
    if _tune is None:
        p = HERE / "tune.json"
        _tune = json.loads(p.read_text()) if p.exists() else {}
    return _tune


H, OS = 16, 512                                   # sinc 半寬（零交越數）、每格細分
_x = np.arange(H * OS + 2) / OS
_w = np.i0(9.0 * np.sqrt(np.clip(1 - (_x / H) ** 2, 0, 1))) / np.i0(9.0)
TAB = (np.sinc(_x) * _w).astype(np.float64)
TAB[H * OS:] = 0


@njit(cache=True, fastmath=True)
def _play(pcm, s0, s1, l0, l1, loop, pos, inc, tab, out):
    ll = l1 - l0
    for i in range(len(inc)):
        r = inc[i]
        sc = 1.0 / r if r > 1.0 else 1.0
        half = H / sc
        k0, k1 = int(np.ceil(pos - half)), int(np.floor(pos + half))
        a = 0.0
        for k in range(k0, k1 + 1):
            kk = k
            if loop and kk >= l1:
                kk = l0 + (kk - l0) % ll
            if kk < s0 or kk >= s1:
                continue
            x = abs(k - pos) * sc * OS
            j = int(x)
            f = x - j
            a += pcm[kk] * (tab[j] + (tab[j + 1] - tab[j]) * f)
        out[i] = a * sc / 32768.0
        pos += r
        if not loop and pos >= s1 + half:
            return i
    return len(inc)


def tc(x):
    return 0.0 if x <= -12000 else 2.0 ** (x / 1200.0)


def lp(x, hz, q=0.7071):
    """二階低通。"""
    if hz >= SR * .45:
        return x
    w = 2 * np.pi * hz / SR
    c, al = np.cos(w), np.sin(w) / (2 * q)
    b = np.array([(1 - c) / 2, 1 - c, (1 - c) / 2]) / (1 + al)
    return lfilter(b, [1, -2 * c / (1 + al), (1 - al) / (1 + al)], x, axis=0)


def _curve(pts, x):
    p = np.asarray(pts, float)
    return np.interp(x, p[:, 0], p[:, 1])


def _pcm(lib):
    return real.load(lib)[0] if lib else font().pcm


@lru_cache(96)
def _trend(lib, s0, s1, rate, fref):
    """取樣本身的音高慢慢飄了多少（音分，每 5 ms 一點），抖音已經抹掉。

    真人吹的音常常一開始偏高、後來才穩下來；短音只用到開頭那一段，聽起來就會走音。
    """
    x = np.asarray(_pcm(lib)[s0:s1], float) / 32768
    n = len(x)
    N = 1 << int(np.ceil(np.log2(n + rate // 4)))
    fr = np.fft.fftfreq(N, 1 / rate)
    z = np.fft.ifft(np.fft.fft(x, N) * np.exp(-.5 * ((fr - fref) / (fref * .05)) ** 2) * (fr > 0))[:n]
    d = z[1:] * np.conj(z[:-1])                    # 相鄰樣本的相位差 = 瞬時頻率，大聲的地方權重高
    w = max(int(rate * .2), 8)                     # 200 ms 約等於一次抖音
    h = np.hanning(w)
    d = np.convolve(np.pad(d, w, "edge"), h, "same")[w:-w]
    c = 1200 * np.log2(np.clip(np.angle(d) * rate / 2 / np.pi, fref * .8, fref * 1.25) / fref)
    return c[::max(rate // 200, 1)].copy()


@lru_cache(160)
def note(inst, key, vel, dur, opt=()):
    """inst=(bank, prog)；key 可以是小數；dur 秒；opt 是排序過的 (名稱, 值) 組。回傳 float32 [n, 2]。

    att 起音淡入 ms｜rel 收尾秒數（到 -60 dB）｜skip 從取樣第幾 ms 開始（連音時跳過吹奏的起音）
    vib (深度音分, 速率 Hz, 延遲 s)｜scoop (起始音分, ms)｜fall (結尾音分, ms)｜dyn ((位置 0–1, dB)…)
    lp 低通 Hz｜body 改用低／高幾個半音的取樣（琴身聽起來變小／變大）｜width 立體寬度 0–1｜cents 微調
    flat 0–1：把取樣本身忽大忽小的音量拉平（管樂的長音）｜true=1：扣掉取樣本身的音高飄移
    air：加上吹氣聲，比樂音小幾 dB（口哨、笛子；太純的音聽起來像電子琴）
    """
    o = dict(opt)
    key = float(key)
    if inst[0] == "real":
        zs = real.pick(inst[1], key + o.get("body", 0), int(vel))
    else:
        zk = int(round(key + o.get("body", 0)))
        zs = font().pick(inst[0], inst[1], zk, int(vel))
    if not zs:
        raise ValueError(f"沒有取樣：{inst} key={key} vel={vel}")
    out = None
    wid = o.get("width", 1.0)
    for z in zs:
        x, pan = _zone(z, key, vel, dur, o)
        th = (np.clip(pan * wid, -1, 1) + 1) * np.pi / 4
        st = np.stack([x * np.cos(th), x * np.sin(th)], 1)
        if out is None:
            out = st
        else:
            if len(st) > len(out):
                out, st = st, out
            out[:len(st)] += st
    if "flat" in o:
        out = out * _flatten(out, dur, o["flat"])[:, None]
    if "air" in o:
        out = out + _air(out, key, o["air"], zlib.crc32(f"{inst}{key}{vel}{dur}".encode()))
    return out.astype(np.float32)


def _air(x, key, db, seed):
    """吹氣聲：雜訊用音高附近和高一點的兩個寬頻帶濾過，跟著樂音的音量走，開頭多一點點「呼」。"""
    n = len(x)
    e = np.sqrt((x ** 2).sum(1))
    e = lfilter([.0012], [1, -.9988], e)            # 20 ms 平滑
    t = np.arange(n) / SR
    e = e + e.max() * .55 * np.exp(-t / .022) * np.minimum(t / .004, 1)
    r = np.random.default_rng(seed).normal(size=(n, 2))
    f = 440 * 2 ** ((key - 69) / 12)
    y = 0
    for c, q, g in ((f * 1.15, 1.2, 1.0), (min(f * 3, 5200), .8, .55)):
        w = 2 * np.pi * c / SR
        a = np.sin(w) / (2 * q)
        y = y + g * lfilter([a / (1 + a), 0, -a / (1 + a)], [1, -2 * np.cos(w) / (1 + a), (1 - a) / (1 + a)], r, axis=0)
    y = y * e[:, None]
    return y * 10 ** (db / 20) * np.sqrt((x ** 2).sum() / max((y ** 2).sum(), 1e-12))


def _flatten(x, dur, k):
    w = int(.05 * SR)
    e = np.sqrt(np.convolve((x ** 2).sum(1), np.ones(w) / w, "same")) + 1e-9
    a, b = int(.07 * SR), max(int(min(dur, len(x) / SR) * SR) - w, int(.08 * SR))
    ref = np.median(e[a:b])
    g = np.clip(ref / e, .35, 2.5) ** k
    i = np.arange(len(x))
    g = np.interp(np.clip(i, a, b), i, g)          # 起音之前、收尾之後維持固定倍率
    return np.convolve(np.pad(g, w, "edge"), np.hanning(w) / np.hanning(w).sum(), "same")[w:-w]


def _zone(z, key, vel, dur, o):
    g = lambda n: z.get(n, 0)
    drum = o.get("drum", False)
    cents = (key - z["rootKey"]) * g("scale") + 100 * g("coarse") + g("fine") + z["corr"] + o.get("cents", 0)
    if not drum:
        cents -= tune().get(f'{z["name"]}|{z["rootKey"]}', 0)
    base = z["rate"] / SR * 2 ** (cents / 1200)
    kt = 60 - key
    A = max(tc(z["vAttack"]), o.get("att", 1.5) / 1000)
    Hd = tc(z["vHold"] + kt * g("k2vHold"))
    D = max(tc(z["vDecay"] + kt * g("k2vDecay")), 1e-3) * o.get("decay", 1.0)
    S = min(max(g("vSustain"), 0), 1000) / 10
    R = o["rel"] / .6 if "rel" in o else max(tc(z["vRelease"]), .03)
    n_on = int(dur * SR)
    n = n_on + int(R * .8 * SR) + 64
    if not z["loop"]:
        n = min(n, int((z["s1"] - z["s0"]) / base * 1.1) + 64)
    t = np.arange(n) / SR
    c = np.zeros(n)
    if "vib" in o:
        d, rate, dl = o["vib"]
        ramp = np.clip((t - dl) / .25, 0, 1)
        rate = rate * (1 + .05 * np.sin(2 * np.pi * .31 * t + key))
        ph = np.cumsum(rate) / SR
        c += d * ramp * np.sin(2 * np.pi * ph)
    if "scoop" in o:
        a, ms = o["scoop"]
        c += a * np.exp(-t / (ms / 1000 / 3))
    if "fall" in o:
        a, ms = o["fall"]
        c += a * np.clip((t - (dur - ms / 1000)) / (ms / 1000), 0, 1) ** 1.6
    if o.get("drift"):                             # 吹奏的人音準會微微飄
        rg = np.random.default_rng(zlib.crc32(f'{z["name"]}{key}{dur:.3f}'.encode()))
        q = rg.normal(0, 1, int(n / SR * 6) + 4)
        c += o["drift"] * np.interp(t * 6, np.arange(len(q)), q)
    inc = base * 2.0 ** (c / 1200)
    if o.get("true"):                              # 把取樣自己的音高飄移扣回來，抖音留著
        off = 100 * g("coarse") + g("fine") + z["corr"] - tune().get(f'{z["name"]}|{z["rootKey"]}', 0)
        fr = 440 * 2 ** ((z["rootKey"] - 69 - off / 100) / 12)
        tr = _trend(z.get("lib"), z["s0"], z["s1"], z["rate"], fr)
        p = o.get("skip", 0) / 1000 * z["rate"] + np.cumsum(inc)
        if z["loop"]:
            a, b = z["l0"] - z["s0"], z["l1"] - z["s0"]
            p = np.where(p >= b, a + (p - a) % (b - a), p)
        dv = np.interp(p / max(z["rate"] // 200, 1), np.arange(len(tr)), tr)
        w = int(.06 * SR)
        inc *= 2.0 ** (-np.convolve(np.pad(dv, w, "edge"), np.ones(w) / w, "same")[w:-w] / 1200)
    x = np.zeros(n)
    _play(z["pcm"] if "pcm" in z else font().pcm, z["s0"], z["s1"], z["l0"], z["l1"], z["loop"],
          z["s0"] + o.get("skip", 0) / 1000 * z["rate"], inc, TAB, x)
    db = -np.clip((t - A - Hd) / D * 100, 0, S)
    db -= np.clip((t - dur) / R * 100, 0, None)
    env = 10 ** (db / 20) * np.where(t < A, .5 - .5 * np.cos(np.pi * np.clip(t / A, 0, 1)), 1)
    if "vib" in o:                                 # 抖音同時帶一點音量起伏
        env *= 1 + .05 * ramp * np.sin(2 * np.pi * ph + .6)
    if "dyn" in o:
        env *= 10 ** (_curve(o["dyn"], np.clip(t / max(dur, 1e-6), 0, 1)) / 20)
    k = min(n, 220)                                # 最後 5 ms 一定歸零，不會有喀聲
    env[-k:] *= np.linspace(1, 0, k)
    x *= env
    x = lp(x, min(8.176 * 2 ** (z["fc"] / 1200), SR * .45))
    if "lp" in o:
        x = lp(x, o["lp"])
    x *= (vel / 127) ** 2 * 10 ** (-max(g("att"), 0) * .04 / 20 * 1.0)
    return x, g("pan") / 500


def opts(**k):
    """把選項變成可以快取的形式。"""
    fz = lambda v: tuple(fz(q) for q in v) if isinstance(v, (list, tuple)) else v
    return tuple(sorted((a, fz(b)) for a, b in k.items()))
