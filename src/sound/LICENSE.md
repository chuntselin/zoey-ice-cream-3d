# 音樂的授權

## 曲子、歌詞、音效

〈小羽的冰淇淋車〉的旋律、歌詞、編曲和所有短音效都是為這個遊戲新寫的，沒有改編任何現成的歌。
比對過的曲子列在 `known.py`（遊戲現有的 11 首，加上 110 首兒歌、民謠、冰淇淋車與台灣街頭常聽到的旋律）。

## 樂器取樣：Fluid (R3) General MIDI SoundFont

聲音是用 `FluidR3_GM.sf2` 的真實樂器取樣算出來的。音色庫本身沒有放進這個 repo，`fetch.sh` 會去下載。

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
