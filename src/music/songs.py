"""路上、做冰品、地圖、遊樂園的十一首兒歌，真樂器版。旋律都是公眾領域；每首有一個自己的主角樂器，才不會二十座島聽起來都一樣。

跟主題曲同一組小樂隊、同一個房間。調性只用 F 大調和 C 大調，觸控音效（C D E G A）疊上去不會打架。
檔名 s_<代號>.mp3，代號跟遊戲裡的 SONG 一樣。
"""
import numpy as np

from arr import Chart, bass, hit, nt, pad, pluck, rep, ring, root, sing, tones, uke
from mix import SR, Song, kweight, room
from score import PENTA
from theme import IR

DR, BR = (128, 0), (128, 40)
RING = {"glk", "cel", "box", "harp", "nyl", "mar", "kal", "vib", "chi", "stk"}
QUIET = ("shk", "wood", "log", "clv", "kik", "brs", "tri", "cong", "hat", "clp", "tmb")
TITLE = dict(lou="Skip to My Lou", row="Row, Row, Row Your Boat", old="This Old Man", farm="Old MacDonald", mary="Mary Had a Little Lamb",
             twinkle="Twinkle, Twinkle, Little Star", john="Frère Jacques", weasel="Pop! Goes the Weasel", bridge="London Bridge",
             lav="Lavender's Blue", bun="Hot Cross Buns")
# 旋律（C 大調記譜；一格是一拍，六八拍的歌一拍等於附點四分音符）
TUNE = dict(
    lou="E C E:.5 E:.5 G D b D:.5 D:.5 F E C E:.5 E:.5 G D:.5 E:.5 F:.5 E:.5 D C",
    row="C C C:2/3 D:1/3 E E:2/3 D:1/3 E:2/3 F:1/3 G:2 c:1/3 c:1/3 c:1/3 G:1/3 G:1/3 G:1/3 E:1/3 E:1/3 E:1/3 C:1/3 C:1/3 C:1/3 G:2/3 F:1/3 E:2/3 D:1/3 C:2",
    old="G E G:2 G E G:2 A G F E D E F E:.5 F:.5 G C C C C:.5 D:.5 E:.5 F:.5 G:2 G D D F E D C:2",
    farm="C C C g a a g:2 E E D D C:3 g",
    mary="E D C D E E E:2 D D D:2 E G G:2 E D C D E E E E D D E D C:4",
    twinkle="C C G G A A G:2 F F E E D D C:2 G G F F E E D:2 G G F F E E D:2 C C G G A A G:2 F F E E D D C:2",
    john="C D E C C D E C E F G:2 E F G:2 G:.5 A:.5 G:.5 F:.5 E C G:.5 A:.5 G:.5 F:.5 E C C g C:2 C g C:2",
    weasel="C:2/3 C:1/3 D:2/3 D:1/3 E:1/3 G:1/3 E:1/3 C C:2/3 C:1/3 D:2/3 D:1/3 E C C:2/3 C:1/3 D:2/3 D:1/3 E:1/3 G:1/3 E:1/3 C A D:2/3 F:1/3 E C",
    bridge="G:1.5 A:.5 G F E F G:2 D E F:2 E F G:2 G:1.5 A:.5 G F E F G:2 D:2 G:2 E C:3",
    lav="C G G G F:.5 E:.5 D:.5 C:.5 C A A A:3 C G G G F:.5 E:.5 D:.5 C:.5 F E D C:3",
    bun="E:2 D:2 C:4 E:2 D:2 C:4 C C C C D D D D E:2 D:2 C:4")

VERSE = "E:.5 E:.5 C:.5 C:.5 E:.5 E:.5 G D:.5 D:.5 b:.5 b:.5 D:.5 D:.5 F E:.5 E:.5 C:.5 C:.5 E:.5 E:.5 G D:.5 E:.5 F:.5 E:.5 D C"   # lou 的主歌：同樣的旋律、比較密的節奏


