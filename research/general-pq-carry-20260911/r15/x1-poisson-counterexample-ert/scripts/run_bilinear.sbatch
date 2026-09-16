#!/bin/bash
#SBATCH --job-name=jc2-r15-x1-bilinear
#SBATCH --array=0-2
#SBATCH --cpus-per-task=1
#SBATCH --mem=8G
#SBATCH --time=02:00:00
#SBATCH --output=r15-bilinear-%A_%a.out
#SBATCH --error=r15-bilinear-%A_%a.err

set -euo pipefail
export PATH="/home/ert/.local/bin:$PATH"
STAGE="${JC2_R15_STAGE:?set immutable staged source directory}"
RUN_ROOT="${JC2_R15_RUN_ROOT:?set unique immutable run directory}"
N=(2 4 6)
IDX="${SLURM_ARRAY_TASK_ID}"
mkdir -p "$RUN_ROOT/n${N[$IDX]}"
cd "$STAGE"
python3 scripts/bilinear_system.py --n "${N[$IDX]}" \
  --output "$RUN_ROOT/n${N[$IDX]}/system.json" \
  --singular-output "$RUN_ROOT/n${N[$IDX]}/system.sing"
Singular "$RUN_ROOT/n${N[$IDX]}/system.sing" \
  > "$RUN_ROOT/n${N[$IDX]}/singular.out" 2> "$RUN_ROOT/n${N[$IDX]}/singular.err"
grep -E 'BASIS_SIZE=|UNIT_REMAINDER=|G\[1\]=1' \
  "$RUN_ROOT/n${N[$IDX]}/singular.out" > "$RUN_ROOT/n${N[$IDX]}/summary.txt"
python3 scripts/write_manifest.py --root "$RUN_ROOT/n${N[$IDX]}" \
  --out "$RUN_ROOT/n${N[$IDX]}/RUN_MANIFEST.json" --phase final \
  --commands "python3 scripts/bilinear_system.py --n ${N[$IDX]}" "Singular system.sing"
sha256sum "$RUN_ROOT/n${N[$IDX]}"/system.json "$RUN_ROOT/n${N[$IDX]}"/system.sing \
  "$RUN_ROOT/n${N[$IDX]}"/singular.out "$RUN_ROOT/n${N[$IDX]}"/singular.err \
  "$RUN_ROOT/n${N[$IDX]}"/summary.txt "$RUN_ROOT/n${N[$IDX]}"/RUN_MANIFEST.json \
  > "$RUN_ROOT/n${N[$IDX]}/SHA256SUMS"
