# 音樂

主題曲〈小羽的冰淇淋車〉、卡拉 OK 版、過關等短音效、四種心情的背景音樂、十一首兒歌（`s_*`，路上、做冰品、地圖、遊樂園）、
二十六個觸控音效（`x_*`）。全部由程式依樂譜演奏真實樂器的錄音，沒有電子音；唯一算出來的是長笛和口哨的一點吹氣聲。

## 重做一次

```bash
pip install --break-system-packages numpy scipy numba soundfile pyloudnorm matplotlib   # 另外要有 ffmpeg
./fetch.sh                              # 下載音色庫（129.5 MB）和 CC0 錄音（cc0.txt），存到 cache/，不進版控
python3 make.py --to 輸出資料夾          # 全部，約 15 分鐘；母帶 WAV 在 out/
python3 make.py --to 輸出資料夾 songs    # 只做十一首兒歌和觸控音效
python3 make.py --to 輸出資料夾 s_lou touch
python3 roll.py 輸出資料夾               # theme_roll.png、lyrics.txt、songs_roll_1.png、songs_roll_2.png
python3 check.py 輸出資料夾              # 四項檢查；後面加 1 2 3 4 只跑其中幾項，加 songs 只查兒歌和觸控音效
```

每次做出來的波形都一樣（亂數種子固定）。

| 檔案 | 內容 |
|---|---|
| `score.py` | 旋律、歌詞、和弦、烏克麗麗按法、叭噗 |
| `theme.py` | 主題曲編曲，22 小節；`strip()` 拿掉主旋律變成卡拉 OK 版 |
| `jingle.py` | `clear_a/b/c`、`island`、`friend`、`dress`、`healed` |
| `mood.py` | `home`、`clinic`、`ball`、`night` |
| `songs.py` | 十一首兒歌：旋律、編曲、每首的主角樂器 |
| `isles.py` | 二十座島路上的配樂：`python3 isles.py 輸出資料夾 [編號…]`，約 6 分鐘。長度有變要改 `../band.js` |
| `park.py` | 旋轉木馬 `m_caro`（三拍子的遊樂園風琴）、晚安模式 `m_lull`（音樂盒，很慢很小聲） |
| `arr.py` | 編曲工具：簡譜、和弦把位、弦樂走聲部、旋律的連音和換氣、撥弦與刷弦的型 |
| `touch.py` | 觸控音效 |
| `tune_s.py` | 樂器遊戲的木琴、豎琴、鼓、沙鈴（`x_xy* x_hp* x_mb* x_dr* x_sk* x_clap`），積木的木頭聲（`x_tk*`）：`python3 tune_s.py 輸出資料夾` |
| `real.py`、`cc0.txt` | CC0 錄音樂器；`cc0.txt` 是用到的檔案和指紋 |
| `sf2.py`、`voice.py` | 讀音色庫、把一個音變成波形 |
| `mix.py` | 排程、起音對拍、分軌、殘響、母帶、轉 mp3 |
| `tuner.py` → `tune.json` | 每個取樣本身的音差；換樂器時重跑一次 |
| `known.py` | 原創性比對用的曲庫 |
| `LICENSE.md` | 授權，以及上線時要標示誰 |

## 有人唱的版本

`m_song`（整首）和 `m_songend`（最後兩句加口號）是 `sing/make_song.py` 做的，長度和 `m_theme` 完全一樣，唱完可以無縫接純音樂。

```bash
# 聲庫 Qixuan_v2.7.0_DiffSinger_OpenUtau.zip（401 MB）：github.com/yqzhishen/qixuan-diffsinger 的 Releases
# 聲碼器 pc_nsf_hifigan_44.1k_hop512_128bin_2025.02.oudep（改名 .zip 解開）：github.com/openvpi/vocoders 的 Releases
# Kokoro：src/voice-setup.sh 會下載到 src/tts
pip install --break-system-packages onnxruntime pyworld kokoro-onnx
export QIXUAN=解開的聲庫資料夾 VOCODER=解開的.onnx KOKORO=../../tts
cd sing && python3 make_song.py 輸出資料夾      # 約 8 分鐘；要先有 ../out/theme.wav 和 theme_karaoke.wav
```

| 檔案 | 內容 |
|---|---|
| `sing/ds.py` | 歌手：每句一段，時長、音高、氣聲由聲庫自己的模型預測。`gender` 越大越像小孩 |
| `sing/chant.py` | 英文口號：`EV` 是拍子、字、音高 |
| `sing/make_song.py` | 誰唱哪一句、混音、剪出結尾 |

歌聲每次重做都會有一點不同。授權和要標示的字在 `../sound/LICENSE.md`。

## 作曲的想法

- F 大調、每分鐘 105 拍、輕搖擺，唱的音域 D4–C5。遊戲現有的音效用 C D E G A，都在 F 大調裡，疊在一起不會打架
- 「小羽」每次都唱成往下的小三度，跟大人喊小孩名字、叭噗喇叭是同一個音程；勾子接著往上爬，像把車推上坡
- 歌詞跟著國語聲調走，高的字唱高、低的字唱低，才不會聽成別的字
- 所有短音效都是勾子濃縮而成，最後補上主音，變成「登—登！」

