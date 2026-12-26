"""二十座島的路上音樂：同一首主題曲，換成當地的樂器和節奏。檔名 i_00.mp3–i_19.mp3，順序跟島一樣。

旋律一定認得出來：八句都在，只有台灣、日本、泰國改成五聲音階；土耳其、埃及、摩洛哥配小調和弦；墨西哥、法國改成三拍子。
調性還是 F 大調／D 小調，觸控音效（C D E G A）疊上去不會打架。一首十六小節，30 到 40 秒，可以一直循環。
"""
import sys

from arr import SLUR, WIND, Chart, bass, hit, nt, pad, pluck, ring, sing, tones, uke
from mix import SR, Song, room
from score import LINES
from songs import BR, DR, QUIET, RING, kit, ride, shaker
from theme import IR

for k, v in dict(pan=(70, 26), sha=(95, 34), fid=(95, 32), shn=(70, 22), trp=(60, 16), hrn=(80, 26), oboe=(65, 20), bag=(40, 14), tub=(65, 18), mus=(60, 16)).items():
    SLUR[k] = v
    WIND.add(k)
RING |= {"koto", "sit", "dul", "std", "hps", "shm"}
FMAJ = [0, 2, 4, 5, 7, 9, 10]                       # F 大調的音級（Bb）


def kit2(s):
    t = s.track
    H = lambda lo, hi, sh=-3: [("hp", lo), ("lp", hi), ("hs", 4500, sh)]
    t("pan", (0, 75), -1, pan=-.1, width=.7, eq=H(260, 7000), rev=-9, at=12, flat=.5, rel=.18)
    t("sha", (0, 77), -1, pan=.08, width=.6, eq=H(260, 6500), rev=-8, at=14, flat=.5, rel=.2, vib=(12, 5.0, .3))
    t("oca", (0, 79), -1.5, pan=.05, width=.5, eq=H(300, 6000), rev=-10, at=10, flat=.5, rel=.18)
    t("fid", (0, 110), -2.5, pan=-.14, width=.6, eq=[("hp", 240), ("pk", 2800, -4, .8), ("lp", 5200)], rev=-9, at=12, flat=.5, rel=.18)
    t("shn", (0, 111), -5, pan=.12, width=.5, eq=[("hp", 280), ("pk", 1800, -4, .9), ("lp", 4200)], rev=-10, at=10, flat=.5, rel=.14)
    t("trp", (0, 56), -2.5, pan=-.16, width=.6, eq=[("hp", 220), ("pk", 2500, -3, .8), ("lp", 5200)], rev=-10, at=10, flat=.4, rel=.12)
    t("hrn", (0, 60), -1.5, pan=.2, width=.8, eq=H(140, 3600), rev=-9, at=14, rel=.2)
    t("oboe", (0, 68), -2.5, pan=-.08, width=.5, eq=[("hp", 260), ("pk", 1400, -2, .9), ("lp", 4800)], rev=-10, at=10, flat=.5, rel=.14)
    t("bag", (0, 109), -5, pan=.1, width=.6, eq=[("hp", 280), ("lp", 3600)], rev=-10, at=8, rel=.1)
    t("tub", (0, 58), -1, pan=.05, width=.5, eq=H(55, 2400), rev=-14, at=12, rel=.14)
    t("mus", (8, 21), -2, pan=.04, width=.8, eq=[("hp", 220), ("pk", 2600, -3, .8), ("lp", 4800)], rev=-11, at=10, flat=.4, rel=.12)
    t("koto", (0, 107), 1, pan=.2, width=.8, eq=H(140, 7500), rev=-11, rel=.8)
    t("shm", (0, 106), .5, pan=-.24, width=.6, eq=H(180, 6500), rev=-12, rel=.3)
    t("sit", (0, 104), 0, pan=-.12, width=.7, eq=[("hp", 150), ("pk", 3200, -3, .8), ("lp", 7000)], rev=-11, rel=.7)
    t("bjo", (0, 105), .5, pan=.26, width=.6, eq=H(200, 6500), rev=-14, rel=.25)
    t("mdl", (16, 25), .5, pan=-.2, width=.7, eq=H(220, 7000), rev=-12, rel=.2)
    t("gst", (0, 25), 1, pan=-.3, width=.7, eq=[("hp", 150), ("pk", 1200, -2, .8), ("lp", 7000)], rev=-14, rel=.25)
    t("dul", (0, 15), 0, pan=.22, width=.8, eq=H(200, 7500), rev=-11, rel=.7)
    t("xyl", (0, 13), 0, pan=.1, width=.6, eq=H(250, 7000), rev=-12, rel=.25)
    t("hps", (0, 6), -1.5, pan=-.18, width=.8, eq=[("hp", 180), ("pk", 3500, -3, .8), ("lp", 7000)], rev=-12, rel=.2)
    t("ago", (0, 113), -1, pan=.3, width=.4, eq=H(400, 6000), rev=-13, rel=.2)
    t("cst", (8, 115), 0, pan=.26, width=.5, eq=H(500, 7000), rev=-13)
    t("tai", (0, 116), 1, pan=0, width=.6, eq=H(45, 1800), rev=-13, rel=.5)
    t("tmb", DR, 0, pan=-.26, width=.5, eq=[("hp", 1500), ("lp", 8500), ("hs", 6000, -5)], rev=-14, drum=True)
    t("sn", BR, 0, pan=-.05, width=.5, eq=[("hp", 180), ("lp", 6500)], rev=-13, drum=True)
    t("sit2", (0, 104), 0, pan=.25, width=.8, eq=[("hp", 110), ("lp", 2600)], rev=-10, rel=.9)
    return s


