#!/bin/bash
#SBATCH --job-name=jc2-face-exact
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=00:20:00
#SBATCH --array=0-15
#SBATCH --output=logs/%A_%a.log
set -eu
cd "$SLURM_SUBMIT_DIR"
exec ../cluster-20260910/.venv/bin/python shard.py
