#!/bin/bash
#SBATCH --job-name=jc2-r14-hc1-modrank
#SBATCH --cpus-per-task=1
#SBATCH --mem=8G
#SBATCH --time=01:00:00
#SBATCH --output=hc1-modrank-%j.out
#SBATCH --error=hc1-modrank-%j.err

set -euo pipefail
STAGE="${JC2_HC1_STAGE:?set immutable staged source directory}"
RUN_ROOT="${JC2_HC1_RUN_ROOT:?set unique immutable run directory}"
mkdir -p "$RUN_ROOT/results"
cd "$STAGE"
python3 scripts/write_run_manifest.py --root "$STAGE" --out "$RUN_ROOT/RUN_MANIFEST.start.json" --phase start \
  --commands 'python3 scripts/modular_rank.py --output results/modular-rank.json'
python3 scripts/modular_rank.py --output "$RUN_ROOT/results/modular-rank.json"
python3 scripts/write_run_manifest.py --root "$STAGE" --out "$RUN_ROOT/RUN_MANIFEST.final.json" --phase final \
  --commands 'modular rank discovery completed with exit 0'
sha256sum "$RUN_ROOT"/results/* "$RUN_ROOT"/RUN_MANIFEST.final.json > "$RUN_ROOT/SHA256SUMS"
