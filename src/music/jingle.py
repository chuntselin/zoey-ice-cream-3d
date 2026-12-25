"""短音效：全部用主題曲的勾子（小羽的冰淇淋車 = F D F A G Bb C）做成，最後都落在溫暖的 F 和弦。"""
from mix import Song, room
from score import PENTA, strum

DR, BR, OK = (128, 0), (128, 40), (128, 48)
# 勾子濃縮版：（拍, 音, 拍長）；最後補上主音 F'，變成「登—登！」
FAST = [(0, 65, .5), (.5, 62, .25), (.75, 65, .25), (1, 69, .5), (1.5, 67, .25), (1.75, 70, .25), (2, 72, .5), (2.5, 77, 2.4)]
VEL = (92, 80, 84, 96, 86, 92, 100, 108)


def band(s):
    """音效共用的樂器。db 相對主旋律。"""
    t = s.track
    t("flute", (0, 73), 0, pan=.06, width=.7, eq=[("hp", 300), ("hs", 6000, -3)], rev=-12, at=10, flat=.6, true=1, rel=.25)
    t("rec", (0, 74), -2, pan=-.06, width=.5, eq=[("hp", 300), ("pk", 3200, -2), ("hs", 6500, -4)], rev=-12, at=10, flat=.8, true=1, rel=.2)
    t("clar", (0, 71), -1, pan=-.14, width=.5, eq=[("hp", 180), ("pk", 1500, -3, 1.0), ("lp", 4200)], rev=-13, at=10, rel=.15, vib=(7, 5, .3), lp=2800)
    t("whis", (0, 78), -4, pan=.12, width=.5, eq=[("hp", 400), ("lp", 7000)], rev=-12, at=10, flat=.6, true=1, rel=.2)
    t("oca", (0, 79), -2, pan=0, eq=[("hp", 250), ("lp", 6000)], rev=-11, at=10, flat=.7, true=1, rel=.2)
    t("glk", (0, 9), -5, pan=.16, eq=[("hp", 500), ("hs", 5000, -5), ("lp", 10000)], rev=-10, rel=1.6)
    t("cel", (0, 8), -5, pan=-.14, width=.8, eq=[("hp", 300), ("hs", 6000, -3)], rev=-10, rel=1.2)
    t("box", (0, 10), -4, pan=.05, eq=[("hp", 300), ("hs", 6000, -4)], rev=-10, rel=1.4)
    t("xyl", (0, 13), -9, pan=.24, width=.6, eq=[("hp", 300), ("hs", 5000, -4)], rev=-13, rel=.3)
    t("mar", (0, 12), -5, pan=.2, width=.7, eq=[("hp", 150), ("hs", 5000, -3)], rev=-13, rel=.4)
    t("piz", (0, 45), -5, pan=-.1, width=.8, eq=[("hp", 120), ("hs", 5000, -2)], rev=-12, rel=.3)
    t("bas", (0, 45), -4, width=.35, eq=[("hp", 60), ("hs", 4000, -3)], rev=-18, rel=.3)
    t("dbl", (0, 32), -7, eq=[("hp", 55), ("lp", 2200)], rev=None, rel=.2)
    t("uke", (8, 24), -9, pan=-.3, eq=[("hp", 170), ("pk", 3000, 1.5, .8), ("hs", 7000, -4)], rev=-14, body=-4, rel=.12, att=2)
    t("harp", (0, 46), -9, pan=.1, width=.9, eq=[("hp", 160), ("hs", 5000, -3)], rev=-10, rel=1.6)
    t("str", (0, 48), -10, width=1, eq=[("hp", 200), ("lp", 5200)], rev=-11, at=20, rel=.45)
    t("slo", (0, 49), -10, width=1, eq=[("hp", 200), ("lp", 4200)], rev=-10, at=20, rel=.9)
    t("hrn", (0, 60), -9, pan=.1, width=.8, eq=[("hp", 150), ("lp", 4200)], rev=-10, at=10, rel=.4)
    t("tpt", (0, 56), -9, pan=-.12, width=.5, eq=[("hp", 250), ("lp", 5000), ("pk", 2500, -3, .8)], rev=-10, rel=.18, lp=3600)
    t("ahh", (0, 52), -11, width=1, eq=[("hp", 220), ("lp", 4500)], rev=-9, at=20, rel=.8)
    t("honA", (0, 59), 0, pan=-.1, width=.4, eq=[("hp", 180), ("lp", 3000)], rev=-14, rel=.07, lp=2400)
    t("honB", (0, 21), -4, pan=-.1, width=.4, eq=[("hp", 180), ("lp", 2800)], rev=-14, rel=.07, lp=2200)
    t("timp", (0, 47), -4, width=.6, eq=[("hp", 55), ("lp", 3000)], rev=-14, rel=.7)
    t("cym", OK, -15, width=1, eq=[("hp", 500), ("lp", 8000), ("hs", 5000, -5)], rev=-12, drum=True)
    t("snr", OK, -11, pan=.08, width=.6, eq=[("hp", 160), ("lp", 7000)], rev=-13, drum=True)
    t("kik", BR, -6, width=.2, eq=[("hp", 45), ("lp", 3000)], rev=-24, drum=True)
    t("clp", DR, -6, width=1, eq=[("hp", 400), ("hs", 5000, -3)], rev=-11, drum=True)
    t("wod", DR, -8, pan=-.24, width=.4, eq=[("hp", 300), ("lp", 6000)], rev=-13, drum=True)
    t("tri", DR, -17, pan=.3, eq=[("hp", 1500), ("lp", 9500), ("hs", 6000, -4)], rev=-11, drum=True)
    t("tre", DR, -19, width=1, eq=[("hp", 1500), ("lp", 9000), ("hs", 6000, -4)], rev=-10, at=220, drum=True)
    return s


