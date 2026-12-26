"""編曲工具：簡譜、和弦、旋律的語氣（連音、換氣、輕重）、伴奏的彈法。songs.py 用。"""
import re
from functools import lru_cache
from itertools import combinations, product

from score import strum

PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
QUAL = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "m7": (0, 3, 7, 10), "maj7": (0, 4, 7, 11), "6": (0, 4, 7, 9),
        "7s": (0, 5, 7, 10), "9": (0, 4, 7, 2), "5": (0, 7)}


def nt(s, base=60, at=0.0):
    """「E C:.5 z:2 g c' F#:1/3」→ [(拍, 音, 拍長)]。大寫是中音，小寫 g a b 低八度、c d e f 高八度，' 再高、, 再低，z 休止。"""
    out, b = [], at
    for q in s.split():
        m = re.fullmatch(r"([A-Ga-gz])([#b]?)([',]*)(?::([\d./]+))?", q)
        n, ac, oc, d = m.groups()
        if d and "/" in d:
            x, y = d.split("/")
            d = float(x) / float(y)
        d = float(d or 1)
        if n != "z":
            k = PC[n.upper()] + (ac == "#") - (ac == "b") + 12 * (oc.count("'") - oc.count(","))
            k += -12 if n in "gab" else 12 if n in "cdef" else 0
            out.append((round(b, 4), base + k, d))
        b += d
    return out


def beats(s):
    return round(sum((lambda d: float(d.split("/")[0]) / float(d.split("/")[1]) if "/" in d else float(d))(q.split(":")[1]) if ":" in q else 1
                     for q in s.split()), 4)


# ---------- 和弦 ----------
@lru_cache(None)
def chord(n):
    """名稱 → (低音, 和弦內音的音級)"""
    a, _, bass = n.partition("/")
    m = re.fullmatch(r"([A-G][#b]?)(.*)", a)
    pc = lambda x: (PC[x[0]] + (x[1:] == "#") - (x[1:] == "b")) % 12
    r = pc(m[1])
    return pc(bass) if bass else r, tuple((r + q) % 12 for q in QUAL[m[2]])


def tones(n, lo, hi):
    """音域裡所有的和弦內音，由低到高。"""
    p = chord(n)[1]
    return [k for k in range(lo, hi + 1) if k % 12 in p]


def root(n, lo=41):
    b = chord(n)[0]
    return lo + (b - lo) % 12


class _Uke(dict):
    """烏克麗麗按法：四條弦 G4 C4 E4 A4，找最好按、音最齊的把位。"""
    def __missing__(self, n):
        p = chord(n)[1]
        best = None
        for f in product(range(0, 5), repeat=4):
            k = [o + q for o, q in zip((67, 60, 64, 69), f)]
            c = {q % 12 for q in k}
            if not c <= set(p):
                continue
            pr = [q for q in f if q]
            miss = [q for q in p if q not in c]
            cost = sum(f) + 2.2 * len(pr) + 12 * len(miss) + (12 if p[1] in miss else 0) + 2 * max(0, max(pr, default=0) - min(pr, default=0) - 1)
            if best is None or cost < best[0]:
                best = (cost, tuple(k))
        self[n] = best[1]
        return best[1]


UKE = _Uke()


@lru_cache(None)
def _voicings(n, lo, hi, cnt):
    p = chord(n)[1]
    need = {p[1]} | ({p[3]} if len(p) > 3 and n.partition("/")[0][-1] in "7s" else set())   # 三音、七音一定要有
    out = []
    for c in combinations(tones(n, lo, hi), cnt):
        q = [k % 12 for k in c]
        if len(set(q)) < cnt or not need <= set(q) or min(b - a for a, b in zip(c, c[1:])) < 2:
            continue
        out.append(c)
    return out


