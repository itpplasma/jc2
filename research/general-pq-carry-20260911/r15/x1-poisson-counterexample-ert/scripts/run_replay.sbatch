#!/bin/bash
#SBATCH --job-name=jc2-r15-x1-replay
#SBATCH --cpus-per-task=1
#SBATCH --mem=8G
#SBATCH --time=01:00:00
#SBATCH --output=r15-replay-%j.out
#SBATCH --error=r15-replay-%j.err

set -euo pipefail
STAGE="${JC2_R15_STAGE:?set immutable staged source directory}"
RUN_ROOT="${JC2_R15_RUN_ROOT:?set unique immutable run directory}"
mkdir -p "$RUN_ROOT"
cd "$STAGE"
python3 scripts/check_fixed_q.py > "$RUN_ROOT/fixed-q.json"
python3 scripts/check_bilinear_certificate.py > "$RUN_ROOT/bilinear-certificate.json"
python3 scripts/check_unbounded_claims.py > "$RUN_ROOT/unbounded-jet.json"
python3 scripts/check_native.py > "$RUN_ROOT/native.json"
python3 scripts/special_fibre.py --n 2 4 6 --output "$RUN_ROOT/special-fibre.json" > /dev/null
python3 scripts/write_manifest.py --root "$RUN_ROOT" --out "$RUN_ROOT/RUN_MANIFEST.json" --phase final \
  --commands 'check_fixed_q.py' 'check_bilinear_certificate.py' 'check_unbounded_claims.py' 'check_native.py' 'special_fibre.py'
sha256sum "$RUN_ROOT"/*.json > "$RUN_ROOT/SHA256SUMS"
