#!/bin/bash
#SBATCH -J jc2C -p compute -c 8 --mem=64G -t 21-00:00:00 --requeue
# Campaign C array element: full completion space, one (k, prime) per task (tasks.tsv).
# Resumable: fullspace.py restarts from OUTDIR/state.json.gz.
source ~/jc2run/hpc-algebra/env.sh
read IDX S K P <<< $(awk -v i=$SLURM_ARRAY_TASK_ID '$1==i' $HPC/C/tasks.tsv)
OUT=$RUNS/C/${S}_k${K}_p${P}; mkdir -p $OUT
[ -f $OUT/result.json ] && { echo "already done"; cat $OUT/result.json; exit 0; }
python3 $HPC/C/fullspace.py $S $K $P $OUT --ms-timeout 300 --tries 2 --try-timeout 1800 --search-budget 172800 \
   --final-timeout 1500000 >> $OUT/log.txt 2>&1
rc=$?; [[ "$TMPDIR" == /tmp/jc2_* ]] && rm -rf "$TMPDIR"; exit $rc