def new(bpm, seed, swing=.5, beats=64):
    return kit2(kit(Song(bpm, beats, swing=swing, seed=seed, human=.005)))


# ---------- 旋律 ----------
_O = [[(sum(x[2] for x in ln[:j]), k, d) for j, (_, k, d) in enumerate(ln)] for _, ln in LINES]
_W = [nt("F:2 D F A:2 G:2 Bb c:3", 60), nt("A F Bb G:2 G A:3 F:3", 60)]      # 三拍子的兩句
_W3 = [_W[0], _W[1], _W[0], _W[1], nt("G:2 Bb G:3 F:2 A F:3", 60), nt("A F D F G Bb c:5", 60), _W[0], _W[1]]


def T(L, up=0, pent=False, bar3=False):
    """第幾句（0–7）的音，移高 up 個半音；pent：沒有 Bb 的五聲音階。"""
    out = []
    for i in L:
        for b, k, d in (_W3 if bar3 else _O)[i]:
            if pent and k == 70:
                k = 69 if i in (0, 2, 5, 6) else 72
            out.append(((12 if bar3 else 8) * i + b, k + up, d))
    return out


def dia(k, n):
    """F 大調裡往上（下）n 個音級。"""
    p = [(5 + q) % 12 for q in (0, 2, 4, 5, 7, 9, 11)]
    while n:
        k += 1 if n > 0 else -1
        if k % 12 in p:
            n -= 1 if n > 0 else -1
    return k


def par(N, n):      # 平行三度、六度
    return [(b, dia(k, n), d) for b, k, d in N]


def grace(N, n=1, w=.12, every=2, least=.9):
    """長一點的音前面加一個短短的裝飾音。"""
    out, c = [], 0
    for b, k, d in N:
        if d >= least:
            c += 1
            if c % every == 0 and b > .3:
                out.append((b - w, dia(k, n), w))
        out.append((b, k, d))
    return out


def turn(N, least=1.9):
    """拉長的音繞一下（上、下、回來），中東、印度的唱法。"""
    out = []
    for b, k, d in N:
        if d >= least:
            q = .25
            out += [(b, k, .75), (b + .75, dia(k, 1), q / 2), (b + .75 + q / 2, k, q / 2), (b + 1, dia(k, -1), q), (b + 1.25, k, d - 1.25)]
        else:
            out.append((b, k, d))
    return out


def trem(s, tr, N, vel=80, db=0., r=.25, **o):
    """顫音：曼陀林、木琴、揚琴把長音敲滿。"""
    for b, k, d in N:
        n = max(1, int(round(d * .92 / r)))
        for i in range(n):
            s.add(tr, k, b + i * r, r * .95, vel - (0 if i == 0 else 12 if i % 2 else 8), db=db, **o)


def C(H, A, B1, B2, per=8, h2=None):
    """八句的和弦：勾子、回答、B 段兩句。"""
    t = []
    for i, x in enumerate((H, A, h2 or H, A, B1, B2, H, A)):
        t += [(per * i + b, c) for b, c in x]
    return Chart(t, per * 8)


MAJ = dict(H=[(0, "F"), (3, "C7"), (4, "F")], A=[(0, "F"), (1, "Bb"), (2, "C7"), (4, "F")], B1=[(0, "Gm7"), (2, "C7"), (4, "F"), (6, "Dm7")], B2=[(0, "Dm7"), (2, "Gm7"), (4, "C7")],
           h2=[(0, "F"), (3, "C7"), (4, "Am7"), (6, "Dm7")])
MIN = dict(H=[(0, "Dm"), (3, "Gm"), (4, "Am")], A=[(0, "Dm"), (1, "Gm"), (3, "A7"), (4, "Dm")], B1=[(0, "Gm"), (4, "Dm")], B2=[(0, "Dm"), (2, "Gm"), (4, "Am")])
PEN = dict(H=[(0, "F"), (4, "C")], A=[(0, "Dm7"), (2, "C"), (4, "F")], B1=[(0, "C"), (4, "Dm7")], B2=[(0, "Dm7"), (2, "C")])


def beat(s, tr, pat, b0, b1, db, bar=4):
    """一小節的鼓點：[(拍, 哪一顆, 力度)…]"""
    b = b0
    while b < b1 - .01:
        for o, k, v in pat:
            s.add(tr, k, b + o, .3, v, db=db)
        b += bar


A1, A2, B_, A3 = (0, 1), (2, 3), (4, 5), (6, 7)