def kit(s):
    t = s.track
    W = [("hp", 300), ("hs", 6000, -3)]
    # 吹的
    t("flute", (0, 73), -1.5, pan=.08, width=.7, eq=W, rev=-11, at=10, flat=.6, true=1, rel=.2, air=-27)
    t("whis", (0, 78), -3.5, pan=.05, width=.4, eq=[("hp", 400), ("lp", 6500)], rev=-11, at=10, flat=.6, true=1, rel=.16, air=-21, vib=(13, 5.3, .22))
    t("clar", (0, 71), -1, pan=-.12, width=.5, eq=[("hp", 180), ("pk", 1500, -3, 1.0), ("lp", 4200)], rev=-12, at=10, rel=.17, vib=(7, 4.9, .3), drift=3, lp=2600)
    t("bsn", (0, 70), -0.5, pan=.14, width=.6, eq=[("hp", 110), ("lp", 4200), ("pk", 420, 1.5, .8)], rev=-13, at=12, flat=.5, rel=.16)
    t("enh", (0, 69), -1, pan=-.1, width=.6, eq=[("hp", 200), ("lp", 4600), ("pk", 1100, -2, .9)], rev=-10, at=12, flat=.5, rel=.2)
    t("altr", ("real", "altrec"), -2, pan=-.05, width=.45, eq=[("hp", 320), ("hs", 5500, -3)], rev=-12, at=14, flat=.6, true=1, rel=.2)
    t("harmo", ("real", "harmonica"), -3, pan=0, width=.8, eq=[("hp", 260), ("pk", 3300, -7, .7), ("hs", 4200, -9), ("lp", 6000)], rev=-11, at=14, flat=.5, rel=.16)
    t("org", ("real", "organ"), -3, pan=0, width=.9, eq=[("hp", 220), ("lp", 6500)], rev=-12, at=8, rel=.12)
    # 敲的
    t("glk", (0, 9), -0.5, pan=.18, eq=[("hp", 500), ("hs", 5000, -6), ("lp", 9000)], rev=-10, rel=1.2)
    t("cel", (0, 8), -1, pan=-.08, width=.8, eq=[("hp", 250), ("hs", 3800, -5), ("lp", 9000)], rev=-10, rel=1.0)
    t("box", (0, 10), -1, pan=.04, eq=[("hp", 250), ("hs", 2900, -9), ("lp", 6500)], rev=-10, rel=1.4)
    t("mar", (0, 12), 0, pan=.2, width=.6, eq=[("hp", 150), ("hs", 5000, -3)], rev=-13, rel=.45)
    t("vib", ("real", "vibes"), -1, pan=.12, width=.8, eq=[("hp", 200), ("hs", 5000, -3)], rev=-12, rel=.7)
    t("chi", ("real", "chimes"), 0, pan=.16, width=.8, eq=[("hp", 220), ("hs", 5000, -3)], rev=-11, rel=1.2)
    t("kal", ("real", "kalimba"), 1.5, pan=-.18, width=.8, eq=[("hp", 200), ("hs", 6000, -3)], rev=-12, rel=.6)
    # 撥的
    t("uke", (8, 24), 2.5, pan=-.32, eq=[("hp", 170), ("pk", 1100, -2, .8), ("pk", 3000, 1, .8), ("hs", 6500, -4)], rev=-15, body=-4, rel=.12, att=2.5)
    t("nyl", (0, 24), 1.5, pan=.3, eq=[("hp", 120), ("hs", 6000, -4)], rev=-14, rel=.3, att=2)
    t("stk", ("real", "strum"), 4, pan=.32, width=.7, eq=[("hp", 180), ("pk", 2600, -2.5, .8), ("hs", 5000, -5)], rev=-14, rel=.22, att=2)
    t("harp", ("real", "harp"), 1.5, pan=.14, width=.9, eq=[("hp", 90), ("hs", 5000, -3)], rev=-12, rel=.9)
    t("piz", (0, 45), 0.5, pan=-.12, width=.8, eq=[("hp", 120), ("hs", 5000, -3)], rev=-12, rel=.3)
    t("bas", (0, 45), -.5, width=.35, eq=[("hp", 60), ("pk", 250, -1.5, .8), ("hs", 4000, -3)], rev=-19, rel=.28)
    t("dbl", (0, 32), -.5, eq=[("hp", 55), ("lp", 2000)], rev=None, rel=.15)
    # 拉的、墊的
    t("vln", (0, 48), -1.5, pan=-.1, width=.9, eq=[("hp", 250), ("lp", 5200), ("pk", 3000, -2)], rev=-10, at=14, rel=.28)
    t("str", (0, 49), 1, width=1, eq=[("hp", 200), ("lp", 3400)], rev=-10, at=20, rel=.8)
    t("ooh", (0, 53), 1, width=1, eq=[("hp", 220), ("lp", 2800)], rev=-9, at=20, rel=.9)
    t("acc", (0, 21), 1.5, pan=.1, width=.8, eq=[("hp", 200), ("lp", 3000)], rev=-12, at=14, rel=.14)
    # 打的
    t("shk", DR, 1, pan=.28, width=.5, eq=[("hp", 2500), ("lp", 8500), ("hs", 6500, -6)], rev=-15, drum=True)
    t("wood", ("real", "wood"), 0, pan=-.22, width=.5, eq=[("hp", 250), ("lp", 5500)], rev=-12, drum=True)
    t("log", ("real", "log"), 0, pan=.1, width=.5, eq=[("hp", 80), ("lp", 3000)], rev=-14, drum=True)
    t("cong", DR, 1, pan=.12, width=.5, eq=[("hp", 110), ("lp", 4500)], rev=-13, drum=True)
    t("kik", BR, 1, width=.2, eq=[("hp", 45), ("lp", 2200)], rev=None, drum=True)
    t("brs", BR, 1, pan=.05, width=.6, eq=[("hp", 200), ("lp", 7000)], rev=-13, drum=True)
    t("hat", BR, 1, pan=.2, width=.5, eq=[("hp", 1500), ("lp", 8000), ("hs", 5000, -5)], rev=-14, drum=True)
    t("clp", DR, 0, width=1, eq=[("hp", 400), ("hs", 4500, -4)], rev=-10, drum=True)
    t("tri", DR, 0, pan=.3, eq=[("hp", 1500), ("lp", 9000), ("hs", 6000, -5)], rev=-11, drum=True)
    return s


def song(bpm, beats, seed, swing=.5):
    return kit(Song(bpm, beats, swing=swing, seed=seed, human=.0045))


def shaker(s, b0, b1, db, step=.5, vels=(66, 48, 78, 52)):
    for i in range(int(round((b1 - b0) / step))):
        s.add("shk", 70 if i % 2 else 69, b0 + i * step, .3, vels[i % len(vels)], db=db)