def stab(s, tr, keys, beat, dur, vel, **k):
    for q in keys:
        s.add(tr, q, beat, dur, vel, **k)


def run(s, tr, keys, b0, b1, dur, v0, v1, **k):
    n = len(keys)
    for i, q in enumerate(keys):
        s.add(tr, q, b0 + (b1 - b0) * i / n, dur, round(v0 + (v1 - v0) * i / max(n - 1, 1)), **k)


RING = {"glk", "cel", "box", "harp", "mar", "xyl", "piz"}
QUIET = ("timp", "cym", "snr", "kik", "clp", "wod", "tri", "tre", "honB")


def clear_a(seed=11):
    """小樂團：長笛、撥弦、木琴一路往上，定音鼓一敲，整團落在 F，鐵琴灑亮片。"""
    s = band(Song(108, 5.6, loop=False, seed=seed, tail=.6))
    for (b, k, d), v in zip(FAST, VEL):
        s.add("flute", k + 12 if k < 77 else k + 12, b, d * .92, v, dyn=((0, 0), (.4, 0), (1, -7)) if d > 1 else ((0, 0), (1, 0)))
        s.add("rec", k + 12, b, d * .9 if d < 1 else 1.3, v - 4, dyn=((0, 0), (1, -6)) if d > 1 else ((0, 0), (1, 0)))
        s.add("glk", k + 24 if k < 77 else 89, b, 1.0 if d < 1 else 2.5, v - 14, db=0 if k < 77 else -2)
        s.add("piz", k, b, .5, v - 4)
        s.add("xyl", k + 12, b, .5, v - 8)
    for b, c, bass, d in [(0, (65, 69, 72), 53, .35), (1, (65, 69, 72), 57, .35), (1.5, (62, 67, 70), 55, .35), (2, (64, 70, 72), 48, .4)]:
        stab(s, "str", c, b, d, 88)
        s.add("bas", bass, b, .5, 92)
        s.add("dbl", bass - 12 if bass > 49 else bass, b, .4, 84)
    # 登！
    stab(s, "str", (65, 69, 72, 77), 2.5, 2.0, 96, db=3, dyn=((0, 0), (.35, -1), (1, -9)))
    stab(s, "hrn", (60, 65, 69), 2.5, 1.9, 92, db=3.5, dyn=((0, 0), (.4, -1), (1, -9)))
    s.add("hrn", 60, 2, .42, 84, db=2); s.add("hrn", 64, 2, .42, 84, db=2)
    stab(s, "piz", (65, 69, 72, 77), 2.5, .8, 100)
    s.add("bas", 41, 2.5, 1.4, 104); s.add("dbl", 41, 2.5, 1.6, 96); s.add("bas", 53, 2.5, 1.2, 90)
    s.add("timp", 48, 2, .45, 84); s.add("timp", 41, 2.5, 1.8, 100)
    s.add("kik", 36, 2.5, .5, 92)
    s.add("cym", 59, 2.5, 2.0, 84)
    run(s, "harp", PENTA[:10], 1.98, 2.5, 1.2, 66, 92)
    run(s, "glk", (84, 81, 84, 89), 3.0, 4.0, 1.6, 82, 66, db=-1)
    run(s, "cel", (77, 81, 84, 86, 89), 3.12, 4.25, 1.4, 80, 64)
    s.add("tri", 81, 2.5, 1.8, 84)
    return s