# ---------- 二十座島 ----------
def taiwan():
    """二胡、竹笛、古箏，木魚一下一下。五聲音階。"""
    s, ch = new(102, 100), C(**PEN)
    sing(s, "fid", grace(T(A1, 0, True), 1), 88, 0)
    sing(s, "altr", T(A2, 12, True), 88, -.5)
    ring(s, "koto", T(A2, 0, True), 78, -7)
    sing(s, "flute", grace(T(B_, 12, True), 1), 86, -.5)
    sing(s, "fid", T(A3, 0, True), 86, -1)
    sing(s, "altr", T(A3, 12, True), 84, -3)
    pluck(s, "koto", ch, 0, 64, (0, 2, 3, 4, 5, 4, 3, 2), 70, lo=53, hi=79, hold=1.4, db=-9)
    ring(s, "koto", [(b + i * .125, k, .6) for b in (6, 22, 38, 54) for i, k in enumerate((65, 67, 69, 72, 74, 77, 79, 81))], 66, -10, hold=.8)
    bass(s, ch, 0, 64, 80, -7, every=2)
    pad(s, "str", ch, 32, 64, 74, -14)
    hit(s, "wood", 1, [b + o for b in range(0, 64, 4) for o in (1, 3)], (72, 64), -13)
    hit(s, "wood", 3, [b + 3.5 for b in range(4, 64, 8)], 58, -14)
    hit(s, "tri", 81, range(0, 64, 8), 58, -19, dur=1)
    return s


def italy():
    """曼陀林和手風琴的塔朗泰拉舞曲，鈴鼓搖個不停。"""
    s, ch = new(118, 101, .665), C(**MAJ)
    trem(s, "mdl", T(A1, 12), 86, 0, 1 / 6)
    sing(s, "mus", T(A2, 0), 86, 0, art=.8)
    trem(s, "mdl", par(T(A2, 12), -2), 66, -9, 1 / 6)
    sing(s, "clar", T(B_, 0), 88, 0)
    ring(s, "mdl", [(b, k, .4) for b, k in ((38, 81), (38.5, 79), (39, 77), (46, 84), (46.5, 82), (47, 79), (47.5, 76))], 72, -7)
    trem(s, "mdl", T(A3, 12), 84, -.5, 1 / 6)
    sing(s, "mus", T(A3, 0), 82, -4, art=.8)
    for b in range(64):
        for k in tones(ch.at(b + .5), 57, 70)[:3]:
            s.add("acc", k, b + .5, .22, 68, db=-12)
    bass(s, ch, 0, 64, 86, -5.5, every=1, dur=.6)
    beat(s, "tmb", [(0, 54, 74), (1 / 3, 54, 46), (2 / 3, 54, 56), (1, 54, 66), (4 / 3, 54, 46), (5 / 3, 54, 58)], 0, 64, -17, 2)
    pad(s, "str", ch, 32, 64, 76, -14)
    hit(s, "clp", 39, [b + 1 for b in range(48, 64, 2)], 66, -17)
    return s


def kenya():
    """拇指琴、馬林巴、手鼓和沙鈴。"""
    s, ch = new(112, 102), C(**MAJ)
    ring(s, "kal", T(A1, 0), 90, 0, hold=.9)
    ring(s, "mar", T(A2, 0), 88, 0, hold=.6)
    ring(s, "mar", par(T(A2, 0), -2), 76, -5, hold=.6)
    sing(s, "flute", T(B_, 12), 90, 2.5)
    ring(s, "kal", T(A3, 12), 86, -1, hold=.8)
    ring(s, "mar", T(A3, 0), 84, -2, hold=.6)
    pluck(s, "kal", ch, 0, 32, (2, None, 4, 3, None, 5, 4, None), 68, lo=53, hi=77, hold=.9, db=-10)
    pluck(s, "mar", ch, 32, 64, (0, 3, None, 2, 0, None, 3, 2), 70, lo=48, hi=70, hold=.5, db=-10)
    bass(s, ch, 0, 64, 86, -6, every=1.5, dur=.7)
    beat(s, "cong", [(0, 64, 82), (.75, 63, 58), (1.5, 63, 72), (2, 64, 70), (2.5, 62, 58), (3, 63, 76), (3.5, 62, 62)], 0, 64, -12)
    shaker(s, 0, 64, -17)
    hit(s, "log", 0, [b + o for b in range(0, 64, 4) for o in (0, 1.5, 3)], (72, 60, 66), -14)
    pad(s, "ooh", ch, 32, 64, 78, -12)
    return s


def japan():
    """箏彈一句、尺八吹一句，三味線和太鼓。五聲音階，慢一點。"""
    s, ch = new(94, 103), C(**PEN)
    ring(s, "koto", grace(T(A1, 0, True), 1, .1), 88, 0, hold=1.5)
    sing(s, "sha", T(A2, 12, True), 86, 0)
    ring(s, "shm", grace(T(B_, 0, True), 1, .1, 1), 86, 0, hold=.8)
    sing(s, "sha", T(B_, 12, True), 74, -8)
    sing(s, "sha", T(A3, 12, True), 86, -.5)
    ring(s, "koto", T(A3, 0, True), 80, -4, hold=1.2)
    pluck(s, "koto", ch, 0, 64, (1, None, 3, None, 4, None, 3, None), 66, lo=53, hi=77, hold=1.8, db=-9)
    ring(s, "koto", [(b + i * .11, k, .6) for b in (14, 30, 46, 62) for i, k in enumerate((84, 81, 79, 77, 74, 72, 69, 67))], 64, -10, hold=.9)
    bass(s, ch, 0, 64, 76, -8, every=4, dur=.6)
    hit(s, "tai", 41, [b + o for b in range(0, 64, 8) for o in (0, 4, 4.5)], (72, 60, 52), -13)
    hit(s, "tri", 80, range(4, 64, 8), 54, -20, dur=1)
    pad(s, "str", ch, 32, 64, 72, -14)
    return s


