# 開發說明

單一畫布的 2D 遊戲，純 JavaScript，沒有函式庫。所有指令都在 `src/` 執行。

這是第二版。第一版在 `chuntselin/zoey-ice-cream`，停在 v113，要一直能玩：**不要推送、不要開 PR、不要改它的設定**，除非使用者同意修某個嚴重的錯。兩版同一個網域、共用瀏覽器儲存空間，所以這一版的存檔叫 `zoeyq.*`、餅乾叫 `zoeyq`、快取叫 `zoeyq-site`；第一版的 `zoey.*` 只在第一次打開時讀一次，不寫。改到這些名稱後一定要跑 `tside.py`。

```bash
cd src && ./setup.sh            # 第一次：從 docs/ 還原素材與錄音，並建置
python3 core.py && python3 build.py   # 改完程式後建置，產生 game/index.html
./release.sh 201 "這版改了什麼"   # 上線：建置 → 舊存檔測試 → 產生 docs/ → 網站測試 → 推到 main 與 gh-pages
```

## 建置流程

- `game_v7.html` 是引擎，`core.py` 逐條修補成 `base.html`（每個舊字串都必須存在，否則會報錯）
- `build.py` 把其他 `.js` 併進去，並改掉幾處原本寫死的黑框、時間和音樂（每個舊字串都必須剛好出現一次）
- `split.py` 把錄音切成 `v00.js`（共用）、`v01–v20.js`（每座島）、`v21.js`（診所、城堡）
- `icon.py` 用遊戲裡的小羽畫主畫面圖示，存到 `web/`；`icon.py try` 只畫樣本到 `shots/`
- `web.py` 產生 `docs/`：加上主畫面圖示、離線快取，檔名帶內容指紋，改版只重抓有變的檔案