def clear_b(seed=12):
    """玩具樂隊：單簧管和口哨吹、烏克麗麗刷、大家拍手，最後冰淇淋車「叭噗！」。"""
    s = band(Song(112, 5.2, loop=False, swing=.56, seed=seed, tail=.5))
    for (b, k, d), v in zip(FAST, VEL):
        d = min(d, .9)
        s.add("clar", k, b, d * .85, v)
        s.add("whis", k + 12, b, d * .85, v - 2)
        s.add("mar", k + 12, b, .5, v - 6)
    s.add("glk", 89, 2.5, 1.6, 88)
    for b, c, e, v in [(0, "F", .45, 88), (.5, "F", .95, 74), (1, "F", 1.45, 90), (1.5, "Gm7", 1.95, 80), (2, "C7", 2.45, 92), (2.5, "F", 3.2, 104)]:
        strum(s, "uke", c, b, e, v)
    for b, k in [(0, 53), (1, 48), (1.5, 43), (2, 48), (2.5, 53)]:
        s.add("bas", k, b, .45, 94); s.add("dbl", k - 12 if k > 49 else k, b, .4, 88)
    for b, v in [(0, 80), (.5, 54), (.75, 60), (1, 78), (1.5, 58), (1.75, 64), (2, 74), (2.125, 56), (2.25, 64), (2.375, 72), (2.5, 96)]:
        s.add("snr", 38, b, .3, v, db=0 if b in (0, 1, 2.5) else -3)
    for b in (0, 1, 2.5):
        s.add("kik", 36, b, .5, 90)
    for b, k in [(.5, 76), (.75, 77), (1.5, 76), (1.75, 77)]:
        s.add("wod", k, b, .3, 80)
    for b in (2, 2.5):
        s.add("clp", 39, b, .5, 96); s.add("clp", 39, b, .5, 84, db=-4, shift=.016, cents=-130)
    honk_at(s, 3.25, .42, .62)
    s.add("tri", 81, 4.35, 1, 90); s.add("tri", 81, 4.6, 1, 84)
    s.add("glk", 84, 4.35, 1, 74); s.add("glk", 89, 4.6, 1.2, 74)
    return s


def honk_at(s, b, a, c, db=0):
    for tr in ("honA", "honB"):
        s.add(tr, 60, b, a, 96, db=db, scoop=(-140, 80), fall=(-35, 60))
        s.add(tr, 57, b + a + .06, c, 92, db=db - .5, scoop=(60, 60), fall=(-110, 140))