def brazil():
    """森巴：長笛、口哨、尼龍弦吉他、阿哥哥鈴。"""
    H = dict(H=[(0, "F6"), (2, "Gm7"), (3, "C9"), (4, "F6")], A=[(0, "Dm7"), (1, "Gm7"), (2, "C9"), (4, "F6")], B1=[(0, "Gm7"), (2, "C9"), (4, "Am7"), (6, "Dm7")], B2=[(0, "Dm7"), (2, "Gm7"), (4, "C9")])
    s, ch = new(118, 104), C(**H)
    sing(s, "flute", T(A1, 12), 88, 0, art=.82)
    sing(s, "whis", T(A2, 12), 90, -.5)
    ring(s, "nyl", T(A2, 0), 74, -7, hold=.8)
    sing(s, "mus", T(B_, 0), 84, 0, art=.85)
    sing(s, "flute", T(A3, 12), 88, -.5, art=.82)
    sing(s, "clar", par(T(A3, 0), -2), 78, -7)
    for b in range(0, 64, 2):
        for o, v in ((0, 74), (.75, 66), (1.5, 70)):
            for k in tones(ch.at(b + o), 55, 70)[:3]:
                s.add("nyl", k, b + o, .4, v, db=-12)
    bass(s, ch, 0, 64, 86, -6, every=1, dur=.55)
    beat(s, "ago", [(0, 79, 70), (.5, 79, 56), (1, 72, 68), (1.75, 72, 58), (2.5, 79, 66), (3, 72, 66), (3.5, 72, 54)], 16, 64, -17)
    shaker(s, 0, 64, -16, .25, (64, 40, 52, 44))
    beat(s, "cong", [(0, 64, 64), (1, 63, 70), (1.75, 62, 56), (2, 64, 78), (3, 63, 70), (3.5, 62, 58)], 0, 64, -13)
    hit(s, "kik", 36, [b + o for b in range(0, 64, 2) for o in (0, 1)], (56, 74), -14)
    return s


def iceland():
    """音樂盒、鋼片琴和弦樂，像結冰的早晨。"""
    H = dict(H=[(0, "F6"), (3, "C/E"), (4, "Dm7")], A=[(0, "F/A"), (1, "Bb"), (2, "C7s"), (3, "C7"), (4, "F")], B1=[(0, "Gm7"), (2, "C7"), (4, "F/A"), (6, "Dm7")], B2=[(0, "Dm7"), (2, "Gm7"), (4, "C7s"), (6, "C7")])
    s, ch = new(90, 105), C(**H)
    ring(s, "box", T(A1, 12), 86, 0, hold=1.6)
    ring(s, "cel", T(A2, 12), 86, 0, hold=1.6)
    sing(s, "vln", T(B_, 12), 84, 0)
    ring(s, "glk", [(b, k, 1) for b, k in ((38, 89), (38.5, 91), (39, 93), (47, 91), (47.5, 88))], 62, -10)
    sing(s, "flute", T(A3, 12), 84, -1)
    ring(s, "box", T(A3, 12), 78, -4, hold=1.4)
    pluck(s, "harp", ch, 0, 64, (0, 2, 3, 4, 5, 4, 3, 2), 64, lo=50, hi=79, hold=2, db=-10)
    pad(s, "str", ch, 0, 64, 76, -11.5)
    pad(s, "ooh", ch, 32, 64, 72, -14)
    bass(s, ch, 0, 64, 72, -9, every=4, dur=.8)
    hit(s, "tri", 81, range(0, 64, 4), (56, 46), -20, dur=1.5)
    return s


def wal(s, ch, b0, b1, tr, db, vel=70, lo=57, hi=71, d=.5):      # 蹦、恰、恰
    for b in range(b0, b1):
        if b % 3:
            for k in tones(ch.at(b), lo, hi)[:3]:
                s.add(tr, k, b, d, vel - (6 if b % 3 == 2 else 0), db=db)


W3 = dict(H=[(0, "F"), (6, "C7"), (9, "F")], A=[(0, "F"), (3, "C7"), (6, "F")], B1=[(0, "Gm7"), (3, "C7"), (6, "F")], B2=[(0, "Dm7"), (3, "Gm7"), (6, "C7")], per=12)


