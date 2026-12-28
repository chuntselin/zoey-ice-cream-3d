# 旁白：檢查、重錄、調年輕

`../rec_tw.py` 錄好的句子（`../tts/tw/`，不進版控）再過三關才放進遊戲：

| 檔案 | 做什麼 |
|---|---|
| `readings.py` | 錄之前先看每個破音字念哪個音，跟字典比。`rec_tw.py` 會自己叫它，有沒看過的就不錄。看過沒問題的記在 `readings_ok.json` |
| `renew.py` | 讀音改了以後重錄那幾句：舊的念錯了，不拿來比，也不留 |
| `ear.py` | 量每個字的位置和聲調，抓出不對的地方。`python3 ear.py` 全部檢查一次 |
| `retake.py` | 把不對的、不自然的重錄好幾次，留最好的一次 |
| `mos.py` | 自然度分數（UTMOS22），`retake.py` 會自己叫它 |
| `young.py` | 把聲音調得年輕一點，`rec_tw.py pack` 會用到。使用者在四個版本裡選的 |

讀音的規則：pypinyin 的詞典只有簡體字，繁體的詞查不到，就一個字一個字拿第一個讀音，所以 v213 以前「睡覺」念成「睡決」、「切」念成「竊」、「擦乾淨」念成「擦前淨」。破音字都要寫在 `../twg2p.py` 的 `W`，用台灣的讀音（教育部）。改了讀音，錄音的檔名不會變，要用 `renew.py` 重錄，再用 `renew.py 句子.json --drop` 把舊的從 `data/voice-zh.js` 拿掉，才會重新打包。

「好好吃」的規則：第一個「好」往上或平、不拖長，第二個「好」要低，直接接高的「吃」。念成前低後高就是「好好睡覺」的「好好」，聽起來會斷開。原因是交給模型的聲調：寫成變調後的 `hao2 hao3`，44 句有 30 句念錯；兩個都寫 `hao3` 就對了（`../zv.py` 的 `said()`）。其他連續第三聲的詞沒有這個問題。`ear.py` 的 `lowhigh()` 量的就是這件事。

## 要準備的東西

```bash
../voice-setup.sh                                  # 錄音模型
export QIXUAN=… VOCODER=…                          # 聲庫和聲碼器，見 ../music/README.md 的「有人唱的版本」
git clone https://github.com/tarepan/SpeechMOS utmos      # 自然度分數
curl -L -o utmos/utmos22_strong_step7459_v1.pt https://github.com/tarepan/SpeechMOS/releases/download/v1.0.0/utmos22_strong_step7459_v1.pt
export MOS_PYTHON=裝了 torch、torchaudio、librosa 的 python      # 例如用 conda-forge 的 pytorch-cpu 另外開一個環境
```

聲庫「绮萱」在這裡只拿來對時間，不會發出聲音；它的條款不准拿歌聲去做講話的聲音。聲碼器是 CC BY-NC-SA 4.0，標示在 `../sound/LICENSE.md`。
