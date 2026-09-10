#!/bin/bash
#SBATCH --job-name=jc2-tail-follow
#SBATCH --cpus-per-task=1
#SBATCH --mem=3G
#SBATCH --time=02:00:00
#SBATCH --array=0-127%16
#SBATCH --output=followup-logs/%A_%a.log
set -eu
cd "$SLURM_SUBMIT_DIR"
shard="$((SLURM_ARRAY_TASK_ID + TASK_OFFSET))"
exec python3 followup.py "runs/$shard" --output followup --seconds-per-tuple 60
