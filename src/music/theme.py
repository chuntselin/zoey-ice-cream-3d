"""主題曲〈小羽的冰淇淋車〉：前奏 2 小節 → A → A → B → A → 尾奏 4 小節，共 22 小節，循環。"""
import numpy as np

from mix import Song, room
from score import ARP, BEATS, BPM, PAD, PENTA, SWING, chords, honk, island, melody, strum
from voice import opts

DR, BR = (128, 0), (128, 40)
CH = [(0, "F"), (4, "Gm7"), (6, "C7"),
      (8, "F"), (11, "C7"), (12, "F"), (16, "F"), (17, "Bb6"), (18, "C"), (20, "F"), (23, "C7"),
      (24, "F"), (26, "C"), (28, "Dm7"), (30, "Am7"), (32, "F"), (33, "Bb6"), (34, "C"), (36, "F"),
      (40, "Bb6"), (44, "F"), (48, "Dm7"), (50, "Gm7"), (52, "C7s"), (54, "C7"),
      (56, "F"), (58, "C"), (60, "Dm7"), (62, "Am7"), (64, "F"), (65, "Bb6"), (66, "C"), (68, "F"),
      (72, "Bb"), (74, "C"), (76, "Am7"), (78, "Dm7"), (80, "Gm7"), (82, "C7"), (84, "F9")]
BASS = [(0, 53, .8), (2, 48, .8), (4, 43, .8), (5.5, 46, .4), (6, 48, .8), (7, 50, .4), (7.5, 52, .4),
        (8, 53, .8), (10, 48, .8), (11, 52, .8), (12, 53, .8), (14, 57, .8), (15, 55, .7), (16, 53, .8), (17, 46, .8), (18, 48, 1.2), (19.5, 48, .4),
        (20, 53, .8), (22, 48, .8), (23, 52, .7),
        (24, 53, 1.2), (25.5, 53, .4), (26, 52, 1.2), (27.5, 52, .4), (28, 50, 1.2), (29.5, 50, .4), (30, 48, 1.2), (31.5, 48, .4),
        (32, 45, .85), (33, 46, .85), (34, 48, 1.2), (35.5, 48, .4), (36, 53, 1.2), (38, 45, .8), (39, 48, .8),
        (40, 46, 2.6), (43, 46, .8), (44, 45, 2.6), (47, 48, .8), (48, 50, 1.6), (50, 43, 1.6), (52, 48, 1.6), (54, 48, .8), (55, 50, .4), (55.5, 52, .4),
        (56, 53, 1.2), (57.5, 53, .4), (58, 52, 1.2), (59.5, 52, .4), (60, 50, 1.2), (61.5, 50, .4), (62, 48, 1.2), (63.5, 48, .4),
        (64, 45, .85), (65, 46, .85), (66, 48, 1.2), (67.5, 48, .4), (68, 53, .5),
        (72, 46, 1.2), (73.5, 46, .4), (74, 48, 1.2), (75.5, 48, .4), (76, 45, 1.2), (77.5, 45, .4), (78, 50, 1.2), (79.5, 50, .4),
        (80, 43, 1.2), (81.5, 43, .4), (82, 48, 1.2), (83.5, 48, .4), (84, 53, 1.6)]
# 旋律樂器：每段誰吹、差幾個八度
LEAD = ("rec", "flute", "clar", "whis", "flute2")
VEL = {1: (98, 82, 86, 100, 86, 90, 102), 2: (98, 80, 98, 80, 88, 94, 96)}


