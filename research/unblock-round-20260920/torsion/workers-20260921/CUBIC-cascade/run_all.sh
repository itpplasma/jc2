#!/bin/bash
# Receipt generator for the CUBIC-cascade worker packet. Replays every script with an explicit timeout
# and records exact commands and outputs in receipt.txt. No git commands are used (HEAD recorded at start
# of the session by the worker: dca22cf13728cb7b454c6df171c989a2a4c62204).
cd "$(dirname "$0")" || exit 1
OUT=receipt.txt
{
  echo "# receipt: CUBIC-cascade worker, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "# main at session start: dca22cf13728cb7b454c6df171c989a2a4c62204 (recorded by 'git rev-parse HEAD' before any work)"
  echo "# host: $(uname -srm); python: $(python3 --version 2>&1); sympy: $(python3 -c 'import sympy;print(sympy.__version__)'); $(sage --version 2>/dev/null | head -1)"
  echo "# input digests (sha256):"
  sha256sum ../../../../../research/external-intake/grok-20260921/01-theorem34-constant-leading-34-chart.md \
            ../../../../../research/external-intake/grok-20260921/grok.md \
            ../../../../../research/external-intake/grok-20260921/check_theorem34.py \
            ../../../../../research/route-A-20260921/CI-37e70a97-astra/01-chart-integrality-and-retained-line.md \
            ../../../../../research/route-A-20260921/CI-37e70a97-astra/03-legal-target-descent-and-unresolved-coverage.md
  echo "# script digests (sha256):"
  sha256sum cascade.py formal_power.py exotic_line.py families.py newton_box.py verify_member.py run_verify.py check_d4.py check_n11.sage controls.py
} > "$OUT"
run() {
  local to="$1"; shift
  echo "" >> "$OUT"; echo "\$ timeout $to $*" >> "$OUT"
  local t0=$(date +%s)
  timeout "$to" "$@" >> "$OUT" 2>&1
  local rc=$?
  echo "[exit=$rc, wall=$(( $(date +%s) - t0 ))s]" >> "$OUT"
}
run 300 python3 cascade.py 4 5 7 8 10 11
run 300 python3 formal_power.py 4 5 6 7 8 9 10 11 13 14
run 300 python3 exotic_line.py 8
run 300 python3 families.py 5
run 300 python3 families.py 7
run 300 python3 families.py 8
run 300 python3 newton_box.py 5 8
run 300 python3 newton_box.py 7 8
run 300 python3 newton_box.py 8 8
run 300 python3 newton_box.py 10 8
run 300 python3 newton_box.py 11 8
run 300 python3 controls.py
run 300 python3 check_d4.py
run 300 sage check_n11.sage
run 480 python3 -u run_verify.py
echo "" >> "$OUT"; echo "# end of receipt $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$OUT"