def mexico():
    """兩支小號吹三度、馬林巴、吉他刷三拍子，像街上的馬里亞奇樂隊。"""
    s, ch = new(172, 106, beats=96), C(**W3)
    for t, n, db in (("trp", 0, 0), ("trp", -2, -4)):
        N = T(A1, 0, bar3=True)
        sing(s, t, par(N, n) if n else N, 88, db, bar=3, art=.8)
    ring(s, "mar", T(A2, 0, bar3=True), 88, 0, hold=.8, bar=3)
    ring(s, "mar", par(T(A2, 0, bar3=True), -2), 78, -4, hold=.8, bar=3)
    sing(s, "vln", T(B_, 12, bar3=True), 86, 0, bar=3)
    sing(s, "vln", par(T(B_, 12, bar3=True), -2), 76, -5, bar=3)
    sing(s, "trp", T(A3, 0, bar3=True), 88, -.5, bar=3, art=.8)
    sing(s, "trp", par(T(A3, 0, bar3=True), -2), 80, -4.5, bar=3, art=.8)
    ring(s, "mar", [(b + i, k, .8) for b in (81, 93) for i, k in enumerate((77, 81, 84))], 70, -8, bar=3)
    wal(s, ch, 0, 96, "nyl", -10, 74)
    wal(s, ch, 0, 96, "gst", -13, 66, 62, 76, .35)
    bass(s, ch, 0, 96, 86, -5.5, every=3, dur=.4)
    beat(s, "shk", [(0, 69, 66), (1, 70, 52), (2, 70, 56), (2.5, 69, 44)], 0, 96, -16, 3)
    hit(s, "clp", 39, [b + o for b in range(72, 96, 6) for o in (1, 2)], (62, 56), -18)
    return s


DARB = [(0, 64, 86), (.5, 62, 58), (1, 62, 72), (1.5, 62, 50), (2, 64, 78), (2.5, 62, 52), (3, 62, 74), (3.5, 62, 46)]
MAQ = [(0, 64, 84), (.5, 62, 70), (1.5, 62, 70), (2, 64, 80), (3, 62, 74), (3.5, 62, 44)]


def turkey():
    """單簧管轉來轉去，烏德琴（用尼龍弦）跟著，達布卡鼓。小調和弦。"""
    s, ch = new(100, 107), C(**MIN)
    sing(s, "clar", grace(turn(T(A1, 0)), 1), 90, 0)
    trem(s, "nyl", grace(T(A2, 0), 1), 84, 0, .5)
    sing(s, "vln", T(B_, 0), 84, 0)
    ring(s, "dul", T(B_, 12), 68, -8, hold=.8)
    sing(s, "clar", turn(T(A3, 0)), 90, -.5)
    trem(s, "nyl", T(A3, 0), 70, -7, .5)
    pluck(s, "nyl", ch, 0, 64, (0, None, 2, 1, None, 2, 3, None), 68, lo=50, hi=69, hold=1, db=-10)
    bass(s, ch, 0, 64, 82, -7, every=2, dur=.7)
    pad(s, "str", ch, 32, 64, 74, -13)
    beat(s, "cong", DARB, 0, 64, -11)
    beat(s, "tmb", [(1, 54, 58), (3, 54, 62), (3.5, 54, 44)], 0, 64, -18)
    return s


def australia():
    """口琴、班鳩琴，低低的迪吉里杜管用低音管代替，敲木棒。"""
    s, ch = new(108, 108), C(**{k: [(b, "C7s" if c == "C7" else c) for b, c in v] for k, v in MAJ.items()})      # 底下的 F 一直響，和弦裡不放 E
    sing(s, "harmo", T(A1, 12), 88, 0)
    ring(s, "bjo", T(A2, 0), 90, 0, hold=.7)
    ring(s, "bjo", par(T(A2, 0), 2), 72, -6, hold=.7)
    sing(s, "fid", T(B_, 0), 88, 1.5)
    sing(s, "harmo", T(A3, 12), 88, -.5)
    sing(s, "fid", par(T(A3, 0), -2), 76, -7)
    pluck(s, "bjo", ch, 0, 64, (0, 2, 3, 1, 2, 3, 1, 2), 66, lo=53, hi=72, hold=.5, db=-11)
    uke(s, ch, 0, 64, ((0, 0, 0), (1, 0, 4), (1.5, 1, -6), (2.5, 1, -4), (3, 0, 4)), 68, tr="gst", db=-12)
    for b in range(0, 64, 2):
        for o, d in ((0, .9), (1, .4), (1.5, .4)):
            s.add("bsn", 41, b + o, d, 84 if o == 0 else 70, db=-9)
    bass(s, ch, 16, 64, 80, -8, every=2)
    hit(s, "cst", 60, [b + o for b in range(0, 64, 4) for o in (0, 1, 2, 2.5, 3)], (72, 60, 70, 52, 62), -16)
    return s


def egypt():
    """奈伊笛（用中音直笛）、卡農琴（用揚琴）、弦樂齊奏，鈴鼓和手鼓。小調和弦。"""
    s, ch = new(94, 109), C(**MIN)
    sing(s, "altr", grace(turn(T(A1, 12)), 1), 90, 2)
    trem(s, "dul", grace(T(A2, 12), 1), 90, 3.5)
    sing(s, "vln", T(B_, 0), 86, 0)
    sing(s, "vln", T(B_, 12), 74, -7)
    sing(s, "altr", turn(T(A3, 12)), 86, -.5)
    trem(s, "dul", T(A3, 0), 72, -6)
    pluck(s, "dul", ch, 0, 64, (0, 1, 2, 3, 2, 1, 2, 3), 62, lo=50, hi=74, hold=.9, db=-12)
    bass(s, ch, 0, 64, 80, -7, every=2, dur=.7)
    pad(s, "str", ch, 0, 64, 72, -13.5)
    beat(s, "cong", MAQ, 0, 64, -11)
    beat(s, "tmb", [(.5, 54, 56), (1.5, 54, 56), (3, 54, 64), (3.5, 54, 42)], 0, 64, -18)
    return s


