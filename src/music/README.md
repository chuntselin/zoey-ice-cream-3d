# 音樂

主題曲〈小羽的冰淇淋車〉、卡拉 OK 版、過關等短音效、四種心情的背景音樂。全部由程式依樂譜演奏真實樂器的取樣，**還沒接進遊戲**，先挑選。

## 重做一次

```bash
pip install --break-system-packages numpy scipy numba soundfile pyloudnorm matplotlib   # 另外要有 ffmpeg
./fetch.sh                              # 下載音色庫 FluidR3_GM（129.5 MB，存到 cache/，不進版控）
python3 make.py --to 輸出資料夾          # 全部 13 個 mp3，約 5–8 分鐘；母帶 WAV 在 out/
python3 make.py --to 輸出資料夾 clear_a  # 只做一個
python3 roll.py 輸出資料夾               # theme_roll.png、lyrics.txt
python3 check.py 輸出資料夾              # 四項檢查；後面加 1 2 3 4 只跑其中幾項
```

每次做出來的波形都一樣（亂數種子固定）。

| 檔案 | 內容 |
|---|---|
| `score.py` | 旋律、歌詞、和弦、烏克麗麗按法、叭噗 |
| `theme.py` | 主題曲編曲，22 小節；`strip()` 拿掉主旋律變成卡拉 OK 版 |
| `jingle.py` | `clear_a/b/c`、`island`、`friend`、`dress`、`healed` |
| `mood.py` | `home`、`clinic`、`ball`、`night` |
| `sf2.py`、`voice.py` | 讀音色庫、把一個音變成波形 |
| `mix.py` | 排程、起音對拍、分軌、殘響、母帶、轉 mp3 |
| `tuner.py` → `tune.json` | 每個取樣本身的音差；換樂器時重跑一次 |
| `known.py` | 原創性比對用的曲庫 |
| `LICENSE.md` | 授權，以及上線時要標示誰 |

## 作曲的想法

- F 大調、每分鐘 105 拍、輕搖擺，唱的音域 D4–C5。遊戲現有的音效用 C D E G A，都在 F 大調裡，疊在一起不會打架
- 「小羽」每次都唱成往下的小三度，跟大人喊小孩名字、叭噗喇叭是同一個音程；勾子接著往上爬，像把車推上坡
- 歌詞跟著國語聲調走，高的字唱高、低的字唱低，才不會聽成別的字
- 所有短音效都是勾子濃縮而成，最後補上主音，變成「登—登！」

## 之後要接進遊戲時

- 循環曲整條首尾相接（殘響繞回開頭）。精確長度（44.1 kHz 樣本數）：`theme`、`theme_karaoke` 2217600，`home` 882000，`clinic` 835579，`ball` 846720，`night` 858227
- 有些瀏覽器解 mp3 會在前後多塞一小段空白，直接 `loop=true` 會聽到縫（iPad 上還沒實測）。做法：`buffer.length` 等於上面的數字就整段循環；比較長的話設 `loopStart = 1105/44100`、`loopEnd = loopStart + 樣本數/44100`
- 過關音效現在會跟英文讚美同時播，要讓讚美晚一點，或播讚美時把音效壓小
- 背景音樂照 `duck()` 的做法，旁白說話時壓小
