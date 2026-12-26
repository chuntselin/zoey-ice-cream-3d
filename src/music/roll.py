"""畫鋼琴捲軸圖：python3 roll.py [輸出資料夾]
主題曲（每個音下面是歌詞）→ theme_roll.png、lyrics.txt；十一首兒歌 → songs_roll_1.png、songs_roll_2.png（加 songs 只畫兒歌）"""
import sys
from pathlib import Path

import matplotlib
import numpy as np
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, Patch

from mix import OUT
from score import BARS, BPM, LINES, melody

INK, INK2, GRID, HOOK, REST = "#191919", "#666666", "#e6e6e6", "#f47230", "#257de0"
NOTE = {62: "D4", 64: "E4", 65: "F4", 67: "G4", 69: "A4", 70: "Bb4", 72: "C5"}
ANSWER = {4: (3, "叭噗！"), 6: (3, "叮叮叮"), 8: (3, "叭噗！"), 10: (3, "馬林巴往上跑"), 11: (3.5, "叮"), 12: (3.62, "叮叮"),
          16: (3, "叭噗！"), 18: (1.12, "拍")}   # 第幾小節：（第幾拍, 樂器在空拍的回答）


def font():
    have = {f.name for f in font_manager.fontManager.ttflist}
    for n in ("Noto Sans CJK TC", "Noto Sans TC", "Noto Sans CJK JP"):
        if n in have:
            return n
    return "sans-serif"


def draw(path):
    plt.rcParams.update({"font.family": [font(), "DejaVu Sans"], "axes.unicode_minus": False})
    M = melody()
    fig, axs = plt.subplots(4, 1, figsize=(13, 12.6), facecolor="white")
    rows = [("A1", 2), ("A2", 6), ("B", 10), ("A3", 14)]
    for ax, (sec, b0) in zip(axs, rows):
        x0 = b0 * 4
        ax.set_xlim(-.05, 16.05)
        ax.set_ylim(59.6, 74)
        for k in NOTE:
            ax.axhline(k, color=GRID, lw=.8, zorder=0)
        for i in range(17):
            ax.axvline(i, color="#cfcfcf" if i % 4 == 0 else GRID, lw=1.2 if i % 4 == 0 else .6, zorder=0)
        for b, k, d, ch, ln, s in M:
            if not x0 <= b < x0 + 16:
                continue
            x = b - x0
            c = HOOK if ln in (1, 3, 7) else REST
            ax.add_patch(FancyBboxPatch((x + .04, k - .42), d - .08, .84, boxstyle="round,pad=0,rounding_size=.12",
                                        mutation_aspect=.9, fc=c, ec="white", lw=1.2, zorder=3))
            ax.text(x + min(d, 1) / 2, k - .72, ch, ha="center", va="top", fontsize=17, color=INK, zorder=4)
        for i in range(4):
            bar = b0 + i + 1
            ax.text(i * 4 + .08, 73.7, f"第 {bar} 小節", ha="left", va="top", fontsize=9.5, color=INK2)
            if bar in ANSWER:
                p, t = ANSWER[bar]
                for q in ((p, p + 1, p + 2) if bar == 18 else (p,)):
                    ax.text(i * 4 + q, 62.6 if bar in (12, 18) else 63.4, t, ha="center", va="center", fontsize=11, color=INK2)
        ax.set_yticks(list(NOTE), list(NOTE.values()), fontsize=10, color=INK2)
        ax.set_xticks([])
        ax.tick_params(length=0)
        for q in ax.spines.values():
            q.set_visible(False)
        ax.set_title({"A1": "A　直笛＋長笛", "A2": "A　加上鐵琴、弦樂、單簧管", "B": "B　單簧管，像坐船", "A3": "A　整團，口哨也加進來"}[sec],
                     loc="left", fontsize=12.5, color=INK, pad=8)
    fig.suptitle("〈小羽的冰淇淋車〉旋律與歌詞", x=.055, y=.988, ha="left", fontsize=20, color=INK, weight="bold")
    fig.text(.055, .945, f"F 大調・每分鐘 {BPM} 拍・音域 D4–C5・一個字一個音。灰字是樂器在空拍的回答。樂器吹的比這裡高八度（B 段除外）。",
             fontsize=11, color=INK2, ha="left")
    fig.legend(handles=[Patch(fc=HOOK, label="勾子（歌名那一句）"), Patch(fc=REST, label="其他句子")], loc="upper right",
               bbox_to_anchor=(.985, .992), ncol=2, frameon=False, fontsize=11, labelcolor=INK)
    fig.subplots_adjust(left=.055, right=.985, top=.905, bottom=.015, hspace=.24)
    fig.savefig(path, dpi=110)


