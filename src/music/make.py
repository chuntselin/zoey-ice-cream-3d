"""一次做完全部：python3 make.py [--to 資料夾] [名稱…]

名稱：theme theme_karaoke clear_a clear_b clear_c island friend dress healed home clinic ball night（不寫就全部）
母帶 WAV 存在 out/（不進版控），--to 指定 mp3 要放哪裡（預設 out/mp3）。
"""
import json
import sys
import time

import jingle
import mood
import theme
from mix import OUT, master, save

NAMES = ["theme", "theme_karaoke", *jingle.ALL, *mood.ALL]
MUSIC, JINGLE = -18, -16                          # LUFS


def one(n):
    if n.startswith("theme"):
        s, x = theme.render(karaoke=n != "theme")
        return master(x, MUSIC, True)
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
    for n in a or NAMES:
        t = time.time()
        x, rep = one(n)
        save(n, x, dest)
        print(n, json.dumps(rep), f"{time.time() - t:.0f}s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
