# 音樂的授權

## 曲子、歌詞、音效

〈小羽的冰淇淋車〉的旋律、歌詞、編曲和所有短音效都是為這個遊戲新寫的，沒有改編任何現成的歌。

路上、做冰品、地圖、遊樂園的十一首（`s_*.mp3`）是傳統英文兒歌，旋律都已是公眾領域，編曲是新寫的：
Skip to My Lou、Row Row Row Your Boat、This Old Man、Old MacDonald、Mary Had a Little Lamb、Twinkle Twinkle Little Star、
Frère Jacques、Pop! Goes the Weasel、London Bridge、Lavender's Blue、Hot Cross Buns。
比對過的曲子列在 `known.py`（遊戲現有的 11 首，加上 110 首兒歌、民謠、冰淇淋車與台灣街頭常聽到的旋律）。

## 歌聲：聲庫「绮萱」（DiffSinger），AI 合成

`m_song.mp3`、`m_songend.mp3` 的中文歌聲是 AI 合成的，用聲庫「绮萱」（Qixuan）v2.7.0 和合成技術 DiffSinger。
聲庫：<https://github.com/yqzhishen/qixuan-diffsinger>，數據提供 颜绮萱，模型訓練 YQ之神，技術支持 DiffSinger、OpenVPI Team。

- 使用條款允許公開分享，但要標示：AI 合成、聲庫名稱「绮萱」、技術名稱「DiffSinger」。進度卡的左下角和 README 都有寫，**不要拿掉**
- 不能用別的名字稱呼這個歌聲；不能拿這些歌聲去訓練或複製成別的聲音（包括講話的聲音）
- 模型檔不放進 repo
- 聲碼器：DiffSinger Community Vocoder「PC-NSF-HiFiGAN 2025.02」，OpenVPI Team，CC BY-NC-SA 4.0（非商業使用）：<https://github.com/openvpi/vocoders>
- 中文旁白不是用這個聲庫做的（條款不准）。旁白只借用同一個聲碼器把聲音調得年輕一點，做法在 `../voice/`

英文口號一部分用同一個聲庫唱，一部分用 Kokoro-82M（Apache 2.0）的英文女聲變成小朋友：<https://huggingface.co/hexgrad/Kokoro-82M>

## 樂器取樣：Fluid (R3) General MIDI SoundFont

主題曲、短音效、心情音樂全部，以及十一首兒歌的大部分樂器，是用 `FluidR3_GM.sf2` 的真實樂器取樣算出來的。音色庫本身沒有放進這個 repo，`fetch.sh` 會去下載。

- 作者：Frank Wen，Copyright (c) 2000-2002, 2008
- 授權：**MIT**。作者原文：「I hereby release Fluid under the MIT license, as described in COPYING.」
- 依據：
  - 我們實際使用的檔案：Ubuntu 套件 `fluid-soundfont-gm 3.1-5.3`，內附 `usr/share/doc/fluid-soundfont-gm/copyright`
    <http://archive.ubuntu.com/ubuntu/pool/universe/f/fluid-soundfont/fluid-soundfont-gm_3.1-5.3_all.deb>
    SHA-256 `eadee8a07697a15789c16c542b355cdf5bc01f97f7c19d1ac8ae237c7d73fce4`
  - 同一份 README 與 COPYING 的另一個公開副本（MuseScore 2.3.2）：
    <https://raw.githubusercontent.com/musescore/MuseScore/2.3.2/share/sound/FluidR3Mono_License.md>

`gleitz/midi-js-soundfonts` 把同一個音色庫逐音轉成 mp3，它的 README 寫的是 CC BY 3.0（也是只要標示作者）：
<https://raw.githubusercontent.com/gleitz/midi-js-soundfonts/gh-pages/README.md>。
我們沒有用那些 mp3，用的是上面 MIT 的原檔。

### 要標示誰

上線時，在遊戲的說明或 repo 的 README 放這一行就好：

> 樂器取樣：Fluid (R3) SoundFont © 2000-2002, 2008 Frank Wen（MIT 授權）

MIT 授權全文：

> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated
> documentation files (the "Software"), to deal in the Software without restriction, including without limitation the
> rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit
> persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the
> Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
> WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
> COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
> OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## 錄音樂器與自然聲音：CC0（公眾領域）

