#!/bin/bash
#SBATCH --job-name=r17-rns-mate
#SBATCH --cpus-per-task=1
#SBATCH --mem=8G
#SBATCH --time=00:10:00
#SBATCH --array=0-5%3
set -euo pipefail
export PATH=/home/ert/.local/bin:$PATH
: "${RNS_STAGE:?supply immutable stage directory}"
: "${RNS_RUN_ROOT:?supply unique run directory}"
task_root="$RNS_RUN_ROOT/task-$SLURM_ARRAY_TASK_ID"
mkdir -p "$task_root"
cd "$task_root"
packet="$RNS_STAGE/research/r17-rns-terminal-solver-20260917"
date -u +%Y-%m-%dT%H:%M:%SZ > start-utc.txt
hostname > hostname.txt
Singular --version > software.txt
python3 "$packet/scripts/mate_module.py" --case "$SLURM_ARRAY_TASK_ID" --format json --output matrix.json
python3 "$packet/scripts/mate_module.py" --case "$SLURM_ARRAY_TASK_ID" --format singular --output input.sing
sha256sum "$packet/scripts/mate_module.py" "$packet/scripts/run_mate_modules.sbatch" matrix.json input.sing > inputs.sha256
/usr/bin/time -v timeout 540 Singular -q input.sing > singular.out 2> resource.txt
date -u +%Y-%m-%dT%H:%M:%SZ > end-utc.txt
sha256sum matrix.json input.sing singular.out resource.txt software.txt hostname.txt start-utc.txt end-utc.txt inputs.sha256 > SHA256SUMS
