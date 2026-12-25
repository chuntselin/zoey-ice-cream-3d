"""主題曲的四種心情，都是可以循環的短曲：家（悠閒）、診所（安撫）、舞會（圓舞曲）、晚安（搖籃曲）。"""
from mix import Song, room
from score import ARP, HOOK, PAD, PENTA, answer, chords, strum

DR, BR = (128, 0), (128, 40)
RING = {"glk", "cel", "box", "harp", "mar", "nyl", "low"}
QUIET = ("shk", "wod", "kik", "tri", "tre", "brs")


def kit(s):
    t = s.track
    t("whis", (0, 78), 0, pan=.05, width=.5, eq=[("hp", 400), ("lp", 6500)], rev=-10, at=10, flat=.6, true=1, rel=.2)
    t("oca", (0, 79), 0, pan=0, eq=[("hp", 250), ("lp", 6000)], rev=-10, at=10, flat=.75, true=1, rel=.2)
    t("rec", (0, 74), 0, pan=-.05, width=.5, eq=[("hp", 300), ("pk", 3200, -2), ("hs", 6000, -5)], rev=-11, at=10, flat=.8, true=1, rel=.18)
    t("flute", (0, 73), -4, pan=.1, width=.7, eq=[("hp", 300), ("hs", 6000, -3)], rev=-10, at=10, flat=.6, true=1, rel=.22)
    t("clar", (0, 71), -2, pan=-.12, width=.5, eq=[("hp", 180), ("pk", 1500, -3, 1.0), ("lp", 3600)], rev=-11, at=10, rel=.2, vib=(7, 4.8, .3), drift=3, lp=2200)
    t("glk", (0, 9), -8, pan=.18, eq=[("hp", 500), ("hs", 5000, -6), ("lp", 9000)], rev=-9, rel=1.4)
    t("cel", (0, 8), -1, pan=-.06, width=.8, eq=[("hp", 250), ("hs", 5000, -4)], rev=-9, rel=1.2)
    t("box", (0, 10), 0, pan=.04, eq=[("hp", 250), ("hs", 5000, -5), ("lp", 9000)], rev=-9, rel=1.6)
    t("low", (0, 10), -7, pan=-.12, eq=[("hp", 120), ("hs", 4000, -6)], rev=-9, rel=1.6)
    t("uke", (8, 24), -8, pan=-.32, eq=[("hp", 170), ("pk", 3000, 1.5, .8), ("hs", 7000, -4)], rev=-14, body=-4, rel=.15, att=2)
    t("nyl", (0, 24), -7, pan=.3, eq=[("hp", 110), ("hs", 6000, -4)], rev=-13, rel=.35, att=2)
    t("harp", (0, 46), -8, pan=.1, width=.9, eq=[("hp", 90), ("hs", 5000, -3)], rev=-10, rel=1.6)
    t("mar", (0, 12), -9, pan=.24, width=.6, eq=[("hp", 150), ("hs", 5000, -3)], rev=-12, rel=.45)
    t("piz", (0, 45), -8, pan=-.1, width=.8, eq=[("hp", 120), ("hs", 5000, -3)], rev=-11, rel=.35)
    t("bas", (0, 45), -5, width=.35, eq=[("hp", 60), ("hs", 4000, -3)], rev=-17, rel=.35)
    t("dbl", (0, 32), -8, eq=[("hp", 55), ("lp", 2000)], rev=None, rel=.2)
    t("vln", (0, 48), -3, pan=-.1, width=.9, eq=[("hp", 250), ("lp", 6000), ("pk", 3000, -2)], rev=-10, at=10, rel=.3)
    t("str", (0, 49), -14, width=1, eq=[("hp", 200), ("lp", 3400)], rev=-9, at=20, rel=.9)
    t("ooh", (0, 53), -15, width=1, eq=[("hp", 220), ("lp", 3000)], rev=-8, at=20, rel=1.0)
    t("shk", DR, -17, pan=.3, width=.5, eq=[("hp", 2500), ("lp", 8500), ("hs", 6500, -6)], rev=-14, drum=True)
    t("wod", DR, -14, pan=-.24, width=.4, eq=[("hp", 300), ("lp", 5000)], rev=-12, drum=True)
    t("kik", BR, -9, width=.2, eq=[("hp", 45), ("lp", 2500)], rev=None, drum=True)
    t("brs", BR, -13, pan=.05, width=.6, eq=[("hp", 200), ("lp", 7000)], rev=-13, drum=True)
    t("tri", DR, -23, pan=.3, eq=[("hp", 1500), ("lp", 9000), ("hs", 6000, -5)], rev=-10, drum=True)
    return s


