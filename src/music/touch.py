"""點到東西的聲音：用真的樂器和自然的聲音做，換掉原本的電子嗶聲。單聲道，最大音量都在 −12 dBFS。

水聲是真的泡泡錄音，其他是鈴、木魚、拇指琴、刮瓜、海浪鼓這些東西的錄音（都是 CC0）。
有音高的只用 C D E G A，疊在 F 大調和 C 大調的背景音樂上都合。拖曳時遊戲會很密地觸發，所以都很短。
"""
from functools import lru_cache

import numpy as np
import soundfile as sf
from scipy.signal import istft, stft

from mix import SR, Song, eq, loud, room, true_peak
from real import DIR
from songs import kit
from voice import TAB, _play, note, opts

BUB = "vsco/Miscellania Raw/Misc 1/"
IDI = "vcsl/Idiophones/Struck Idiophones/"


USED = set()


@lru_cache(None)
def raw(path):
    USED.add(path)
    x, sr = sf.read(DIR / path, always_2d=True)
    x = x.mean(1) if abs(np.corrcoef(x[:, 0], x[:, -1])[0, 1]) > .3 else x[:, 0]
    return x / np.abs(x).max() if sr == SR else play(x / np.abs(x).max(), sr / SR)


def play(x, r, n=None):
    """變速播放：r 是倍數（2＝高八度、快一倍），也可以給一整條會變的曲線。"""
    inc = np.full(n or int(len(x) / r), float(r)) if np.isscalar(r) else np.asarray(r, float)
    out = np.zeros(len(inc))
    _play((x * 32768).astype(np.float64), 0, len(x), 0, 1, False, 0.0, inc, TAB, out)
    return out


