#!/bin/bash
#SBATCH --job-name=jc2-post125
#SBATCH --cpus-per-task=1
#SBATCH --mem=3G
#SBATCH --time=00:30:00
#SBATCH --array=0-47%32
#SBATCH --output=general-logs/%A_%a.log
set -eu
cd "$SLURM_SUBMIT_DIR"
exec ../cluster-20260910/.venv/bin/python general_shard.py
