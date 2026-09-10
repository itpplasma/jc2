#!/bin/bash
#SBATCH --job-name=jc2-complex-pencil
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=01:00:00
#SBATCH --array=0-7%8
#SBATCH --output=intersection-logs/%A_%a.log
set -eu
cd "$SLURM_SUBMIT_DIR"
exec python3 run_intersection.py --config "$((SLURM_ARRAY_TASK_ID + CONFIG_OFFSET))" --output intersection-runs
