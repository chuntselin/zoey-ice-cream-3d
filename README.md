# 小羽的冰淇淋車 2

給兩歲小孩玩的網頁遊戲。小羽推著冰淇淋車去 20 座島，做冰給受傷的動物吃，再帶牠們回診所治療，最後開公主舞會。

**玩遊戲：** https://chuntselin.github.io/zoey-ice-cream-3d/

這是第二版：角色、動物、冰品、房間、工具和一百關的風景全部換成立體的 Q 版霧面公仔，另外多了新的診所、三輪不同的玩法、路上的小事件、每座島都不一樣的採食材、溜滑梯和旋轉木馬、坐船坐火車去下一座島、動物的叫聲、真樂器的音樂，還有睡前用的晚安模式。第一版在 [zoey-ice-cream](https://github.com/chuntselin/zoey-ice-cream)，停在 v113，照常可以玩，兩邊的進度分開存。

## 在 iPad 全螢幕玩

1. 用 Safari 打開上面的網址
2. 按「分享」→「加入主畫面」
3. 之後都從主畫面的圖示打開（藍底是第二版，粉紅底是第一版）

這樣沒有網址列，往下滑也不會跳出。載入過一次之後，沒有網路也能玩。

小孩自己玩的時候，手掌可能會碰到 iPad 的系統手勢（從邊緣往上滑、四五指縮合）而跳回桌面。到「設定」→「輔助使用」打開「引導使用模式」，進遊戲後連按三下頂端按鈕，iPad 就會鎖在遊戲裡。

畫面右下角如果有一小段弧線，代表 iPad 開著「視窗化 App」，小孩可能會把遊戲視窗拉小。到「設定」→「多工處理與手勢」改選「全螢幕 App」就不會。

## 睡前：晚安模式

點首頁左上角的月亮（直拿的時候在右上角）。幫大家蓋被子、關燈、點亮星星，小羽就說晚安，畫面在半分鐘裡慢慢變暗，音樂越來越小聲，最後全部安靜。都不點也會自己走完，大約一分半。

變暗以後再點螢幕只有一點點星光，不會再出聲。要離開，點左上角很淡的小房子；平板睡著再打開也會回到首頁。

## 把第一版的進度帶過來

- 在同一個瀏覽器裡玩過第一版：第一次打開第二版時會自動抄一份過來
- 從主畫面圖示玩的：打開第一版的進度卡（首頁右上角小卡片）截圖，再到第二版的進度卡，按住「大人按住：讀回進度」選那張圖

兩種都只讀，不會改到第一版。

## 存檔

進度自動存在這台裝置裡，不用登入。改版不會清掉：

- 存檔欄位只能增加，不能改名或刪除
- 每次打開會先備份上一次的存檔（三份），換版本時一定會備份
- `src/tests/saves` 放了每個舊版本的真實存檔，上線前每一份都要讀得回來

## 進度卡

首頁右上角的小卡片會打開進度卡，上面有關卡數、寶石、衣服、動物，還有一組代碼和 QR code。每次過關、拿到新衣服和寶石時，畫面右上角也會出現小張的。截圖存著就好。

QR 裡是整份存檔，所以一張截圖就能全部讀回來，不用登入，也不用雲端空間。印出來的代碼是手打用的，不含動物顏色和愛心次數。

要讀回進度：打開進度卡，按住下面的「大人按住：讀回進度」，選那張截圖，或輸入代碼。只會加上去，不會蓋掉現在的進度。

自動存檔只在這台 iPad 上。換 iPad、刪掉主畫面圖示或清除網站資料之前，先截一張最新的。代碼的對照表在 [CODE.md](CODE.md)。

## 版本

`main` 上每一版是一個 commit，標題開頭是版本號（`v200 …`）。網站本身在 `gh-pages` 分支。要退回舊版，把 `docs/` 換回那個 commit 的內容再上線一次。

## 資料夾

| 位置 | 內容 |
|---|---|
| `docs/` | 上線的網站，上線時同步到 `gh-pages` |
| `src/` | 程式、關卡、測試、語音工具 |
| `src/art3d/` | 用 Blender 算出人物、場景、房間和玩具的程式 |
| `src/pics/` | 算好的圖 |
| `src/font/` | 圓體字 Huninn（justfont，SIL OFL 1.1），只留遊戲用到的字 |
| `src/sound/` | 音樂和短曲；`src/music/` 是產生它們的程式 |
| `src/cry/` | 一百隻動物的叫聲、環境聲，和產生它們的程式 |

開發方式寫在 [CLAUDE.md](CLAUDE.md)。

## 來源

- 中文旁白：[ZipVoice](https://github.com/k2-fsa/ZipVoice)（Apache 2.0），參考音取自聯發科創新基地 [BreezyVoice](https://github.com/mtkresearch/BreezyVoice) 官方範例（Apache 2.0）；再用 [OpenVPI 的聲碼器](https://github.com/openvpi/vocoders)（CC BY-NC-SA 4.0）把聲音調得年輕一點
- 英文單字：[Kokoro](https://github.com/hexgrad/kokoro)（Apache 2.0）
- 字型：jf open 粉圓 Huninn（OFL）；夜市招牌的字是 Noto Sans CJK TC（OFL），只留用到的字
- 主題曲、心情音樂、短曲：自己作曲，音色取自 Fluid (R3) SoundFont，© 2000-2002, 2008 Frank Wen（MIT），全文在 [src/sound/LICENSE.md](src/sound/LICENSE.md)
- 主題曲的歌聲是 AI 合成的：聲庫「[绮萱](https://github.com/yqzhishen/qixuan-diffsinger)」、合成技術 [DiffSinger](https://github.com/openvpi/DiffSinger)；聲碼器來自 [OpenVPI Team](https://github.com/openvpi/vocoders)（CC BY-NC-SA 4.0）。英文口號的一部分是 Kokoro。條件和出處在 [src/sound/LICENSE.md](src/sound/LICENSE.md)
- 做冰品的背景音樂：公有領域英文兒歌；路上的配樂是主題曲的二十種編曲，一座島一種
- 動物叫聲和環境聲：大部分是 CC0 錄音；要標示的二十幾位錄音的人寫在 [src/sound/LICENSE.md](src/sound/LICENSE.md)

插圖與角色請勿轉作他用。
