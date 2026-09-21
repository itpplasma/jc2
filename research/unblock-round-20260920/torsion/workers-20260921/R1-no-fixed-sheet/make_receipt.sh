#!/bin/bash
# Assemble receipt.txt from the run logs (the .log files are gitignored; receipt.txt is the record).
cd "$(dirname "$0")"
{
  echo "# receipt.txt : R1-no-fixed-sheet worker packet, assembled $(date -Is)"
  echo "# host: $(uname -srm); python3 $(python3 --version 2>&1 | cut -d' ' -f2); sage $(sage --version 2>/dev/null | head -1); gap $(gap --version 2>/dev/null | head -1 | cut -c1-40)"
  echo "# git HEAD at assembly: $(git -C /home/ert/proj/jc2 rev-parse HEAD)"
  echo "# sha256 of scripts:"; sha256sum bm_curve.sage local_model_enum.py nfs_test.g cyclic_test.g pair_test.g k38_profile.sage 2>/dev/null
  for f in "$@"; do
    echo; echo "=================================================================="; echo "== $f"; echo "=================================================================="
    grep -v "^#I  packagemanager\|^#I  and it is present" "$f" | cut -c1-400
  done
} > receipt.txt
echo "wrote receipt.txt ($(wc -l < receipt.txt) lines)"
