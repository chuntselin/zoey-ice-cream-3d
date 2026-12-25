#!/bin/bash
# 下載取樣音色庫 FluidR3_GM（Ubuntu 套件，129.5 MB），核對指紋後解開到 cache/。不裝進系統、不進版控。
set -e
cd "$(dirname "$0")"
F=cache/deb/usr/share/sounds/sf2/FluidR3_GM.sf2
[ -f "$F" ] && { echo "已經有了：$F"; exit 0; }
mkdir -p cache/deb
curl -fsS -o cache/font.deb http://archive.ubuntu.com/ubuntu/pool/universe/f/fluid-soundfont/fluid-soundfont-gm_3.1-5.3_all.deb
echo "eadee8a07697a15789c16c542b355cdf5bc01f97f7c19d1ac8ae237c7d73fce4  cache/font.deb" | sha256sum -c -
dpkg-deb -x cache/font.deb cache/deb
echo "好了：$F"
