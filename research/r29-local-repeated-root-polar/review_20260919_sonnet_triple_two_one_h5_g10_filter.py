#!/usr/bin/env python3
"""Cross-model independent review script for
R29_Q3_TRIPLE_TWO_ONE_SIMPLE_H5_G10_FILTER (Claude Sonnet).

1. Cross-engine gcd confirmation: recompute gcd(S610,J5) and
   gcd(S610_shared,J5_shared) in SageMath.
2. Independent derivation by a different method: compute the full classical
   resultant Res_C2(P6,P10) directly (no polynomial division, no explicit
   norm construction) and confirm it equals a6^3 * S610 up to the exact
   scalar/legal-monomial bookkeeping the note reports (content 144, legal
   factor h^10*q^6/m^4), via the standard pseudo-division resultant
   identity Res(f,g) = lc(f)^(deg g - deg r) * Res(f,r).
"""
from __future__ import annotations

import contextlib
import io
import os
import runpy
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKER = os.path.join(
    HERE, "check_triple_root_3_2_1_simple_zero_h5_g10_filter.py"
)

with contextlib.redirect_stdout(io.StringIO()):
    D = runpy.run_path(CHECKER)

P, S610, J5 = D["P"], D["S610"], D["J5"]
S610_shared, J5_shared = D["S610_shared"], D["J5_shared"]
a6 = D["a6"]

sage_available = subprocess.run(
    ["which", "sage"], capture_output=True
).returncode == 0
if not sage_available:
    print("Sage not found on PATH; skipping (see review file for the "
          "recorded result).")
    raise SystemExit(0)

main_script = f"""
R.<b,c,h,q,m,C2> = QQ[]
P6 = R({str(P[6].as_expr())!r})
P10 = R({str(P[10].as_expr())!r})
S610 = R({str(S610.as_expr())!r})
J5 = R({str(J5.as_expr())!r})
a6 = R({str(a6)!r})
print('cross-engine gcd(S610,J5) degree:', gcd(S610,J5).total_degree())
import time
t0=time.time()
Res = P6.polynomial(C2).resultant(P10.polynomial(C2))
print('Res_C2(P6,P10) computed in', time.time()-t0, 's, degree',
      Res.total_degree() if Res != 0 else 'ZERO',
      'nterms', len(Res.monomials()) if Res != 0 else 0)
ratio = Res / (a6**3 * S610)
print('Res / (a6^3 * S610) simplified:', ratio)
"""
shared_script = f"""
R.<b,c,h,q> = QQ[]
S610s = R({str(S610_shared.as_expr())!r})
J5s = R({str(J5_shared.as_expr())!r})
print('cross-engine gcd(S610_shared,J5_shared) degree:',
      gcd(S610s,J5s).total_degree())
"""

for label, script in (("main", main_script), ("shared", shared_script)):
    with tempfile.NamedTemporaryFile("w", suffix=".sage", delete=False) as fh:
        fh.write(script)
        path = fh.name
    result = subprocess.run(
        ["sage", path], capture_output=True, text=True, timeout=180
    )
    print(f"=== Sage {label} check ===")
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr)
    os.unlink(path)