def cut(x, a, b, fi=.0015, fo=.015):
    y = x[int(a * SR):int(b * SR)].copy()
    i, o = min(int(fi * SR), len(y) // 2), min(int(fo * SR), len(y) // 2)
    y[:i] *= np.linspace(0, 1, i)
    y[-o:] *= np.linspace(1, 0, o)
    return y


def die(x, t60):
    """讓它更快安靜下來：t60 秒內降 60 dB。"""
    return x * 10 ** (-3 * np.arange(len(x)) / SR / t60)


def soft(x, sec):
    """起音磨圓一點，敲到的那一下「喀」不要蓋過鈴聲。"""
    y = x.copy()
    n = int(sec * SR)
    y[:n] *= .5 - .5 * np.cos(np.linspace(0, np.pi, n))
    return y


def loudest(x, lo=1200, hi=6500):
    P = np.abs(np.fft.rfft(x, 1 << 18))
    f = np.fft.rfftfreq(1 << 18, 1 / SR)
    P[(f < lo) | (f > hi)] = 0
    return f[int(np.argmax(P))]


def fil(x, *bands):
    return eq(x[:, None], bands, False)[:, 0]


def onset(x):
    return x[max(int(np.flatnonzero(np.abs(x) > np.abs(x).max() * .05)[0]) - 20, 0):]


class Mix:
    def __init__(self, sec):
        self.x = np.zeros(int((sec + .5) * SR))

    def put(self, y, t=0., db=0., peak=True):
        """peak：先把 y 拉到同樣的最大值再放，db 才好估。"""
        y = y / np.abs(y).max() if peak else y
        i = int(t * SR)
        y = y[:len(self.x) - i]
        self.x[i:i + len(y)] += y * 10 ** (db / 20)
        return self


def done(x, sec, fo=.06, wet=None, rt=.35, th=.02):
    """加一點點小房間、修頭修尾、最大音量 −12 dBFS。"""
    if wet is not None:
        ir = room(rt=rt, pre=.004, seed=9).mean(1)
        x = x + np.convolve(x, ir / np.sqrt((ir ** 2).sum()))[:len(x)] * 10 ** (wet / 20)
    a = max(int(np.flatnonzero(np.abs(x) > np.abs(x).max() * th)[0]) - int(.001 * SR), 0)
    x = x[a:a + int(sec * SR)].copy()
    i, o = int(.0007 * SR), int(fo * SR)
    x[:i] *= np.linspace(0, 1, i)
    x[-o:] *= np.cos(np.linspace(0, np.pi, o)) * .5 + .5
    x = fil(x, ("hp", 90))
    return x * 10 ** ((-12.05 - true_peak(x[:, None])) / 20)


# ---------- 有音高的 ----------
def bell():
    """推車上的小手鈴：搖一下，鈴舌來回碰三次。真的銅鈴，下面墊一點手搖鐘讓它暖。"""
    b = onset(raw(IDI + "Hand Bells, Nepalese/HB_3.wav"))
    b = soft(play(b, 2093 / 1945 * 1.0005), .004)
    m = Mix(1.2)
    for t, db, r in ((0, 0, 1), (.125, -3, 1.0012), (.27, -7, .9991)):
        m.put(die(play(b, r), 1.5), t, db)
    for t, db in ((0, -24), (.125, -26)):
        m.put(note(("real", "chimes"), 84, 80, 1.0, opts(rel=.3)).mean(1), t, db)
        m.put(note(("real", "chimes"), 91, 80, .8, opts(rel=.3)).mean(1), t, db - 5)
    return done(fil(m.x, ("hs", 4500, -7), ("lp", 10000)), 1.2, .5, -20)


def kalimba(k):
    """拇指琴，下面疊一點馬林巴讓低一點的喇叭也聽得到。"""
    m = Mix(.85)
    a = soft(onset(note(("real", "kalimba"), k, 92, .8, opts(rel=.25)).mean(1)), .0035)
    b = onset(note((0, 12), k, 88, .6, opts(rel=.25)).mean(1))
    m.put(a, 0, 0).put(b, 0, -5)
    return done(fil(m.x, ("hs", 4500, -5)), .85, .3, -19)


def yay():
    """做好了：拇指琴、撥弦、鐵琴一起往上跳四個音，烏克麗麗刷一下。比過關的短曲小很多。"""
    s = kit(Song(120, 1.6, loop=False, seed=5, tail=.4, human=.0015))
    for i, k in enumerate((72, 76, 79, 84)):
        b = i * .172
        s.add("kal", k, b, .8, 88 + i * 4, db=-1)
        s.add("piz", k, b, .3, 84 + i * 4, db=-3)
        s.add("mar", k, b, .4, 80 + i * 4, db=-5)
        s.add("glk", k + 12, b, .8, 66 + i * 4, db=-9)
    for j, k in enumerate((67, 72, 76, 79)):
        s.add("uke", k, .516, .7, 86, db=-6, shift=j * .006)
    x = s.mix(room(rt=.7, seed=4)).mean(1)
    return done(x[int((s.pre - .002) * SR):], .78, .3)


def wob():
    """搖一搖、還沒好：木琴配撥弦，音高像果凍一樣晃兩下，尾巴停在比較高的地方，像在問「嗯？」。"""
    n = int(.5 * SR)
    t = np.arange(n) / SR
    c = -300 * np.exp(-t / .06) + 190 * np.exp(-t / .12) * np.sin(2 * np.pi * 9.5 * t)      # 從 E 滑上 G，邊滑邊晃
    out = Mix(.5)
    for inst, k, db in (((0, 12), 67, 0), ((0, 45), 67, -5), (("real", "kalimba"), 67, -9)):
        y = onset(note(inst, k, 86, .5, opts(rel=.2)).mean(1))
        y = np.concatenate([y, np.zeros(n)])
        out.put(play(y, 2 ** (c / 1200)), 0, db)
    x = fil(out.x, ("lp", 3200), ("pk", 500, 2, .8))
    x[:n] *= 1 + .25 * np.sin(2 * np.pi * 9.5 * t + 1.2) * np.exp(-t / .16)
    return done(x, .42, .16, -20)


def sparkle():
    """魔法粉：真的風鈴串（mark tree）由下往上刷，鋼片琴跟著灑五個音。"""
    w = raw(IDI + "Mark Trees/Legacy/windchimes_fastAsc1.wav")
    w = play(cut(w, .10, 1.4, .004, .3), .62)
    m = Mix(1.1)
    m.put(die(w[:int(1.1 * SR)], 1.7), 0, 0)
    for i, k in enumerate((84, 86, 88, 91, 93, 96)):
        m.put(note((0, 8), k, 80, .5, opts(rel=.4)).mean(1), .02 + i * .058, -15 + (0, -1, 0, -1, -1, 0)[i])
    return done(fil(m.x, ("hp", 500), ("hs", 5500, -5), ("lp", 9500)), 1.05, .5, -20)


# ---------- 水 ----------
@lru_cache(None)
def water(name):
    """泡泡錄音去掉底噪：最安靜的那幾格當作底噪，比它大聲的才留下。"""
    x = raw(BUB + name + ".wav")
    f, t, Z = stft(x, SR, nperseg=1024, noverlap=768)
    P = np.abs(Z)
    nz = np.percentile(P, 22, axis=1, keepdims=True) * 1.8
    g = np.clip(1 - (nz / np.maximum(P, 1e-12)) ** 2, .05, 1) ** .8
    return fil(istft(Z * g, SR, nperseg=1024, noverlap=768)[1], ("hp", 170), ("hp", 170))


def glug(i):
    """倒果汁：真的泡泡，調快一點變成小杯子；四個版本杯子越來越滿，共鳴越來越高。"""
    f, a, r, c = (("bubbles2", .715, 1.75, 520), ("bubbles", 1.175, 1.95, 600), ("bubbles2", 1.765, 1.85, 690), ("bubbles2", 2.985, 1.9, 780))[i]
    x = play(cut(water(f), a, a + .30 * r, .004, .06), r)
    x = fil(x, ("pk", c, 7, 2.2), ("pk", c * 2.6, 3, 1.5), ("lp", 5200))
    return done(x, .28, .09, -21, .22, .09)


def pop():
    """拔軟木塞「啵」：真的啵聲，加一顆往上跑的小泡泡。"""
    m = Mix(.2)
    m.put(play(raw("sonic/etc/samples/elec_pop.flac"), 1.16), 0, 0)
    m.put(play(cut(water("bubbles2"), .588, .632, .003, .012), 1.5), .012, -5)
    return done(fil(m.x, ("lp", 6000), ("pk", 620, 2, 1)), .13, .05, -21, .22)


def plop():
    """軟軟的東西落下來：木鼓用軟槌、手鼓輕拍，再一顆大泡泡「咚噗」。"""
    m = Mix(.35)
    m.put(play(onset(raw(IDI + "Slit Drum/LogDrumLo_MedM_v1_rr1_Sum.wav")), 1.75), 0, 0)
    m.put(note((128, 0), 64, 70, .3, opts(drum=True)).mean(1), 0, -6)
    m.put(play(cut(water("bubbles"), 1.20, 1.31, .004, .03), 1.25), .045, -6)
    return done(fil(die(m.x, .45), ("lp", 1500), ("pk", 330, 2, .8)), .26, .1, -20, .25)


# ---------- 冰、糖、咬 ----------
def ice(i):
    """小冰晶：真的鈴樹單顆小鈴，調低成比較柔的高音，兩顆碰在一起。"""
    n, k, k2 = (("C5", 91, 96), ("D5", 88, 91), ("A#5", 93, 88))[i]
    b = onset(raw(IDI + f"Bell Tree/Individual/BellTree_Hit_{n}_rr1_Mid.wav"))
    hz = lambda q: 440 * 2 ** ((q - 69) / 12)
    m, r = Mix(.3), .6
    for _ in range(3):                             # 照最明顯的那個泛音去調，調到 C D E G A
        r *= hz(k) / loudest(die(play(b, r), .42))
    m.put(die(play(b, r), .42), 0, 0).put(die(play(b, r * hz(k2) / hz(k)), .32), .048 + .012 * i, -6)
    return done(fil(m.x, ("hp", 900), ("hs", 5500, -8), ("lp", 9000)), .26, .12, -22, .3)


def tick(i):
    """一粒糖掉在盤子上：很輕很短的木頭「的」，帶一點點盤子的聲音。"""
    p, r = (("Claves/Legacy/claves_pp1.wav", .80), ("Claves/Legacy/claves_mf_2.wav", .88), ("Woodblock/wood_click2_mp.wav", .92))[i]
    m = Mix(.08)
    m.put(die(play(onset(raw(IDI + p)), r), .075), 0, 0)
    b = onset(raw(IDI + "Bell Tree/Individual/BellTree_Hit_D5_rr1_Mid.wav"))
    m.put(die(play(b, (.62, .70, .56)[i]), .16), .001, -17)
    return done(fil(m.x, ("hp", 900), ("hs", 6000, -4)), .06, .03)


def click():
    """木頭玩具按鈕：小木魚調低，加一下木鼓的「叩」。"""
    m = Mix(.15)
    m.put(die(play(onset(raw(IDI + "Woodblock/wood_click_mp.wav")), .66), .16), 0, 0)
    m.put(die(play(onset(raw(IDI + "Slit Drum/LogDrumHi_MedM_v1_rr1_Sum.wav")), 2.4), .18), 0, -5)
    return done(fil(m.x, ("lp", 4500)), .1, .04, -22, .2)


def bite(i):
    """咬一口脆脆的冰：很多小裂開的聲音擠在一起。每一顆都是刮瓜、沙鈴、木片錄音裡剪下來的碎片，前牙一下、再嚼一下。"""
    rg = np.random.default_rng(70 + i)
    src = [raw(IDI + f"Guiro/Legacy/guiro_short{q}.wav") for q in ("", "2", "4", "5")]
    sand = [raw(IDI + f"Cabasa/Cabasa1_Rub_v2_rr{q}_Mid.wav") for q in (1, 2)]
    chip = [raw(IDI + "Claves/Legacy/claves_pp1.wav"), raw(IDI + "Woodblock/wood_click2_mp.wav")]
    m = Mix(.4)

    def grains(t0, T, n, db, bright):
        for _ in range(n):
            t = t0 + T * rg.beta(1.1, 2.0)
            a = 10 ** (-rg.exponential(6.5) / 20)      # 大多很小、偶爾一個大的，真的脆裂就是這樣
            q = rg.random()
            s = src[rg.integers(4)] if q < .62 else sand[rg.integers(2)] if q < .85 else chip[rg.integers(2)]
            e = np.flatnonzero(np.abs(s) > np.abs(s).max() * .35)
            p = max(int(rg.choice(e)) - 40, 0)
            d = rg.uniform(.004, .011)
            g = s[p:p + int(d * SR * 1.6)] * np.exp(-np.arange(len(s[p:p + int(d * SR * 1.6)])) / SR / (d * .35))
            m.put(play(g, rg.uniform(.75, 1.5) * bright), t, db + 20 * np.log10(a))
    grains(0, .085, 26, 0, 1.0 + .1 * i)
    grains(.105 + .02 * i, .13, 30, -4, .85)
    for t, db in ((0, -7), (.11 + .02 * i, -10)):          # 牙齒合起來的悶聲
        m.put(fil(play(onset(raw("vcsl/Idiophones/Struck Idiophones/Cajon/" + "Cajon_hit2_pp_rr1.wav")), 1.9), ("lp", 700)), t, db)
    x = fil(m.x, ("hp", 160), ("pk", 1900, 4, .7), ("hs", 5000, -5), ("lp", 9000))
    return done(x, .29, .1, -22, .2)


def swish():
    """換畫面：海浪鼓裡的珠子「沙——」滾過去，濾成一陣由低到高再散掉的風。"""
    x = raw("vcsl/Membranophones/Other Membranophones/Ocean Drum/OceanDrum_Sus_1_Mid.wav")
    n = int(.6 * SR)
    p = int(30.0 * SR)
    f, t, Z = stft(x[p:p + n], SR, nperseg=1024, noverlap=896)
    P = np.abs(Z)
    Z = Z / np.maximum(np.median(P, axis=1, keepdims=True), 1e-9)       # 先把錄音本身的音色拉平
    u = np.clip(t / .5, 0, 1)
    c = 650 * 2 ** (2.3 * np.sin(np.pi * np.clip(u, 0, 1) ** .8))
    g = np.exp(-.5 * (np.log2(np.maximum(f, 20)[:, None] / c[None]) / .62) ** 2) * (np.maximum(f, 20)[:, None] / 1000) ** -.35
    y = istft(Z * g, SR, nperseg=1024, noverlap=896)[1][:n]
    a = np.arange(len(y)) / SR
    y *= np.sin(np.pi * np.clip(a / .52, 0, 1) ** .75) ** 1.6
    return done(y, .5, .16, -24, .3)


ALL = {"bell": bell, "pop": pop, "plop": plop, **{f"glug{i + 1}": (lambda i=i: glug(i)) for i in range(4)},
       **{f"ice{i + 1}": (lambda i=i: ice(i)) for i in range(3)}, **{f"tick{i + 1}": (lambda i=i: tick(i)) for i in range(3)},
       "bite1": lambda: bite(0), "bite2": lambda: bite(1), "yay": yay, "wob": wob,
       **{f"note{i + 1}": (lambda k=k: kalimba(k)) for i, k in enumerate((72, 74, 76, 79, 81, 84))}, "swish": swish, "sparkle": sparkle, "click": click}
FAMILY = (("glug", 4), ("ice", 3), ("tick", 3), ("bite", 2), ("note", 6))   # 同一類的幾個版本，聽起來要一樣大聲


def build(names=None):
    """{名稱: 波形}。單一的音效最大音量 −12 dBFS；同一類的先對齊聽起來的響度，最大的那個是 −12。"""
    out = {n: f() for n, f in ALL.items() if not names or n in names or n.rstrip("0123456789") in {q.rstrip("0123456789") for q in names}}
    for f, c in FAMILY:
        g = [f"{f}{i + 1}" for i in range(c) if f"{f}{i + 1}" in out]
        L = {n: loud(np.stack([out[n]] * 2, 1) * .7071, .12) for n in g}
        for n in g:
            out[n] = out[n] * 10 ** ((min(L.values()) - L[n]) / 20)
    return {n: x for n, x in out.items() if not names or n in names}


PITCH = {"bell": 96, **{f"note{i + 1}": k for i, k in enumerate((72, 74, 76, 79, 81, 84))}, "ice1": 91, "ice2": 88, "ice3": 93}
