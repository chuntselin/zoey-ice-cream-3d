"""旋轉木馬（m_caro）和晚安模式（m_lull）的音樂：還是同一首主題曲。

旋轉木馬是三拍子的遊樂園風琴，低音號和手風琴蹦恰恰；晚安是音樂盒、豎琴和很薄的弦樂，很慢、很小聲。
python3 park.py 輸出資料夾 [caro lull]      長度寫在 ../band.js 的 MUS
"""
import sys

from arr import SLUR, WIND, bass, hit, pad, pluck, ring, root, sing
from isles import A1, A2, A3, B_, C, RING, T, W3, clash, new, par, wal
from mix import room
from songs import QUIET, ride
from theme import IR

SLUR["cal"] = (60, 14)
WIND.add("cal")


def caro():
    s, ch = new(158, 201, beats=96), C(**W3)
    s.track("cal", (0, 82), -2.5, pan=-.05, width=.7, eq=[("hp", 280), ("pk", 2600, -3, .8), ("lp", 5600)], rev=-10, at=8, flat=.5, rel=.12)
    sing(s, "cal", T(A1, 12, bar3=True), 84, 0, bar=3, art=.8)
    ring(s, "glk", T(A1, 12, bar3=True), 64, -9, hold=1.2, bar=3)
    sing(s, "mus", T(A2, 0, bar3=True), 86, 0, bar=3, art=.85)
    ring(s, "box", T(A2, 12, bar3=True), 72, -7, hold=1.2, bar=3)
    sing(s, "flute", T(B_, 12, bar3=True), 86, 0, bar=3)
    sing(s, "clar", par(T(B_, 12, bar3=True), -2), 76, -6, bar=3)
    sing(s, "cal", T(A3, 12, bar3=True), 84, -.5, bar=3, art=.8)
    sing(s, "mus", T(A3, 0, bar3=True), 82, -4, bar=3, art=.85)
    ring(s, "glk", T(A3, 12, bar3=True), 62, -10, hold=1.2, bar=3)
    wal(s, ch, 0, 96, "acc", -11, 70, 57, 72, .38)
    bass(s, ch, 0, 96, 84, -7, every=3, dur=.5)
    for b in range(0, 96, 3):
        s.add("tub", root(ch.at(b), 41), b, .8, 78, db=-8)
    hit(s, "brs", 38, [b + o for b in range(0, 96, 3) for o in (1, 2)], (54, 46), -19)
    hit(s, "tri", 81, range(0, 96, 6), (60, 50), -18, dur=1)
    ring(s, "glk", [(b + i * .5, k, .8) for b in (22, 46, 94) for i, k in enumerate((84, 89, 93, 96))], 60, -11, bar=3)
    pad(s, "str", ch, 48, 96, 72, -15)
    return s


def lull():
    H = dict(H=[(0, "F6"), (3, "C/E"), (4, "Dm7")], A=[(0, "F/A"), (1, "Bb"), (2, "C7s"), (3, "C7"), (4, "F")], B1=[(0, "Gm7"), (2, "C7"), (4, "F/A"), (6, "Dm7")], B2=[(0, "Dm7"), (2, "Gm7"), (4, "C7s"), (6, "C7")])
    s, ch = new(63, 202), C(**H)
    ring(s, "box", T(A1, 12), 78, 0, hold=2.2)
    ring(s, "cel", T(A2, 12), 74, -1, hold=2)
    sing(s, "vln", T(B_, 0), 70, -2)
    ring(s, "box", T(B_, 12), 62, -9, hold=2)
    ring(s, "box", T(A3, 12), 76, -.5, hold=2.4)
    pluck(s, "harp", ch, 0, 64, (0, 2, 4, 5, 4, 2, 3, 2), 58, lo=48, hi=77, hold=2.2, db=-8)
    pad(s, "str", ch, 0, 64, 70, -11)
    pad(s, "ooh", ch, 32, 64, 66, -15)
    bass(s, ch, 0, 64, 66, -10, every=4, dur=.85)
    return s


ALL = dict(caro=(caro, -18, 80), lull=(lull, -21, 64))

if __name__ == "__main__":
    import time

    from mix import master, save
    for n in sys.argv[2:] or ALL:
        t = time.time()
        f, lufs, kb = ALL[n]
        s = f()
        s.damp(RING, QUIET, wrap=True)
        y, r = master(ride(s.mix(room(**IR), table=False)), lufs, True)
        save("m_" + n, y, sys.argv[1], kbps=kb)
        print(n, r["sec"], "s", len(y), "samples", r["lufs"], "LUFS", "limiter", r["limiter"], "clash", sum(clash(s).values()), "%.0f s" % (time.time() - t), flush=True)
