#!/bin/bash
#SBATCH --job-name=jc2-r14-hc1-exact
#SBATCH --cpus-per-task=1
#SBATCH --mem=16G
#SBATCH --time=02:00:00
#SBATCH --output=hc1-exact-%j.out
#SBATCH --error=hc1-exact-%j.err

set -euo pipefail
STAGE="${JC2_HC1_STAGE:?set immutable staged source directory}"
RUN_ROOT="${JC2_HC1_RUN_ROOT:?set unique immutable run directory}"
mkdir -p "$RUN_ROOT/results"
cd "$STAGE"
python3 scripts/write_run_manifest.py --root "$STAGE" --out "$RUN_ROOT/RUN_MANIFEST.start.json" --phase start \
  --commands 'python3 x1/verifier/test_pipeline.py' 'python3 x1/verifier/test_mate.py' \
  'python3 x2/check_seed_fibres.py' 'python3 x2/check_construction.py' \
  'python3 x2/validate_candidate.py x2/candidates.json' 'python3 scripts/fixed_a_mate_check.py'

python3 x1/verifier/test_pipeline.py > "$RUN_ROOT/results/x1-pipeline.json"
python3 x1/verifier/test_mate.py > "$RUN_ROOT/results/x1-mate.json"
python3 x1/verifier/dual_independent.py x1/certificates/degree72-duals.json > "$RUN_ROOT/results/x1-dual-independent.json"
python3 x2/check_seed_fibres.py > "$RUN_ROOT/results/x2-seed.json"
python3 x2/check_construction.py > "$RUN_ROOT/results/x2-construction.json"
python3 x2/validate_candidate.py x2/candidates.json > "$RUN_ROOT/results/x2-candidates.json"
python3 scripts/fixed_a_mate_check.py --output "$RUN_ROOT/results/x2-fixed-A.json" > /dev/null

python3 scripts/write_run_manifest.py --root "$STAGE" --out "$RUN_ROOT/RUN_MANIFEST.final.json" --phase final \
  --commands 'all exact controls completed with exit 0'
sha256sum "$RUN_ROOT"/results/* "$RUN_ROOT"/RUN_MANIFEST.final.json > "$RUN_ROOT/SHA256SUMS"
