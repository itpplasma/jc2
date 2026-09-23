#!/bin/bash
# Item 2 worker: line ID+1 of jobs_h.txt = "MU R TYPE MEM" -> out/h_MU_R_TYPE.txt (census) and
# .flt (filters, hfilter.py). Submit per line so that --mem matches: see README (submit_h.sh).
#SBATCH -J hurw
#SBATCH -p compute
#SBATCH -c 1
#SBATCH -o /home/ert/jc2-hpc-mono/logs/hurw.%A_%a.out
ROOT=/home/ert/jc2-hpc-mono; ENV=/home/ert/opt/mamba/envs/jc2cas/bin; cd $ROOT/item2; mkdir -p out
read MU R TYPE MEM <<< "$(sed -n "$((SLURM_ARRAY_TASK_ID+1))p" jobs_h.txt)"
O=out/h_${MU}_${R}_${TYPE//,/-}.txt
grep -q '^DONE' $O 2>/dev/null || ./hurwitz $MU $R $TYPE $O
grep -q '^DONE' $O && $ENV/python3 hfilter.py $O $ENV/gap > $O.flt
grep -q 'SEED' $O.flt && echo "!!!!! PRE-LAT SEED in $O.flt !!!!!"
