#!/bin/bash
# campaign A merge + chain.  Merges layer L; small layers (<= INLINE_MAX parents and
# <= INLINE_SEC cpu-seconds last time) are then solved inline in this job (no queue
# latency), larger ones are handed to a new array via layer.sh.
source ~/jc2run/hpc-algebra/env.sh
INLINE_MAX=${INLINE_MAX:-60}; INLINE_SEC=${INLINE_SEC:-3000}
LEND=$(python3 -c "import json;print(json.load(open('$RUNDIR/config.json')).get('lend',10**6))")
while true; do
  [ -f "$RUNDIR/STOP" ] && { echo "STOP file present"; exit 0; }
  EXTRA=""; [ "$RETRY" -ge 2 ] && EXTRA="--allow-missing"
  python3 $HPC/A/merge.py "$RUNDIR" "$L" "$NT" $EXTRA; rc=$?
  echo "merge L=$L rc=$rc $(date +%T)"
  case $rc in
    0) ;;
    2) bash $HPC/A/layer.sh "$RUNDIR" "$L" $((RETRY+1)); exit 0 ;;
    3) echo "STORAGE CAP at L=$L" > "$RUNDIR/DONE"; exit 0 ;;
    4) echo "FINAL VERDICT at L=$L" > "$RUNDIR/DONE"; exit 0 ;;
    *) echo "MERGE ERROR rc=$rc at L=$L" > "$RUNDIR/DONE"; exit 1 ;;
  esac
  read N S <<< $(tail -1 "$RUNDIR/summary.jsonl" | python3 -c "import sys,json;r=json.loads(sys.stdin.read());print(r['children'],int(r['sec_sum']))")
  [ "$N" -eq 0 ] && { echo "ALL BRANCHES DEAD after L=$L" > "$RUNDIR/DONE"; exit 0; }
  [ "$L" -ge "$LEND" ] && { echo "REACHED LEND $LEND" > "$RUNDIR/DONE"; exit 0; }
  if [ "$N" -le "$INLINE_MAX" ] && [ "$S" -le "$INLINE_SEC" ]; then
    L=$((L+1)); NT=1; RETRY=0
    echo -e "$(date +%F_%T)\tL=$L\tparents=$N\tinline=$SLURM_JOB_ID" >> "$RUNDIR/jobs.tsv"
    python3 $HPC/A/task.py "$RUNDIR" "$L" 0 1 > "$RUNDIR/slurm/L${L}_inline.out" 2>&1 || { echo "inline task failed L=$L"; bash $HPC/A/layer.sh "$RUNDIR" "$L" 0; exit 0; }
  else
    bash $HPC/A/layer.sh "$RUNDIR" $((L+1)) 0; exit 0
  fi
done
