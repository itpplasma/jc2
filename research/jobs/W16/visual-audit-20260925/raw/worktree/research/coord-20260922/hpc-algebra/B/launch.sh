#!/bin/bash
# Campaign B (scluster): one campaign-A-style chain per shape in shapes.tsv
# (per-layer arrays over the open branches, small layers inline, resumable).
# No square split here (it multiplies branches ~50x at L=2 on full-triangle shapes);
# J=0 branches die when the J != 0 inequation enters.
# usage: bash launch.sh [CAP]     requires $RUNS/smokeB/SMOKE_PASS
source ~/jc2run/hpc-algebra/env.sh
CAP=${1:-25}
[ -f $RUNS/smokeB/SMOKE_PASS ] || { echo "smoke test not passed"; exit 1; }
grep -v '^#' $HPC/B/shapes.tsv | cut -f1 | while read F; do
  R=$RUNS/B/$F; mkdir -p $R
  [ -f $R/config.json ] || echo "{\"family\": \"$F\", \"name\": \"B$F\", \"sq\": false, \"msolve\": true, \"ms_timeout\": 120, \"lend\": 1000000, \"cap\": $CAP, \"cpus\": 1, \"mem\": \"12G\", \"task_time\": \"3-00:00:00\"}" > $R/config.json
  bash $HPC/A/start.sh $R $F
done
