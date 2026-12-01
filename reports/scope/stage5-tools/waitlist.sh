#!/bin/bash
# exits printing the first M3 list (>=16) whose writing is done and which nobody claimed for review; exits "SUP" if supervisor stopped with nothing claimable
S=$(dirname "$0"); cd "/Volumes/HIKVISION/AI projects/Atlas/atlas-repo" || exit 1
while :; do
  for i in $(seq 16 50); do L=m3_$i; [ -f reports/scope/stage5-lists/$L.txt ] || continue
    [ -d $S/claims/r_$L ] && continue
    [ "$(python3 $S/left.py w $L)" = 0 ] && { echo "READY $L"; exit 0; }
  done
  pgrep -f supervisor_m3b.py >/dev/null || { echo "SUP-STOPPED"; exit 0; }
  sleep 60
done