| 檔案 | 內容 |
|---|---|
| `world.js` | 3D 布景和大玩具：圖的載入與回收（`picOn`、`stageOn`）、畫法（`pic3(名字, x, y, 一公尺幾點)`）、每個場景先載哪些圖（`needOf`）、首頁 |
| `rooms.js`、`land.js` | 診所、城堡、更衣室的房間；地圖的陸地、浮島、遊樂園、示範的手指 |
| `kitchen3.js`、`clinic3.js`、`road3.js`、`gather3.js` | 廚房、看診工具、路上小事件、採食材的 3D 圖。每一段都先看圖載好沒，沒有就用原本畫的，所以原本的畫法不能刪 |
| `relief.js` | 會變形、沒辦法先算圖的東西（做到一半的冰、其他島的機器）：每一格用剪影補亮補暗 |
| `puff.js`、`toy.js`、`bake.py` | 一百隻動物的光圖：動物還是程式畫的，亮暗和反光用 `bake.py` 先算好（改了動物的樣子要重跑 `python3 bake.py 名字`） |
| `pics/`、`font/` | 算好的圖和尺寸表 `pics.json`；圓體字（Huninn，SIL OFL），多了新字要重跑 `font/mkfont.py` |
| `art3d/sets/` | 算出 `pics/` 的 Blender 程式：`scenes3d.py more1-3.py` 是 87 個場景，`dio_*.py` 是玩具、房間、工具（`dio_a1gather.py` 採食材、`dio_b1play.py` 遊樂園、船、火車、睡房，`dio_c1booth.py` 四個手指遊戲、`dio_d1toss.py` 丟球攤位、`dio_e1open.py` 開場的布幕、`dio_f1juice.py` 水果和果汁機、`dio_g1paint.py` 畫畫的白車、蝴蝶、果醬罐、`dio_g2race.py` 賽車、`dio_g3tune.py` 樂器、`dio_g4block.py` 積木）；`picweb.py` 轉成 webp |
| `soft.js` | 霧面公仔的畫法：換掉 `el rr pa st ln blob eye mouth paws`，所有動物、冰品、機器、風景一起變，不用算圖。黑框自動改成同色系的淡線 |
| `open.js` | 開場：打開遊戲時布幕關著，第一下拉開布幕、打開聲音、唱主題曲，人留在首頁。iPad 只有在手指放開（`pointerup`、`touchend`）的那一刻才准開始出聲音，不能在按下時開，也不能自動播放。任何 `enter()` 都會取消開場，所以其他測試不受影響。圖在 `dio_e1open.py`，用 `topen.py` 測（它會模仿 iPad 的規定） |
| `mini.py` | 地圖上路旁的小攤位（這一關後面會玩到哪個遊戲）：把遊樂園選單的攤位連動物一起縮小，存成 `pics/p_ms_*.webp`。攤位的圖或動物改了要重跑，再 `build.py`；位置由 `map.js` 的 `bonusAt()` 自己找空位 |
| `puppet.js` | 小羽、爸爸、媽媽：頭、辮子、身體、手、腳是分開的圖，動作由程式轉；眼睛和嘴巴由程式畫 |
| `art3d/zoey.py`、`toy.py` | 用 Blender 算那些圖，產生 `game/zoey.js`（要 `pip install bpy cairocffi scikit-image`）。`zoey.py gown` 只重算一組 |
| `band.js`、`sound/` | 首頁主題曲、城堡、診所、舞會、夜晚的音樂，過關等短曲；載不到就放原本的兒歌。打開遊戲後首頁先放有人唱的 `m_song`，唱完一遍無縫接純音樂 `m_theme`；玩完一座島放 `m_songend`。`songT()` 是唱到第幾秒，標題的字和愛心照它跳 |
| `amb.js`、`cry/` | 動物叫聲和環境聲。點到動物先叫一聲再說英文（`enNow`），叫的時候嘴巴會動；廚房裡點客人也會叫。`AMG` 是哪個風景放哪一種環境聲。做法、換聲音、授權看 `cry/README.md`，用 `tsnd.py` 測 |
| `music/park.py` | 旋轉木馬 `m_caro` 和晚安模式 `m_lull` 的音樂 |
| `music/isles.py` | 二十座島路上的配樂 `i_00`–`i_19`：同一首主題曲，換當地的樂器和節奏。長度寫在 `band.js` |
| `music/sing/` | 做出歌聲的程式。歌聲的授權要求標示「绮萱」「DiffSinger」「AI 合成」，寫在進度卡左下角和 README，不要拿掉；也不能拿歌聲去做講話的聲音 |
| `taiwan.js` | 台灣島五個風景 |
| `clinic2.js` | 新診所：救護車、掛號、牙科、藥局、病房、護士、新的病和檢查。救護車載所有還沒治好的（一趟最多五隻），一隻一節窗戶；`tamb` 這張圖切成車尾、窗戶、車頭三段，窗戶那段重複畫 |
| `isl/NN_*.js` | 每座島的動物、冰品、做法 |
| `princess.js`、`wear.js` | 存檔裡的公主資料、換裝、舞會、寶石；57 套衣服 |
| `clinic.js` | 八種小傷、診所工具與步驟 |
| `castle.js`、`map.js`、`scenes.js` | 首頁與城堡、地圖、遊樂園 |
| `code.js` | 進度代碼、QR code、進度卡、讀回進度；格式見 `CODE.md` |
| `rounds.js` | 三輪玩法：跟著做、自己選（圖卡、三選一）、招待大家（分冰、數一二三）；輪數看 `PX.rd` |
| `road.js` | 路上的八種小事件：`ROAD[事件]`，輪流規則在 `roadOf()` |
| `gather.js` | 先採食材再做冰：`GATH[關]`、`GA[種類]`。這三個檔用 `tplay2.py LP all` 測，`tplay2.py LP sheet` 出圖 |
| `gather2.js` | 其他十七座島的採食材，七種玩法：採、搖樹、敲開、挖和撈、動物給的、踩葡萄、拔起來。只有 3D 圖，圖載不到就直接去廚房。它的中文和英文由 `split.py` 放進那座島的錄音檔。用 `tgath.py` 測 |
| `play.js` | 遊樂園的溜滑梯、旋轉木馬和六格選單（第一頁）。第二、三頁的選單在 `play2.js` 最後面；第三頁是想做什麼就做什麼的遊戲，在 `PARK3` 加一個，位置自己排 |
| `play2.js` | 遊樂園第二頁的四個手指遊戲：冰淇淋雨（左右拖）、躲貓貓（點）、鋪鐵軌（沿著點點畫）、毛毛蟲（兩指捏，一指拖和連點也可以）。`FGT` 記住螢幕上每一根手指。鐵軌的形狀是 `TRD`。過關後也會路過，五座島輪一次（`princess.js` 的 `WAY`）：泡泡和爆米花、溜滑梯和木馬、冰淇淋雨和躲貓貓、鐵軌和毛毛蟲、丟球和打果汁。圖在 `dio_c1booth.py`，用 `tbooth.py LP` 測 |
| `toss.js` | 遊樂園第二頁的丟球攤位，三輪：氣球、疊疊罐（後面躲著動物）、大嘴巴。往上滑、拖過去、點目標、只點球都會飛；方向差 50 度以內都算中，沒中的話下一次一定中。球要離螢幕底邊三公分左右，從最底邊往上滑會跳回桌面。圖在 `dio_d1toss.py`，用 `tbooth.py LP toss` 測 |
| `juice.js` | 遊樂園第二頁的切水果、打果汁：劃過去切開（點也可以，每一根手指都算，手指的動作排在 `JQ`）→ 按住打成果汁 → 大家用吸管喝光。每一輪只出兩種顏色的水果，混出來一定是乾淨的顏色（`JMIX`），加新水果時不要混進第三種顏色。沒有刀，只有一道光。玻璃杯、果汁、吸管由程式畫，水果、底座、蓋子是圖（`dio_f1juice.py`）。用 `tbooth.py LP juice` 測 |
| `paint.js` | 遊樂園第三頁的畫畫：手指就是果醬筆，畫在裙子、蝴蝶、車子、白紙上，畫好就活起來。點一下蓋一個印章；沒挑過顏色，每一筆自己換一個；顏料不會塗出去。畫好的存在 `zoeyq.art`（每種留最後幾張，跟進度分開，進度代碼裡沒有），`artPic('car')` 可以拿到上好色的圖。穿著自己畫的裙子時 `PX.o.d` 是 `mine`；蝴蝶住在首頁。裙子的白圖用 `python3 art3d/zoey.py stage` 算，車子哪裡可以畫用 `art3d/sets/carmask.py`。用 `tfree.py LP paint` 測 |
| `race.js` | 遊樂園第三頁的賽車：選車（第一台是她畫的車）→ 三二一 → 手指上下拖。車自己跑，`rcTrack()` 排水果、加速、水坑、坡道；開過三座島（每座島用哪個風景在 `RCBG`，配樂跟著換），終點一定是她先到，大家都有獎牌。別的車開在她旁邊時走遠的那一道，才不會擋住小羽；沒有人碰就自己去吃水果。距離記成「幾個螢幕寬」。圖在 `dio_g2race.py`，用 `tfree.py LP race` 測 |
| `tune.js` | 遊樂園第三頁的樂器：冰棒木琴、鼓和餅乾鈸、豎琴、冰淇淋沙鈴，只有 C D E G A 五個音，怎麼敲都好聽。每一根手指都算，滑過去一排一起響。停下來兩秒，動物樂團就照她敲的順序演一次（`play()` 把間隔對到八分音符，底下鋪和弦和鼓），演完換下一個樂器。只記敲了哪些音，不用麥克風。這個畫面不放音樂（`bandUpd` 裡有寫）。圖在 `dio_g3tune.py`，聲音 `x_xy* x_hp* x_mb* x_dr* x_sk* x_clap` 用 `music/tune_s.py` 做，用 `tfree.py LP tune` 測 |
| `block.js` | 遊樂園第三頁的積木：從下面拖一塊上去，放開就自己對齊；點一下自己找位子（`auto()`）。橫的五格、直的以半格算，`settle()` 每次把全部重新放一遍，所以不會倒也不會浮在空中；屋頂、冰淇淋球、旗子永遠在最上面（`BKD` 的 `r`）。有圓窗戶的房間會有動物搬進去；點大象打噴嚏，全部倒下來重蓋。蓋好的存在 `zoeyq.blk`（跟進度分開，進度代碼裡沒有），欄位只能增加。圖在 `dio_g4block.py`，用 `tfree.py LP block` 測（每一步都檢查有沒有浮空、有沒有重疊） |
| `travel.js` | 去下一座島：彩虹橋、坐船、坐火車輪流（`tripOf`）。回家（`home`）固定走彩虹橋 |
| `sleep.js` | 晚安模式：首頁的月亮進去，蓋被子、關燈、點星星、慢慢變暗。這三個檔用 `tfun.py` 測 |

