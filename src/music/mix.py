"""混音：排程（搖擺、人味）、分軌、殘響、母帶。

循環的曲子整條用「環狀」緩衝：尾巴的殘響自然繞回開頭，濾波器與限制器也跑兩圈取穩定的那一圈，
所以接縫處沒有任何斷點。單次的音效則照一般線性處理，最後修掉靜音。
"""
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from numba import njit
from scipy.ndimage import minimum_filter1d, uniform_filter1d
from scipy.signal import butter, oaconvolve, resample_poly, sosfilt

from voice import SR, note, opts

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
REF = -23.0                                       # 每個音校正到同樣的感知響度（K 加權，400 ms）


# ---------- 濾波 ----------
def biquad(kind, f, g=0.0, q=.7071):
    A, w = 10 ** (g / 40), 2 * np.pi * f / SR
    c, al = np.cos(w), np.sin(w) / (2 * q)
    r = 2 * np.sqrt(A) * al
    if kind == "lp":
        b, a = [(1 - c) / 2, 1 - c, (1 - c) / 2], [1 + al, -2 * c, 1 - al]
    elif kind == "hp":
        b, a = [(1 + c) / 2, -(1 + c), (1 + c) / 2], [1 + al, -2 * c, 1 - al]
    elif kind == "pk":
        b, a = [1 + al * A, -2 * c, 1 - al * A], [1 + al / A, -2 * c, 1 - al / A]
    elif kind == "ls":
        b = [A * (A + 1 - (A - 1) * c + r), 2 * A * (A - 1 - (A + 1) * c), A * (A + 1 - (A - 1) * c - r)]
        a = [A + 1 + (A - 1) * c + r, -2 * (A - 1 + (A + 1) * c), A + 1 + (A - 1) * c - r]
    elif kind == "hs":
        b = [A * (A + 1 + (A - 1) * c + r), -2 * A * (A - 1 + (A + 1) * c), A * (A + 1 + (A - 1) * c - r)]
        a = [A + 1 - (A - 1) * c + r, 2 * (A - 1 - (A + 1) * c), A + 1 - (A - 1) * c - r]
    return np.array(b + a) / a[0]


def eq(x, bands, loop):
    """循環時先用尾巴一秒把濾波器暖好，再從頭濾，接縫就是連續的。"""
    if not len(bands):
        return x
    sos = np.array([biquad(*b) for b in bands])
    return warm(lambda y: sosfilt(sos, y, axis=0), x, loop)


def warm(fn, x, loop, post=0):
    if not loop:
        return fn(x)
    return fn(np.concatenate([x[-SR:], x, x[:post]]))[SR:SR + len(x)]


# ---------- 響度 ----------
_kw = [(p.b, p.a) for p in pyln.Meter(SR)._filters.values()]


def kweight(x):
    from scipy.signal import lfilter
    for b, a in _kw:
        x = lfilter(b, a, x, axis=0)
    return x


def loud(x, win=.4):
    """最大聲的 400 ms 有多響（LUFS 刻度）。"""
    y = (kweight(np.pad(x, ((0, int(.2 * SR)), (0, 0)))) ** 2).sum(1)
    c = np.concatenate([[0], np.cumsum(y)])
    w = min(int(win * SR), len(y))
    return -.691 + 10 * np.log10((c[w:] - c[:-w]).max() / (win * SR) + 1e-12)


@lru_cache(None)
def calib(inst, key, opt, bands=()):
    """量一個音（等化之後）：要補幾 dB 才會跟別的樂器一樣響、取樣開頭到真正發聲隔了幾秒。

    撥弦的取樣前面有五十幾毫秒的空白，管樂、弦樂起音慢；不校正的話低音會一直拖拍。
    """
    o = {k: v for k, v in opt if k in ("lp", "body", "skip", "decay", "drum", "att", "flat")}
    x = eq(note(inst, key, 90, 1.0, opts(**o)), bands, False)
    e = np.sqrt(np.maximum(uniform_filter1d((x[:int(.45 * SR)] ** 2).sum(1), 132), 0))
    return REF - loud(x), float(np.argmax(e >= e[:int(.3 * SR)].max() * .5) / SR)


def lufs(x, loop=False):
    if loop:                                      # 循環播放時聽到的響度（接一小段開頭，讓視窗跨過接縫）
        x = np.concatenate([x, x[:SR]])
    if len(x) < .4 * SR:
        x = np.pad(x, ((0, int(.41 * SR) - len(x)), (0, 0)))
    return pyln.Meter(SR).integrated_loudness(x)


