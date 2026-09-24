#!/usr/bin/env bash
set -euo pipefail
scratch_dir=research/coord-20260924/r6-noneven-k0
expected_h_sobj_sha256=edccbf153c673e42316fc1d48bb049b32209ae7bc5973616c3f9ce5352710f8e
actual_h_sobj_sha256=$(sha256sum research/coord-20260924/r6-noneven-k0/inputs/r6-next-i2-carrier/H.sobj | cut -d' ' -f1)
if [[ "$actual_h_sobj_sha256" != "$expected_h_sobj_sha256" ]]; then
  echo "H.sobj SHA-256 mismatch: $actual_h_sobj_sha256" >&2
  exit 1
fi
timeout 120 sage "$scratch_dir/k0_check.sage" > "$scratch_dir/k0_check.log" 2>&1
timeout 120 sage research/coord-20260922/bb5-r6c-class-statement/zvk_own.sage \
  "$scratch_dir/bm-x-anchor.sobj" > "$scratch_dir/artin-x.log" 2>&1
timeout 120 sage "$scratch_dir/k0_yoracle.sage" > "$scratch_dir/k0_yoracle.log" 2>&1
cat "$scratch_dir/k0_check.log" "$scratch_dir/artin-x.log" "$scratch_dir/k0_yoracle.log"