def tune(b0=0):
    """A 句（勾子＋回答），四小節：[(拍, 音, 拍長)]"""
    out = []
    for i, ln in enumerate((HOOK, answer("推呀推呀一起走"))):
        b = b0 + i * 8
        for _, k, d in ln:
            out.append((b, k, d))
            b += d
    return out


V = (92, 78, 82, 96, 82, 88, 98, 94, 78, 94, 78, 86, 92, 92)
LONG = dict(dyn=((0, -1), (.3, 0), (1, -6)))


def home(seed=21):
    """家：96 拍，口哨吹、吉他慢慢撥，第二遍換音樂盒＋單簧管回答。8 小節，20 秒。"""
    s = kit(Song(96, 32, swing=.57, seed=seed))
    ch = [(0, "F9"), (2, "C"), (4, "Dm7"), (6, "Am7"), (8, "F/A"), (9, "Bb6"), (10, "C"), (12, "F9"),
          (16, "Bb6"), (18, "C"), (20, "Am7"), (22, "Dm7"), (24, "F/A"), (25, "Bb6"), (26, "C"), (28, "F9")]
    at = chords(ch)
    nx = lambda b: next((c[0] for c in ch if c[0] > b + .01), 32)
    for (b, k, d), v in zip(tune(), V):
        s.add("whis", k + 12, b, d * .92, v, **(LONG if d >= 2 else {}))
        s.add("flute", k + 12, b, d * .9, v - 6, db=-4, **(LONG if d >= 2 else {}))
    for (b, k, d), v in zip(tune(16), V):
        if b < 24:
            s.add("box", k + 12, b, max(d, 1), v - 4)
            s.add("cel", k + 12, b, max(d, 1), v - 12, db=-3)
        else:
            s.add("clar", k, b, d * .95, v, **(LONG if d >= 2 else {}))
            s.add("whis", k + 12, b, d * .92, v - 8, db=-3, **(LONG if d >= 2 else {}))
    for i in range(62):                            # 吉他分散和弦
        b = i / 2
        a = ARP[at(b)]
        if b >= 30:
            break
        s.add("nyl", a[(1, 3, 4, 3, 5, 3, 4, 3)[i % 8]], b, min(1.4, nx(b) - b), 76 - (6 if i % 2 else 0) + (6 if i % 4 == 0 else 0))
    for bar in range(8):
        for o, up in ((1, 0), (2.5, 1), (3, 0)):
            b = bar * 4 + o
            if b < 30:
                strum(s, "uke", at(b), b, min(b + .9, nx(b)) - .04, 70, up=bool(up), spread=.02)
        for i in range(4):
            s.add("shk", 70 if i % 2 else 69, bar * 4 + i, .3, 78 if i % 2 else 64)
        s.add("wod", 76, bar * 4 + 1, .3, 72); s.add("wod", 77, bar * 4 + 3, .3, 66)
    strum(s, "uke", "F9", 28, 31.6, 74, spread=.05)
    for b, k, d in [(0, 53, 1.6), (2, 52, 1.6), (4, 50, 1.6), (6, 48, 1.6), (8, 45, .9), (9, 46, .9), (10, 48, 1.6), (12, 53, 1.6), (14, 48, 1.6),
                    (16, 46, 1.6), (18, 48, 1.6), (20, 45, 1.6), (22, 50, 1.6), (24, 45, .9), (25, 46, .9), (26, 48, 1.6), (28, 53, 2.4)]:
        s.add("bas", k, b, d, 86); s.add("dbl", k - 12 if k >= 50 else k, b, d, 78)
    for b, c in ch:
        for k in PAD[c]:
            s.add("str", k, b, 0, 80, end=min(nx(b), 31) + .05)
    for b, k, v in [(6, 84, 72), (6.5, 81, 68), (14, 77, 70), (14.5, 81, 70), (15, 84, 74), (30, 84, 66), (30.5, 89, 66)]:
        s.add("glk", k, b, 1.2, v)
    return s.damp(RING, QUIET)