def over4(x, block=1 << 18, pad=64):
    """四倍取樣後每個原始樣本附近的最大峰值（分段算，省記憶體）。"""
    n = len(x)
    y = np.pad(x, ((pad, pad), (0, 0)))
    out = np.empty(n, np.float32)
    for i in range(0, n, block):
        m = min(block, n - i)
        u = np.abs(resample_poly(y[i:i + m + 2 * pad], 4, 1, axis=0)).max(1)
        out[i:i + m] = u[4 * pad:4 * (pad + m)].reshape(-1, 4).max(1)
    return out


def true_peak(x):
    return float(20 * np.log10(over4(x).max() + 1e-12))


# ---------- 殘響 ----------
@lru_cache(None)
def room(rt=1.15, pre=.012, lo=220, hi=5200, seed=3):
    """小房間：早期反射 + 高頻衰減較快的尾音，左右不同。每聲道能量為 1。"""
    rg = np.random.default_rng(seed)
    n = int((rt * 1.25 + pre) * SR)
    t = np.arange(n) / SR
    F, fr = np.fft.rfft(rg.normal(size=(n, 2)), axis=0), np.fft.rfftfreq(n, 1 / SR)
    lf = np.log2(np.maximum(fr, 20))
    cs = [250, 500, 1000, 2000, 4000, 8000]
    k = [1.05, 1.05, 1.0, .9, .7, .48]
    x = np.zeros((n, 2))
    for i, (c, r) in enumerate(zip(cs, k)):       # 八度音程重疊的餘弦帶
        m = np.clip(1 - np.abs(lf - np.log2(c)), 0, 1)
        m = np.sin(m * np.pi / 2) ** 2
        if i == 0:
            m[lf < np.log2(c)] = 1
        if i == len(cs) - 1:
            m[lf > np.log2(c)] = 1
        x += np.fft.irfft(F * m[:, None], n, axis=0) * 10 ** (-3 * t / (rt * r))[:, None]
    x *= (1 - np.exp(-t / .010))[:, None]
    x = np.concatenate([np.zeros((int(pre * SR), 2)), x])[:n]
    e = np.sqrt((x ** 2).sum(0).mean())
    for i in range(9):                            # 早期反射
        d = int((pre * .6 + rg.uniform(.003, .038)) * SR)
        a = .20 * e * rg.uniform(.6, 1) * 10 ** (-d / SR * 12) * rg.choice([-1, 1])
        p = rg.uniform(.15, .85)
        x[d] += a * np.array([np.sqrt(1 - p), np.sqrt(p)]) * 1.4
    x = eq(x, [("hp", lo), ("lp", hi), ("hs", 3500, -2.5)], False)
    return x / np.sqrt((x ** 2).sum(0))


def wet(x, ir, loop):
    if not loop:
        return oaconvolve(x, ir, axes=0)[:len(x)]
    n = len(x)
    h = np.zeros((n, 2))
    for i in range(0, len(ir), n):
        h[:len(ir[i:i + n])] += ir[i:i + n]
    return np.fft.irfft(np.fft.rfft(x, axis=0) * np.fft.rfft(h, axis=0), n, axis=0)


# ---------- 限制器 ----------
@njit(cache=True)
def _release(g, k):
    o = np.empty_like(g)
    a = 1.0
    for i in range(len(g)):
        a = min(g[i], a + (1 - a) * k)
        o[i] = a
    return o


def limit(x, ceil_db, loop, look=.004, rel=.12):
    n, thr = len(x), 10 ** (ceil_db / 20)
    y = np.concatenate([x[-SR:], x, x[:SR]]) if loop else x
    u = over4(y)
    if u.max() <= thr:
        return x, 0.0
    w = int(look * SR)
    g = minimum_filter1d(np.minimum(1, thr / np.maximum(u, 1e-9)), 2 * w + 1)
    g = _release(g, 1 - np.exp(-1 / (rel * SR)))
    g = uniform_filter1d(uniform_filter1d(g, w), w)
    if loop:
        y, g = y[SR:SR + n], g[SR:SR + n]
    return y * g[:, None], float(20 * np.log10(g.min()))


# ---------- 一首曲子 ----------
VARY = ("vib", "scoop", "fall", "dyn", "drift", "rel", "cents", "width", "air")   # 不影響響度與起音校正的選項


