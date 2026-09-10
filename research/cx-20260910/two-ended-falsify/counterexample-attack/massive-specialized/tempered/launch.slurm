#!/bin/bash
#SBATCH --job-name=jc2-tempered
#SBATCH --array=0-15%8
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:12:00
set -euo pipefail
: "${JC2_TEMPERED_ROOT:?set absolute massive-specialized directory}"
: "${JC2_TEMPERED_SEED_BASE:?set distinct cluster seed base}"
cd "$JC2_TEMPERED_ROOT"
python3 tempered/run.py --config "$SLURM_ARRAY_TASK_ID" --seed "$((JC2_TEMPERED_SEED_BASE + SLURM_ARRAY_TASK_ID))" --seconds 600 --plateau-window 4096 --output "tempered/runs/${SLURM_ARRAY_JOB_ID}-${SLURM_ARRAY_TASK_ID}"