def voice_lead(names, lo=57, hi=71, cnt=3, loop=True):
    """每個和弦挑一個把位，讓每個聲部走得最少（循環的話最後一個也要接得回第一個）。"""
    V = [_voicings(n, lo, hi, cnt) for n in names]
    mid = (lo + hi) / 2
    own = lambda c: .35 * abs(sum(c) / cnt - mid) + sum(1.5 for a, b in zip(c, c[1:]) if b - a < 3)
    mv = lambda a, b: sum(abs(x - y) for x, y in zip(a, b)) + .8 * sum(x != y for x, y in zip(a, b))
    best = None
    for s in V[0]:
        cost, back = {s: own(s)}, []
        for v in V[1:]:
            nx, bk = {}, {}
            for c in v:
                a = min(cost, key=lambda q: cost[q] + mv(q, c))
                nx[c], bk[c] = cost[a] + mv(a, c) + own(c), a
            cost = nx
            back.append(bk)
        for e, c in cost.items():
            c += mv(e, s) if loop else 0
            if best is None or c < best[0]:
                path = [e]
                for bk in reversed(back):
                    path.append(bk[path[-1]])
                best = (c, path[::-1])
        if not loop:
            break
    return best[1]


class Chart:
    """整首的和弦表。at(拍)、nx(拍)＝下一次換和弦的拍。"""
    def __init__(self, tab, end):
        self.tab, self.end = sorted(tab), end

    def at(self, b):
        c = self.tab[0][1]
        for p, n in self.tab:
            if p <= b + 1e-6:
                c = n
        return c

    def nx(self, b):
        return next((p for p, _ in self.tab if p > b + 1e-6), self.end)


def rep(tab, by):
    return [(b + by, c) for b, c in tab]


# ---------- 旋律 ----------
SLUR = {"flute": (75, 24), "rec": (60, 18), "clar": (55, 18), "whis": (60, 22), "altr": (100, 26), "bsn": (65, 20), "enh": (85, 24),
        "harmo": (110, 24), "vln": (95, 30), "vla": (95, 30), "oca": (60, 20), "pic": (80, 22)}
WIND = set(SLUR)


def sing(s, tr, notes, vel=88, db=0., bar=4, art=.9, legato=True, arch=6, **o):
    """把一串音當成一句話來唱：換氣的地方收一點、往高處走大聲一點、不同音之間連起來、同音重複才斷開。"""
    N = list(notes)
    ph, cur = [], []
    for i, n in enumerate(N):                      # 分句：遇到休止或兩拍以上的長音就換氣
        cur.append(i)
        last = i == len(N) - 1
        if last or N[i + 1][0] > n[0] + n[2] + .01 or (n[2] >= 2 and len(cur) > 2):
            ph.append(cur)
            cur = []
    wind = tr in WIND
    for p in ph:
        top = max(N[i][1] for i in p)
        for j, i in enumerate(p):
            b, k, d = N[i]
            x = j / max(len(p) - 1, 1)
            v = vel + arch * (1 - abs(2 * x - 1) ** 1.6) - arch / 2 + (2 if k == top else 0)
            f = b % bar
            v += 4 if abs(f) < .01 else 1 if abs(f - bar / 2) < .01 else -1 if abs(b % 1) < .01 else -6
            nx = N[p[j + 1]] if j + 1 < len(p) else None
            pv = N[p[j - 1]] if j else None
            q = dict(o)
            if nx is None:
                e = b + d * (.9 if d >= 1 else .85)
            elif nx[1] == k or not (wind and legato):
                e = b + d * (art if d >= 1 else min(art + .02, .95))
            else:
                e = nx[0] + .035
            if wind and legato and pv and pv[1] != k and abs(pv[1] - k) <= 7:
                q["skip"], q["att"] = SLUR[tr]
                if tr == "whis":                   # 口哨是滑過去的
                    q["scoop"] = (max(-160, min(160, (pv[1] - k) * 55)), 60)
            elif tr == "whis":
                q["scoop"] = (-70, 70)
            if tr == "bsn" and 56 <= k <= 59:      # 這幾個音的取樣幾乎沒有基音，會聽成高八度；改用隔壁基音很足的那個
                q["body"] = 60 - k
            if wind and d >= 1.9:
                q["dyn"] = ((0, -1.5), (.25, 0), (.65, -.8), (1, -5))
            s.add(tr, k, b, 0, v, db=db, end=e, **q)


def ring(s, tr, notes, vel=80, db=0., hold=1.2, bar=4, **o):
    """敲的、撥的旋律（鐵琴、鋼片琴、豎琴、馬林巴）：讓它自然響，不用連。"""
    for b, k, d in notes:
        f = b % bar
        v = vel + (4 if abs(f) < .01 else 1 if abs(f - bar / 2) < .01 else -1 if abs(b % 1) < .01 else -6)
        s.add(tr, k, b, max(d, hold), v, db=db, **o)


