#!/bin/bash
# 照 sources.txt 下載所有錄音到 raw/（不進版控），順便核對指紋
cd "$(dirname "$0")"; mkdir -p raw
grep -v '^#' sources.txt | while IFS='|' read -r f a l u g h; do f=$(echo $f); g=$(echo $g); h=$(echo $h); [ -s "raw/$f" ] || curl -sfL -o "raw/$f" "$g" || { echo "下載不到 $f"; continue; }
  [ "$(sha256sum "raw/$f" | cut -c1-16)" = "$h" ] || echo "$f 跟紀錄的不一樣"; done; ls raw | wc -l
