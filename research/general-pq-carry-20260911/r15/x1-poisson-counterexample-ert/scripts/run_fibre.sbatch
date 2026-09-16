#!/bin/bash
#SBATCH --job-name=jc2-r15-x1-fibre
#SBATCH --cpus-per-task=1
#SBATCH --mem=8G
#SBATCH --time=01:00:00
#SBATCH --output=r15-fibre-%j.out
#SBATCH --error=r15-fibre-%j.err

set -euo pipefail
STAGE="${JC2_R15_STAGE:?set immutable staged source directory}"
RUN_ROOT="${JC2_R15_RUN_ROOT:?set unique immutable run directory}"
mkdir -p "$RUN_ROOT"
cd "$STAGE"
python3 scripts/special_fibre.py --n 2 4 6 --output "$RUN_ROOT/special-fibre.json"
python3 scripts/write_manifest.py --root "$RUN_ROOT" --out "$RUN_ROOT/RUN_MANIFEST.json" --phase final \
  --commands 'python3 scripts/special_fibre.py --n 2 4 6'
sha256sum "$RUN_ROOT/special-fibre.json" "$RUN_ROOT/RUN_MANIFEST.json" > "$RUN_ROOT/SHA256SUMS"