十一首兒歌裡的 strumstick、口琴、鐵琴（vibraphone）、手搖鐘、中音直笛、小管風琴、民謠豎琴、拇指琴、木魚、木鼓，
以及所有觸控音效（`x_*.mp3`）的鈴、泡泡、風鈴串、刮瓜、沙鈴、海浪鼓、木箱鼓，來自下面三個 CC0 1.0 的錄音集。
CC0 等於放棄著作權：可以放在公開網站、可以修改，**不需要標示作者**。用到的每一個檔案和指紋都列在 `cc0.txt`。

| 來源 | 授權依據 | 固定的版本 |
|---|---|---|
| VCSL（Versilian Community Sample Library，Versilian Studios） | repo 的 `LICENSE` 是 CC0 1.0 全文，README 也寫明 <https://github.com/sgossner/VCSL> | `c1ea7bcc3c7309650ab0da9d15c9cd1fbc4a4c7e` |
| VSCO 2 Community Edition（Sam Gossner、Simon Dalzell 錄音）：泡泡的聲音 | repo 的 `LICENSE` 是 CC0 1.0 全文 <https://github.com/sgossner/VSCO-2-CE> | `440300901dfe9275fd84e0b7763af1f8443ae62e` |
| Sonic Pi 內附取樣，只用一個 `elec_pop`（原始錄音 freesound.org/people/looppool/sounds/13134） | `etc/samples/README.md` 寫明全部是 CC0 1.0 <https://github.com/sonic-pi-net/sonic-pi/tree/dev/etc/samples> | `68a38d07b8bd7e261e05649228f365635641b55c` |

想道謝的話可以加一行（不是必須）：「部分錄音：VCSL、VSCO 2 CE（Versilian Studios，CC0）」。

## 動物叫聲和環境聲：大部分是 CC0，下面這些要標示

全部的錄音和出處列在 `../cry/sources.txt`。錄音都剪短過，有的調高或調低。長頸鹿、大嘴鳥這兩聲照原本的條款用 CC BY-SA 4.0 分享。

- 白鸛：Benboncan，CC BY 3.0，<https://freesound.org/people/Benboncan/sounds/66955/>
- 狐狸、沙狐：rogerforeman，CC BY 3.0，<https://freesound.org/s/68067/>
- 海豚：Nagaty Studio，CC BY，<https://www.youtube.com/watch?v=AZuzadlAGL0>
- 鴨嘴獸、小鴨：dobroide / qubodup，CC BY 3.0，<https://freesound.org/s/442820/>
- 長頸鹿：Anton Baotic, Florian Sicks, Angela S. Stoeger，CC BY-SA 4.0，<https://bmcresnotes.biomedcentral.com/articles/10.1186/s13104-015-1394-3#Sec10>
- 獨角獸：GoodListener，CC BY 3.0，<https://freesound.org/s/322443/>
- 耳廓狐：Mathevon N, Koralek A, Weldele M, Glickman S, Theunissen F，CC BY 2.0，<https://commons.wikimedia.org/wiki/File:Giggling_call_of_a_spotted_hyena_(Crocuta_crocuta)_-_1472-6785-10-9-S3.oga>
- 美洲豹：About Zoos，CC BY，<https://www.youtube.com/watch?v=VJ0RCZXu0v4>
- 鸚鵡、奇異鳥：Mings，CC BY 3.0，<https://freesound.org/s/160381/>
- 孔雀：dobroide，CC BY 3.0，<https://freesound.org/s/59186/>
- 刺蝟、馴鹿、犰狳：yottasounds，CC BY 3.0，<https://freesound.org/s/174615/>
- 浣熊、小獴：jnargus，CC BY，<https://www.youtube.com/watch?v=BGjFP1CP7E0>
- 小馬島蝟、松鼠：bmccoy2，CC BY 3.0，<https://freesound.org/s/342105/>
- 大嘴鳥：Niels Krabbe，CC BY-SA 4.0，<https://www.xeno-canto.org/250531>
- 鯨魚、虎鯨：Ian Fairley，CC BY，<https://www.youtube.com/watch?v=VIElj_SLxfc>
- 斑馬：Peet J van Eeden，CC BY，<https://www.youtube.com/watch?v=xjGJ_XMVTRE>
