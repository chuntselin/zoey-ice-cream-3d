# 動物叫聲和環境聲

一百隻動物各有一聲，加上八段環境聲。能用真的錄音就用真的；沒有叫聲的（蝴蝶、螃蟹、章魚、變色龍）用鐵琴、敲擊聲和泡泡聲做。
大老虎、大熊故意調得小隻一點，兩歲小孩聽了不會怕。

```bash
./fetch.sh                     # 照 sources.txt 下載錄音到 raw/（不進版控）
python3 calls.py               # 一百隻的叫聲，存到 mp3/，build.py 會跟著名字放進 v??.js
python3 amb.py ../sound        # 八段環境聲 a_*.mp3；長度有變要改 ../amb.js 的 AML
```

| 檔案 | 內容 |
|---|---|
| `calls.py` | 每隻動物一行：用哪一段錄音、變大隻還是變小隻、接幾聲 |
| `amb.py` | 海浪、鳥叫、夜裡的蟲、叢林、流水、水底、滴水、下雨 |
| `syn.py` | 剪接、合成、把每一聲調成一樣大 |
| `sources.txt` | 用到的每一個錄音：誰錄的、授權、出處、指紋 |

換一隻動物的聲音：改 `calls.py` 那一行，跑 `python3 calls.py`，再 `build.py`。`tsnd.py` 會檢查一百隻都有聲音、順序是先叫再說名字。

## 要標示的（其他都是 CC0 或公眾領域）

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