# ---------- 伴奏 ----------
def pad(s, tr, ch, b0, b1, vel=80, db=0., lo=57, hi=71, cnt=3, loop=False, over=.07, longest=10, **o):
    """弦樂鋪底：共同音不重拉，只有要動的聲部換音。"""
    T = [(b, c) for b, c in ch.tab if b0 <= b < b1]
    if not T or T[0][0] > b0:
        T.insert(0, (b0, ch.at(b0)))
    V = voice_lead([c for _, c in T], lo, hi, cnt, loop)
    st = [t[0] for t in T] + [b1]
    for v in range(cnt):
        i = 0
        while i < len(T):
            j = i + 1
            while j < len(T) and V[j][v] == V[i][v] and st[j + 1] - st[i] <= longest:
                j += 1
            s.add(tr, V[i][v], st[i], 0, vel - (3 if v == 1 else 0), db=db, end=st[j] + (over if j < len(T) else 0), **o)
            i = j


def pluck(s, tr, ch, b0, b1, pat, vel=70, step=.5, lo=52, hi=78, hold=1.6, db=0., accent=4, skip=(), **o):
    """分散和弦。pat 是和弦內音的序號（由低到高），None 是休息；換和弦時手會先按住。"""
    n = int(round((b1 - b0) / step))
    for i in range(n):
        b = round(b0 + i * step, 4)
        p = pat[i % len(pat)]
        if p is None or b in skip:
            continue
        t = tones(ch.at(b), lo, hi)
        v = vel + (accent if (b - b0) % 2 < .01 else 0) - (accent if abs((b * 2) % 2 - 1) < .01 and step == .5 else 0)
        s.add(tr, t[min(p, len(t) - 1)], b, 0, v, db=db, end=min(b + hold, max(ch.nx(b), b + step)), **o)


def bass(s, ch, b0, b1, vel=86, db=0., every=2, lo=41, dur=.8, tr="bas", sub="dbl", beat3="fifth"):
    """低音：換和弦走根音，不換就走五音（往下找）。"""
    b, prev = b0, None
    while b < b1 - 1e-6:
        c = ch.at(b)
        k = root(c, lo)
        if c == prev and beat3 == "fifth":
            p = chord(c)[1][2]
            k = lo - 1 + (p - lo + 1) % 12
        prev = c if k == root(c, lo) else None
        d = min(every, ch.nx(b) - b) * dur
        s.add(tr, k, b, d, vel, db=db)
        if sub:
            s.add(sub, k - 12 if k >= 50 else k, b, d, vel - 8, db=db - (2 if k < 50 else 0))
        b = min(b + every, max(ch.nx(b), b + .5))


def uke(s, ch, b0, b1, hits, vel=70, last=4, tr="uke", bar=4, spread=.014, **k):
    """刷弦：hits=[(拍, 上刷?, 輕重)…] 是一小節的型。"""
    b = b0
    while b < b1 - 1e-6:
        for n, (o, up, dv) in enumerate(hits):
            if b + o >= b1 - 1e-6:
                continue
            e = b + (hits[n + 1][0] if n + 1 < len(hits) else last)
            strum(s, tr, ch.at(b + o), b + o, min(e, max(ch.nx(b + o), b + o + .3)) - .04, vel + dv, up=bool(up), shape=UKE, spread=spread, **k)
        b += bar


def hit(s, tr, key, bs, vels, db=0., dur=.3, **o):
    for i, b in enumerate(bs):
        s.add(tr, key, b, dur, vels[i % len(vels)] if isinstance(vels, (list, tuple)) else vels, db=db, **o)


if __name__ == "__main__":
    N = "C D E F G A Bb".split()
    nm = lambda k: ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"][k % 12] + str(k // 12 - 1)
    for c in "F C C7 C7s Gm7 Dm7 Bb Bb6 Am7 F/A F/C F9 G G7 G7s Am F6 Fmaj7 Em7 C6 C/E C/G C9".split():
        print(c.ljust(6), "uke", " ".join(nm(k) for k in UKE[c]).ljust(18), "低音", nm(root(c)), " 分散", " ".join(nm(k) for k in tones(c, 52, 74)))
    print(voice_lead("F Dm7 Gm7 C7 F/A Bb6 C7 F".split()))
    print(voice_lead("C Am7 Dm7 G7 C/E F G7 C".split()))
