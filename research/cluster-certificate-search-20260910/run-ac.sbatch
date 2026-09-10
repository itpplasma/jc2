#!/bin/bash
#SBATCH --job-name=jc2-power-long
#SBATCH --cpus-per-task=1
#SBATCH --mem=32G
#SBATCH --time=02:00:00
set -eu
cd "$SLURM_SUBMIT_DIR"
python3 run.py compatibility-first --seconds 7100 --interval 30
