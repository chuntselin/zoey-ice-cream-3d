"""SoundFont 2 讀檔：把 FluidR3_GM.sf2 的樂器、分區、取樣讀成 numpy。

只做讀檔與「哪個鍵、哪個力度要用哪些取樣」；發聲在 voice.py。
"""
import struct
from functools import lru_cache
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
FONT = HERE / "cache/deb/usr/share/sounds/sf2/FluidR3_GM.sf2"

GEN = {0: "start", 1: "end", 2: "loop0", 3: "loop1", 4: "startC", 5: "lfo2pitch", 6: "vib2pitch",
       7: "env2pitch", 8: "fc", 9: "q", 10: "lfo2fc", 11: "env2fc", 12: "endC", 13: "lfo2vol",
       15: "chorus", 16: "reverb", 17: "pan", 21: "lfoDelay", 22: "lfoFreq", 23: "vibDelay",
       24: "vibFreq", 25: "mDelay", 26: "mAttack", 27: "mHold", 28: "mDecay", 29: "mSustain",
       30: "mRelease", 31: "k2mHold", 32: "k2mDecay", 33: "vDelay", 34: "vAttack", 35: "vHold",
       36: "vDecay", 37: "vSustain", 38: "vRelease", 39: "k2vHold", 40: "k2vDecay", 41: "inst",
       43: "keys", 44: "vels", 45: "loop0C", 46: "keynum", 47: "velocity", 48: "att", 50: "loop1C",
       51: "coarse", 52: "fine", 53: "sample", 54: "mode", 56: "scale", 57: "excl", 58: "root"}
# 規格書的預設值
DEF = {"fc": 13500, "lfoDelay": -12000, "vibDelay": -12000, "mDelay": -12000, "mAttack": -12000,
       "mHold": -12000, "mDecay": -12000, "mRelease": -12000, "vDelay": -12000, "vAttack": -12000,
       "vHold": -12000, "vDecay": -12000, "vRelease": -12000, "scale": 100, "keynum": -1,
       "velocity": -1, "root": -1}
# 這些只在樂器層有效，音色層不能疊加
INST_ONLY = {"start", "end", "loop0", "loop1", "startC", "endC", "loop0C", "loop1C", "keynum",
             "velocity", "mode", "excl", "root", "sample"}


