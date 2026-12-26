#!/bin/bash
# final pictures of the toys and rooms: name scale samples, one by one; skips those already done
cd "$(dirname "$0")"; mkdir -p dout; while read n s p; do [ -z "$n" ] && continue; [ -s dout/$n.png ] && continue; nice -n 12 python3 dio.py $n dout $s $p >> /tmp/dfinal.log 2>&1; done < ${1:-dlist.txt}; echo ALLDONE >> /tmp/dfinal.log
