"""品質檢查（聽不到，就用量的）：python3 check.py [mp3 資料夾] [只跑哪幾項，例如 1 3] [songs]

加 songs 只查十一首兒歌和觸控音效（s_*、x_*），不重查主題曲那一批。

1 音準：主旋律每個音用 YIN 追出實際音高，跟樂譜比；其他樂器用到的每個音也逐一檢查有沒有拿錯取樣
2 循環：真的從頭連播，第二遍要跟交付的母帶檔一模一樣；再看 wav、mp3 接起來波形有沒有跳
3 檔案：解開 mp3 量響度、真峰值、直流、開頭靜音、長度、頻譜
4 原創：勾子和每一句跟曲庫比對
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

import jingle
import known
import mood
import score
import songs
import theme
import touch
from mix import OUT, SR, eq, loud, lufs, room, true_peak, wet
from voice import note, opts

BAD = []
ONLY = False


def ok(c, msg):
    if not c:
        BAD.append(msg)
    return "✓" if c else "✗"


def hz(k):
    return 440 * 2 ** ((k - 69) / 12)


def yin(x, lo=70, hi=2600):
    """YIN 基頻（不給它看樂譜，範圍 70–2600 Hz）。"""
    n, W = len(x), len(x) // 2
    tmax = min(int(SR / lo), W - 1)
    f = np.fft.rfft(x, 2 * n)
    g = np.fft.rfft(x[:W], 2 * n)
    r = np.fft.irfft(f * np.conj(g))[:tmax + 1]
    c = np.concatenate([[0], np.cumsum(x ** 2)])
    d = c[W] + (c[np.arange(tmax + 1) + W] - c[np.arange(tmax + 1)]) - 2 * r
    d[0] = 0
    cm = np.ones(tmax + 1)
    cm[1:] = d[1:] * np.arange(1, tmax + 1) / np.maximum(np.cumsum(d[1:]), 1e-12)
    t0 = max(int(SR / hi), 2)
    c2 = np.flatnonzero(cm[t0:] < .12)
    t = t0 + (c2[0] if len(c2) else int(np.argmin(cm[t0:])))
    while t + 1 < tmax and cm[t + 1] < cm[t]:
        t += 1
    a, b, e = d[t - 1:t + 2]
    return SR / (t + .5 * (a - e) / (a - 2 * b + e))


def loudest(x):
    """整段頻譜最強的那個峰（不看樂譜），給音盒、鋼片琴這種泛音不整齊的樂器用。"""
    P = np.abs(np.fft.rfft(x * np.hanning(len(x)), 1 << 19))
    P[:int(70 * (1 << 19) / SR)] = 0
    i = int(np.argmax(P))
    a, b, c = np.log(P[i - 1:i + 2] + 1e-15)
    return (i + .5 * (a - c) / (a - 2 * b + c)) * SR / (1 << 19)


SOLO = ("rec", "flute", "whis", "oca", "clar", "altr", "harmo", "bsn", "enh", "org")     # 一次只有一個音，直接追整條分軌；其他會疊音的改成一個音一個音追


def pitch_lead(name, s, tracks):
    E = []
    for tr in tracks:
        T = s.tr[tr]
        x = s.stem(tr).mean(1) if tr in SOLO else None
        if x is not None and s.loop:
            x = np.concatenate([x, x])
        for e, l in zip(s.ev, s.log):
            if l[0] != tr:
                continue
            a, d = l[2], l[3]
            if x is None:
                y = eq(note(T["inst"], e[1], e[4], round(e[3], 2), opts(**e[6])), T["eq"], False).mean(1)
                y = y[int((e[3] - d) * SR):]
                a = 0
            else:
                y = x
            if tr in ("box", "cel", "vib", "chi", "kal", "mar"):
                f = loudest(y[int(.02 * SR):int(max(d, .25) * SR)]) / hz(l[1])
                v = [1200 * np.log2(f / max(round(f), 1))]
            else:
                m = min(d * .5, .16)              # 取音的中段，最多 160 ms，錯開量三次取中位數
                v = []
                for c in (.38, .52, .66):
                    i = int((a + d * c - m / 2) * SR)
                    v.append(1200 * np.log2(yin(y[i:i + int(m * SR)]) / hz(l[1])))
            c = float(np.median(v))
            E.append((c, tr, l[1], round(l[5], 2)))
    w = max(E, key=lambda q: abs(q[0]))
    e = np.array([q[0] for q in E])
    print(f"  {name:8} {'+'.join(tracks):16} {len(E):3} 個音  最大偏差 {abs(w[0]):4.1f} 音分（{w[1]} 音 {w[2]:.0f} 第 {w[3]} 拍）  平均 {e.mean():+.1f}  "
          f"超過 15 音分 {int((abs(e) > 15).sum())} 個  " + ok(abs(w[0]) < 25, f"{name} 音準 {w}"))
    return E


def pitch_all(songs):
    """所有有音高的樂器：每個用到的（樂器, 鍵）單獨發聲，看頻譜峰在不在該在的地方。"""
    seen, worst = {}, (0, "")
    for s in songs:
        for (nm, k, a, d, v, db, o) in s.ev:
            if o.get("drum") or nm in ("honA", "honB", "hornA", "hornB", "wood", "log") or "fall" in o:
                continue
            T = s.tr[nm]
            seen[(T["inst"], k, o.get("body", 0))] = o
    for (ins, k, body), o in seen.items():
        x = note(ins, k, 90, .6, opts(**{q: w for q, w in o.items() if q in ("body", "flat")})).mean(1)[int(.03 * SR):int(.6 * SR)]
        P = np.abs(np.fft.rfft(x * np.hanning(len(x)), 1 << 18)) ** 2
        fr = np.arange(len(P)) * SR / (1 << 18)
        best = None
        for h in (1, 2, 3):                       # 基音或前兩個泛音，取最強的那個
            f = hz(k) * h
            w = (fr > f * 2 ** (-60 / 1200)) & (fr < f * 2 ** (60 / 1200))
            e = P[w].sum()
            if best is None or e > best[0]:
                best = (e, 1200 * np.log2((P[w] * fr[w]).sum() / e / f), h)
        f = hz(k) * best[2]
        near = lambda c: P[(fr > f * 2 ** ((c - .4) / 12)) & (fr < f * 2 ** ((c + .4) / 12))].sum()
        side = max(near(c) for c in (-2, -1, 1, 2))
        if abs(best[1]) > abs(worst[0]):
            worst = (best[1], f"{ins} 音 {k:.0f}")
        ok(abs(best[1]) < 25 and best[0] > side, f"取樣 {ins} 音 {k}：{best[1]:.0f} 音分，鄰音能量比 {best[0] / side:.2f}")
    print(f"  全部樂器用到 {len(seen)} 種（樂器, 音）：最大偏差 {abs(worst[0]):.1f} 音分（{worst[1]}），沒有拿錯音  " + ok(abs(worst[0]) < 25, "取樣音準"))


def seam(name, s, ir, d, post=None):
    """從頭到尾真的連播（不用環狀緩衝），第二遍拿來跟交付的母帶檔比；再看 mp3 接起來有沒有跳。"""
    L = s.n
    out, send = np.zeros((2 * L, 2)), np.zeros((2 * L, 2))
    for nm in s.names():
        y = np.zeros((2 * L, 2), np.float32)
        for e in s.ev:
            if e[0] != nm:
                continue
            x = note(s.tr[nm]["inst"], e[1], e[4], round(e[3], 2), opts(**e[6])) * np.float32(10 ** (e[5] / 20))
            for lap in range(3):                  # 第三遍只為了第一拍提早起音的那一點點
                p = int(round(e[2] * SR)) + lap * L
                i, m = max(-p, 0), min(len(x), 2 * L - p)
                if m > i:
                    y[p + i:p + m] += x[i:m]
        y = s.chain(nm, y, False)
        out += y
        if s.tr[nm]["rev"] is not None:
            send += y * 10 ** (s.tr[nm]["rev"] / 20)
    b = sosfilt(butter(2, 70, "hp", fs=SR, output="sos"), out + wet(send, ir, False), axis=0)[L:]
    if post:                                      # 兒歌還有一道「推桿」，連播的結果也要照樣推一次才能比
        b = sosfilt(butter(2, 70, "hp", fs=SR, output="sos"), np.concatenate([post((out + wet(send, ir, False))[L:])] * 2), axis=0)[L:]
    a = sf.read(OUT / f"{name}.wav")[0]
    g = (a * b).sum() / (b * b).sum()
    r = 10 * np.log10(((a - g * b) ** 2).mean() / (a ** 2).mean() + 1e-20)

    def jump(x):                                  # 接縫那一格的跳動，跟前後 0.25 秒裡最大的一格比
        q = np.abs(np.diff(np.concatenate([x[-SR // 4:], x[:SR // 4]]), axis=0)).max(1)
        return q[SR // 4 - 1], q.max()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(Path(d) / f"{name}.mp3"), "-c:a", "pcm_f32le", str(OUT / "chk.wav")], check=True)
    w = sf.read(OUT / "chk.wav")[0]
    (OUT / "chk.wav").unlink()
    (j, k), (j2, k2) = jump(a), jump(w)
    print(f"  {name:14} 連播第二遍與母帶檔相差 {r:6.1f} dB  接縫跳動 {j:.4f}（附近最大 {k:.4f}）  mp3 {j2:.4f}（附近最大 {k2:.4f}）  "
          + ok(r < -80 and j < k and j2 < k2, f"{name} 接縫"), flush=True)


def files(d):
    print(f"  {'檔案':14} 秒     LUFS   真峰值  直流      開頭   >6k/中頻 <150/中頻 2.5-5k/中頻 單聲道")
    for f in sorted(Path(d).glob("*.mp3")):
        n = f.stem
        if n.startswith("x_") or (ONLY and not n.startswith("s_")):
            continue
        w = OUT / "chk.wav"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(f), "-c:a", "pcm_f32le", str(w)], check=True)
        x, sr = sf.read(w)
        w.unlink()
        info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate,channels,bit_rate", "-of", "json", str(f)],
                                         capture_output=True, text=True).stdout)["streams"][0]
        loop = n in mood.ALL or n.startswith(("theme", "s_"))
        L, tp, m = lufs(x, loop), true_peak(x), x.mean(1)
        pk = np.abs(m).max()
        on = np.flatnonzero(np.abs(m) > pk * 10 ** (-20 / 20))[0] / sr * 1000
        P, fr = np.abs(np.fft.rfft(m)) ** 2, np.fft.rfftfreq(len(m), 1 / sr)
        q = lambda a, b: 10 * np.log10(P[(fr >= a) & (fr < b)].sum() + 1e-12)
        mid = q(300, 3000)
        hi, lo, pr = q(6000, 2e4) - mid, q(20, 150) - mid, q(2500, 5000) - mid
        want = songs.LUFS if n.startswith("s_") else mood.LOUD.get(n, -18 if loop else -16)
        ref = len(sf.read(OUT / f"{n}.wav")[0])
        g = (abs(L - want) < .5 and tp < -1 and abs(m.mean()) < 1e-3 and (loop or on < 15) and hi < -12 and lo < 0 and abs(len(x) - ref) <= 1
             and info["sample_rate"] == "44100" and info["channels"] == 2)
        print(f"  {n:14} {len(x) / sr:6.3f} {L:6.2f} {tp:6.2f} {m.mean():+.5f} {on:5.1f}ms {hi:8.1f} {lo:8.1f} {pr:9.1f} "
              f"{10 * np.log10((m ** 2).mean() / (x ** 2).mean()):8.2f}  {int(info['bit_rate']) // 1000}k " + ok(g, f"{n} 檔案"))


def touches(d):
    """觸控音效：單聲道、最大音量 −12 dBFS 上下、一開始就有聲音、有音高的要準、同一類的一樣大聲。"""
    print(f"  {'檔案':12} 秒     樣本數  真峰值  開頭   響度   重心")
    for n in touch.ALL:
        f = Path(d) / f"x_{n}.mp3"
        w = OUT / "chk.wav"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(f), "-c:a", "pcm_f32le", str(w)], check=True)
        x, sr = sf.read(w, always_2d=True)
        w.unlink()
        m = x[:, 0]
        tp, on = true_peak(x), np.flatnonzero(np.abs(m) > np.abs(m).max() * .1)[0] / sr * 1000
        P, fr = np.abs(np.fft.rfft(m, 1 << 18)) ** 2, np.fft.rfftfreq(1 << 18, 1 / sr)
        c = ""
        if n in touch.PITCH:                      # 最明顯的那個音是不是要的音（同音名就好，小鈴的泛音可能差八度）
            k = 69 + 12 * np.log2(fr[int(np.argmax(P))] / 440)
            c = 100 * ((k - touch.PITCH[n] + 6) % 12 - 6)
        L = loud(np.stack([m, m], 1) * .7071, .12)
        g = (x.shape[1] == 1 and sr == 44100 and -18.5 < tp < -11.4 and on < 40 and len(m) == len(sf.read(OUT / f"x_{n}.wav")[0])
             and (c == "" or abs(c) < 25))
        print(f"  x_{n:10} {len(m) / sr:5.3f} {len(m):6} {tp:7.2f} {on:5.1f}ms {L:6.1f} {(fr * P).sum() / P.sum():6.0f}Hz"
              + (f"  音差 {c:+.0f} 音分" if c != "" else "") + "  " + ok(g, f"x_{n}"))


def original():
    lib = known.library()
    ph = {}
    for _, ln in score.LINES:
        t = "".join(c for c, _, _ in ln)
        ph.setdefault(tuple((k, d) for _, k, d in ln), t)
    whole = [(k, d) for b, k, d, *_ in score.melody()]
    print(f"  曲庫 {len(lib)} 首（遊戲現有 {len(known.game_songs())} 首）")
    for p, t in ph.items():
        c, l, r = known.compare(list(p), lib, 1)[0], known.longest(list(p), lib), known.longest(list(p), lib, True)
        print(f"  {t:9} 最像 {c[1]}：{c[0]:.2f}（音程相同 {c[3]}/{len(p) - 1}）  最長相同音程 {l[0]} 音（{l[1]}）  連節奏也相同 {r[0]} 音  "
              + ok(c[0] < .8 and r[0] < 6, f"{t} 太像 {c[1]}"))
    c = known.compare(whole[:14], lib, 1)[0]
    print(f"  勾子＋回答（14 音）最像 {c[1]}：{c[0]:.2f}")


def pitch():
    print("一、音準")
    S = {n: songs.build(n) for n in songs.ALL}
    for n, t in dict(lou=["altr", "clar"], row=["flute", "clar", "cel"], old=["bsn", "flute"], farm=["harmo", "clar", "flute"], mary=["altr", "enh"],
                     twinkle=["cel", "flute", "vln", "box"], john=["clar", "flute", "vib", "bsn", "chi"], weasel=["org", "flute", "clar"],
                     bridge=["mar", "clar", "kal"], lav=["box", "vln", "flute", "clar"], bun=["vib", "clar"]).items():
        pitch_lead("s_" + n, S[n], t)
    pitch_all(S.values())
    if ONLY:
        return
    th = theme.build()
    pitch_lead("theme", th, ["rec", "clar", "whis"])
    J, M = {n: f().damp(jingle.RING, jingle.QUIET) for n, f in jingle.ALL.items()}, {n: f() for n, f in mood.ALL.items()}
    for n, t in dict(clear_a=["flute"], clear_b=["clar"], clear_c=["box"], island=["flute"], friend=["oca"], dress=["cel"], healed=["clar"]).items():
        pitch_lead(n, J[n], t)
    for n, t in dict(home=["whis"], clinic=["cel"], ball=["vln"], night=["box"]).items():
        pitch_lead(n, M[n], t)
    pitch_all([th, *J.values(), *M.values()])


def seams(d):
    print("二、循環接縫")
    for n in songs.ALL:
        seam("s_" + n, songs.build(n), room(**songs.IR), d, songs.ride)
    if ONLY:
        return
    seam("theme", theme.build(), room(**theme.IR), d)
    seam("theme_karaoke", theme.strip(theme.build()), room(**theme.IR), d)
    for n in mood.ALL:
        seam(n, mood.ALL[n](), room(**mood.ROOM[n]), d)


def main(a):
    global ONLY
    if "songs" in a:
        ONLY = True
        a = [q for q in a if q != "songs"]
    d = next((q for q in a if not q.isdigit()), OUT / "mp3")
    w = [q for q in a if q.isdigit()] or list("1234")
    if "1" in w:
        pitch()
    if "2" in w:
        seams(d)
    if "3" in w:
        print("三、檔案（解開 mp3 之後量）")
        files(d)
        touches(d)
    if "4" in w and not ONLY:
        print("四、原創")
        original()
    print("全部通過" if not BAD else "沒過：" + "；".join(BAD))
    return len(BAD)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