## 換一張 3D 圖

在 `src/art3d/sets/` 執行（要 `pip install bpy`）。單位是公尺，遊戲裡 1 公尺畫成 100 點；原點就是遊戲裡那個東西的原點。圖先算到 `/tmp`，不要放進 repo。

```bash
python3 dio.py jugt,fr_berry /tmp/o .6 8     # 先看小張的
python3 tsheet.py /tmp/o /tmp/s.jpg 6 200 jugt,fr_berry   # 排成一張來看
python3 dio.py jugt,fr_berry /tmp/o 1.4 22   # 正式：倍率、取樣數，照 dlist.txt 寫的
python3 run.py bamboo /tmp/o 1.05 10         # 場景（中景、遠景各一張）
python3 picweb.py /tmp/o ../../pics          # 轉成 webp，尺寸寫進 pics.json，再 build.py
```

- 夜市和它的遠景是用 `strip.py` 算的：`python3 strip.py market /tmp/o/market_mid.png 1.05 24`、`python3 strip.py far:market /tmp/o/market_far.png 1.05 24`
- `dlist.txt` 是每個玩具正式的倍率和取樣數，`order.txt` 是全部場景。倍率 1 是一公尺 200 點，iPad mini 上大約要 1.2；畫得比較大的東西要再高
- 要染色的東西（果汁壺、冰球、醬料瓶）算成灰白色，遊戲裡用 `tintP` 照口味上色
- 兩個面疊在同一個位置會算成黑色一塊，錯開一點點就好。換完圖要看有沒有黑塊
- 影子碰到圖的邊緣時，`picweb.py` 會自己淡出
- iPad 的螢幕很細，場景會放大 1.7 倍來畫。`picweb.py` 用 `sharp.py` 把中景放大 1.5 倍、房間和看診工具照 `UP` 名單放大，邊緣比較利，一張約半分鐘，比重新算大張的快很多。要先 `pip install ncnn`，再把 `realesrgan-ncnn-py` 這個套件裡的 `realesr-animevideov3-x2.param`、`.bin` 放在旁邊（BSD-3，不放進 repo）；沒有的話就照原本的大小存