def lou(seed=31):
    """門廊上的小樂團：口哨加直笛吹、三弦的 strumstick（像小班鳩琴）滾奏、烏克麗麗、拍手。F 大調，108 拍。"""
    s = song(108, 64, seed, .57)
    A = [(0, "F"), (4, "C7"), (8, "F"), (12, "Gm7"), (13, "C7"), (15, "F")]
    ch = Chart(A + rep(A, 16) + [(32, "F"), (34, "Dm7"), (36, "C7"), (40, "F/A"), (42, "Dm7"), (44, "Gm7"), (45, "C7"), (47, "F")]
               + [(48, "F"), (52, "C7"), (56, "F"), (60, "C7"), (63, "F")], 64)
    T = TUNE["lou"]
    low = "C g C:.5 C:.5 E b g b:.5 b:.5 D C g C:.5 C:.5 E b:.5 C:.5 D:.5 C:.5 b g"
    for b0, db in ((0, 0), (48, -1)):                      # 口哨太純，疊上真的直笛才有氣聲和泛音，像一支錫笛
        sing(s, "whis", nt(T, 77, b0), 92, db - 1.5)
        sing(s, "altr", nt(T, 77, b0), 90, db - 2.5)
    sing(s, "clar", nt(VERSE, 65, 16), 90, -1)
    sing(s, "flute", nt("G:2 E:2 F:2 D:2 G:2 E:2 F D D C", 77, 16), 78, -9)
    ring(s, "piz", nt(T, 65, 32), 90, -1.5, hold=.5)
    ring(s, "glk", nt("z:3 G z:3 F z:3 G z:4", 77, 32), 74, -9)
    sing(s, "flute", nt("G:1.5 A:.5 G:2 F:1.5 G:.5 F:2 E:1.5 F:.5 G:2 A F D C", 77, 32), 82, -5)
    sing(s, "clar", nt(low, 65, 48), 84, -6)
    # 滾奏：高音弦一直響，三三二的重音
    for b0, b1, db in ((0, 16, -8.5), (48, 64, -8.5)):
        pluck(s, "stk", ch, b0, b1, (1, 3, 4, 2, 3, 4, 2, 3), 74, lo=52, hi=70, hold=.9, db=db, accent=3)
    pluck(s, "stk", ch, 16, 32, (None, None, 3, 4, None, None, 3, 2), 70, lo=52, hi=72, hold=.8, db=-9.5)
    pluck(s, "stk", ch, 32, 48, (1, None, 3, None, 4, None, 3, None), 66, lo=52, hi=72, hold=1.4, db=-10)
    uke(s, ch, 0, 16, ((1, 0, 0), (3, 0, 3), (3.5, 1, -8)), 70, db=-10.5)
    uke(s, ch, 16, 32, ((0, 0, -6), (1, 0, 4), (1.5, 1, -6), (2.5, 1, -4), (3, 0, 4), (3.5, 1, -6)), 72, db=-10)
    uke(s, ch, 48, 64, ((0, 0, -6), (1, 0, 4), (1.5, 1, -6), (2.5, 1, -4), (3, 0, 4), (3.5, 1, -6)), 74, db=-10)
    bass(s, ch, 0, 32, 84, -6)
    bass(s, ch, 32, 48, 76, -8, every=4, dur=.5)
    bass(s, ch, 48, 64, 86, -5.5)
    pad(s, "str", ch, 16, 32, 76, -15)
    pad(s, "str", ch, 32, 64, 78, -14)
    shaker(s, 0, 32, -17)
    shaker(s, 48, 64, -16)
    hit(s, "wood", 0, [16 + 4 * i + o for i in range(4) for o in (1.5, 3.5)], (66, 58), -15)
    hit(s, "brs", 38, [48 + i for i in range(1, 16, 2)], 66, -15)
    hit(s, "clp", 39, [49, 51, 53, 55, 57, 59, 61, 63], (70, 76), -16)
    hit(s, "kik", 36, [48 + 2 * i for i in range(8)], (74, 66), -12)
    ring(s, "glk", nt("z:15 C:.5 E:.5", 77), 70, -9)
    ring(s, "glk", nt("G:.5 E:.5 C", 77, 62), 70, -10)
    return s


def row(seed=32):
    """小船：長笛、民謠豎琴，六八拍搖呀搖；第二遍單簧管晚兩小節進來輪唱；第三遍換鋼片琴，水面亮亮的。C 大調。"""
    s = song(72, 48, seed)
    A = [(0, "C"), (2, "Am7"), (4, "Fmaj7"), (6, "G"), (8, "C"), (10, "Am7"), (12, "G"), (14, "C")]
    ch = Chart(A + [(16, "C"), (18, "C/E"), (20, "C"), (22, "C/G"), (24, "C"), (26, "C/E"), (28, "C/G"), (30, "C")] + rep(A, 32), 48)
    M = TUNE["row"]
    sing(s, "flute", nt(M, 72), 90, bar=2)
    sing(s, "flute", nt(M, 72, 16), 92, bar=2)
    sing(s, "clar", nt(M, 60, 20), 90, -1.5, bar=2)
    ring(s, "cel", nt(M, 72, 32), 86, .5, hold=.9, bar=2)
    sing(s, "flute", nt("z:4 A:2 B d c:2 A:2 F B c:2", 72, 32), 78, -7, bar=2)
    for b0, b1, db in ((0, 32, -7), (32, 48, -7.5)):
        pluck(s, "harp", ch, b0, b1, (0, 2, 4, 3, 4, 2) if b0 == 0 else (0, 3, 5, 4, 5, 3), 74, step=1 / 3, lo=48, hi=76, hold=1.6, db=db, accent=3)
    bass(s, ch, 0, 16, 76, -8, every=2, dur=.7)
    bass(s, ch, 16, 48, 80, -7, every=2, dur=.7)
    pad(s, "str", ch, 8, 48, 78, -12.5)
    pad(s, "ooh", ch, 32, 47.5, 70, -16, cnt=2, lo=60, hi=72)
    hit(s, "shk", 69, [i + o for i in range(8, 32) for o in (0, 2 / 3)], (58, 44), -18)
    hit(s, "tri", 81, [0, 16, 32], 58, -21, dur=1.4)
    ring(s, "cel", nt("z:14 G:1/3 c:1/3 e:1/3", 72), 70, -7, hold=1.2)
    ring(s, "glk", nt("z:2 c:1/3 e:1/3 g:1/3", 84, 44), 58, -13)
    ring(s, "harp", [(47 + i / 9, k, .1) for i, k in enumerate((60, 62, 64, 67, 69, 72, 74, 76, 79))], 62, -9, hold=1.2)
    return s


