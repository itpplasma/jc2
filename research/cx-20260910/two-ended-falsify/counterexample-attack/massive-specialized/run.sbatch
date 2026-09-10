#!/bin/bash
#SBATCH --job-name=jc2-tail-trillion
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=02:00:00
#SBATCH --array=0-127%16
#SBATCH --output=logs/%A_%a.log
set -eu
cd "$SLURM_SUBMIT_DIR"
exec python3 run.py --shard "$((SLURM_ARRAY_TASK_ID + TASK_OFFSET))" --output "${RUN_ROOT:-runs}" ${RUN_ARGS:-}