def build(seed=5):
    s = Song(BPM, BEATS, swing=SWING, seed=seed)
    t = s.track
    # 主旋律
    t("rec", (0, 74), -1, pan=-.04, width=.5, eq=[("hp", 300), ("pk", 3200, -2), ("hs", 6500, -4)], rev=-13, at=10, flat=.8, true=1, rel=.16)
    t("flute", (0, 73), -5, pan=.10, width=.7, eq=[("hp", 300), ("hs", 6000, -3)], rev=-12, at=10, flat=.6, true=1, rel=.18)
    t("clar", (0, 71), -0.5, pan=-.06, width=.5, eq=[("hp", 180), ("pk", 1500, -3, 1.0), ("lp", 4200)], rev=-13, at=10, rel=.15, vib=(7, 4.9, .3), drift=3, lp=2600)
    t("whis", (0, 78), -6, pan=.06, width=.5, eq=[("hp", 400), ("lp", 7000)], rev=-11, at=10, flat=.6, true=1, rel=.15)
    t("flute2", (0, 73), -9, pan=.28, width=.7, eq=[("hp", 300), ("hs", 6000, -3)], rev=-12, at=10, flat=.6, true=1, rel=.18)
    t("glk", (0, 9), -8, pan=.18, width=1, eq=[("hp", 500), ("hs", 5000, -5), ("lp", 10000)], rev=-10, rel=1.2)
    # 伴奏
    t("uke", (8, 24), -8.5, pan=-.34, eq=[("hp", 170), ("pk", 1100, -2, .8), ("pk", 3000, 1.5, .8), ("hs", 7000, -4)], rev=-17, body=-4, rel=.09, att=2)
    t("nyl", (0, 24), -6.5, pan=.36, eq=[("hp", 130), ("hs", 6000, -4)], rev=-15, rel=.3, att=2)
    t("pizz", (0, 45), -3.5, pan=0, width=.35, eq=[("hp", 60), ("pk", 250, -1.5, .8), ("hs", 4000, -3)], rev=-20, rel=.25)
    t("dbl", (0, 32), -5.5, pan=0, eq=[("hp", 55), ("lp", 2200)], rev=None, rel=.12)
    t("mar", (0, 12), -9.5, pan=.26, width=.6, eq=[("hp", 160), ("hs", 5000, -3)], rev=-15, rel=.4)
    t("str", (0, 49), -14.5, width=1, eq=[("hp", 210), ("lp", 3800)], rev=-11, at=20, rel=.7)
    t("cl2", (0, 71), -8, pan=-.22, width=.5, eq=[("hp", 180), ("lp", 3000)], rev=-13, at=10, rel=.18, vib=(6, 4.7, .35), drift=3, lp=1900)
    t("harp", (0, 46), -12.5, pan=.12, width=.8, eq=[("hp", 160), ("hs", 5000, -3)], rev=-11, rel=1.2)
    t("hornA", (0, 59), -2, pan=-.12, width=.4, eq=[("hp", 180), ("lp", 3000)], rev=-13, rel=.07, lp=2400)
    t("hornB", (0, 21), -6, pan=-.12, width=.4, eq=[("hp", 180), ("lp", 2800)], rev=-13, rel=.07, lp=2200)
    # 打擊
    t("shk", DR, -15.5, pan=.30, width=.5, eq=[("hp", 2500), ("lp", 9000), ("hs", 6500, -5)], rev=-16, drum=True)
    t("wood", DR, -12, pan=-.24, width=.4, eq=[("hp", 300), ("lp", 6000)], rev=-13, drum=True)
    t("kick", BR, -7, width=.2, eq=[("hp", 45), ("pk", 90, 1.5), ("lp", 3000)], rev=None, drum=True)
    t("brsh", BR, -11, pan=.05, width=.6, eq=[("hp", 200), ("lp", 8000)], rev=-14, drum=True)
    t("clap", DR, -6.5, pan=0, width=1, eq=[("hp", 400), ("hs", 5000, -3)], rev=-10, drum=True)
    t("tri", DR, -20, pan=.3, eq=[("hp", 1500), ("lp", 9500), ("hs", 6000, -4)], rev=-11, drum=True)
    t("tree", DR, -21, pan=.1, width=1, eq=[("hp", 1500), ("lp", 9000), ("hs", 6000, -4)], rev=-10, at=220, drum=True)

    # ---- 主旋律 ----
    pos = {}
    for b, k, d, ch, ln, sec in melody():
        i = pos[ln] = pos.get(ln, -1) + 1
        v = VEL[1 if ln in (1, 3, 7) else 2][i] if sec != "B" else 92 + (6 if i in (1, 4) else 0)
        if ln == 6:
            v = (88, 82, 80, 86, 92, 98, 104)[i]
        g = d * (.80 if d == 1 else .92 if d < 1 else .88)
        long = dict(dyn=((0, -1.5), (.25, 0), (.7, -.5), (1, -4))) if d >= 2 else {}
        if sec == "B":
            s.add("clar", k, b, g * 1.04, v, **long)
            s.add("flute", k + 12, b, g, v - 10, db=-5, **long)
            continue
        s.add("rec", k + 12, b, g, v, **long)
        s.add("flute", k + 12, b, g, v - 4, db=0 if sec == "A1" else 1, **long)
        if sec == "A2":
            s.add("glk", k + 24, b, max(g, .9), 78 if d < 1 else 84)
        if sec == "A3":
            s.add("whis", k + 12, b, g, v - 4, **long)
            s.add("glk", k + 24, b, max(g, .9), 80 if d < 1 else 86, db=-1)
    # A3 的二部：低三度左右的長笛，像兩個小朋友一起唱
    for b, k, d in [(56, 72, 1), (57, 69, .5), (57.5, 72, .5), (58, 76, 1), (59, 76, .5), (59.5, 79, .5), (60, 81, 2),
                    (64, 77, .5), (64.5, 74, .5), (65, 77, .5), (65.5, 74, .5), (66, 76, 1), (67, 76, 1), (68, 72, 1)]:
        s.add("flute2", k, b, d * .85, 86)

    # ---- 叭噗 ----
    for b in (2, 14, 30, 62):
        for tr in ("hornA", "hornB"):
            honk(s, tr, b, db=-1.5 if b == 62 else 1 if b == 2 else 0)

    # ---- 烏克麗麗 ----
    at = chords(CH)
    for bar in range(22):
        b = bar * 4
        if 10 <= bar < 14 or bar in (17, 21):
            continue
        v = {0: 80, 1: 78}.get(bar, 68 if bar < 6 else 74 if bar < 10 else 78 if bar < 18 else 70)
        if bar < 6 and bar > 1:                    # A1 刷得疏一點，讓人先聽清楚旋律
            island(s, "uke", at, b, v, hits=((0, 0, 0), (1, 0, 5), (1.5, 1, -2), (2.5, 1, 0), (3, 0, 4)))
        else:
            island(s, "uke", at, b, v)
    strum(s, "uke", "F", 68, 68.9, 82)
    strum(s, "uke", "F9", 84, 86.6, 74, spread=.05)
    # 尼龍吉他：B 段分散和弦，A3 補右邊
    for b0, n, vel in ((40, 16, 70), (72, 12, 62)):
        for i in range(n * 2):
            b = b0 + i / 2
            a = ARP[at(b)]
            nx = next(c[0] for c in CH + [(88, "")] if c[0] > b + .01)
            s.add("nyl", a[(1, 3, 4, 3, 5, 4, 3, 4)[i % 8]], b, min(1.2, nx - b), vel + (6 if i % 4 == 0 else 0) - (0 if i % 2 == 0 else 6))
    # ---- 低音 ----
    for b, k, d in BASS:
        soft = -2 if 40 <= b < 55 else 1.5 if b < 8 else 0
        s.add("pizz", k, b, d, 88, db=soft)
        s.add("dbl", k - 12 if k >= 50 else k, b, d, 80, db=soft - (3 if k < 50 else 0))
    # ---- 馬林巴 ----
    for bar in [0, 1, *range(6, 10), *range(14, 17), *range(18, 21)]:
        for o, i, j in ((0, 3, 4), (1.5, 2, 4), (3, 3, 5)):
            a = ARP[at(bar * 4 + o)]
            for k in (a[i], a[j]):
                s.add("mar", k, bar * 4 + o, .6, 76 if o else 82)
    for b, k in [(38, 65), (38.5, 67), (39, 69), (39.5, 72), (10, 60), (10.5, 65), (20.5, 69), (21, 72), (21.5, 77)]:
        s.add("mar", k, b, .5, 80, db=2)
    # ---- 弦樂鋪底 ----
    tab = [c for c in CH if 24 <= c[0]]
    for (b, c), nx in zip(tab, [x[0] for x in tab[1:]] + [87.5]):
        e = 68.6 if b == 68 else nx
        for k in PAD[c]:
            s.add("str", k, b, 0, 84, end=e + .06, db=(0 if b < 40 else 1.5 if b < 56 else 1 if b < 72 else 0) + (2 if 52 <= b < 56 else 0))
    # ---- 單簧管的對旋律（跟低音平行十度）----
    for b, k, d in [(24, 69, 1.9), (26, 67, 1.9), (28, 65, 1.9), (30, 64, 1.9), (32, 60, .95), (33, 62, .95), (34, 64, 1.9), (36, 65, 1.9), (38, 69, .9), (39, 67, .9),
                    (56, 69, 1.9), (58, 67, 1.9), (60, 65, 1.9), (62, 64, 1.9), (64, 60, .95), (65, 62, .95), (66, 64, 1.9), (68, 65, .6)]:
        s.add("cl2", k, b, d, 84)
    # ---- 亮晶晶 ----
    for b, k, v in [(6, 79, 70), (6.5, 82, 72), (7, 84, 76), (7.5, 86, 74), (22, 81, 74), (22.5, 84, 74), (23, 91, 76),
                    (43, 86, 74), (47, 84, 74), (47.5, 84, 70)]:  # 一座島：叮；兩座島：叮叮
        s.add("glk", k, b, 1.2, v)
    for n in range(14):                            # 疊高高之後，豎琴一路滑上去接回主題
        s.add("harp", ((55,) + PENTA)[n], 54 + n / 7, 1.5, 62 + n * 2)
    s.add("tree", 84, 53, 2.6, 80)
    # ---- 尾奏：音樂盒般的鐵琴＋口哨再唱一次勾子，最後走回主音 ----
    for (b, k, d), v in zip([(72, 65, 1), (73, 62, .5), (73.5, 65, .5), (74, 69, 1), (75, 67, .5), (75.5, 70, .5), (76, 72, 2.6),
                             (80, 65, .5), (80.5, 62, .5), (81, 65, 1), (82, 67, .5), (82.5, 70, .5), (83, 72, 1), (84, 77, 2.4)],
                            (92, 78, 82, 94, 82, 88, 98, 88, 78, 90, 84, 90, 96, 98)):
        s.add("whis", k + 12 if k < 77 else k, b, d * .88, v, db=2)
        s.add("glk", k + 24 if k < 77 else k + 12, b, max(d, .9), v - 10, db=1)
    for b, k, d in [(78, 81, .5), (78.5, 84, .5), (79, 81, .9), (84, 81, 2), (84, 84, 2)]:
        s.add("glk", k, b, max(d, 1), 70, db=-1)
    s.add("tri", 81, 86, 1, 84)
    s.add("tri", 81, 86.5, 1.4, 78)
    # ---- 打擊 ----
    for bar in range(22):
        b = bar * 4
        full = 6 <= bar < 10 or 14 <= bar < 17 or 18 <= bar < 21
        if bar in (17, 21):
            continue
        for i in range(8):
            if 10 <= bar < 14 and i % 2:
                continue
            s.add("shk", 70 if i % 2 else 69, b + i / 2, .3, (70, 52, 84, 56, 70, 52, 84, 58)[i], db=-3 if 10 <= bar < 14 else 0 if full else -1.5)
        if not 10 <= bar < 14:
            for o, k, v in ((1, 76, 80), (1.5, 77, 66), (3, 76, 78), (3.5, 77, 64)) if bar % 2 == 0 else ((1, 76, 80), (2.5, 77, 66), (3, 76, 78)):
                s.add("wood", k, b + o, .3, v)
        if full:
            for o, v in ((0, 84), (2, 78), (2.5, 60)):
                s.add("kick", 36, b + o, .5, v)
            for o in (1, 3):
                s.add("brsh", 38, b + o, .5, 78)
    s.add("kick", 36, 68, .5, 92)
    s.add("kick", 36, 84, .5, 80)
    for b, v in ((69, 92), (70, 94), (71, 98)):    # 跟著小羽拍拍手：樂隊停下來，只剩拍手
        s.add("clap", 39, b, .5, v)
        s.add("clap", 39, b, .5, v - 12, db=-4, shift=.017, cents=-120)
    for b in (73, 75, 77, 79, 81, 83):
        s.add("clap", 39, b, .5, 78, db=-6)
    return s.damp({"glk", "harp", "nyl", "mar"}, quiet=("shk", "wood", "kick", "brsh", "clap", "tri", "tree"))


IR = dict(rt=1.15, seed=3)


def render(karaoke=False):
    """karaoke：拿掉主旋律和跟著它走的鐵琴、二部，其他完全一樣（同一個亂數種子）。"""
    s = strip(build()) if karaoke else build()
    return s, s.mix(room(**IR), table=True)


def strip(s):
    k = {round(m[0], 3) for m in melody()}
    keep = []
    for e, l in zip(s.ev, s.log):
        nm, b = l[0], round(l[5], 3)
        if nm in ("rec", "flute", "clar", "flute2") or (nm in ("whis", "glk") and b in k and not (nm == "glk" and b in (43, 47, 47.5))):
            if not (nm == "glk" and l[1] in (81, 84, 91) and b in (22, 22.5, 23)):
                continue
        keep.append((e, l))
    s.ev, s.log = [x[0] for x in keep], [x[1] for x in keep]
    return s