def old(seed=33):
    """玩具進行曲：低音管爺爺先唱，木魚叩叩回答；第二遍長笛和鐵琴，像孫子跟在後面走。F 大調，120 拍。"""
    s = song(120, 72, seed)
    A = [(0, "F"), (8, "Bb"), (11, "F"), (12, "C"), (16, "F"), (24, "C7"), (28, "F"), (29, "C7"), (30, "F")]
    ch = Chart(A + [(32, "F"), (36, "C7")] + rep(A, 40), 72)
    M = TUNE["old"]
    sing(s, "bsn", nt(M, 53), 92, legato=False, art=.8)
    ring(s, "piz", nt(M, 65), 74, -8, hold=.4)
    sing(s, "flute", nt(M, 77, 40), 88, -1, art=.82)
    sing(s, "clar", nt("z:16 E g g g g:.5 b:.5 C:.5 D:.5 E:2 D b b D C b g:2", 65, 40), 80, -7)
    ring(s, "glk", nt("z:16 G z:3 C:.5 D:.5 E:.5 F:.5 G:2", 77, 40), 74, -8, hold=.8)
    # 間奏：木頭和撥弦玩一下
    ring(s, "piz", nt("C:.5 E:.5 G:.5 E:.5 C g E:.5 G:.5 Bb:.5 G:.5 E C", 65, 32), 84, -5, hold=.4)
    sing(s, "clar", nt("z:2 G:.5 A:.5 G z:2 Bb:.5 A:.5 G", 65, 32), 82, -4)
    for b0, b1, db in ((0, 32, -8), (40, 72, -7.5)):        # 蹦、恰
        for b in range(b0, b1):
            if b % 2:
                for k in tones(ch.at(b), 57, 72)[:3]:
                    s.add("piz", k, b, .35, 72, db=db - 3)
    bass(s, ch, 0, 72, 86, -5, every=2, dur=.45)
    sing(s, "bsn", nt("C:2 g:2 C:2 g:2 F:2 C:2 g:2 G:2 C:2 g:2 C:2 E:2 D:2 g:2 C g C:2", 53, 40), 78, -8, legato=False, art=.6)
    pad(s, "str", ch, 16, 32, 74, -15)
    pad(s, "str", ch, 48, 72, 78, -13.5)
    # 叩叩：他敲著一個、敲著兩個
    hit(s, "wood", 0, [3, 3.5, 7, 7.5, 34, 34.5, 35, 38, 38.5, 39, 43, 43.5, 47, 47.5], (84, 72), -8)
    hit(s, "wood", 3, [22, 22.5, 23, 62, 62.5, 63, 36, 36.5], (74, 66, 80), -10)
    hit(s, "log", 1, [32, 33, 37], 80, -10)
    for b in range(40, 72, 4):
        hit(s, "brs", 38, [b, b + 1, b + 2, b + 3, b + 3.5], (60, 50, 64, 52, 46), -14)
    for b in range(0, 32, 2):
        hit(s, "shk", 69, [b + 1], 58, -17)
    hit(s, "kik", 36, range(40, 72, 2), (72, 64), -12)
    hit(s, "tri", 81, [40, 56, 71], 60, -20, dur=1)
    return s


def farm(seed=34):
    """農場：真的口琴、手風琴、烏克麗麗。中間「這裡哞哞、那裡呱呱」由低音管當牛、單簧管當鴨子。F 大調，120 拍。"""
    s = song(120, 80, seed, .56)
    A = [(0, "F"), (4, "Bb"), (6, "F"), (10, "C7"), (12, "F")]
    ch = Chart(A + [(16, "F"), (20, "Bb"), (22, "F/A"), (24, "F/C"), (26, "C7"), (28, "F"), (32, "F"), (36, "Dm7"), (40, "Bb"), (44, "C7s"),
                    (48, "F"), (52, "Bb"), (54, "F/A"), (58, "C7"), (60, "F")] + rep(A, 64), 80)
    V = TUNE["farm"]
    end = V[:-1] + "z"
    sing(s, "harmo", nt(V, 77), 90, legato=True)
    sing(s, "clar", nt(end, 65, 16), 90, -.5)
    sing(s, "harmo", nt("z:4 F:2 E:2 z:4 z G:.5 E:.5 C:2", 77, 16), 74, -7)
    # 動物
    moo = dict(scoop=(-160, 110), fall=(-140, 150))
    for b, d in ((32, .9), (33, .9), (40, .45), (40.5, .45)):
        s.add("bsn", 53, b, d, 94, db=-1.5, **moo)
    s.add("bsn", 53, 41, .8, 88, db=-3)
    for b, d in ((36, .4), (36.5, .4), (37, .7), (42, .35), (42.5, .35)):
        s.add("clar", 65, b, d, 96, db=-1, scoop=(-90, 40), fall=(-60, 60), lp=1900)
    s.add("clar", 65, 43, .7, 88, db=-2)
    sing(s, "harmo", nt("z:2 C C:.5 C:.5 z:2 C:1.9 z:6 C:.5 C:.5 C:.5 C:.5 C C", 77, 32), 82, -3, arch=2)
    ring(s, "piz", nt("z:2 E:.5 G:.5 E z:2 E:.5 A:.5 E z:4 F G A:.5 A:.5 D:.5 g:.5", 65, 32), 78, -6, hold=.4)
    ring(s, "glk", nt("z:12 C:.5 C:.5 C:.5 C:.5 C C", 89, 32), 66, -11, hold=.7)
    sing(s, "harmo", nt(V, 77, 48), 94)
    sing(s, "flute", nt("E E E C F F E:2 G G F F E:3 C", 77, 48), 82, -6.5)
    sing(s, "flute", nt(end, 77, 64), 86, -1.5)
    sing(s, "clar", nt("E:3 C F:2 E:2 G:2 F:2 E G:.5 E:.5 C z", 65, 64), 78, -7)
    for b0, b1, h, v, db in ((0, 32, ((0, 0, -8), (1, 0, 3), (2, 0, -8), (3, 0, 3), (3.5, 1, -8)), 70, -10),
                             (32, 48, ((1, 0, 0), (3, 0, 0)), 64, -11),
                             (48, 80, ((0, 0, -6), (1, 0, 4), (1.5, 1, -7), (2, 0, -6), (3, 0, 4), (3.5, 1, -7)), 74, -9.5)):
        uke(s, ch, b0, b1, h, v, db=db)
    bass(s, ch, 0, 32, 86, -5.5)
    bass(s, ch, 32, 48, 78, -7, dur=.5)
    bass(s, ch, 48, 80, 88, -5.5)
    pad(s, "acc", ch, 16, 32, 70, -15, cnt=2, lo=57, hi=69)
    pad(s, "acc", ch, 48, 79.6, 74, -13.5, cnt=3, lo=57, hi=70)
    pad(s, "str", ch, 32, 48, 74, -14)
    shaker(s, 0, 32, -17)
    shaker(s, 48, 80, -16.5)
    hit(s, "wood", 0, [33.5, 37.5, 41.5, 43.5], 66, -12)
    hit(s, "brs", 38, [48 + i for i in range(1, 32, 2)], (62, 68), -15.5)
    hit(s, "kik", 36, range(48, 80, 2), (74, 66), -12)
    return s


