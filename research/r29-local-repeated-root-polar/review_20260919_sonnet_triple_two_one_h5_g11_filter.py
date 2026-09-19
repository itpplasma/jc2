#!/usr/bin/env python3
"""Cross-model independent review script for
R29_Q3_TRIPLE_TWO_ONE_SIMPLE_H5_G11_FILTER (Claude Sonnet).

1. Cross-engine gcd confirmation for gcd(S611,J5) and
   gcd(S611_shared,J5_shared) in SageMath.
2. Independent derivation of S611 via the classical resultant
   Res_C2(P6,P11), confirming it equals a6^3 * S611 up to the exact
   scalar/legal-monomial bookkeeping the note reports (content 784, legal
   factor h^10*q^6/m^4).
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
    HERE, "check_triple_root_3_2_1_simple_zero_h5_g11_filter.py"
)

with contextlib.redirect_stdout(io.StringIO()):
    D = runpy.run_path(CHECKER)

P6, P11, S611, J5 = D["P6"], D["P11"], D["S611"], D["J5"]
S611_shared, J5_shared = D["S611_shared"], D["J5_shared"]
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
P6 = R({str(P6.as_expr())!r})
P11 = R({str(P11.as_expr())!r})
S611 = R({str(S611.as_expr())!r})
J5 = R({str(J5.as_expr())!r})
a6 = R({str(a6)!r})
print('cross-engine gcd(S611,J5) degree:', gcd(S611,J5).total_degree())
import time
t0=time.time()
Res = P6.polynomial(C2).resultant(P11.polynomial(C2))
print('Res_C2(P6,P11) computed in', time.time()-t0, 's, degree',
      Res.total_degree() if Res != 0 else 'ZERO',
      'nterms', len(Res.monomials()) if Res != 0 else 0)
ratio = Res / (a6**3 * S611)
print('Res / (a6^3 * S611) simplified:', ratio)
"""
shared_script = f"""
R.<b,c,h,q> = QQ[]
S611s = R({str(S611_shared.as_expr())!r})
J5s = R({str(J5_shared.as_expr())!r})
print('cross-engine gcd(S611_shared,J5_shared) degree:',
      gcd(S611s,J5s).total_degree())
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
