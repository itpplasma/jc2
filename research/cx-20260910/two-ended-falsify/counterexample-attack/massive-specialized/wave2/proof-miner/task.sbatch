#!/bin/bash
#SBATCH --job-name=jc2-proof-mine
#SBATCH --cpus-per-task=1
#SBATCH --mem=8G
#SBATCH --time=00:32:00
set -eu
: "${JC2_PYTHON:?}"
: "${JC2_PROOF_MINER:?}"
: "${JC2_PROOF_OUTPUT:?}"
exec "$JC2_PYTHON" "$JC2_PROOF_MINER/run_task.py" --source-dir "${JC2_OLD_LOCUS:-$HOME/jc2-runs/20260910-continuation/locus-runs}" --output "$JC2_PROOF_OUTPUT/miner-${SLURM_ARRAY_TASK_ID:-0}.json" --seed "${SLURM_ARRAY_TASK_ID:-0}" --budget 1800 --max-loci 8
