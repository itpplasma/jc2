#!/bin/bash
#SBATCH --job-name=jc2-radical-long
#SBATCH --cpus-per-task=1
#SBATCH --mem=32G
#SBATCH --time=02:00:00
set -eu
cd "$SLURM_SUBMIT_DIR"
python3 run.py rabinowitsch --seconds 7100 --interval 30
