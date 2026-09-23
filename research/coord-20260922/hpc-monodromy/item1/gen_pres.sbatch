#!/bin/bash
# Stage A (scluster only: needs the jc2sage env with sirocco). Array index i -> point i/2, chg 1+i%2.
#SBATCH -J i1pres
#SBATCH -p compute
#SBATCH -c 1
#SBATCH --mem=4G
#SBATCH -o /home/ert/jc2-hpc-mono/logs/i1pres.%A_%a.out
cd /home/ert/jc2-hpc-mono/item1 && mkdir -p pres_pts
i=$SLURM_ARRAY_TASK_ID; p=$((i/2)); c=$((1+i%2)); f=pres_pts/p${p}_c${c}.g
[ -s "$f" ] && grep -q '^LOC' "$f" && { echo "exists $f"; exit 0; }
T=$(mktemp -d); cp localbm_points.sage zvk_table.py $T/; ~/opt/mamba/envs/jc2sage/bin/sage $T/localbm_points.sage $p $c $PWD/$f.tmp && mv $f.tmp $f; rm -rf $T
