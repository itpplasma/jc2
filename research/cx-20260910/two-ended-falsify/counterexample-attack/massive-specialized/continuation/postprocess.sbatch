#!/bin/bash
#SBATCH --job-name=jc2-full-tail
#SBATCH --cpus-per-task=1
#SBATCH --mem=3G
#SBATCH --time=00:02:00
set -euo pipefail
cd /home/ert/jc2-runs/20260910-continuation
exec venv/bin/python exceptional-locus/postprocess.py locus-runs --budget 60 --index "$SLURM_ARRAY_TASK_ID"