def clear_c(seed=13):
    """魔法音樂盒：音樂盒和鋼片琴唱勾子，豎琴往上滑，合唱輕輕「啊——」。沒有鼓，安靜的房間也能用。"""
    s = band(Song(104, 5.6, loop=False, seed=seed, tail=.9))
    for (b, k, d), v in zip(FAST, VEL):
        s.add("box", k + 12, b, 1.6 if d < 1 else 3, v, db=1.5)
        s.add("cel", k + 12, b, 1.4 if d < 1 else 3, v - 4, db=1)
        s.add("glk", k + 12 if k < 77 else 89, b, 1.6, v - 22, db=-2)
    for b, ks in [(0, (53, 60, 65, 69)), (1, (57, 60, 65, 72)), (1.5, (55, 62, 67, 70)), (2, (48, 58, 64, 70))]:
        for i, k in enumerate(ks):
            s.add("harp", k, b, 1.4, 76 - i * 4, shift=i * .018, db=-2)
    run(s, "harp", PENTA[:11], 2.05, 2.6, 2.0, 68, 90)
    stab(s, "ahh", (60, 65, 72), 0, 2.0, 74, dyn=((0, -8), (1, 0)))
    stab(s, "ahh", (65, 69, 72, 77), 2.42, 2.5, 90, dyn=((0, -3), (.25, 0), (1, -10)))
    stab(s, "slo", (62, 67, 70), 1.4, 1.05, 80)
    stab(s, "slo", (60, 65, 69, 72), 2.45, 2.4, 90, dyn=((0, -2), (.3, 0), (1, -10)))
    s.add("dbl", 41, 2.5, 2.2, 88); s.add("bas", 41, 2.5, 1.4, 84)
    s.add("tre", 84, 1.9, 2.2, 84)
    run(s, "cel", (81, 84, 89, 93), 3.0, 4.2, 1.6, 78, 60)
    run(s, "box", (77, 81, 84, 89), 3.15, 4.35, 1.6, 74, 58)
    return s


