#!/bin/bash
#SBATCH --job-name=jc2-locus-wave2
#SBATCH --cpus-per-task=1
#SBATCH --mem=8G
#SBATCH --time=00:32:00
set -eu
: "${JC2_PYTHON:?}"
: "${JC2_WAVE_SOURCE:?}"
: "${JC2_WAVE_OUTPUT:?}"
: "${JC2_WAVE_MODE:?}"
extra=()
if [ "${JC2_WAVE_PILOT:-0}" = 1 ]; then extra+=(--pilot-index); fi
exec "$JC2_PYTHON" "$JC2_WAVE_SOURCE/run_task.py" --mode "$JC2_WAVE_MODE" --index "$SLURM_ARRAY_TASK_ID" --source "${JC2_OLD_LOCUS:-/home/ert/jc2-runs/20260910-continuation/locus-runs}" --output "$JC2_WAVE_OUTPUT" --budget 1800 "${extra[@]}"
