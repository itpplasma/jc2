#!/bin/bash
#SBATCH -J jc2-probe -p compute -c 8 --mem=32G -t 02:00:00
#SBATCH -o %x-%j.out
# development probe: stalled controls with msolve + timing of the new families
source ~/jc2run/hpc-algebra/env.sh
export MSOLVE_THREADS=1
cd $RUNS/dev
for f in ctl_neg_8_12_xy3 ctl_neg_10_15_x2y3 ctl_neg_9_12_xy2 cell88 cell88s4 c48 c45 c42; do
  rm -rf pk_$f
  ( timeout 6000 python3 $HPC/lib/runner.py $f pk_$f --lend 12 --ms-timeout 300 > plog_$f.txt 2>&1; echo "$f exit $?" >> plog_$f.txt ) &
done
wait