def france():
    """手風琴的圓舞曲，單簧管接一段，巴黎的街角。"""
    s, ch = new(168, 110, beats=96), C(**W3)
    sing(s, "mus", grace(T(A1, 0, bar3=True), 1, .2), 88, 0, bar=3)
    sing(s, "clar", T(A2, 0, bar3=True), 88, 0, bar=3)
    sing(s, "mus", T(B_, 0, bar3=True), 86, -.5, bar=3)
    ring(s, "glk", T(B_, 12, bar3=True), 66, -9, hold=1.4, bar=3)
    sing(s, "mus", T(A3, 0, bar3=True), 88, -.5, bar=3)
    sing(s, "vln", T(A3, 12, bar3=True), 78, -6, bar=3)
    wal(s, ch, 0, 96, "nyl", -10, 72)
    wal(s, ch, 0, 96, "acc", -14, 66, 57, 70, .4)
    bass(s, ch, 0, 96, 84, -6, every=3, dur=.5)
    hit(s, "brs", 38, [b + o for b in range(0, 96, 3) for o in (1, 2)], (58, 50), -18)
    hit(s, "tri", 81, range(0, 96, 12), 56, -20, dur=1)
    pad(s, "str", ch, 48, 96, 74, -14)
    return s


def thailand():
    """木琴滾奏（像 ranat）、揚琴，小鈸一亮一悶。五聲音階。"""
    s, ch = new(106, 111), C(**PEN)
    trem(s, "xyl", T(A1, 12, True), 86, 0)
    trem(s, "xyl", T(A1, 0, True), 74, -5)
    ring(s, "dul", grace(T(A2, 12, True), 1, .1), 92, 4, hold=1)
    ring(s, "xyl", T(A2, 12, True), 74, -5)
    sing(s, "oca", T(B_, 12, True), 88, 0)
    ring(s, "xyl", T(B_, 12, True), 66, -10)
    trem(s, "xyl", T(A3, 12, True), 84, -.5)
    ring(s, "dul", T(A3, 0, True), 78, -5, hold=1)
    pluck(s, "mar", ch, 0, 64, (0, 2, 1, 3, 2, 4, 3, 2), 66, lo=53, hi=77, hold=.4, db=-11)
    bass(s, ch, 0, 64, 80, -7, every=2)
    beat(s, "tri", [(1, 81, 62), (3, 80, 58)], 0, 64, -18)
    beat(s, "cong", [(0, 64, 74), (1.5, 63, 58), (2, 64, 66), (3, 63, 70), (3.5, 62, 54)], 0, 64, -13)
    return s


def usa():
    """鄉村小提琴、口琴、班鳩琴滾奏，大家拍手。"""
    s, ch = new(120, 112, .55), C(**MAJ)
    sing(s, "fid", grace(T(A1, 0), -1, .12), 88, 0)
    sing(s, "harmo", T(A2, 12), 88, 0)
    ring(s, "bjo", T(B_, 0), 92, 0, hold=.6)
    sing(s, "fid", T(B_, 0), 70, -10)
    sing(s, "fid", T(A3, 0), 88, -.5)
    sing(s, "harmo", T(A3, 12), 80, -5)
    pluck(s, "bjo", ch, 0, 64, (1, 3, 4, 2, 3, 4, 2, 3), 74, lo=52, hi=72, hold=.6, db=-9.5, accent=3)
    uke(s, ch, 0, 64, ((1, 0, 4), (3, 0, 4)), 72, last=3.5, tr="gst", db=-11)
    bass(s, ch, 0, 64, 88, -5.5, every=2, dur=.6)
    hit(s, "brs", 38, [b + 1 for b in range(0, 64, 2)], (66, 70), -15)
    shaker(s, 0, 64, -18)
    hit(s, "clp", 39, [b + 1 for b in range(48, 64, 2)], 72, -16)
    return s


def morocco():
    """雙簧管吹、拉一段提琴，鐵響板咔啦咔啦，低音彈得很有彈性。小調和弦。"""
    s, ch = new(104, 113, .56), C(**MIN)
    sing(s, "oboe", grace(turn(T(A1, 0)), 1), 92, 4)
    ring(s, "nyl", grace(T(A2, 0), 1, .1, 1), 90, 0, hold=.8)
    sing(s, "fid", turn(T(B_, 0)), 86, 0)
    sing(s, "oboe", turn(T(A3, 0)), 92, 3.5)
    sing(s, "altr", T(A3, 12), 76, -6)
    pluck(s, "nyl", ch, 0, 64, (0, None, 0, 1, None, 0, 2, 1), 72, lo=50, hi=65, hold=.6, db=-11)
    bass(s, ch, 0, 64, 86, -6, every=1.5, dur=.6)
    beat(s, "cst", [(0, 60, 74), (.5, 60, 50), (.75, 60, 56), (1, 60, 70), (1.5, 60, 50), (1.75, 60, 56)], 0, 64, -17, 2)
    beat(s, "cong", MAQ, 0, 64, -12)
    hit(s, "clp", 39, [b + o for b in range(32, 64, 4) for o in (1, 2.5, 3)], (64, 56, 62), -17)
    return s


