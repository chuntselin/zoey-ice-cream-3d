#!/bin/bash
# 下載做音樂要用的取樣，逐檔核對指紋，放到 cache/。不裝進系統、不進版控。
#   1. FluidR3_GM 音色庫（Ubuntu 套件，129.5 MB，MIT）
#   2. 錄音樂器與自然聲音（cc0.txt 列的檔案，全部 CC0），從 GitHub 固定的 commit 逐檔下載
set -e
cd "$(dirname "$0")"
F=cache/deb/usr/share/sounds/sf2/FluidR3_GM.sf2
if [ ! -f "$F" ]; then
  mkdir -p cache/deb
  curl -fsS -o cache/font.deb http://archive.ubuntu.com/ubuntu/pool/universe/f/fluid-soundfont/fluid-soundfont-gm_3.1-5.3_all.deb
  echo "eadee8a07697a15789c16c542b355cdf5bc01f97f7c19d1ac8ae237c7d73fce4  cache/font.deb" | sha256sum -c -
  dpkg-deb -x cache/font.deb cache/deb
fi
declare -A U=(
  [vcsl]=https://raw.githubusercontent.com/sgossner/VCSL/c1ea7bcc3c7309650ab0da9d15c9cd1fbc4a4c7e
  [vsco]=https://raw.githubusercontent.com/sgossner/VSCO-2-CE/440300901dfe9275fd84e0b7763af1f8443ae62e
  [sonic]=https://raw.githubusercontent.com/sonic-pi-net/sonic-pi/68a38d07b8bd7e261e05649228f365635641b55c
)
n=0
while IFS=$'\t' read -r sum lib path; do
  o="cache/cc0/$lib/$path"
  if [ ! -f "$o" ]; then
    mkdir -p "$(dirname "$o")"
    curl -fsS --retry 3 -o "$o.part" "${U[$lib]}/$(sed 's/%/%25/g; s/ /%20/g; s/#/%23/g' <<<"$path")"
    mv "$o.part" "$o"
  fi
  echo "$sum  $o"
  n=$((n + 1))
done < cc0.txt | sha256sum -c --quiet -
echo "好了：音色庫，加上 $(wc -l < cc0.txt) 個 CC0 錄音，指紋都對"