## 十一首兒歌

同一個小樂隊、同一個房間，每首一個自己的主角。調性只用 F 和 C 大調，觸控音效疊上去都合。檔案響度 −18 LUFS，跟首頁、診所那幾首一樣；
`band.js` 播放時乘 .30，實際聽到約 −28.5。每首裡面忽大忽小控制在 4 LU 以內，旁白下面不會突然變大聲。

| 檔案 | 曲子 | 主角樂器 | 調、速度 | 秒 | 循環長度（44.1 kHz 樣本） |
|---|---|---|---|---|---|
| `s_lou` | Skip to My Lou | strumstick（像小班鳩琴）、錫笛（口哨＋直笛）、拍手 | F，108 | 35.556 | 1568000 |
| `s_row` | Row, Row, Row Your Boat | 長笛與單簧管輪唱、豎琴 | C，6/8，72 | 40.000 | 1764000 |
| `s_old` | This Old Man | 低音管、撥弦、木魚「叩叩」 | F，120 | 36.000 | 1587600 |
| `s_farm` | Old MacDonald | 口琴、手風琴；低音管當牛、單簧管當鴨 | F，120 | 40.000 | 1764000 |
| `s_mary` | Mary Had a Little Lamb | 中音直笛、英國管、豎琴 | F，104 | 36.923 | 1628308 |
| `s_twinkle` | Twinkle, Twinkle | 鋼片琴、小提琴、音樂盒、「嗚」 | C，132 | 43.636 | 1924364 |
| `s_john` | Frère Jacques | 手搖鐘、三聲部輪唱 | F，104 | 36.923 | 1628308 |
| `s_weasel` | Pop! Goes the Weasel | 小管風琴（街頭手搖風琴）、木頭「啵」 | C，6/8，80 | 36.000 | 1587600 |
| `s_bridge` | London Bridge | 馬林巴、拇指琴、手鼓 | C，108 | 35.556 | 1568000 |
| `s_lav` | Lavender's Blue | 音樂盒、弦樂、豎琴；三拍子 | F，108 | 40.000 | 1764000 |
| `s_bun` | Hot Cross Buns | 鐵琴、尼龍吉他、鼓刷 | C，搖擺，112 | 34.286 | 1512000 |

代號照遊戲裡的 `SONG`。注意 `old` 是 This Old Man（不是 Old MacDonald），`farm` 是 Old MacDonald（不是 The Farmer in the Dell），照遊戲原本唱的那首做。

## 觸控音效

單聲道，最大音量 −12 dBFS；同一類的幾個版本（glug、ice、tick、bite、note）先對齊聽起來的響度，所以有些最大音量會低一點（到 −17.5）。
有音高的只用 C D E G A。

| 檔案 | 聲音 | 秒 | 檔案 | 聲音 | 秒 |
|---|---|---|---|---|---|
| `x_bell` | 銅手鈴搖三下 | 1.20 | `x_yay` | 拇指琴、撥弦往上四個音 | .78 |
| `x_pop` | 拔軟木塞 | .13 | `x_wob` | 木琴晃兩下，尾巴往上問 | .42 |
| `x_plop` | 木鼓、手鼓、一顆大泡泡 | .26 | `x_note1–6` | 拇指琴 C5 D5 E5 G5 A5 C6 | .85 |
| `x_glug1–4` | 真的泡泡，杯子越來越滿 | .28 | `x_swish` | 海浪鼓「沙——」 | .50 |
| `x_ice1–3` | 小鈴碰一下 | .26 | `x_sparkle` | 風鈴串加鋼片琴 | 1.05 |
| `x_tick1–3` | 一粒糖掉在盤子上 | .06 | `x_click` | 木頭按鈕 | .10 |
| `x_bite1–2` | 脆脆的一口 | .29 | | | |

## 接進遊戲時

- 循環曲整條首尾相接（殘響繞回開頭）。精確長度（44.1 kHz 樣本數）：`theme`、`theme_karaoke` 2217600，`home` 882000，`clinic` 835579，`ball` 846720，`night` 858227，兒歌見上表
- 有些瀏覽器解 mp3 會在前後多塞一小段空白，直接 `loop=true` 會聽到縫（iPad 上還沒實測）。做法：`buffer.length` 等於上面的數字就整段循環；比較長的話設 `loopStart = 1105/44100`、`loopEnd = loopStart + 樣本數/44100`。觸控音效同理：解出來比表上長，就從 `1105/44100` 開始播，不然會慢 25 毫秒
- 手指拖著的時候，`gest()` 會用 .25 的機率每一格都觸發音效，一秒可以到十五次。同一種聲音至少隔 .1 秒再播，不然疊起來會變大聲又糊掉；glug、ice、tick、bite 每次隨機挑一個版本
- 觸控檔最大音量都一樣，播放時各自要乘不同的倍數。原本電子音的大小可以當起點：bite .45、pop .3、plop .25、yay .17、note .16、wob .14、bell .13、glug .09、tick .05、ice .045（除以 .25 就是新檔案的倍數）
- 過關音效會跟英文讚美同時播，要讓讚美晚一點，或播讚美時把音效壓小
- 背景音樂照 `duck()` 的做法，旁白說話時壓小
