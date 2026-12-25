"""原創性檢查：把主題曲的樂句跟大家熟悉的曲子比對（音程＋節奏）。

曲庫 = 遊戲裡現有的 11 首（直接從 game_v7.html、core.py 讀）＋ 下面這些憑記憶記的譜。
記譜：C D E F G A B 是中音，小寫 g a b 是低音，c d e f 加一撇（c'）是高音，# b 升降；冒號後面是拍數。
只記旋律最有名的那一兩句，夠拿來比對就好。
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEMI = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)

K = {
 # 冰淇淋車、街頭常聽到的
 "Turkey in the Straw 主歌": "E:.5 D:.5 C C:.5 D:.5 C:.5 g:.5 e_:.5 g:.5 C C:.5 D:.5 E:.5 E:.5 D:.5 C:.5 D D:.5 C:.5 D:.5 D:.5 E:.5 G:.5 G",
 "Turkey in the Straw 主歌（另一版）": "E:.5 D:.5 C:.5 C:.5 C:.5 C:.5 g g:.5 a:.5 C:.5 C:.5 D:.5 E:.5 G G G:.5 E:.5 C:.5 D:.5 E E D D:2",
 "Turkey in the Straw 副歌": "c' c':.5 c':.5 c':.5 A:.5 G c' A:.5 G:.5 E:2 G G:.5 G:.5 G:.5 E:.5 D",
 "The Entertainer": "D:.5 D#:.5 E:.5 c' E:.5 c' E:.5 c':3 c':.5 d':.5 d#':.5 e':.5 c':.5 d':.5 e' B:.5 d' c':3",
 "Greensleeves": "a C:2 D E:1.5 F:.5 E D:2 b g:1.5 a:.5 b C:2 a a:1.5 g#:.5 a b:2 g# e_:2",
 "O Sole Mio": "G:.5 F:.5 E:.5 D:.5 C:3 D:.5 E:.5 C:1 b:2 a:2",
 "Pop! Goes the Weasel（英國版）": "C D:.5? D E:.5 G:.5 E:.5 C",
 "Girls and Boys Come Out to Play": "G:2 E F:1 E D C:2 E G:2 G A:2 A G:3",
 "Whistle While You Work": "G:.5 E:.5 G:.5 E:.5 C:2 G:.5 E:.5 G:.5 E:.5 C:2",
 "Popeye": "C:1.5 C:.5 C:.5 a:.5 C:.5 D:.5 E D:2",
 "Music Box Dancer": "C:.5 E:.5 G:.5 c':.5 G:.5 E:.5 C:.5 E:.5 G:.5 c':.5",
 # 台灣孩子每天聽到的
 "學校鐘聲（西敏寺）": "E C D g:2 g D E C:2 E D C g:2 g D E C:2",
 "垃圾車：給愛麗絲": "e':.5 d#':.5 e':.5 d#':.5 e':.5 B:.5 d':.5 c':.5 A:1.5 C:.5 E:.5 A:.5 B:1.5 E:.5 G#:.5 B:.5 c':1.5",
 "垃圾車：少女的祈禱": "E:.5 G:.5 c' e':1.5 d':.5 c' B:.5 d' c':.5 A:.5 G:2",
 "全家便利商店門鈴": "E:.5 C:.5 g:.5 C:.5 D:.5 G:1.5 D:.5 E:.5 D:.5 g:.5 C:1.5",
 "生日快樂": "g:.75 g:.25 a g C b:2 g:.75 g:.25 a g D C:2 g:.75 g:.25 G E C b a F:.75 F:.25 E C D C:2",
 "小蜜蜂／蝴蝶（Lightly Row）": "G E E:2 F D D:2 C D E F G G G:2 G E E:2 F D D:2 C E G G C:4",
 "小毛驢": "C:.5 C:.5 C:.5 E:.5 G:.5 G:.5 G:.5 G:.5 A:.5 A:.5 A:.5 c':.5 G:2 F:.5 F:.5 F:.5 A:.5 E:.5 E:.5 E:.5 E:.5 D:.5 D:.5 D:.5 D:.5 G:1.5",
 "妹妹背著洋娃娃（版本一）": "G:.5 G:.5 E:.5 G:.5 A:.5 G:.5 E D:.5 E:.5 G:.5 E:.5 D:.5 C:.5 D E:.5 E:.5 G:.5 E:.5 D:.5 C:.5 a g:.5 a:.5 C:.5 E:.5 D:.5 D:.5 C",
 "妹妹背著洋娃娃（版本二）": "G:.5 G:.5 G:.5 G:.5 A:.5 A:.5 G E:.5 E:.5 G:.5 E:.5 D:.5 E:.5 D C:.5 C:.5 E:.5 E:.5 D:.5 C:.5 a C:.5 D:.5 E:.5 G:.5 D:.5 E:.5 C",
 "妹妹背著洋娃娃（版本三）": "C:.5 C:.5 E:.5 E:.5 G:.5 G:.5 G A:.5 A:.5 c':.5 A:.5 G:.5 E:.5 G",
 "火車快飛": "G:.5 G:.5 E:.5 C:.5 G:.5 G:.5 E:.5 C:.5 D:.5 E:.5 F:.5 F:.5 E:.5 F:.5 G:.5 G:.5 A:.5 A:.5 G:.5 F:.5 E:.5 D:.5 C",
 "造飛機": "C:.5 D:.5 E C:.5 D:.5 E G:.5 G:.5 E:.5 D:.5 C",
 "三輪車": "C:.5 C:.5 D E:.5 E:.5 G G:.5 A:.5 G:.5 E:.5 D:.5 C:.5 D",
 "大象": "G:2 E C:3 G:2 E C:3 D D D E F E D:3",
 "哥哥爸爸真偉大": "C:.5 C:.5 E:.5 C:.5 G:.5 E:.5 G A:.5 A:.5 G:.5 E:.5 D:2",
 "茉莉花": "E E:.5 G:.5 A:.5 c':.5 c':.5 A:.5 G G:.5 A:.5 G:2",
 "康定情歌": "E:.5 G:.5 A A:.5 G:.5 A:.5 E:.5 D:2 E:.5 G:.5 A A:.5 G:.5 A E:2",
 "鳳陽花鼓": "G:.5 G:.5 E:.5 G:.5 c':.5 A:.5 G E:.5 G:.5 E:.5 D:.5 C:2",
 "丟丟銅仔": "A:.5 A:.5 E:.5 G:.5 A:2 A:.5 c':.5 A:.5 G:.5 E:2",
 "望春風": "g:1.5 g:.5 a C:.5 D:.5 E:1.5 G:.5 E:2 D:1.5 E:.5 D C:.5 a:.5 g:2",
 "天黑黑": "E:.5 E:.5 G A:.5 G:.5 E D:.5 E:.5 G:.5 E:.5 D:.5 C:.5 a",
 "捕魚歌": "G:.5 G:.5 E:.5 G:.5 A:.5 c':.5 G E:.5 G:.5 E:.5 D:.5 C:2",
 "泥娃娃": "E:.5 E:.5 E:1 E:.5 E:.5 E:1 a:.5 b:.5 C:.5 D:.5 E:2",
 "潑水歌": "C:.5 C:.5 C:.5 E:.5 G:.5 G:.5 G:.5 E:.5 F:.5 F:.5 F:.5 A:.5 G:2",
 "當我們同在一起（Augustin）": "G:1.5 A:.5 G:.5 F:.5 E C C D g g E C C G:1.5 A:.5 G:.5 F:.5 E C C D g:2 C:3",
 "青蛙的歌（かえるの合唱）": "C D E F E D C:2 E F G A G F E:2 C:2 C:2 C:2 C:2",
 "握緊拳頭（むすんでひらいて）": "E:1.5 D:.5 C C D D F:.5 E:.5 D:.5 C:.5 G G F E D C:2",
 "哆啦A夢": "g:.75 C:.25 C:.75 E:.25 A:.75 E:.25 G:1.5 G:.75 A:.25 G:.75 E:.25 F:.75 E:.25 D:1.5",
 "龍貓 散步": "G:1.5 E:.5 C c':.5 B:.5 A:1.5 G:2 A:1.5 F:.5 D G:.5 F:.5 E:2",
 "龍貓 主題": "e':.5 d':.5 c' G:2.5 f':.5 d':.5 B:1 G:2",
 "天空之城": "a:.5 b:.5 C:1.5 b:.5 C E b:3 e_ a:1.5 g:.5 a C g:3",
 # 英文兒歌
 "Baby Shark": "D E G:.5 G:.5 G:.5 G:.25 G:.5 G:.25 G:.5 D:.5 E:.5 G:.5 G:.5 G:.5 G:.25 G:.5 G:.25",
 "Do-Re-Mi": "C:1.5 D:.5 E:1.5 C:.5 E C E:2 D:1.5 E:.5 F:.5 F:.5 E:.5 D:.5 F:4 E:1.5 F:.5 G:1.5 E:.5 G E G:2 F:1.5 G:.5 A:.5 A:.5 G:.5 F:.5 A:4 G:1.5 C:.5 D:.5 E:.5 F:.5 G:.5 A:4 A:1.5 D:.5 E:.5 F#:.5 G:.5 A:.5 B:4 B:1.5 E:.5 F#:.5 G#:.5 A:.5 B:.5 c':3",
 "The Wheels on the Bus": "g:.5 C C:.5 C:.5 C E G E C:2 D b g:2 G E C:2 g:.5 C C:.5 C:.5 C E G E C:2 D:2 g:1.5 g:.5 C:2",
 "If You're Happy": "g:.5 g:.5 C:.5 C:.5 C:.5 C:.5 C:.5 C:.5 b:.5 C:.5 D:2 g:.5 g:.5 D:.5 D:.5 D:.5 D:.5 D:.5 D:.5 C:.5 D:.5 E:2",
 "Itsy Bitsy Spider": "g:.5 C C:.5 C D:.5 E:1.5 E E:.5 D C:.5 D E:.5 C:1.5 E:1.5 E F:.5 G:1.5 G F:.5 E F:.5 G E:.5",
 "Bingo": "g C C g g a a g:.5 g:.5 C:.5 C:.5 D D E:2 C E E F F F:2 D D E E E:2 C C D D D b C:2",
 "Head Shoulders": "G:1.5 A:.5 G:.5 F:.5 E:.5 F:.5 G C C:.5 D:.5 E:2 C C:.5",
 "Ten Little Indians": "C C:.5 C:.5 C C:.5 C:.5 E G G:.5 E:.5 C D D:.5 D:.5 D D:.5 D:.5 b D D:.5 b:.5 g",
 "Mulberry Bush": "C C:.5 C C:.5 C E:.5 G E:.5 C C:.5 C C:.5 D D:.5 D C:.5 b a:.5 g",
 "Hickory Dickory Dock": "E:.5 F:.5 G:.5 G:.5 A:.5 B:.5 c':1.5 E:.5 G G:.5 F F:.5 E:1.5",
 "Humpty Dumpty": "E G:.5 F A:.5 G:.5 A:.5 B:.5 c':1.5 E G:.5 F A:.5 G:.5 F:.5 E:.5 D:1.5",
 "Ring Around the Rosie": "G G:.5 E A:.5 G E:.5 F? G:.5 G E:.5 A:.5? G E",
 "It's Raining / A-Tisket": "G E A:.5 G E:1.5 F:.5 G:.5 G:.5 E:.5 A:.5 G E",
 "Rain Rain Go Away": "G E G:.5 G:.5 E G:.5 G:.5 E A:.5 A:.5 G:.5 G:.5 E",
 "Alouette": "C:1.5 D:.5 E E D:.5 C:.5 D:.5 E:.5 C g C:1.5 D:.5 E E D:.5 C:.5 D:.5 E:.5 C:2",
 "Au Clair de la Lune": "C C C D E:2 D:2 C E D D C:4 D D D D a:2 a:2 D C b a g:4",
 "Sur le Pont d'Avignon": "C C C:2 D D D:2 E F G C b C D g C C C:2 D D D:2 E F G C D b C:2",
 "Three Blind Mice": "E:1.5 D:1.5 C:3 E:1.5 D:1.5 C:3 G:1.5 F F:.5 E:3",
 "I'm a Little Teapot": "C:.5 D:.5 E:.5 F:.5 G c' A c' G:2 F:.5 F:.5 F:.5 F:.5 E:.5 E:.5 E D:.5 D:.5 D:.5 D:.5 C:2",
 "The Muffin Man": "g:.5 C C:.5 D:.5 E C C:.5 b:.5 D D:.5 C:.5 b g g:.5",
 "The Bear Went Over the Mountain": "C E E E D E F:2 E D D D C D E:2 C",
 "Polly Put the Kettle On": "G:.5 A:.5 G:.5 F:.5 E C C A:.5 B:.5 A:.5 G:.5 F D D",
 "Kookaburra": "G G G:.5 G:.5 G:.5? A A A:.5 A:.5 G E G E",
 "Hush Little Baby": "g E E:.5 E:.5 F:.5 E:.5 D D:.5 D:.5 g D D:.5 D:.5 E:.5 D:.5 C C:.5",
 "Rock-a-bye Baby": "E:2 G c':2 B A:2 G E:2 C",
 "Brahms Lullaby": "E:.5 E:.5 G:2 E:.5 E:.5 G:2 E:.5 G:.5 c' B:1.5 A:.5 A G",
 "Kum Ba Yah": "C E G G G A A G:4 C E G G G F E D:4",
 "Michael Row the Boat": "C E G E G A G:3 E G A:4 G:4",
 "Shortnin' Bread": "c':.5 A:.5 c':.5 A:.5 G:.5 A:.5 c' c':.5 A:.5 G:.5 A:.5 E:2",
 "Li'l Liza Jane": "E D C:.5 E:.5 G G A G:.5 E:.5 G:2",
 # 民謠、節慶
 "Oh! Susanna": "C:.5 D:.5 E G G:.75 A:.25 G E C:.75 D:.25 E E D C D:3 C:.5 D:.5 E G G:.75 A:.25 G E C:.75 D:.25 E E D D C:3",
 "Camptown Races": "G G E G A G E:2 E D:3 E D:3 G G E G A G E:2 D:1.5 E:.5 D C:2",
 "Dixie": "G:.5 E:.5 C C C:.5 D:.5 E:.5 F:.5 G G G E A A A:1.5 G:.5 A",
 "Yankee Doodle": "C C D E C E D g C C D E C:2 b:2 C C D E F E D C b g a b C:2 C:2",
 "She'll Be Coming Round the Mountain": "g:.5 a:.5 C C C C a g e_ g C:3 C:.5 D:.5 E E E E G E D C D:3",
 "Clementine（新年好）": "C:.75 C:.25 C g E:.75 E:.25 E C C:.75 E:.25 G:1.5 G:.5 F:.75 E:.25 D:2 D:.75 E:.25 F F E:.75 D:.25 E C",
 "You Are My Sunshine": "g C D E:2 E E D# E C:2 C C D E F:2 A A G F E:3",
 "When the Saints": "C E F G:4 C E F G:4 C E F G:2 E:2 C:2 E:2 D:4",
 "Skip / Buffalo Gals": "C:.5 C:.5 C D:.5 E:.5 G G:.5 E:.5 F D G E",
 "Little Brown Jug": "E:.5 G:.5 G F:.5 A:.5 A B:.5 B:.5 B:.5 A:.5 G A:.5? B c'",
 "Auld Lang Syne": "g C:1.5 C:.5 C E D:1.5 C:.5 D E C:1.5 C:.5 E G A:3 A G:1.5 E:.5 E C D:1.5 C:.5 D E C:1.5 a:.5 a g C:3",
 "My Bonnie": "g E:1.5 D:.5 C D C a g e_:4 g E:1.5 D:.5 C C b C D:4",
 "Red River Valley": "g C E E D E D C D C a C:3 g C E C E G F E D:4",
 "Home on the Range": "g g C D E:2 C b a F F F:2 F F G",
 "Daisy Bell": "G:3 E:3 C:3 g:3 a b C a:2 C g:6 D:3 G:3 E:3 C:3 a b C D:2 E D:5",
 "Take Me Out to the Ball Game": "C:2 c' A G E G:3 D:3 C:2 c' A G E G:6",
 "Swanee River": "E:3 D:.5 C:.5 E D C c' A c':1.5 G:2 E:1.5 C:.5 D:4",
 "Jingle Bells": "E E E:2 E E E:2 E G C:1.5 D:.5 E:4 F F F:1.5 F:.5 F E E E:.5 E:.5 E D D E D:2 G:2",
 "Jingle Bells 主歌": "g E D C g:3 g:.5 g:.5 g E D C a:4",
 "Rudolph": "G:.5 A G:.5 E c' A G:3 G:.5 A:.5 G:.5 A:.5 G c' B:3",
 "Deck the Halls": "G:1.5 F:.5 E D C D E C D:.5 E:.5 F:.5 D:.5 E:1.5 D:.5 C b C:2",
 "We Wish You a Merry Christmas": "g C C:.5 D:.5 C:.5 b:.5 a a a D D:.5 E:.5 D:.5 C:.5 b g",
 "O Christmas Tree": "g C:.75 C:.25 C:1.5 D:.5 E:.75 E:.25 E:1.5 E:.5 D:.5 E:.5 F b D C",
 "Ode to Joy": "E E F G G F E D C C D E E:1.5 D:.5 D:2 E E F G G F E D C C D E D:1.5 C:.5 C:2",
 "Pachelbel Canon": "e':2 d':2 c':2 B:2 A:2 G:2 A:2 B:2 c' B c' E D G E F",
 "Simple Gifts": "g g C:1 C:.5 D:.5 E:.5 C:.5 E:.5 F:.5 G G:.5 F:.5 E D C",
 "Scarborough Fair": "a:2 a E:2 E b:1.5 C:.5 b a:3 E G A:2 G E F# D E:3",
 # 卡通與流行（避免撞到）
 "It's a Small World 主歌": "E:.5 F:.5 G e' c' d':.5 c':.5 c' B B:2 D:.5 E:.5 F d' B c':.5 B:.5 A G G:2",
 "It's a Small World 副歌": "C:1.5 C:.5 E C D:1.5 D:.5 D:2 D:1.5 D:.5 F D E:1.5 E:.5 E:2 E:1.5 E:.5 G E F F:.5 E:.5 D:2 g:2 b:2 C:2",
 "Mickey Mouse March": "G:1 G G c' e' c' A:2? G:.5 F:.5 E:2",
 "Peppa Pig": "G:1 E:.5 C:.5 D g:1.5 g:.5 b:.5 D:.5 F:.5 E C",
 "I Love You (Barney)": "G E G:2 G E G:2 A G F E D E F:2",
 "Edelweiss": "E:2 G d':3 c':2 G F:3 E:2 E E:1 F G A:3 G:3",
 "A Spoonful of Sugar": "C:.5 D:.5? E:.5 G:.5 G G:.5 A:.5 G E:.5",
 "Shave and a Haircut": "c' G:.5 G:.5 A G:2 B c'",
 "Can-can": "C:2 D:.5 F:.5 E:.5 D:.5 G G G:.5 A:.5 E:.5 F:.5 D D D:.5 F:.5 E:.5 D:.5 C:.5 c':.5 B:.5 A:.5 G:.5 F:.5 E:.5 D:.5",
 "William Tell": "g:.25 g:.25 g:.5 g:.25 g:.25 g:.5 g:.25 g:.25 C:.5 D:.5 E:.5",
 "Mozart Eine Kleine": "C:1.5 g:.5 C:1.5 g:.5 C:.5 g:.5 C:.5 E:.5 G:2 F:1.5 D:.5 F:1.5 D:.5 F:.5 D:.5 b:.5 D:.5 g:2",
}


def parse(s):
    out = []
    for q in s.split():
        q = q.replace("?", "")
        m = re.fullmatch(r"([A-Ga-g])([#b]?)(_?)('?)(?::([\d.]+))?", q)
        n, ac, lo, hi, d = m.groups()
        p = SEMI[n.upper()] + (1 if ac == "#" else -1 if ac == "b" else 0)
        if hi:
            p += 12
        elif n in "gab" or lo:
            p -= 12
        out.append((p, float(d or 1)))
    return out


def game_songs():
    """遊戲現有的 11 首。"""
    V = dict(g=-5, a=-3, b=-1, C=0, D=2, E=4, F=5, G=7, A=9, B=11, c=12)
    txt = (HERE.parent / "game_v7.html").read_text() + (HERE.parent / "core.py").read_text()
    out = {}
    for k, s in re.findall(r"(\w+):_\('([^']+)'\)", txt):
        out["遊戲 " + k] = [(V[q[0]], float(q[2:] or 1) if ":" in q else 1.0) for q in s.split()]
    return out


def library():
    L = game_songs()
    L.update({k: parse(v) for k, v in K.items()})
    return L


def compare(ph, lib, top=5):
    """ph=[(半音, 拍)…]。回傳最像的幾處：(分數, 曲名, 位置, 相同音程數, 相同節奏數)。

    逐音對齊滑動比對。每個音程：完全相同 1 分、同方向且差 1–2 半音 .4 分；每個音長比例相同 1 分。
    總分 = .65 × 音程 + .35 × 節奏；整句完全一樣是 1。最後一個音的長短不計。
    """
    iv = [b[0] - a[0] for a, b in zip(ph, ph[1:])]
    rt = [a[1] / ph[0][1] for a in ph[:-1]]
    n, R = len(iv), []
    for nm, s in lib.items():
        for i in range(len(s) - n):
            w = s[i:i + n + 1]
            jv = [b[0] - a[0] for a, b in zip(w, w[1:])]
            jt = [a[1] / w[0][1] for a in w[:-1]]
            e = sum(1.0 if x == y else .4 if x * y > 0 and abs(x - y) <= 2 else 0 for x, y in zip(iv, jv))
            r = sum(abs(x - y) < .02 for x, y in zip(rt, jt))
            R.append((round(.65 * e / n + .35 * r / n, 2), nm, i, sum(x == y for x, y in zip(iv, jv)), r))
    R.sort(key=lambda q: -q[0])
    seen, out = set(), []
    for q in R:
        if q[1] not in seen:
            seen.add(q[1])
            out.append(q)
        if len(out) == top:
            break
    return out


def longest(ph, lib, rhythm=False):
    """最長的共同片段（音程完全相同；rhythm=True 時節奏比例也要相同），回傳音符數。"""
    best = (0, "")
    for nm, s in lib.items():
        for i in range(len(ph)):
            for j in range(len(s)):
                k = 0
                while i + k + 1 < len(ph) and j + k + 1 < len(s):
                    if ph[i + k + 1][0] - ph[i + k][0] != s[j + k + 1][0] - s[j + k][0]:
                        break
                    if rhythm and abs(ph[i + k][1] / ph[i][1] - s[j + k][1] / s[j][1]) > .02:
                        break
                    k += 1
                if k and k + 1 > best[0]:
                    best = (k + 1, nm)
    return best


if __name__ == "__main__":
    L = library()
    print(len(L), "首；遊戲裡的", len(game_songs()), "首")
    for a in sys.argv[1:]:
        p = parse(a)
        print("\n", a, "| 最長相同音程", longest(p, L), "| 連節奏也相同", longest(p, L, True))
        for q in compare(p, L):
            print("   ", *q)