def clinic(seed=22):
    """診所：76 拍，鋼片琴輕輕唱，撥弦像心跳「噗通、噗通」，弦樂墊在下面。6 小節，19 秒。"""
    s = kit(Song(76, 24, seed=seed, human=.005))
    ch = [(0, "F9"), (2, "C"), (4, "Dm7"), (6, "F9"), (8, "F/A"), (9, "Bb6"), (10, "C"), (12, "F9"), (16, "Bb6"), (18, "C7s"), (20, "F9")]
    at = chords(ch)
    nx = lambda b: next((c[0] for c in ch if c[0] > b + .01), 24)
    for (b, k, d), v in zip(tune(), V):
        s.add("cel", k + 12, b, max(d, 1.2), v - 4)
        s.add("box", k + 12, b, max(d, 1), v - 16, db=-8)
    # 尾巴：單簧管輕輕重複「冰淇淋車」，像在說沒事了
    for (b, k, d), v in zip([(16, 65, 1), (17, 67, .5), (17.5, 70, .5), (18, 72, 1.8), (20, 69, 2.6)], (80, 78, 84, 88, 84)):
        s.add("clar", k, b, d * .96, v, db=-1, **(LONG if d > 1.5 else {}))
    for b in range(0, 22, 2):                      # 心跳
        r = {"F9": 53, "Am7": 57, "Dm7": 50, "F/A": 57, "Bb6": 58, "C": 55, "C7s": 55}[at(b)]
        s.add("piz", r, b, .4, 84); s.add("piz", r, b + .5, .5, 70, db=-1)
        if at(b) != "F/A":
            s.add("piz", PAD[at(b)][1], b + 1.5, .4, 62, db=-3)
    s.add("piz", 58, 9, .4, 78)
    for b, k, d in [(0, 41, 1.8), (2, 40, 1.8), (4, 50, 1.8), (6, 48, 1.8), (8, 45, .9), (9, 46, .9), (10, 48, 1.8), (12, 41, 3.6), (16, 46, 1.8), (18, 48, 1.8), (20, 41, 2.6)]:
        s.add("dbl", k, b, d, 78)
    for b, c in ch:
        for k in PAD[c]:
            s.add("str", k, b, 0, 82, end=min(nx(b), 23) + .06, db=2)
        s.add("ooh", PAD[c][-1], b, 0, 74, end=min(nx(b), 23) + .06)
    for b, ks in [(6, (65, 72, 77)), (14, (60, 67, 69, 72, 77)), (20, (53, 60, 65, 67, 72, 77))]:
        for i, k in enumerate(ks):
            s.add("harp", k, b, 2, 70, shift=i * .09)
    for b, k in [(7, 89), (15, 84), (15.5, 89), (22, 89)]:
        s.add("glk", k, b, 1.2, 60, db=-3)
    return s.damp(RING, QUIET)


