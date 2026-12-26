#!/bin/bash
# final pictures of the places, one after the other, skipping those already done. final.sh names spp
cd "$(dirname "$0")"; mkdir -p out; for k in $(echo $1 | tr , ' '); do [ -s out/${k}_mid.png ] && [ -s out/${k}_far.png ] && continue; nice -n 12 python3 run.py $k out 1.05 ${2:-10} >> /tmp/final.log 2>&1; done; echo ALLDONE >> /tmp/final.log
