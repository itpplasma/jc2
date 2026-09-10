#!/bin/bash
#SBATCH --job-name=jc2-planes
#SBATCH --array=0-239%64
#SBATCH --cpus-per-task=2
#SBATCH --mem=1G
#SBATCH --time=00:32:00
set -euo pipefail
: "${JC2_PLANES_ROOT:?absolute massive-specialized root}"
: "${JC2_PLANES_PRIME:?8191 or 8209; use distinct prime per cluster}"
cd "$JC2_PLANES_ROOT"
config=$((SLURM_ARRAY_TASK_ID / 15))
plane=$((SLURM_ARRAY_TASK_ID % 15))
python3 wave2/planes/run.py --config "$config" --plane "$plane" --prime "$JC2_PLANES_PRIME" --seconds 1500 --output "wave2/planes/runs/${SLURM_ARRAY_JOB_ID}-${SLURM_ARRAY_TASK_ID}"
