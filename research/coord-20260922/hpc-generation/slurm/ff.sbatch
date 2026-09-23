#!/bin/bash
# FF campaign array: task i runs curves FIRST + i*PER ... (run_ff.py; resumable).
# usage: sbatch -a 0-N%200 -o $RUNS/CAMP/log/%A_%a.out slurm/ff.sbatch CAMP FIRST PER BUDGET
#SBATCH -J hpg-ff
#SBATCH -c 1
#SBATCH --mem=8G
source $HOME/jc2run/hpc-generation/env.sh
export TMPDIR=/tmp/hpg_${SLURM_JOB_ID}_${SLURM_ARRAY_TASK_ID:-0}; mkdir -p $TMPDIR
python $HPG/run_ff.py "$@"
rm -rf $TMPDIR
