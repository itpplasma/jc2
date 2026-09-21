#!/bin/sh
# Reproduce every foreground computation of worker SI-deepest-residual and
# collect the background logs into receipt.txt.  Exact arithmetic (sympy QQ);
# numeric scans are marked exploratory in their own headers.
cd "$(dirname "$0")" || exit 1
OUT=receipt.txt
{
echo "# receipt: worker SI-deepest-residual, $(date -u +%Y-%m-%dT%H:%MZ)"
echo "# host: $(uname -srm); $(python3 --version); sympy $(python3 -c 'import sympy;print(sympy.__version__)'); numpy $(python3 -c 'import numpy;print(numpy.__version__)'); mpmath $(python3 -c 'import mpmath;print(mpmath.__version__)')"
echo "# sha256 of consumed files (repo-relative to research/unblock-round-20260920/torsion/):"
for f in 42-deepest-special-infinity-normal-form.md 48-deepest-level-separation-directions.md sage/deepest_separation_directions.py sage/cusp_matrix.py; do
  printf '%s  %s\n' "$(sha256sum ../../$f | cut -c1-64)" "$f"; done
echo "# sha256 of consumed files (repo-relative to research/frontier-global-20260920/C/):"
for f in 293-deepest-ordered-corridor.md 294-luna-review-deepest-ordered-corridor.md 267-luna-review-one-fibre-r2-source-exclusion.md 284-heavy-r1-tube-frame-repair.md 285-luna-review-heavy-r1-tube-frame-repair.md 286-luna-review-deepest-uniform-r3.md infinity-separation-conductor-20260921.md deepest-ramification-weighted-forest-20260921.md deepest-rotational-multicore-20260921.md; do
  printf '%s  %s\n' "$(sha256sum ../../../../frontier-global-20260920/C/$f | cut -c1-64)" "$f"; done
echo "# sha256 of this worker's scripts:"
sha256sum si_residual_folds.py si_corridor_certificate.py si_numeric_scan.py si_batch_controls.py si_crossing_detail.py si_path_tracker.py run_receipt.sh
echo; echo "## [1] python3 si_residual_folds.py   (residual members with folds, s=5,7,9; exact)"
timeout 900 python3 si_residual_folds.py 2>&1
echo; echo "## [2] C/293 control member through si_corridor_certificate.certify (exact)"
timeout 600 python3 -c "
from si_corridor_certificate import certify, T
q = T**6 + 6*T**3 + 6*T**2; print('q =', q); certify(q)" 2>&1
echo; echo "## [3] python3 si_corridor_certificate.py 5   (s=5 lam=0 residual member; exact)"
timeout 900 python3 si_corridor_certificate.py 5 2>&1
echo; echo "## [4] cert_s7.log  (python3 si_corridor_certificate.py 7; exact)"; cat cert_s7.log
echo; echo "## [5] cert_s9.log  (python3 si_corridor_certificate.py 9; exact)"; cat cert_s9.log
echo; echo "## [6] batch_controls.log  (python3 -u si_batch_controls.py: lam=-1,1,3,10, nu_1=0, non-deepest; exact + numeric lambda at midpoint)"; cat batch_controls.log
echo; echo "## [7] python3 si_crossing_detail.py 3   (exact crossing identification, lam=3)"
timeout 900 python3 si_crossing_detail.py 3 2>&1
echo; echo "## [8] python3 si_numeric_scan.py   (NUMERIC exploratory: cross-check + family scan)"
timeout 900 python3 si_numeric_scan.py 2>&1
echo; echo "## [9] python3 si_path_tracker.py 3 order   (NUMERIC exploratory: base-point order scan, lam=3)"
timeout 900 python3 si_path_tracker.py 3 order 2>&1 | grep -v '^  x0=.*k0:'
echo; echo "## [10] solvability_s11_13.log  (A_{s-3} linear system, s=11,13; exact)"; cat solvability_s11_13.log
echo; echo "# end of receipt"
} > $OUT 2>&1
