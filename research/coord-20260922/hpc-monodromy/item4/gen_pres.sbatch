#!/bin/bash
# Item 4 stage A (scluster, jc2sage env): array i -> id i/4, sample (i/2)%2, shear 0 or 1/3.
#SBATCH -J i4pres
#SBATCH -p compute
#SBATCH -c 1
#SBATCH --mem=8G
#SBATCH -o /home/ert/jc2-hpc-mono/logs/i4pres.%A_%a.out
cd /home/ert/jc2-hpc-mono/item4 && mkdir -p pres_pts
i=$SLURM_ARRAY_TASK_ID; id=$((i/4)); sm=$(((i/2)%2)); sh=$((i%2)); a=0; [ $sh = 1 ] && a=1/3
f=pres_pts/id${id}_s${sm}_h${sh}.g
[ -s "$f" ] && exit 0
T=$(mktemp -d); cp r6a_points.sage $T/r6a_$i.sage
~/opt/mamba/envs/jc2sage/bin/sage $T/r6a_$i.sage $id $sm $a $PWD/$f.tmp && mv $f.tmp $f; rm -rf $T