class Font:
    def __init__(self, path=FONT):
        raw = np.memmap(path, dtype=np.uint8, mode="r")
        self.ck = {}
        self._walk(raw, 0, len(raw))
        p, n = self.ck["smpl"]
        self.pcm = np.frombuffer(raw, dtype="<i2", count=n // 2, offset=p)
        g = lambda k: bytes(raw[self.ck[k][0]:self.ck[k][0] + self.ck[k][1]])
        self.phdr = [struct.unpack("<20sHHHIII", x) for x in _cut(g("phdr"), 38)]
        self.inst = [struct.unpack("<20sH", x) for x in _cut(g("inst"), 22)]
        self.shdr = [struct.unpack("<20sIIIIIBbHH", x) for x in _cut(g("shdr"), 46)]
        self.pbag = np.frombuffer(g("pbag"), "<u2").reshape(-1, 2)
        self.ibag = np.frombuffer(g("ibag"), "<u2").reshape(-1, 2)
        self.pgen = np.frombuffer(g("pgen"), "<u2").reshape(-1, 2)
        self.igen = np.frombuffer(g("igen"), "<u2").reshape(-1, 2)
        self.presets = {(h[2], h[1]): (_s(h[0]), i) for i, h in enumerate(self.phdr[:-1])}

    def _walk(self, raw, p, end):
        while p + 8 <= end:
            k = bytes(raw[p:p + 4]).decode("latin1")
            n = struct.unpack("<I", bytes(raw[p + 4:p + 8]))[0]
            if k in ("RIFF", "LIST"):
                self._walk(raw, p + 12, p + 8 + n)
            else:
                self.ck[k] = (p + 8, n)
            p += 8 + n + (n & 1)

    def _zones(self, bag, gen, a, b, last):
        glob, out = {}, []
        for z in range(a, b):
            d = {}
            for op, amt in gen[bag[z][0]:bag[z + 1][0]]:
                k = GEN.get(int(op))
                if k in ("keys", "vels"):
                    d[k] = (int(amt) & 255, int(amt) >> 8)
                elif k in ("sample", "inst"):
                    d[k] = int(amt)
                elif k:
                    d[k] = int(np.int16(amt))
            if last in d:
                out.append({**glob, **d})
            elif z == a:
                glob = d
        return out

    @lru_cache(None)
    def zones(self, bank, prog):
        """一個音色的所有分區，音色層已疊加到樂器層。"""
        _, i = self.presets[(bank, prog)]
        out = []
        for pz in self._zones(self.pbag, self.pgen, self.phdr[i][3], self.phdr[i + 1][3], "inst"):
            k = pz["inst"]
            for iz in self._zones(self.ibag, self.igen, self.inst[k][1], self.inst[k + 1][1], "sample"):
                z = {**DEF, **iz}
                for g, v in pz.items():
                    if g not in INST_ONLY and g not in ("keys", "vels", "inst"):
                        z[g] = z.get(g, 0) + v
                for r in ("keys", "vels"):
                    a, b = iz.get(r, (0, 127)), pz.get(r, (0, 127))
                    z[r] = (max(a[0], b[0]), min(a[1], b[1]))
                if z["keys"][0] > z["keys"][1] or z["vels"][0] > z["vels"][1]:
                    continue
                z["instName"] = _s(self.inst[k][0])
                h = self.shdr[z["sample"]]
                g0 = lambda n: z.get(n, 0)
                z["name"], z["rate"] = _s(h[0]), h[5]
                z["s0"] = h[1] + g0("start") + 32768 * g0("startC")
                z["s1"] = h[2] + g0("end") + 32768 * g0("endC")
                z["l0"] = h[3] + g0("loop0") + 32768 * g0("loop0C")
                z["l1"] = h[4] + g0("loop1") + 32768 * g0("loop1C")
                z["rootKey"] = z["root"] if z["root"] >= 0 else h[6]
                z["corr"] = h[7]
                z["loop"] = (g0("mode") & 3) in (1, 3)
                out.append(z)
        return out

    def pick(self, bank, prog, key, vel):
        return [z for z in self.zones(bank, prog)
                if z["keys"][0] <= key <= z["keys"][1] and z["vels"][0] <= vel <= z["vels"][1]]


def _cut(b, n):
    return [b[i:i + n] for i in range(0, len(b) - n + 1, n)]


def _s(b):
    return b.split(b"\0")[0].decode("latin1").strip()


if __name__ == "__main__":
    import sys
    f = Font()
    if len(sys.argv) < 2:
        for k in sorted(f.presets):
            print(k, f.presets[k][0])
    else:
        for a in sys.argv[1:]:
            b, p = (int(x) for x in a.split(":")) if ":" in a else (0, int(a))
            zs = f.zones(b, p)
            print("==", b, p, f.presets[(b, p)][0], len(zs), "zones")
            for z in zs:
                n = z["s1"] - z["s0"]
                print(f'  k{z["keys"][0]:3}-{z["keys"][1]:3} v{z["vels"][0]:3}-{z["vels"][1]:3} root{z["rootKey"]:3} '
                      f'{z["rate"]:5}Hz {n / z["rate"]:5.2f}s loop={int(z["loop"])} pan{z.get("pan", 0):5} '
                      f'att{z.get("att", 0):4} fc{z["fc"]:6} A{z["vAttack"]:6} H{z["vHold"]:6} D{z["vDecay"]:6} '
                      f'S{z.get("vSustain", 0):5} R{z["vRelease"]:6} e2f{z.get("env2fc", 0):5} {z["name"]}')
