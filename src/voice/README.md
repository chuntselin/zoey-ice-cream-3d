# 旁白：檢查、重錄、調年輕

`../rec_tw.py` 錄好的句子（`../tts/tw/`，不進版控）再過三關才放進遊戲：

| 檔案 | 做什麼 |
|---|---|
| `ear.py` | 量每個字的位置和聲調，抓出不對的地方。`python3 ear.py` 全部檢查一次 |
| `retake.py` | 把不對的、不自然的重錄好幾次，留最好的一次 |
| `mos.py` | 自然度分數（UTMOS22），`retake.py` 會自己叫它 |
| `young.py` | 把聲音調得年輕一點，`rec_tw.py pack` 會用到。使用者在四個版本裡選的 |

「好好吃」的規則：第一個「好」不拖長，第二個「好」壓低，直接接「吃」。第二個「好」往上揚的話，聽起來會斷成「好好？吃喔」。

## 要準備的東西

```bash
../voice-setup.sh                                  # 錄音模型
export QIXUAN=… VOCODER=…                          # 聲庫和聲碼器，見 ../music/README.md 的「有人唱的版本」
git clone https://github.com/tarepan/SpeechMOS utmos      # 自然度分數
curl -L -o utmos/utmos22_strong_step7459_v1.pt https://github.com/tarepan/SpeechMOS/releases/download/v1.0.0/utmos22_strong_step7459_v1.pt
export MOS_PYTHON=裝了 torch、torchaudio、librosa 的 python      # 例如用 conda-forge 的 pytorch-cpu 另外開一個環境
```

聲庫「绮萱」在這裡只拿來對時間，不會發出聲音；它的條款不准拿歌聲去做講話的聲音。聲碼器是 CC BY-NC-SA 4.0，標示在 `../sound/LICENSE.md`。