## 上線

GitHub Pages 讀的是 `gh-pages` 分支，內容等於 `docs/`，只由 `release.sh` 更新，不要直接改。每一版是 `main` 上的一個 commit，標題開頭寫版本號。定版時把那個 commit 推成 `release/v<版本>` 分支（例如 `release/v110`），之後不再改它。退回舊版：`git checkout <舊 commit> -- docs`，再推一次 `gh-pages`。

## 存檔規則（一定要遵守）

1. 欄位只能增加，不能改名、改意思或刪除；不認得的欄位原樣保留
2. 改到存檔時，先把目前版本的存檔樣本放進 `tests/saves/`，並讓 `saves.py` 全部通過
3. `VERSION` 每版加一，換版本時遊戲會自動備份舊存檔
4. 新增會收集的東西時，同時加進進度代碼的完整區（新標籤，見 `CODE.md`）。關卡、口味、衣服的順序只能往後加；`tcode.py` 必須全部通過

## 設計規則

- 玩家兩歲：沒有失敗、按鈕越少越好、手指直接操作；每個動作也能用連點完成；新動作要有手指教學
- 小孩要點的東西，摸得到的範圍至少 2 公分（iPad mini 約 128 點），點在旁邊就算最近的那一個；只有給大人的按鈕（進度卡、全螢幕）維持小顆
- 兩歲小孩一按就是半秒以上，手指還會晃：不能用「按多久」來分是點還是拖，放開時還沒做到事的工具要自己去做；也不能用「總共動了多少」來分是點還是滑，要看放開的地方離按下去的地方多遠（`map.js` 的 `slid()`）
- 手掌壓在螢幕上不能打斷拖曳；畫面出錯要自己回首頁，不能卡住
- 旁白會講完，點出來的英文排在後面；不要直接播放聲音繞過 `say()`、`en()`
- 能點的東西都用女聲說英文；旁白是台灣國語，會用喔、囉、耶
- 全螢幕靠「加入主畫面」。Safari 的網頁全螢幕往下滑就會退出，網頁關不掉，不要改成自動進入
- iPadOS 26 的狀態列會疊在網頁上並把下面的畫面弄糊，網頁關不掉。網站版的畫布從狀態列下面開始畫，狀態列的底色由 `web.py` 的 `.rim` 決定；不要改回 `black-translucent`（網頁會少一條，底部畫不到）
- 每座島三套衣服，借一套穿著過完五關、看完診、開完舞會才會變成小羽的

- 遊樂園第三頁的遊戲（使用者同意的）：畫畫、樂器、積木自由，賽車有局限。做什麼隨她，但結果一定成立：顏料不會塗出去、音不會難聽、積木不會倒、車不會撞壞；不從空白開始，先給一個起頭
- 畫風是使用者選的「霧面公仔」：大圓眼、沒有眼白、小點鼻、嘴巴沒有牙齒和嘴唇。**不要畫寫實的眼皮、牙齒、嘴唇、髮絲**，他說那樣很可怕
- 換造型時先用線稿（一張不到一秒）多畫幾種給他挑，他點頭了才算 3D 圖；一次不要做太多