class Song:
    """beat 從 0 開始；loop=True 時總長剛好 beats 拍。tempo 可以是數字或 [(拍, bpm), …]（漸慢）。"""

    def __init__(self, bpm, beats, loop=True, swing=.5, seed=1, tail=2.5, human=.004):
        self.loop, self.swing, self.human, self.beats = loop, swing, human, beats
        self.pre = 0 if loop else .2               # 單次音效前面留一點空間給提早起音的樂器，最後會修掉
        self.rg = np.random.default_rng(seed)
        self.tr, self.ev, self.log = {}, [], []
        pts = [(0, bpm)] if np.isscalar(bpm) else bpm
        self.b = np.arange(0, beats * 96 + 96 * 24 + 1) / 96
        q = 60 / np.interp(self.b, [p[0] for p in pts], [p[1] for p in pts])
        self.t = np.concatenate([[0], np.cumsum((q[1:] + q[:-1]) / 2 / 96)])
        self.n = int(round(self.sec0(beats) * SR))
        if not loop:
            self.n += int((tail + self.pre) * SR)

    def sec0(self, b):
        return float(np.interp(b, self.b, self.t))

    def sec(self, b):
        """拍 → 秒，含搖擺：反拍的八分音符往後挪。"""
        k = np.floor(b + 1e-9)
        f = b - k
        s = self.swing
        f = f * 2 * s if f < .5 else s + (f - .5) * 2 * (1 - s)
        return self.sec0(k + f)

    def track(self, name, inst, db=0, pan=0., width=1., eq=(), rev=-14, at=6, **o):
        """db：相對主旋律的響度；rev：殘響比原音低幾 dB；at：讓聲音在拍點後幾 ms 出來（自動扣掉取樣的起音時間）。"""
        self.tr[name] = dict(inst=inst, db=db, pan=pan, width=width, eq=tuple(eq), rev=rev, at=at / 1000, o=o)

    def add(self, name, key, beat, dur, vel=90, db=0., shift=0., exact=False, end=None, **o):
        """加一個音。shift：秒，手動提前／延後；exact：不加人味；end：直接指定結束的拍。"""
        T = self.tr[name]
        j = 0 if exact else float(np.clip(self.rg.normal(0, self.human), -.010, .010))
        v = vel if exact else int(np.clip(vel + self.rg.normal(0, 2.5), 20, 120))
        a = self.sec(beat) + shift
        e = self.sec(beat + dur if end is None else end) + shift
        d = max(e - a, .03)
        o = {**T["o"], **o}
        g, r = calib(T["inst"], float(key), opts(**{k: q for k, q in o.items() if k not in VARY}), T["eq"])
        r = min(max(r - T["at"], 0), .3)
        p = a + self.pre + j - r
        self.log.append((name, key, a + self.pre, d, vel, beat, dur))
        self.ev.append((name, float(key), p if self.loop else max(p, 0), d + r, v, db + g + T["db"], o))

    def damp(self, ringing, quiet=(), keep=.04, rel=.2, wrap=False):
        """會餘音繚繞的樂器：下一個相差半音的音一響，就把它按住（跟真人彈豎琴、鐵琴一樣），不會糊在一起。
        wrap：循環的曲子連下一遍的開頭也一起看。"""
        L = [(i, l[0], l[1], l[2], l[2] + l[3]) for i, l in enumerate(self.log) if l[0] not in quiet]
        N = L + ([(i, nm, k, a + self.n / SR, e) for i, nm, k, a, e in L if a < 4] if wrap else [])
        for i, nm, k, a, e in L:
            if nm not in ringing:
                continue
            t = [q[3] for q in N if q[3] > a + .03 and q[3] < e and abs(q[2] - k) % 12 in (1, 11)]
            if t:
                d = max(min(t) + keep - a, .08)
                x, l = self.ev[i], self.log[i]
                self.ev[i] = x[:3] + (d + x[3] - l[3],) + x[4:6] + ({**x[6], "rel": rel},)
                self.log[i] = l[:3] + (d,) + l[4:]
        return self

    def stem(self, name):
        """一條分軌，已含等化與左右位置，不含殘響。"""
        T = self.tr[name]
        y = np.zeros((self.n, 2), np.float32)
        for nm, key, a, d, v, db, o in self.ev:
            if nm != name:
                continue
            x = note(T["inst"], key, v, round(d, 2), opts(**o)) * np.float32(10 ** (db / 20))
            p = int(round(a * SR))
            if not self.loop:
                m = min(len(x), self.n - p)
                y[p:p + m] += x[:m]
                continue
            p %= self.n
            i = 0
            while i < len(x):
                m = min(len(x) - i, self.n - p)
                y[p:p + m] += x[i:i + m]
                i, p = i + m, 0
        return self.chain(name, y, self.loop)

    def chain(self, name, y, loop):
        """等化、立體寬度、左右位置。"""
        T = self.tr[name]
        y = eq(y, T["eq"], loop)
        m, s = y.mean(1), (y[:, 0] - y[:, 1]) / 2 * T["width"]
        th = (T["pan"] + 1) * np.pi / 4
        return (np.stack([(m + s) * np.cos(th), (m - s) * np.sin(th)], 1) * np.sqrt(2)).astype(np.float32)

    def names(self):
        return [n for n in self.tr if any(e[0] == n for e in self.ev)]

    def mix(self, ir, table=False, only=None):
        """一條一條算完就加進去，不佔記憶體。table=True 時印出每軌相對主旋律的響度。"""
        out, send, T = np.zeros((self.n, 2)), np.zeros((self.n, 2)), {}
        for nm in self.names():
            if only and nm not in only:
                continue
            x = self.stem(nm)
            if table:
                T[nm] = lufs(x)
            out += x
            if self.tr[nm]["rev"] is not None:
                send += x * 10 ** (self.tr[nm]["rev"] / 20)
        out += wet(send, ir, self.loop)
        if table:
            L = lufs(out)
            print(f"  混音 {L:.1f} LUFS，各軌相對混音：" + "  ".join(f"{k} {v - L:.1f}" for k, v in T.items()))
        return out