def mary(seed=35):
    """草地：中音直笛、豎琴、弦樂；第二遍換英國管吹旋律，直笛在上面飄。F 大調，104 拍。"""
    s = song(104, 64, seed)
    ch = Chart([(0, "F"), (4, "Dm7"), (8, "Gm7"), (10, "C7"), (12, "F"), (16, "F/A"), (20, "Dm7"), (24, "Gm7"), (26, "C"), (28, "F"),
                (32, "F"), (36, "Dm7"), (40, "C7"), (44, "F/A"), (48, "Dm7"), (52, "Am7"), (56, "Gm7"), (58, "C"), (60, "F")], 64)
    M = TUNE["mary"]
    sing(s, "altr", nt(M, 77), 90)
    sing(s, "enh", nt(M, 65, 32), 90)
    sing(s, "altr", nt("G:2 c:2 c:2 A:2 G:2 F:2 G:4 A:2 c:2 B:2 G:2 A:2 B:2 c:3 z", 77, 32), 78, -6)
    pluck(s, "harp", ch, 0, 32, (0, 2, 4, 5, 4, 2, 3, 2), 76, lo=48, hi=77, hold=2.2, db=-7)
    pluck(s, "harp", ch, 32, 48, (0, None, 3, None, 5, None, 3, None), 74, lo=50, hi=79, hold=2.6, db=-6.5)
    pluck(s, "harp", ch, 48, 64, (0, 2, 4, 5, 4, 2, 3, 2), 76, lo=48, hi=77, hold=2.2, db=-7)
    bass(s, ch, 0, 32, 78, -7.5, every=4, dur=.6)
    bass(s, ch, 48, 64, 82, -6.5, every=2, dur=.7)
    pad(s, "str", ch, 8, 32, 76, -13)
    pad(s, "str", ch, 32, 64, 82, -11.5)
    ring(s, "piz", nt("z:16 G z G z E z E z F z D z E:.5 G:.5 c", 65, 0), 74, -10, hold=.4)
    ring(s, "cel", nt("z:6 G:.5 c:.5 e z:5 E:.5 G:.5 c", 77), 66, -10, hold=1.4)
    ring(s, "cel", nt("z:2 G:.5 c:.5 z", 77, 28), 66, -9, hold=1.4)
    ring(s, "glk", nt("z:3 G z:3 B z:3 B:.5 G:.5 z:3 G", 77, 48), 62, -12)
    hit(s, "tri", 81, [0, 16, 32, 48], 60, -20, dur=1.4)
    shaker(s, 16, 32, -19, 1, (60, 46))
    shaker(s, 48, 64, -18.5, 1, (62, 48))
    return s


def twinkle(seed=36):
    """星空：鋼片琴、豎琴、輕輕的「嗚」；第二遍小提琴唱，鋼片琴變成眨眼睛的星星。C 大調，132 拍（感覺上慢一倍）。"""
    s = song(132, 96, seed)
    A1 = [(0, "C"), (4, "F"), (6, "C/E"), (8, "F"), (10, "C/E"), (12, "G7"), (14, "C")]
    A2 = [(0, "C"), (2, "Am7"), (4, "F"), (6, "C/G"), (8, "Dm7"), (10, "C/E"), (12, "G7"), (14, "C")]
    B1 = [(0, "C"), (2, "Dm7"), (4, "C/E"), (6, "G"), (8, "Em7"), (10, "F"), (12, "C/E"), (14, "G7")]
    B2 = [(0, "C"), (2, "F"), (4, "Am7"), (6, "G"), (8, "C/E"), (10, "Dm7"), (12, "C/G"), (14, "G7")]
    ch = Chart(A1 + rep(B1, 16) + rep(A2, 32) + rep(A1, 48) + rep(B2, 64) + rep(A2, 80), 96)
    M = nt(TUNE["twinkle"], 72)
    part = lambda a, b, at: [(q - a + at, k, d) for q, k, d in M if a <= q < b]
    ring(s, "cel", part(0, 16, 0), 88, 0, hold=1.6)
    ring(s, "glk", [(b, k + 12, d) for b, k, d in part(0, 16, 0)], 64, -14, hold=1.4)
    sing(s, "flute", part(16, 32, 16), 88, -.5)
    ring(s, "cel", part(32, 48, 32), 88, 0, hold=1.6)
    sing(s, "vln", part(0, 16, 48), 90, .5)
    sing(s, "vln", [(b, k - 12, d) for b, k, d in part(0, 16, 48)], 80, -6)
    ring(s, "box", part(16, 32, 64), 88, -.5, hold=1.6)
    sing(s, "vln", part(32, 48, 80), 90, 0)
    sing(s, "flute", part(32, 48, 80), 84, -4)
    # 星星眨眼睛
    for b0, v in ((16, 62), (48, 66), (80, 66)):
        for i in range(16):
            b = b0 + i + .5
            t = tones(ch.at(b), 79, 91)
            s.add("cel", t[(0, 2, 1, 3)[i % 4] % len(t)], b, 1.2, v - (i % 2) * 6, db=-9.5, lp=6500)
    for b, k in ((7, 91), (7.5, 88), (15, 84), (15.5, 91), (38.5, 88), (39, 91), (46, 84), (47, 88), (71, 86), (79, 83), (79.5, 86), (94.5, 88), (95, 91)):
        s.add("glk", k, b, 1.6, 60, db=-12)
    pluck(s, "harp", ch, 0, 48, (0, 2, 3, 4), 74, step=1, lo=48, hi=74, hold=3, db=-7)
    pluck(s, "harp", ch, 48, 64, (0, 2, 3, 4, 5, 4, 3, 2), 72, lo=48, hi=77, hold=2, db=-7.5)
    pluck(s, "harp", ch, 64, 80, (0, None, 3, 4), 70, step=1, lo=50, hi=76, hold=3, db=-7)
    pluck(s, "harp", ch, 80, 96, (0, 2, 3, 4, 5, 4, 3, 2), 74, lo=48, hi=77, hold=2, db=-7.5)
    bass(s, ch, 0, 48, 74, -8, every=4, dur=.6)
    bass(s, ch, 48, 64, 78, -7, every=2, dur=.7)
    bass(s, ch, 80, 96, 78, -7, every=2, dur=.7)
    pad(s, "str", ch, 0, 96, 78, -12.5, loop=True)
    pad(s, "ooh", ch, 32, 48, 72, -14, cnt=2, lo=60, hi=72)
    pad(s, "ooh", ch, 64, 96, 72, -14, cnt=2, lo=60, hi=72)
    hit(s, "tri", 81, [0, 32, 48, 80], 58, -21, dur=1.6)
    return s


