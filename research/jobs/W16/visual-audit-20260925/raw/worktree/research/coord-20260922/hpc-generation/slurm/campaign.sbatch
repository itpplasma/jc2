#!/bin/bash
# campaign array: task i runs curves FIRST + i*PER .. FIRST + i*PER + PER - 1 (run_task.py; resumable)
# usage: sbatch -a 0-N%200 -o $RUNS/CAMP/log/%A_%a.out slurm/campaign.sbatch CAMP FIRST PER BUDGET
#SBATCH -J hpg-camp
#SBATCH -c 1
#SBATCH --mem=6G
source $HOME/jc2run/hpc-generation/env.sh
python $HPG/run_task.py "$@"
