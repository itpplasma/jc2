#!/bin/bash
# smoke test: (A) replay every frozen sirocco basis of R1-straight-arm/data (8 shards); (B) task 0 also runs the
# chamber counts T34/N37/N49 (compat = published sampling, full = complete sampling) and the direct-engine check.
#SBATCH -J hpg-smoke
#SBATCH -a 0-7
#SBATCH -c 1
#SBATCH --mem=4G
source $HOME/jc2run/hpc-generation/env.sh
cd $HPG/smoke
D=$JC2/research/unblock-round-20260920/torsion/workers-20260921/R1-straight-arm/data
files=$(ls $D/*_words.py | awk -v k=$SLURM_ARRAY_TASK_ID 'NR%8==k')
python smoke.py replay $files
if [ "$SLURM_ARRAY_TASK_ID" = 0 ]; then
  python smoke.py arr T34 N37 N49 A2 N57
  python smoke.py direct N37 N49
fi