def master(x, target, loop, ceil=-1.6, bands=(), start=None, length=None, fade=.9):
    """高通 70 Hz → 等化 → 響度對齊 → 柔限制。回傳 (音訊, 報告)。length：單次音效的長度（秒），最後 fade 秒淡出。"""
    hp = butter(2, 70, "hp", fs=SR, output="sos")
    y = warm(lambda q: sosfilt(hp, q, axis=0), x, loop)
    y = eq(y, list(bands), loop)
    if not loop:
        y = trim(y, start)
        if length:
            y = y[:int(length * SR)]
            k = min(int(fade * SR), len(y))
            y[-k:] *= (np.cos(np.linspace(0, np.pi, k)) * .5 + .5)[:, None]
    gr = 0
    g = target - lufs(y, loop)
    for _ in range(6):
        z, gr = limit(y * 10 ** (g / 20), ceil, loop)
        e = target - lufs(z, loop)
        g += e
        if abs(e) < .03:
            break
    return z, dict(lufs=round(float(lufs(z, loop)), 2), tp=round(true_peak(np.concatenate([z[-4096:], z, z[:4096]]) if loop else z), 2),
                   limiter=round(gr, 2), sec=round(len(z) / SR, 3))


def trim(x, start=None, thr=-50, tail=-62):
    """修掉開頭靜音（留 3 ms）；尾巴衰減到聽不見就收，並淡出。"""
    pk = np.abs(x).max()
    on = np.flatnonzero(np.abs(x).max(1) > pk * 10 ** (thr / 20))
    a = max(on[0] - int(.003 * SR), 0) if start is None else int(start * SR)
    e = np.sqrt(np.maximum(uniform_filter1d((x ** 2).sum(1), 2205), 0))
    b = np.flatnonzero(e > e.max() * 10 ** (tail / 20))[-1] + 1
    x = x[a:b].copy()
    k = min(int(.25 * SR), len(x) // 3)
    x[-k:] *= (np.cos(np.linspace(0, np.pi, k)) * .5 + .5)[:, None]
    i = int(.002 * SR)
    x[:i] *= np.linspace(0, 1, i)[:, None]
    return x


def save(name, x, dest=None, kbps=128):
    OUT.mkdir(exist_ok=True)
    w = OUT / f"{name}.wav"
    sf.write(w, x, SR, subtype="PCM_24")
    if dest:
        # LAME 會自己把音量乘 0.95，先補回來，mp3 的響度才會等於母帶
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(w), "-af", "volume=0.4455dB", "-c:a", "libmp3lame", "-b:a", f"{kbps}k",
                        "-compression_level", "0", "-joint_stereo", "1", "-map_metadata", "-1", "-id3v2_version", "0",
                        str(Path(dest) / f"{name}.mp3")], check=True)
    return w