## 測試

看畫面用 `look.py out.jpg L home,walk:0,make:3:2`（`場景:關卡:秒數:衣服`）、`lookan.py` 全部動物、`lookdish.py` 全部冰品、`lookcl.py` 看診每一步。`tband.py` 音樂和主題曲、`tsnd.py` 叫聲和環境聲、`tride.py` 救護車和號碼牌、`tside.py` 新舊兩版互不影響、`tcost.py` 看每一格要畫多久、`tcanv.py` 每一格不能開新的畫布（會讓 iPad 發燙變慢；動物會變形的姿勢用 `toy.js` 的 `liveOf` 記住畫好的）、`tclin2.py` 看診、`tplay2.py` 三輪與路上的事、`tgath.py` 二十座島的採食材、`tfun.py` 遊樂園、坐船坐火車、晚安模式、`tbooth.py` 遊樂園第二頁的遊戲（點、拖、兩指捏、往上甩、亂劃、手掌壓著、又慢又會晃、都不碰、亂點、過關途中、新玩家、選單）、`tfree.py` 遊樂園第三頁的遊戲。

`saves.py` 舊存檔、`tcode.py` 進度代碼與舊截圖、`tcard.py` 進度卡讀回流程、`ut.py 0 100 L` 逐關、`tslow.py L 0 100` 小孩按很久又會晃的手指逐關（機器太忙時 `ut.py` 會誤判卡住，單獨重跑那幾關再看）、`tall20.py L 0 20` 每座島完整流程、`tmonk3.py L 7 1 6` 亂點、`tweb.py` 離線與更新、`thome.py` 回首頁鈕、`tbar.py` iPad 狀態列會不會蓋到畫面、`trx.py 0` 動物受傷時的動作、`tclip.py` 圖有沒有被切邊、`trot.py LP all` 玩到一半把平板轉方向、`ttouch.py` 小孩的手（手掌、滑開、按很久、手指晃、按鈕大小）和出錯自動復原、`twob.py` 每個選單都用會晃的手指按一次、`topen.py` 開場（按很久、會晃、滑掉、連點、手掌、歌載不到、沒有聲音、從別的 App 回來）。`L` 是橫向，`P` 是直向。

## 錄音

只改程式不需要這一段。新增或修改中文句子時：

```bash
./voice-setup.sh                       # 下載模型，約 1.5 GB
python3 build.py && python3 lines2.py  # 列出所有句子
python3 voice/readings.py new          # 每個破音字念什麼，自己看一遍：念錯的改 twg2p.py，對了就跑 readings.py ok
python3 rec_tw.py && python3 qa_tw.py  # 錄新句子並檢查
python3 voice/ear.py                   # 檢查聲調；要先設 QIXUAN、VOCODER，見 voice/README.md
python3 voice/retake.py 新句子.json 7   # 有怪的才需要：多錄幾次，留最好的
python3 rec_tw.py pack                 # 調年輕（voice/young.py），併入 data/voice-zh.js
python3 rec_en.py                      # extra_en.json 裡的新英文
```

- `spk.py` 決定實際念的句子（台灣口語），`twg2p.py` 是教育部讀音。繁體字的詞 pypinyin 查不到，會拿每個字的第一個讀音（「睡覺」念成「睡決」、「切」念成「竊」，使用者聽到過），破音字一定要寫進 `twg2p.py` 的 `W`；`rec_tw.py` 遇到沒看過的讀音會停下來。讀音改了用 `voice/renew.py` 重錄
- 旁白的聲音是使用者選的「3 號，年輕一點」：`voice/young.py`，`mouth=1.06, key=.8`，不要改。他聽得出聲調怪的句子：「好好吃」念成前低後高（像「好好睡覺」）就會覺得斷句奇怪；`voice/ear.py` 量得出來。`zv.py` 的 `said()` 把這兩個「好」都用第三聲交給模型，寫成變調後的二聲加三聲就會念錯，不要改回去
- `rec_tw.py pack` 需要全部句子的 wav；只補少數幾句時，直接把新句子的 mp3 併進 `data/voice-zh.js`，不要整批重打包

## 隱私

這是公開 repo。不要放繪本原檔、家人照片或任何就醫資訊。