def island(seed=14):
    """整座島完成：法國號和小號唱勾子，弦樂、定音鼓、小鼓一起往上，最後整團大和弦、鐵琴和豎琴灑花。"""
    s = band(Song([(0, 126), (6.6, 126), (8, 112), (12, 112)], 11.2, loop=False, seed=seed, tail=1.0))
    hook = [(0, 65, 1), (1, 62, .5), (1.5, 65, .5), (2, 69, 1), (3, 67, .5), (3.5, 70, .5), (4, 72, 1.9)]
    tail = [(6, 70, .5), (6.5, 72, .5), (7, 74, .5), (7.5, 76, .5), (8, 77, 3.0)]
    for (b, k, d), v in zip(hook + tail, (96, 84, 88, 100, 88, 94, 102, 90, 94, 98, 102, 110)):
        dy = ((0, 0), (.3, -.5), (1, -8)) if d > 2 else ((0, 0), (1, -2)) if d > 1 else ((0, 0), (1, 0))
        s.add("tpt", k, b, d * .86, v, dyn=dy)
        s.add("hrn", k, b, d * .92, v, db=3, dyn=dy)
        s.add("flute", k + 12, b, d * .9, v - 4, db=-3, dyn=dy)
        s.add("glk", k + 24 if k < 74 else k + 12, b, max(d, .9), v - 16, db=-2)
        s.add("xyl", k + 12, b, .5, v - 12, db=-2)
    # 法國號二部
    for b, k, d, v in [(0, 60, 1, 86), (1, 57, .5, 78), (1.5, 60, .5, 80), (2, 64, 1, 88), (3, 64, .5, 80), (3.5, 64, .5, 84), (4, 69, 1.9, 90),
                       (6, 67, .5, 82), (6.5, 69, .5, 84), (7, 70, .5, 88), (7.5, 72, .5, 92), (8, 72, 3, 98), (8, 69, 3, 94)]:
        s.add("hrn", k, b, d * .92, v, db=1, dyn=((0, 0), (.3, -.5), (1, -8)) if d > 2 else ((0, 0), (1, 0)))
    for b, e, ks in [(0, 2, (57, 65, 69)), (2, 4, (60, 64, 67)), (4, 6, (57, 62, 65)), (6, 7, (58, 62, 67)), (7, 8, (58, 64, 67)), (8, 11, (60, 65, 69, 72, 77))]:
        stab(s, "str", ks, b, e - b + .05, 88 if b < 8 else 100, dyn=((0, -2), (1, 0)) if b < 8 else ((0, 0), (.3, -.5), (1, -9)))
    for b, k in [(0, 53), (1, 48), (2, 52), (3, 48), (4, 50), (5, 45), (6, 46), (7, 48), (8, 41)]:
        s.add("bas", k, b, .8 if b < 8 else 2, 94 if b < 8 else 106); s.add("dbl", k - 12 if k > 49 else k, b, .8 if b < 8 else 2.4, 88)
    for i in range(8):                             # 定音鼓滾奏漸強
        s.add("timp", 48, 6 + i / 4, .24, 62 + i * 5, db=-2)
    s.add("timp", 41, 0, .8, 88); s.add("timp", 41, 8, 2.4, 106)
    for i, b in enumerate([0, .5, .75, 1, 1.5, 1.75, 2, 2.5, 2.75, 3, 3.25, 3.5, 3.75, 4, 4.5, 4.75, 5, 5.5, 5.75] + [6 + j / 6 for j in range(12)] + [8]):
        s.add("snr", 38, b, .2, 88 if b in (0, 8) else 64 if b % 1 == 0 else 52 if b < 6 else 50 + (b - 6) * 16, db=-1)
    for b in (0, 2, 4, 8):
        s.add("kik", 36, b, .5, 88)
    s.add("cym", 59, 8, 3, 92, db=1); s.add("cym", 59, 0, 1.6, 66)
    run(s, "harp", (53, 57, 60, 65, 69, 72, 77), 4, 5.2, 1.6, 74, 86)
    run(s, "harp", PENTA[:12], 6.9, 8, 1.4, 66, 94)
    run(s, "glk", (84, 86, 89, 91, 84, 86, 89, 91, 93), 8.5, 10.4, 1.6, 80, 60, db=-1)
    run(s, "cel", (77, 81, 84, 89, 81, 84, 89, 93), 8.6, 10.6, 1.6, 82, 60)
    s.add("tri", 81, 8, 2, 88)
    s.add("tre", 84, 7.2, 3, 84)
    return s


def friend(seed=15):
    """認識新動物：勾子的開頭三個音蹦蹦跳跳，接最後的「車」，像在揮手說哈囉。"""
    s = band(Song(126, 2.6, loop=False, seed=seed, tail=.5))
    for (b, k, d), v in zip([(0, 65, .25), (.25, 62, .25), (.5, 65, .25), (.75, 69, .5), (1.25, 72, 1.1)], (88, 80, 86, 96, 102)):
        s.add("mar", k + 12, b, .5, v, db=1)
        s.add("piz", k, b, .3, v - 4, db=1)
        s.add("oca", k + 12, b, d * .82, v - 2, skip=25, **(dict(dyn=((0, 0), (1, -7))) if d > 1 else {}))
        s.add("glk", k + 24, b, .9, v - 18, db=-2)
    for b, c, e, v in [(0, "F", .2, 82), (.75, "F", 1.15, 86), (1.25, "F", 2.3, 98)]:
        strum(s, "uke", c, b, e, v)
    for b, k in [(0, 53), (.75, 48), (1.25, 53)]:
        s.add("bas", k, b, .4, 92); s.add("dbl", k - 12 if k > 49 else k, b, .5, 84)
    s.add("wod", 76, .25, .2, 80); s.add("wod", 77, .5, .2, 76)
    s.add("glk", 93, 1.75, 1, 74, db=-2); s.add("glk", 96, 2.0, 1.2, 66, db=-3)
    return s


