#!/bin/bash
#SBATCH --job-name=jc2-r15-x1-linear
#SBATCH --array=0-2
#SBATCH --cpus-per-task=1
#SBATCH --mem=16G
#SBATCH --time=04:00:00
#SBATCH --output=r15-linear-%A_%a.out
#SBATCH --error=r15-linear-%A_%a.err

set -euo pipefail
STAGE="${JC2_R15_STAGE:?set immutable staged source directory}"
RUN_ROOT="${JC2_R15_RUN_ROOT:?set unique immutable run directory}"
N=(2 4 6)
IDX="${SLURM_ARRAY_TASK_ID}"
CAP="${JC2_R15_CAP:-8}"
mkdir -p "$RUN_ROOT/n${N[$IDX]}"
cd "$STAGE"
python3 scripts/fixed_f_linear.py --n "${N[$IDX]}" --q-cap "$CAP" --r-cap "$CAP" \
  --output "$RUN_ROOT/n${N[$IDX]}/linear.json" \
  > "$RUN_ROOT/n${N[$IDX]}/stdout.json"
python3 scripts/write_manifest.py --root "$RUN_ROOT/n${N[$IDX]}" \
  --out "$RUN_ROOT/n${N[$IDX]}/RUN_MANIFEST.json" --phase final \
  --commands "python3 scripts/fixed_f_linear.py --n ${N[$IDX]} --q-cap $CAP --r-cap $CAP"
sha256sum "$RUN_ROOT/n${N[$IDX]}"/linear.json "$RUN_ROOT/n${N[$IDX]}"/stdout.json \
  "$RUN_ROOT/n${N[$IDX]}"/RUN_MANIFEST.json > "$RUN_ROOT/n${N[$IDX]}/SHA256SUMS"
