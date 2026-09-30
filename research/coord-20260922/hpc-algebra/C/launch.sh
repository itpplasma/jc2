#!/bin/bash
# Campaign C (acluster): 27 tasks = k 3..11 x primes {2000003, 1000003, 7919}.
# usage: bash launch.sh        requires $RUNS/smokeC/SMOKE_PASS
source ~/jc2run/hpc-algebra/env.sh
[ -f $RUNS/smokeC/SMOKE_PASS ] || { echo "smoke test not passed"; exit 1; }
mkdir -p $RUNS/C/slurm; cd $RUNS/C
A1=$(sbatch --parsable --array=0-17%4 --cpus-per-task=8 --mem=64G -o $RUNS/C/slurm/%A_%a.out $HPC/C/array.sbatch)
A2=$(sbatch --parsable --array=18-26%2 --cpus-per-task=12 --mem=96G -o $RUNS/C/slurm/%A_%a.out $HPC/C/array.sbatch)
echo -e "$(date +%F_%T)\tC k3-8 array=$A1\tC k9-11 array=$A2" | tee -a $RUNS/C/jobs.tsv