def dress(seed=16):
    """換上新衣服：豎琴往上刷，鋼片琴把勾子灑得亮晶晶，最後一圈閃光。"""
    s = band(Song(104, 4.6, loop=False, seed=seed, tail=.8))
    run(s, "harp", (53, 57, 60, 65, 67, 69, 72, 74, 77, 79, 81, 84), 0, .72, 1.8, 74, 88, db=2)
    hk = [(.75, 65, .25), (1.0, 62, .25), (1.25, 65, .25), (1.5, 69, .25), (1.75, 67, .25), (2.0, 70, .25), (2.25, 72, .25), (2.5, 77, 1.6)]
    for (b, k, d), v in zip(hk, VEL):
        s.add("cel", k + 12, b, 1.4 if d < 1 else 2.4, v, db=2)
        s.add("glk", k + 12 if k < 77 else 89, b, 1.2, v - 20, db=-2)
        s.add("box", k + 12, b, 1.2, v - 10, db=-2)
    stab(s, "slo", (60, 65, 67), .5, 2.0, 78, dyn=((0, -8), (1, 0)))
    stab(s, "slo", (60, 65, 67, 69, 72), 2.45, 1.7, 88, dyn=((0, -2), (.3, 0), (1, -9)))
    s.add("dbl", 41, 2.5, 1.6, 84); s.add("bas", 41, 2.5, 1.2, 82); s.add("bas", 53, 0, .8, 80)
    run(s, "cel", (89, 84, 91, 84, 89, 84, 93, 89), 2.75, 4.2, 1.0, 74, 54)
    run(s, "harp", (77, 81, 84, 89), 2.62, 3.1, 1.6, 76, 66)
    s.add("tre", 84, .3, 2.6, 88)
    s.add("tri", 81, 2.5, 1.6, 78)
    return s


def healed(seed=17):
    """看完診好起來了：單簧管輕輕唱「冰淇淋車」四個音，弦樂像抱抱一樣接住。"""
    s = band(Song(88, 3.0, loop=False, seed=seed, tail=.7))
    for (b, k, d), v in zip([(0, 69, .5), (.5, 67, .25), (.75, 70, .25), (1, 72, 1.5)], (88, 80, 84, 94)):
        dy = dict(dyn=((0, 0), (.35, 0), (1, -8))) if d > 1 else {}
        s.add("clar", k, b, d * .98, v, **dy)
        s.add("flute", k + 12, b, d * .96, v - 6, db=-6, **dy)
        s.add("box", k + 12, b, 1.4, v - 8, db=-3)
    for i, k in enumerate((45, 53, 60, 65)):
        s.add("harp", k, 0, .5, 78, shift=i * .02)
    for i, k in enumerate((46, 58, 62, 67)):
        s.add("harp", k, .5, .5, 74, shift=i * .015)
    for i, k in enumerate((53, 60, 65, 69, 72, 77, 81)):
        s.add("harp", k, 1, 2.2, 82 - i, shift=i * .035)
    stab(s, "slo", (60, 65, 69), 0, .5, 78)
    stab(s, "slo", (58, 62, 67), .5, .5, 82)
    stab(s, "slo", (60, 65, 69), 1, 1.7, 86, dyn=((0, 0), (.4, 0), (1, -9)))
    s.add("bas", 45, 0, .45, 84); s.add("bas", 46, .5, .45, 82); s.add("bas", 53, 1, 1.4, 88); s.add("dbl", 41, 1, 1.6, 84)
    s.add("glk", 89, 1.5, 1.4, 66, db=-2); s.add("glk", 93, 1.75, 1.4, 60, db=-3)
    return s


ALL = dict(clear_a=clear_a, clear_b=clear_b, clear_c=clear_c, island=island, friend=friend, dress=dress, healed=healed)


LEN = dict(clear_a=2.95, clear_b=2.95, clear_c=3.0, island=5.9, friend=1.6, dress=2.7, healed=2.2)
FADE = dict(clear_a=.9, clear_b=.35, clear_c=.9, island=1.1, friend=.4, dress=.8, healed=.8)


def render(name):
    s = ALL[name]().damp(RING, QUIET)
    return s, s.mix(room(rt=1.25, seed=4), table=True)
