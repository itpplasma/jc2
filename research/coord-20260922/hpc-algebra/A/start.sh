#!/bin/bash
# Start (or resume) a campaign-A run.
# usage: start.sh RUNDIR FAMILY [LEND] [CAP] [SQ]  e.g. start.sh ~/jc2run/runs/A/cell88 cell88 218 75 true
# Resume after any stop: rm RUNDIR/STOP RUNDIR/DONE; bash start.sh RUNDIR FAMILY  (restarts at the
# first layer without ck/L*.jsonl.gz; finished parents inside work/ are kept and skipped).
source ~/jc2run/hpc-algebra/env.sh
RUNDIR=$1; FAM=$2; LEND=${3:-218}; CAP=${4:-75}; SQ=${5:-true}
mkdir -p "$RUNDIR/ck"
[ -f "$RUNDIR/config.json" ] || cat > "$RUNDIR/config.json" <<J
{"family": "$FAM", "name": "A$(basename $RUNDIR)", "sq": $SQ, "msolve": true, "ms_timeout": 120,
 "lend": $LEND, "cap": $CAP, "cpus": 1, "mem": "8G", "task_time": "3-00:00:00"}
J
LAST=$(ls "$RUNDIR/ck" | sed -n 's/^L\([0-9]*\)\.jsonl\.gz$/\1/p' | sort -n | tail -1)
L=$(( ${LAST:--1} + 1 ))
bash $HPC/A/layer.sh "$RUNDIR" $L 0
