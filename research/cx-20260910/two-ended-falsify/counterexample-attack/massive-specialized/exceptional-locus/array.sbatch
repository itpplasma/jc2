#!/bin/bash
#SBATCH --job-name=jc2-high-locus
#SBATCH --cpus-per-task=1
#SBATCH --mem=3G
#SBATCH --time=00:04:00
set -eu
: "${JC2_PYTHON:?set absolute venv python}"
: "${JC2_LOCUS_SOURCE:?set absolute exceptional-locus directory}"
: "${JC2_LOCUS_OUTPUT:?set distinct output directory}"
exec "$JC2_PYTHON" "$JC2_LOCUS_SOURCE/run_array.py" --index "$SLURM_ARRAY_TASK_ID" --budget 120 --output "$JC2_LOCUS_OUTPUT"