def ball(seed=23):
    """舞會：三拍子圓舞曲。先是音樂盒小小聲跳，再換弦樂整團一起轉圈。16 小節，19 秒。"""
    s = kit(Song(150, 48, seed=seed, human=.005))
    a = [(0, 65, 1), (1, 62, 1), (2, 65, 1), (3, 69, 1), (4, 67, 1), (5, 70, 1), (6, 72, 5),
         (12, 69, 2), (14, 65, 1), (15, 70, 2), (17, 67, 1), (18, 67, 2), (20, 69, 1), (21, 65, 3)]
    ch = [(0, "F"), (3, "Gm7"), (6, "F"), (9, "Dm7"), (12, "F"), (15, "Bb6"), (18, "C"), (21, "F"),
          (24, "F"), (27, "C"), (30, "Dm7"), (33, "Am7"), (36, "F"), (39, "Gm7"), (42, "C"), (45, "F")]
    at = chords(ch)
    lo = {"F": 53, "Gm7": 55, "Dm7": 50, "Bb6": 58, "C": 48, "C7": 52, "Am7": 57}
    for (b, k, d), v in zip(a, V):
        s.add("box", k + 12, b, max(d, 1.5), v)
        s.add("cel", k + 12, b, max(d, 1.5), v - 12, db=-5)
        if d >= 2 and b == 6:
            for i, q in enumerate((81, 84, 89)):   # 轉一圈
                s.add("glk", q, 8 + i, 1.4, 70)
    for (b, k, d), v in zip(a, V):
        g = d * (.94 if d < 3 else .9)
        s.add("vln", k + 12, b + 24, g, v, **(LONG if d >= 3 else {}))
        s.add("vln", k, b + 24, g, v - 8, db=-5, **(LONG if d >= 3 else {}))
        s.add("flute", k + 12, b + 24, g, v - 4, db=-3, **(LONG if d >= 3 else {}))
        s.add("box", k + 24 if k < 70 else k + 12, b + 24, max(d, 1.2), v - 14, db=-6)
        s.add("glk", k + 24, b + 24, max(d, 1), v - 20, db=-3)
    for b, k, d in [(24, 57, 3), (27, 60, 3), (30, 65, 3), (33, 64, 3), (36, 60, 3), (39, 62, 3), (42, 64, 3), (45, 65, 2.4)]:   # 中提琴的對旋律
        s.add("clar", k, b, d * .96, 80, db=-5)
    for bar in range(16):
        b, c = bar * 3, at(bar * 3)
        full = bar >= 8
        r = lo[c]
        r = r - 12 if (r > 52 and bar % 2 == 0) or r > 56 else r
        s.add("bas", r, b, .9, 92 if full else 84); s.add("dbl", r if r < 50 else r - 12, b, 1.4, 84 if full else 74)
        for q in (1, 2):
            if bar == 15 and q == 2:
                continue
            for k in PAD[c]:
                s.add("piz", k, b + q, .35, 78 if full else 72)
                if full:
                    s.add("harp", k, b + q, .6, 66, db=-4)
        if full:
            for k in PAD[c]:
                s.add("str", k, b, 0, 82, end=b + (3.05 if bar < 15 else 2.2), db=1)
            s.add("kik", 36, b, .4, 74)
            if bar < 15:
                s.add("brs", 38, b + 1, .3, 58); s.add("brs", 38, b + 2, .3, 62)
        s.add("tri", 81, b + (0 if bar % 4 == 0 else 1), 1, 74 if bar % 4 == 0 else 48)
    for i, k in enumerate(PENTA[:12]):             # 豎琴把音樂盒那段接到整團
        s.add("harp", k, 22 + i / 6, 1.4, 64 + i * 2)
    for i, k in enumerate((77, 81, 84, 89)):
        s.add("glk", k, 45.5 + i * .5, 1.2, 66 - i * 3)
    return s.damp(RING, QUIET)


def night(seed=24):
    """晚安：只有音樂盒、豎琴和一層很薄的弦樂，句尾慢下來。5 小節，19 秒。"""
    s = kit(Song([(0, 66), (5, 66), (7.5, 60), (8.5, 66), (13, 63), (16, 56), (20, 54)], 20, seed=seed, human=.007))
    ch = [(0, "F9"), (2, "C"), (4, "Dm7"), (6, "F9"), (8, "F/A"), (9, "Bb6"), (10, "C"), (12, "F9")]
    at = chords(ch)
    nx = lambda b: next((c[0] for c in ch if c[0] > b + .01), 20)
    for (b, k, d), v in zip(tune(), V):
        s.add("box", k + 12, b, max(d * 1.2, 1.5), v - 12)
    for i in range(28):                            # 左手
        b = i / 2
        r = ARP[at(b)]
        s.add("low", r[(1, 3, 4, 3)[i % 4]], b, min(1.8, max(nx(b) - b, .6)), 74 - (10 if i % 2 else 0) + (4 if i % 4 == 0 else 0))
    for i, k in enumerate((53, 60, 65, 67, 72, 77)):
        s.add("low", k, 14.2 + i * .42, 3, 68 - i * 2)
    s.add("box", 81, 17, 2.4, 62); s.add("box", 89, 17.6, 2.4, 54)
    for b, c in ch:
        for k in PAD[c]:
            s.add("str", k, b, 0, 72, end=min(nx(b), 18) + .06, db=1)
    for b, k, d in [(0, 41, 2), (2, 40, 2), (4, 50, 2), (6, 41, 2), (8, 45, 1), (9, 46, 1), (10, 48, 2), (12, 41, 5)]:
        s.add("harp", k, b, d, 72, db=-1)
    for b, ks in [(6, (72, 77, 79)), ]:
        for i, k in enumerate(ks):
            s.add("harp", k, b + .5 + i * .5, 2, 56)
    return s.damp(RING, QUIET)


ALL = dict(home=home, clinic=clinic, ball=ball, night=night)
LOUD = dict(home=-18, clinic=-18, ball=-18, night=-20)   # 晚安刻意小聲一點
ROOM = dict(home=dict(rt=1.15, seed=5), clinic=dict(rt=1.5, seed=6, hi=4500), ball=dict(rt=1.7, seed=7), night=dict(rt=1.9, seed=8, hi=4000))


def render(name):
    s = ALL[name]()
    return s, s.mix(room(**ROOM[name]), table=True)