def lyrics(path):
    t = ["".join(c for c, _, _ in ln) for _, ln in LINES]
    t[4] = "一座島，兩座島，"
    end = ["，", "。", "，", "。", "", "！", "，", "！"]
    out = ["〈小羽的冰淇淋車〉", "", f"F 大調，每分鐘 {BPM} 拍，唱的音域 D4–C5。★ 是勾子（歌名那一句，所有短音效都用它做的）。", ""]
    for i, (s, e) in enumerate(zip(t, end)):
        star = "★ " if i in (0, 2, 6) else "　 "
        out.append(star + s + e + {0: "　（叭噗！）", 2: "　（叭噗！）", 6: "　（叭噗！）", 7: "　（拍、拍、拍）"}.get(i, ""))
        if i in (1, 3, 5):
            out.append("")
    out += ["", "括號裡是樂器在空拍的回答，小孩可以跟著喊、跟著拍。", "",
            "每個字對到的音（數字是拍長）："]
    for i, (_, ln) in enumerate(LINES):
        out.append(f"{i + 1}　" + "　".join(f"{c} {NOTE[k]}×{d:g}" for c, k, d in ln))
    Path(path).write_text("\n".join(out) + "\n")


def draw_songs(names, path):
    """每首一列：橘＝旋律、藍＝對旋律、灰＝伴奏、深灰＝低音。直線是每一小節，粗線是每一遍的開頭。"""
    import songs
    from arr import nt
    plt.rcParams.update({"font.family": [font(), "DejaVu Sans"], "axes.unicode_minus": False})
    fig, axs = plt.subplots(len(names), 1, figsize=(17, 3.05 * len(names)), facecolor="white")
    BACK = {"uke", "stk", "nyl", "harp", "piz", "kal", "acc", "str", "ooh", "mar"}
    for ax, n in zip(np.atleast_1d(axs), names):
        s = songs.build(n)
        bar = {"lav": 3, "row": 2, "weasel": 2}.get(n, 4)
        tune = songs.passes(n)
        want = {(round(b, 2), k % 12): d for p in tune for b, k, d in p}
        for x in np.arange(0, s.beats + .1, bar):
            ax.axvline(x, color=GRID, lw=.6, zorder=0)
        for p in tune:
            ax.axvline(p[0][0], color="#9a9a9a", lw=1.4, zorder=1)
        lead = {}
        for l in s.log:                            # 同一個音有好幾個樂器時，旋律只標最前面那個
            nm, k, b = l[0], l[1], round(l[5] % s.beats, 2)
            if nm not in songs.QUIET and nm not in ("bas", "dbl", "str", "ooh", "uke", "stk", "nyl", "harp", "acc") and (b, k % 12) in want:
                lead.setdefault((b, k % 12), []).append(nm)
        for l in s.log:
            nm, k, t, d, _, b, _ = l
            if nm in songs.QUIET:
                continue
            b %= s.beats
            w = d / (s.sec0(1) if n != "x" else 1)
            mel = nm in lead.get((round(b, 2), k % 12), []) and nm not in ("glk",)
            c, z, h = (HOOK, 5, .9) if mel else (INK2, 2, .6) if nm in ("bas", "dbl") else ("#cfcfcf", 2, .6) if nm in BACK else (REST, 4, .8)
            ax.barh(k, min(w, s.beats - b), left=b, height=h, color=c, zorder=z, lw=0)
        ax.set_xlim(-.3, s.beats + .3)
        ax.set_ylim(35, 97)
        ax.set_yticks([36, 48, 60, 72, 84, 96], ["C2", "C3", "C4", "C5", "C6", "C7"], fontsize=9, color=INK2)
        ax.set_xticks([p[0][0] for p in tune], [f"第 {i + 1} 遍" for i in range(len(tune))], fontsize=9, color=INK2)
        ax.tick_params(length=0)
        for q in ax.spines.values():
            q.set_visible(False)
        ax.set_title(f"{n}　{songs.TITLE[n]}　{s.n / 44100:.1f} 秒　" + songs.ALL[n].__doc__.split("。")[0], loc="left", fontsize=11.5, color=INK)
    fig.legend(handles=[Patch(fc=HOOK, label="旋律"), Patch(fc=REST, label="對旋律、點綴"), Patch(fc="#cfcfcf", label="伴奏"), Patch(fc=INK2, label="低音")],
               loc="upper right", ncol=4, frameon=False, fontsize=11, labelcolor=INK)
    fig.tight_layout(rect=(0, 0, 1, .985))
    fig.savefig(path, dpi=62)


if __name__ == "__main__":
    a = [q for q in sys.argv[1:] if q != "songs"]
    d = Path(a[0] if a else OUT)
    if "songs" not in sys.argv:
        draw(d / "theme_roll.png")
        lyrics(d / "lyrics.txt")
        print(font(), BARS, "小節 →", d)
    import songs
    n = list(songs.ALL)
    draw_songs(n[:6], d / "songs_roll_1.png")
    draw_songs(n[6:], d / "songs_roll_2.png")