def nz():
    """大家「嗚」的合唱、烏克麗麗、木鼓。"""
    s, ch = new(98, 114), C(**MAJ)
    N = T(A1, 0)
    sing(s, "ooh", N, 90, 1)
    sing(s, "ooh", par(N, -2), 82, -3)
    sing(s, "pan", T(A2, 12), 86, 0)
    sing(s, "ooh", T(B_, 0), 90, .5)
    sing(s, "ooh", par(T(B_, 0), -2), 82, -3)
    ring(s, "harp", T(B_, 12), 70, -6, hold=1.2)
    sing(s, "flute", T(A3, 12), 86, -.5)
    sing(s, "ooh", T(A3, 0), 84, -4)
    uke(s, ch, 0, 64, ((0, 0, 0), (1, 0, 6), (1.5, 1, -4), (2.5, 1, -2), (3, 0, 5), (3.5, 1, -4)), 74, db=-9)
    bass(s, ch, 0, 64, 82, -6.5, every=2)
    hit(s, "log", 0, [b + o for b in range(0, 64, 4) for o in (0, 1.5, 2, 3)], (78, 58, 68, 64), -12)
    shaker(s, 16, 64, -18)
    pad(s, "str", ch, 32, 64, 74, -14)
    return s


def uk():
    """大鍵琴和直笛，小號一來像城堡的衛兵走過去。"""
    H = dict(H=[(0, "F"), (3, "C"), (4, "F")], A=[(0, "F"), (1, "Bb"), (2, "C"), (4, "F")], B1=[(0, "C7"), (4, "F")], B2=[(0, "Dm"), (2, "Gm"), (4, "C")])
    s, ch = new(112, 115), C(**H)
    ring(s, "hps", T(A1, 12), 86, 0, hold=.7)
    sing(s, "oboe", T(A1, 0), 82, -2)
    sing(s, "altr", T(A2, 12), 88, 0)
    sing(s, "trp", T(B_, 0), 90, 2.5, art=.8)
    sing(s, "hrn", par(T(B_, 0), -2), 80, -4)
    sing(s, "altr", T(A3, 12), 86, -.5)
    sing(s, "oboe", par(T(A3, 0), -2), 76, -6)
    ring(s, "hps", T(A3, 0), 74, -6, hold=.6)
    pluck(s, "hps", ch, 0, 64, (0, 2, 3, 2, 4, 2, 3, 2), 66, lo=53, hi=74, hold=.45, db=-11)
    bass(s, ch, 0, 64, 84, -6.5, every=1, dur=.7)
    beat(s, "sn", [(0, 38, 66), (1, 38, 54), (1.5, 38, 46), (2, 38, 64), (2.75, 38, 42), (3, 38, 56), (3.5, 38, 48)], 32, 64, -16)
    hit(s, "tri", 81, range(0, 32, 8), 56, -20, dur=1)
    pad(s, "str", ch, 16, 64, 76, -13)
    return s


def india():
    """西塔琴和竹笛，塔布拉鼓，底下一直有嗡嗡的長音。"""
    D = [(0, "F5")]
    s, ch = new(98, 116), C(D, D, D, D)
    ring(s, "sit", grace(turn(T(A1, 0)), 1, .1, 1), 90, 0, hold=1)
    sing(s, "flute", grace(turn(T(A2, 12)), 1), 86, 0)
    ring(s, "sit", T(B_, 0), 88, 0, hold=1)
    sing(s, "shn", T(B_, 0), 72, -7)
    sing(s, "flute", turn(T(A3, 12)), 86, -.5)
    ring(s, "sit", T(A3, 0), 80, -4, hold=.9)
    for b in range(0, 64, 4):
        for i, k in enumerate((48, 53, 53, 41)):
            s.add("sit2", k, b + i, 3, 70, db=-10)
    for b in range(0, 64, 16):
        for k in (53, 60):
            s.add("str", k, b, 16.2, 74, db=-13)
    beat(s, "cong", [(0, 64, 82), (.5, 62, 58), (1, 62, 68), (1.5, 63, 54), (2, 62, 66), (2.5, 64, 62), (3, 64, 72), (3.5, 62, 60), (3.75, 62, 48)], 0, 64, -10.5)
    hit(s, "tai", 48, [b + o for b in range(0, 64, 4) for o in (0, 2.5)], (62, 54), -15)
    hit(s, "tri", 80, [b + o for b in range(0, 64, 4) for o in (1, 3)], (54, 58), -20)
    return s


def peru():
    """兩支排笛吹三度、恰朗哥（用烏克麗麗）、大鼓。"""
    H = dict(H=[(0, "F"), (3, "C"), (4, "F")], A=[(0, "Dm"), (1, "Gm"), (2, "C"), (4, "Dm")], B1=[(0, "C"), (4, "F")], B2=[(0, "Dm"), (2, "Gm"), (4, "C")])
    s, ch = new(108, 117), C(**H)
    sing(s, "pan", T(A1, 12), 88, 0)
    sing(s, "pan", T(A2, 12), 86, 0)
    sing(s, "oca", par(T(A2, 12), -2), 80, -4)
    sing(s, "oca", T(B_, 12), 86, 0)
    sing(s, "pan", T(A3, 12), 88, -.5)
    sing(s, "oca", par(T(A3, 12), -2), 78, -5)
    uke(s, ch, 0, 64, ((0, 0, 4), (.5, 1, -6), (.75, 0, -4), (1, 0, 4), (1.5, 1, -6), (2, 0, 4), (2.5, 1, -6), (2.75, 0, -4), (3, 0, 4), (3.5, 1, -6)), 72, db=-10, spread=.01)
    bass(s, ch, 0, 64, 84, -6.5, every=2, dur=.7)
    hit(s, "tai", 38, [b + o for b in range(0, 64, 4) for o in (0, 1.5, 2)], (78, 58, 70), -11)
    shaker(s, 0, 64, -17)
    pad(s, "str", ch, 32, 64, 72, -15)
    return s


