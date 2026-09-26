#!/bin/bash
# Run every collector present on this cluster (compact). usage: bash ~/jc2-hpc-mono/collect_all.sh
R=~/jc2-hpc-mono; echo "== $(hostname) $(date -Is)"; squeue -u $USER -h -t R | wc -l | sed 's/^/running tasks: /'
for d in smoke controls item1 item4; do
  ls $R/$d/jobs*.txt >/dev/null 2>&1 || continue
  echo "-- $d"; (cd $R/$d && python3 $R/engine/collect.py . | grep -v '^\./.*: 0/1 done' | head -14)
done
[ -d $R/item2/out ] && { echo "-- item2"; (cd $R/item2 && python3 collect_h.py . | tail -12); }
[ -f $R/item1/pi1_table.txt ] && echo "-- item1 pi1: $(grep -c 'Z2exact=true' $R/item1/pi1_table.txt)/$(wc -l < $R/item1/pi1_table.txt) presentations exactly Z^2"
