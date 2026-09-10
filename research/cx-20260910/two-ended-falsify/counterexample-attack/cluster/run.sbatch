#!/bin/bash
#SBATCH --job-name=jc2-sparse-exact
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=00:20:00
#SBATCH --array=0-127%16
#SBATCH --output=logs/%A_%a.log
set -eu
cd "$SLURM_SUBMIT_DIR"
exec .venv/bin/python shard.py
