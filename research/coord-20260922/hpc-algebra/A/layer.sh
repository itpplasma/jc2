#!/bin/bash
# Submit layer L of a campaign-A run: array of solve tasks + a dependent merge job.
# usage: layer.sh RUNDIR L [RETRY]      (runs on the login node or inside the merge job)
set -e
source ~/jc2run/hpc-algebra/env.sh
RUNDIR=$(readlink -f "$1"); L=$2; RETRY=${3:-0}
cfg() { python3 -c "import json;print(json.load(open('$RUNDIR/config.json')).get('$1','$2'))"; }
CAP=$(cfg cap 8); CPUS=$(cfg cpus 8); MEM=$(cfg mem 64G); TL=$(cfg task_time 3-00:00:00)
NAME=$(cfg name A)
[ -f "$RUNDIR/STOP" ] && { echo "STOP file present"; exit 0; }
# Existing saved configurations also need sufficient CPU reservation on CR_CORE.
MIN_CPUS=$(python3 -c 'import math,sys; s=sys.argv[1].upper(); factors={"M":1,"G":1024,"T":1048576}; print(math.ceil(float(s[:-1])*factors[s[-1]]/8192))' "$MEM")
(( CPUS < MIN_CPUS )) && CPUS=$MIN_CPUS
if [ "$L" -eq 0 ]; then N=1; else N=$(zcat "$RUNDIR/ck/L$((L-1)).jsonl.gz" | wc -l); fi
[ "$N" -eq 0 ] && { echo "no parents at L=$L"; exit 0; }
NT=$(( N < 1000 ? N : 1000 ))
mkdir -p "$RUNDIR/slurm"
AID=$(sbatch --parsable -J "${NAME}L$L" -p compute -c $CPUS --mem=$MEM -t $TL --requeue \
      --array=0-$((NT-1))%$CAP -o "$RUNDIR/slurm/L${L}_%a.out" \
      --export=ALL,RUNDIR=$RUNDIR,L=$L,NT=$NT ~/jc2run/hpc-algebra/A/task.sbatch)
MID=$(sbatch --parsable -J "${NAME}M$L" -p compute -c 3 --mem=24G -t 2-00:00:00 \
      --dependency=afterany:$AID -o "$RUNDIR/slurm/merge_L${L}_r$RETRY.out" \
      --export=ALL,RUNDIR=$RUNDIR,L=$L,NT=$NT,RETRY=$RETRY ~/jc2run/hpc-algebra/A/merge.sbatch)
echo -e "$(date +%F_%T)\tL=$L\tparents=$N\tntask=$NT\tarray=$AID\tmerge=$MID\tretry=$RETRY" | tee -a "$RUNDIR/jobs.tsv"