def madagascar():
    """竹琴 valiha（用豎琴）、手風琴，六八拍的沙鈴。"""
    s, ch = new(114, 118, .665), C(**MAJ)
    ring(s, "harp", T(A1, 12), 88, 0, hold=1)
    sing(s, "mus", T(A2, 0), 86, 0, art=.8)
    ring(s, "kal", T(B_, 12), 88, 0, hold=.9)
    sing(s, "flute", T(B_, 12), 72, -9)
    ring(s, "harp", T(A3, 12), 86, -.5, hold=1)
    sing(s, "mus", T(A3, 0), 80, -4, art=.8)
    for b in range(64):
        for i, p in enumerate(((0, 3, 2), (1, 4, 3))[b % 2]):
            t = tones(ch.at(b), 53, 76)
            s.add("harp", t[min(p, len(t) - 1)], b, .7, 64, db=-11, shift=i * 60 / 114 / 3)
    bass(s, ch, 0, 64, 86, -6, every=1, dur=.6)
    beat(s, "shk", [(0, 69, 68), (1 / 3, 70, 46), (2 / 3, 70, 54)], 0, 64, -16, 1)
    beat(s, "cong", [(0, 64, 78), (2 / 3, 62, 56), (1, 63, 66), (5 / 3, 62, 60)], 0, 64, -13, 2)
    hit(s, "clp", 39, [b + 1 for b in range(48, 64, 2)], 64, -17)
    return s


def antarctica():
    """低音管搖搖擺擺像企鵝走路，鋼片琴在上面亮晶晶。"""
    s, ch = new(98, 119, .6), C(**MAJ)
    sing(s, "bsn", T(A1, -12), 90, 0, art=.7, legato=False)
    ring(s, "cel", T(A2, 12), 86, 0, hold=1.3)
    sing(s, "flute", T(B_, 12), 86, 0)
    sing(s, "tub", [(b + i, k, .5) for b, k in ((32, 43), (34, 48), (36, 41), (38, 50), (40, 50), (42, 43), (44, 48), (46, 48)) for i in (0, 1)], 80, -8, legato=False, art=.6)
    ring(s, "box", T(A3, 12), 84, -.5, hold=1.3)
    sing(s, "bsn", T(A3, -12), 86, -4, art=.7, legato=False)
    pluck(s, "piz", ch, 0, 64, (None, 2, None, 3), 74, .5, 57, 74, hold=.4, db=-9)
    bass(s, ch, 0, 32, 84, -6.5, every=1, dur=.45)
    bass(s, ch, 48, 64, 84, -6.5, every=1, dur=.45)
    hit(s, "wood", 2, [b + o for b in range(0, 64, 2) for o in (0, 1)], (66, 54), -14)
    ring(s, "glk", [(b + i * .5, k, 1) for b in (6, 14, 30, 38, 54, 62) for i, k in enumerate((84, 89, 93))], 62, -10)
    pad(s, "str", ch, 32, 64, 74, -13.5)
    hit(s, "tri", 81, range(0, 64, 8), 54, -20, dur=1.5)
    return s


ALL = [taiwan, italy, kenya, japan, brazil, iceland, mexico, turkey, australia, egypt, france, thailand, usa, morocco, nz, uk, india, peru, madagascar, antarctica]


def clash(s):
    """同時響超過 0.18 秒、差半音的音有幾對（鼓不算）。"""
    L = [(n, k, a, a + min(d, 1.2)) for n, k, a, d, *_ in s.log if n not in QUIET and n not in ("sn", "tai", "ago", "cst", "tmb")]
    L.sort(key=lambda q: q[2])
    out = {}
    for i, x in enumerate(L):
        for y in L[i + 1:]:
            if y[2] > x[3] - .18:
                break
            if abs(x[1] - y[1]) % 12 in (1, 11) and min(x[3], y[3]) - y[2] > .18:
                out[(x[0], y[0])] = out.get((x[0], y[0]), 0) + 1
    return out


def build(i):
    s = ALL[i]()
    s.damp(RING, QUIET, wrap=True)
    return s


def render(i, table=False):
    s = build(i)
    return s, ride(s.mix(room(**IR), table=table))


if __name__ == "__main__":      # python3 isles.py 輸出資料夾 [編號…]
    import time

    from mix import master, save
    dest = sys.argv[1]
    for i in map(int, sys.argv[2:] or range(20)):
        t = time.time()
        s, x = render(i)
        y, r = master(x, -18, True)
        save("i_%02d" % i, y, dest, kbps=80)
        print("%02d" % i, ALL[i].__name__, r["sec"], "s", len(y), "samples", r["lufs"], "LUFS", "limiter", r["limiter"], "clash", sum(clash(s).values()), "%.0f s" % (time.time() - t), flush=True)