def john(seed=37):
    """早晨的鐘：單簧管叫起床，真的手搖鐘「叮、噹、咚」；第二遍長笛、鐵琴、低音管三個聲部輪唱，最後一個唱回開頭。F 大調，104 拍。"""
    s = song(104, 64, seed)
    # 每小節都是 I–V7–I：三個聲部疊起來，第二拍永遠是 Bb、G、C，合得起來
    bar = [("F", "F"), ("F", "Dm7"), ("F/A", "F"), ("F/A", "F"), ("F", "Dm7"), ("F/A", "F"), ("F", "F"), ("F", "F")]
    ch = Chart([c for i in range(16) for c in ((4 * i, bar[i % 8][0]), (4 * i + 1, "C7"), (4 * i + 2, bar[i % 8][1]))], 64)
    st = Chart([(0, "F5")], 64)                            # 弦樂只拉 F、C 兩個音，跟哪一拍都合
    M = TUNE["john"]
    sing(s, "clar", nt(M, 65), 92)
    ring(s, "chi", nt("z:24 C g C:2 C g C:2", 77), 84, -4, hold=1.8)
    ring(s, "chi", nt("z:24 C, z C, z C, z C, z", 77), 74, -8, hold=2)
    sing(s, "flute", nt(M, 77, 32), 90, -1)
    ring(s, "vib", nt(M, 65, 40), 86, -2.5, hold=1.0)      # 第二聲部
    sing(s, "bsn", nt(M, 53, 48), 88, -2.5)               # 第三聲部，會繞回開頭
    for b in range(32, 64, 4):                             # 遠遠的鐘
        s.add("chi", (77, 72, 69, 72)[(b // 4) % 4], b, 3, 70, db=-9)
    for b0, b1, v, db in ((0, 32, 72, -9), (32, 64, 76, -8.5)):   # 馬林巴一直走
        for i in range(int((b1 - b0) * 2)):
            b = b0 + i / 2
            t = tones(ch.at(b), 53, 72)
            s.add("mar", t[(0, 3, 2, 4, 1, 3, 2, 3)[i % 8] % len(t)], b, .5, v + (5 if i % 8 == 0 else 0) - (7 if i % 2 else 0), db=db)
    bass(s, ch, 0, 64, 80, -7, every=2, dur=.6)
    pad(s, "str", st, 8, 32, 74, -14, cnt=2, lo=60, hi=72, longest=8)
    pad(s, "str", st, 32, 63.8, 78, -13, cnt=2, lo=60, hi=72, longest=8)
    uk = Chart([(b, "C7s" if c == "C7" else c) for b, c in ch.tab], 64)
    uke(s, uk, 16, 64, ((1, 0, 0), (3, 0, 2), (3.5, 1, -8)), 66, db=-12)
    shaker(s, 16, 64, -18)
    hit(s, "tri", 81, [0, 32], 60, -20, dur=1.4)
    ring(s, "glk", nt("z:3 G z:3 G z:3 c z:3 c", 77, 32), 60, -13)
    return s


def weasel(seed=38):
    """街頭手搖風琴：真的小管風琴吹旋律、手風琴「蹦恰」；「啵！」用木頭和撥弦。六八拍，像小圓舞曲。C 大調。"""
    s = song(80, 48, seed)
    A = [(0, "C"), (1, "G7"), (2, "C"), (5, "G7"), (6, "C"), (9, "G7"), (10, "C"), (12, "F"), (13, "G7"), (14, "C")]
    B = [(0, "C"), (1, "G7"), (2, "Am7"), (4, "C"), (5, "G7"), (6, "C/E"), (8, "C"), (9, "G7"), (10, "Am7"), (12, "F"), (13, "G7"), (14, "C")]
    ch = Chart(A + rep(B, 16) + rep(A, 32), 48)
    M = TUNE["weasel"]
    sing(s, "org", nt(M, 72), 90, bar=2, art=.78)
    sing(s, "flute", nt(M, 72, 16), 88, -.5, bar=2, art=.7, legato=False)
    ring(s, "box", nt("G:1/3 c:1/3 G:1/3 F:1/3 B:1/3 F:1/3 E:1/3 A:1/3 E:1/3 C:1/3 A:1/3 E:1/3 G:1/3 c:1/3 G:1/3 F:1/3 B:1/3 F:1/3 G:1/3 c:1/3 G:1/3 E:1/3 c:1/3 G:1/3 "
                      "G:1/3 c:1/3 G:1/3 F:1/3 B:1/3 F:1/3 E:1/3 A:1/3 E:1/3 C:1/3 A:1/3 E:1/3", 72, 16), 64, -10, hold=.7, bar=2)
    sing(s, "org", nt(M, 72, 32), 92, bar=2, art=.78)
    sing(s, "clar", nt("g:2/3 g:1/3 b:2/3 b:1/3 C:1/3 E:1/3 C:1/3 g g:2/3 g:1/3 b:2/3 b:1/3 C g g:2/3 g:1/3 b:2/3 b:1/3 C:1/3 E:1/3 C:1/3 g F b:2/3 D:1/3 C g", 60, 32), 82, -6, bar=2, legato=False)
    sing(s, "bsn", nt("C g C E C g C:2 C g C E F G C g", 48, 32), 80, -6, bar=2, legato=False, art=.55)
    for b0, b1, db in ((0, 16, -10), (32, 48, -10.5)):     # 蹦（低音）・恰（手風琴在第三個八分）
        for b in range(b0, b1):
            if b == b0 + 12:
                continue                                   # 「啵！」之前大家停一下
            for k in tones(ch.at(b), 58, 70)[:3]:
                s.add("acc", k, b + 2 / 3, .22, 74, db=db - 3)
    for b in range(16, 32):
        for k in tones(ch.at(b), 60, 72)[:2]:
            s.add("piz", k, b + 2 / 3, .25, 68, db=-10)
    bass(s, ch, 0, 32, 86, -5.5, every=1, dur=.5, beat3="fifth")
    bass(s, ch, 32, 48, 82, -7, every=1, dur=.5)
    pad(s, "str", ch, 16, 32, 76, -13)
    for b0 in (0, 16, 32):                                 # 啵！
        hit(s, "wood", 3, [b0 + 12], 90, -10)
        s.add("piz", 81, b0 + 12, .3, 92, db=-6)
        s.add("glk", 93, b0 + 12, 1, 66, db=-11)
        hit(s, "shk", 69, [b0 + i for i in range(12)], (62, 50), -17)
        hit(s, "shk", 70, [b0 + i + 2 / 3 for i in range(12)], 46, -17)
    hit(s, "tri", 81, [0, 4, 8, 32, 36, 40], (60, 52), -20, dur=.8)
    ring(s, "glk", nt("E:1/3 G:1/3 c:1/3", 84, 15), 60, -12, hold=.8)
    ring(s, "glk", nt("E:1/3 G:1/3 c:1/3", 84, 47), 60, -12, hold=.8)
    return s


def bridge(seed=39):
    """河邊：馬林巴唱歌，真的拇指琴（卡林巴）一直轉，手鼓輕輕拍；第二遍單簧管唱。C 大調，108 拍。"""
    s = song(108, 64, seed)
    A = [(0, "C"), (3, "F"), (4, "C"), (5, "Dm7"), (6, "C/E"), (8, "G"), (10, "G7"), (12, "C"), (13, "Dm7"), (14, "C/E"), (16, "C"), (19, "F"),
         (20, "C"), (21, "Dm7"), (22, "C/E"), (24, "Dm7"), (26, "G7"), (28, "C")]
    B = rep(A, 32)
    ch = Chart(A + B, 64)
    M = TUNE["bridge"]
    for b, k, d in nt(M, 72):                              # 長音用輪奏撐住
        ring(s, "mar", [(b, k, d)], 90, 0, hold=.8)
        if d >= 1.5:
            for i in range(1, int(d / .25) - 1):
                s.add("mar", k, b + i * .25, .3, 58 - (i % 2) * 6, db=-3)
    sing(s, "clar", nt(M, 72, 32), 90, -.5)
    for b in range(32, 64):                                # 馬林巴退到後面點和弦
        for o in ((.5,) if b % 2 else (0,)) if b % 4 else ():
            for k in tones(ch.at(b + o), 60, 72)[:2]:
                s.add("mar", k, b + o, .4, 66, db=-11)
    # 拇指琴：三三二的型一直轉
    for b0, b1, v, db in ((0, 32, 74, -8.5), (32, 64, 76, -7.5)):
        for i in range(int((b1 - b0) * 2)):
            b = b0 + i / 2
            t = tones(ch.at(b), 67, 84)
            p = (3, 0, 1, 3, 0, 2, 3, 1)[i % 8]
            s.add("kal", t[min(p, len(t) - 1)], b, .9, v + (6 if i % 8 in (0, 3, 6) else -6), db=db)
    sing(s, "flute", nt("z:2 c:2 c:2 G:2 G:2 B:2 c:4 G:2 A:2 c:2 G:2 A:2 B:2 c:3 z", 72, 32), 76, -8.5)
    bass(s, ch, 0, 64, 84, -5.5, every=2, dur=.75)
    pad(s, "str", ch, 16, 64, 76, -14)
    for b in [*range(0, 32, 4), *range(40, 64, 4)]:        # 手鼓
        hit(s, "cong", 64, [b, b + 2.5], (74, 62), -13)
        hit(s, "cong", 63, [b + 1.5, b + 3], (58, 66), -14)
        hit(s, "cong", 62, [b + 1, b + 3.5], (44, 48), -15)
    shaker(s, 0, 32, -17.5)
    shaker(s, 40, 64, -17)
    hit(s, "log", 0, [4 * i + 3 for i in range(8)], 62, -15)
    ring(s, "glk", nt("z:14 G:.5 c:.5 z", 72), 62, -12)
    hit(s, "tri", 81, [0, 32], 60, -20, dur=1.4)
    return s


def lav(seed=40):
    """花園：音樂盒獨唱，然後小提琴接過去，最後長笛和單簧管一起；三拍子。F 大調，108 拍。"""
    s = song(108, 72, seed)
    A = [(0, "F"), (3, "Dm7"), (6, "Bb"), (9, "Gm7"), (12, "F/A"), (15, "Dm7"), (18, "Gm7"), (19, "C"), (20, "C7"), (21, "F")]
    ch = Chart(A + rep(A, 24) + rep(A, 48), 72)
    M = TUNE["lav"]
    ring(s, "box", nt(M, 77), 90, 0, hold=1.5, bar=3)
    sing(s, "vln", nt(M, 77, 24), 88, 0, bar=3)
    sing(s, "vln", nt(M, 65, 24), 84, -3, bar=3)
    for i in range(24):                                    # 音樂盒在旁邊轉
        for j, p in enumerate((2, 4)):
            b = 24 + i + j / 2
            t = tones(ch.at(b), 72, 89)
            s.add("box", t[(p + (0, 1, 0)[i % 3]) % len(t)], b, 1.2, 62 - j * 6, db=-10)
    sing(s, "flute", nt(M, 77, 48), 88, 0, bar=3)
    sing(s, "clar", nt("g E E E D:.5 C:.5 b:.5 a:.5 a F F F:3 g E E E D:.5 C:.5 b:.5 a:.5 D b:2 g:3", 65, 48), 82, -4, bar=3)
    ring(s, "box", nt("z:9 c:.5 A:.5 F:2 z:9 E:.5 G:.5 c:2", 77, 48), 62, -9, hold=1.4, bar=3)
    for b in range(72):                                    # 豎琴：蹦、恰、恰
        c = ch.at(b)
        if b % 3 == 0:
            s.add("harp", root(c, 48), b, 2.4, 78, db=-7)
        else:
            for k in tones(c, 60, 72)[:2] if b % 3 == 1 else tones(c, 62, 76)[1:3]:
                s.add("harp", k, b, 1.2, 66, db=-9.5)
    for i, b in enumerate(range(24, 72, 3)):
        k = root(ch.at(b))
        s.add("bas", k, b, 1.4, 78, db=-7)
        s.add("dbl", k, b, 1.6, 70, db=-10)
    pad(s, "str", ch, 6, 24, 72, -15)
    pad(s, "str", ch, 24, 72, 80, -12)
    ring(s, "glk", nt("z:11 F:.5 A:.5 z:9 C:.5 E:.5 G", 89, 0), 58, -13, bar=3)
    ring(s, "glk", nt("G z:2 E z:2 F z:2 D z:2 G z:2 E z:2 z:3 C", 89, 48), 56, -14, bar=3)
    hit(s, "tri", 81, [0, 24, 36, 48, 60], 58, -21, dur=1.2)
    return s


def bun(seed=41):
    """麵包店早晨：真的鐵琴（vibraphone）、尼龍吉他、鼓刷，懶懶的搖擺；第二遍單簧管唱、鐵琴在空拍回答。C 大調，112 拍。"""
    s = song(112, 64, seed, .62)
    A = [(0, "C6"), (2, "G7"), (4, "Am7"), (6, "Dm7"), (8, "Em7"), (10, "G7"), (12, "C6"), (16, "Am7"), (18, "F6"), (20, "Dm7"), (22, "G7"),
         (24, "C6"), (26, "G7"), (28, "C6"), (30, "G7s")]
    B = [(32, "C6"), (34, "Dm7"), (36, "Am7"), (38, "Dm7"), (40, "Em7"), (42, "G7"), (44, "C6"), (46, "C7"), (48, "F6"), (52, "Dm7"), (54, "G7"),
         (56, "Em7"), (58, "G7"), (60, "C6"), (62, "G7s")]
    ch = Chart(A + B, 64)
    M = TUNE["bun"]
    ring(s, "vib", nt(M, 72), 90, 0, hold=1.6)
    ring(s, "vib", [(b, k - (8 if k % 12 == 0 else 9), d) for b, k, d in nt(M, 72) if d >= 2], 74, -7, hold=1.6)
    sing(s, "clar", nt(M, 60, 32), 92, -.5)
    fill = "z:5 G:.5 A:.5 c A z:5 E:.5 G:.5 Bb:.5 c:.5 Bb:.5 G:.5 z:16"
    ring(s, "vib", nt(fill, 72, 32), 78, -4, hold=.9)
    ring(s, "vib", nt("z:3 A:.5 c:.5 z:3 B:.5 d:.5 z:4 z G:.5 A:.5 c", 72, 48), 74, -5, hold=1.0)
    sing(s, "flute", nt("z:5 G:.5 A:.5 G:2 z:5 E:.5 G:.5 E:1.5 z:.5", 72, 0), 74, -8)
    ring(s, "cel", nt("z:28.5 E:.5 G:.5 c:.5", 72), 64, -9, hold=1.2)
    # 吉他：拇指按低音，手指在空隙撥和弦
    for b0 in range(0, 64, 4):
        for o, v in ((0, 66), (1.5, 74), (2.5, 62), (3.5, 70)):
            b = b0 + o
            t = tones(ch.at(b), 55, 72)
            e = min(b + (.9 if o in (0, 2.5) else .55), max(ch.nx(b), b + .4))
            for i, k in enumerate((t[-4:] if len(t) > 4 else t)[:3] if o else t[:3]):
                s.add("nyl", k, b, 0, v - i * 2, db=-9.5, end=e, shift=i * .006)
    bass(s, ch, 0, 64, 86, -5.5, every=2, dur=.85)
    for b in range(3, 64, 8):                              # 走一步接到下一小節
        k = tones(ch.at(b), 41, 52)[0]
        s.add("bas", k, b + .5, .4, 70, db=-8)
    pad(s, "str", ch, 32, 63.8, 74, -15)
    for b0 in range(0, 64, 4):                             # 鼓刷：沙——恰
        hit(s, "brs", 40, [b0, b0 + 2], (50, 46), -16)
        hit(s, "hat", 44, [b0 + 1, b0 + 3], (60, 64), -17)
        hit(s, "brs", 39, [b0 + 3.5], 40, -18)
    hit(s, "tri", 81, [0, 32], 58, -20, dur=1.2)
    return s


ALL = dict(lou=lou, row=row, old=old, farm=farm, mary=mary, twinkle=twinkle, john=john, weasel=weasel, bridge=bridge, lav=lav, bun=bun)
LEAD = dict(lou="altr", row="flute", old="bsn", farm="harmo", mary="altr", twinkle="cel", john="clar", weasel="org", bridge="mar", lav="box", bun="vib")
LUFS = -18                                         # 跟首頁、診所那幾首一樣；遊戲播放時再乘 .30


# 每一遍旋律從第幾拍開始、C 是哪個音（檢查和畫圖用）
PASS = dict(lou=((0, 77), (16, 65), (32, 65), (48, 77)), row=((0, 72), (16, 72), (32, 72)), old=((0, 53), (40, 77)),
            farm=((0, 77), (16, 65), (48, 77), (64, 77)), mary=((0, 77), (32, 65)), twinkle=((0, 72), (48, 72)), john=((0, 65), (32, 77)),
            weasel=((0, 72), (16, 72), (32, 72)), bridge=((0, 72), (32, 72)), lav=((0, 77), (24, 77), (48, 77)), bun=((0, 72), (32, 60)))


def passes(name):
    """[[(拍, 音, 拍長)…]…]，每一遍的主旋律。"""
    out = [nt(TUNE[name], k, b) for b, k in PASS[name]]
    if name == "lou":
        out[1] = nt(VERSE, 65, 16)
    return out


def build(name):
    s = ALL[name]()
    s.damp(RING, QUIET, wrap=True)
    return s


def ride(x, amount=.55, win=5.0):
    """手放在推桿上：把前後段落的大小聲拉近一點（五秒的窗，慢慢動，頭尾相接）。放在旁白下面的音樂不能突然變大。"""
    n = len(x)
    p = (kweight(np.concatenate([x[-SR:], x]))[SR:] ** 2).sum(1)
    w = int(win * SR)
    h = np.zeros(n)
    h[:w] = np.hanning(w)
    e = np.fft.irfft(np.fft.rfft(p) * np.fft.rfft(np.roll(h, -(w // 2)) / h.sum()), n)
    d = 10 * np.log10(np.maximum(e, p.mean() * 1e-3) / p.mean())
    return x * 10 ** (-amount * d / 20)[:, None]


def render(name, table=True):
    s = build(name)
    return s, ride(s.mix(room(**IR), table=table))
