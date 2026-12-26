"""一次做完全部：python3 make.py [--to 資料夾] [名稱…]

名稱：theme theme_karaoke clear_a clear_b clear_c island friend dress healed home clinic ball night
      s_lou s_row s_old s_farm s_mary s_twinkle s_john s_weasel s_bridge s_lav s_bun（十一首兒歌）
      touch（二十六個觸控音效 x_*）　songs（兒歌＋觸控音效）　不寫就全部
母帶 WAV 存在 out/（不進版控），--to 指定 mp3 要放哪裡（預設 out/mp3）。
"""
import json
import sys
import time

import jingle
import mood
import songs
import theme
import touch
from mix import OUT, master, save

NAMES = ["theme", "theme_karaoke", *jingle.ALL, *mood.ALL, *("s_" + n for n in songs.ALL)]
MUSIC, JINGLE = -18, -16                          # LUFS


def one(n):
    if n.startswith("theme"):
        s, x = theme.render(karaoke=n != "theme")
        return master(x, MUSIC, True)
    if n.startswith("s_"):
        s, x = songs.render(n[2:])
        return master(x, songs.LUFS, True)
    if n in mood.ALL:
        s, x = mood.render(n)
        return master(x, mood.LOUD[n], True)
    s, x = jingle.render(n)
    return master(x, JINGLE, False, start=s.pre - .004, length=jingle.LEN[n], fade=jingle.FADE[n])


def main(a):
    dest = OUT / "mp3"
    if "--to" in a:
        i = a.index("--to")
        dest = a[i + 1]
        a = a[:i] + a[i + 2:]
    OUT.mkdir(exist_ok=True)
    (OUT / "mp3").mkdir(exist_ok=True)
    a = [q for n in a or [*NAMES, "touch"] for q in ([*("s_" + k for k in songs.ALL), "touch"] if n == "songs" else [n])]
    for n in a:
        t = time.time()
        if n == "touch":
            for k, x in touch.build().items():
                save("x_" + k, x, dest, kbps=96)
            print("x_*", len(touch.ALL), "個", f"{time.time() - t:.0f}s", flush=True)
            continue
        x, rep = one(n)
        save(n, x, dest, kbps=96 if n.startswith("s_") else 128)
        print(n, json.dumps(rep), f"{time.time() - t:.0f}s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
