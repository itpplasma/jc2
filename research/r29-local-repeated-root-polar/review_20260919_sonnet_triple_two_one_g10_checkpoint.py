#!/usr/bin/env python3
"""Cross-model independent review script for
R29_Q3_TRIPLE_TWO_ONE_SIMPLE_G10_CHECKPOINT (Claude Sonnet).

1. Independent branch reconstruction: rebuild g10 on the complementary
   m!=b*h, H5!=0 chart via an order-by-order sp.solve Newton recursion (not
   the checker's coefficient_lists/total_coefficient convolution), at 2
   random rational legal instances, and compare against the checker's own
   Q10/content/factor/K5 extraction algebra.
2. Retry the note's abandoned Res_C2(P6,P10) attempt with a different
   engine (SageMath) on the checker's own exceptional[6], exceptional[10]
   (the H5=0 branch P6, P10), reporting whether it completes and what it
   factors as. This is informational only: the node makes no coprimality
   claim, so there is nothing here that changes its PASS status.
"""
from __future__ import annotations

import contextlib
import io
import os
import random
import runpy
import subprocess
import tempfile

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKER = os.path.join(
    HERE, "check_triple_root_3_2_1_simple_zero_g10_checkpoint.py"
)

with contextlib.redirect_stdout(io.StringIO()):
    D = runpy.run_path(CHECKER)

u, t, s = D["u"], D["t"], D["s"]
c, h, q = D["c"], D["h"], D["q"]
m, b = D["m"], D["b"]
C0, C1, C2, d0 = D["C0"], D["C1"], D["C2"], D["d0"]
A_global, C, E = D["A_global"], D["C"], D["E"]
Q10, K5, R5_0 = D["Q10"], D["K5"], D["R5_0"]
exceptional = D["exceptional"]

# --- 1. Independent branch reconstruction ------------------------------
C0_forced = -m**2 / (4*h**3*q)
d0_forced = sp.factor(
    -C1*m/(2*h**3*q) + b*c - b*m**2/(4*h**6*q**2)
    - m**3/(8*h**6*q**3) + 3*m**3/(8*h**7*q**2)
)


def build_psi(C2_val, params):
    subs = dict(params)
    subs[C0] = C0_forced.subs(params)
    subs[d0] = d0_forced.subs(params)
    subs[C2] = C2_val
    psi = (
        A_global.subs(u, c + t) + s*(m*t + b*t**2)
        + s**2*C + s**3*(d0 - b*(c + t)) + s**4*E
    )
    return sp.expand(psi.subs(subs))


def newton_g(psi_expr, order):
    Fexpr = sp.diff(psi_expr, t)
    branch_val = sp.Integer(0)
    for n in range(1, order + 1):
        gsym = sp.Symbol("gg%d" % n)
        trial = branch_val + gsym*s**n
        sub = sp.expand(Fexpr.subs(t, trial))
        poly = sp.Poly(sub, s)
        coeff_n = poly.coeff_monomial(s**n) if poly.degree() >= n else sp.Integer(0)
        sol = sp.solve(sp.Eq(coeff_n, 0), gsym)
        assert len(sol) == 1
        branch_val = branch_val + sol[0]*s**n
    Gexpr = sp.expand(4*psi_expr - s*sp.diff(psi_expr, s))
    Gsub = sp.expand(Gexpr.subs(t, branch_val))
    polyG = sp.Poly(Gsub, s)
    return {
        n: (polyG.coeff_monomial(s**n) if polyG.degree() >= n else sp.Integer(0))
        for n in range(1, order + 1)
    }


random.seed(4200)
n_ok = 0
n_trials = 2
print("=== Independent branch reconstruction ===")
for trial_idx in range(n_trials):
    while True:
        C1v = sp.Rational(random.randint(-6, 6), random.randint(1, 3))
        bv = sp.Rational(random.randint(1, 6), random.randint(1, 3))
        cv = sp.Rational(random.randint(-4, 4), 1)
        hv = sp.Rational(random.randint(1, 4), 1)
        qv = sp.Rational(random.randint(1, 4), 1)
        mv = sp.Rational(random.randint(1, 6), random.randint(1, 2))
        H5v = (
            -4*C1v*hv**4*qv**2 - 4*bv*hv*mv*qv + 4*hv**7*qv**3
            - 3*hv*mv**2 + 9*mv**2*qv
        )
        if (hv != 0 and qv != 0 and (hv+qv) != 0 and mv != 0
                and mv != bv*hv and H5v != 0):
            break
    params = {C1: C1v, b: bv, c: cv, h: hv, q: qv, m: mv}
    C2v = (-R5_0/K5).subs(params)
    psi = build_psi(C2v, params)
    gmap = newton_g(psi, 10)
    g10_indep = gmap[10]

    Q10v = Q10.as_expr().subs(params)
    K5v = K5.subs(params)
    mono10 = hv**20 * qv**12 * mv
    den10 = 65536*hv**35*qv**17
    pred10 = 98304 * mono10 * Q10v / (K5v**4 * den10)

    match = sp.simplify(g10_indep - pred10) == 0
    print("trial", trial_idx, "H5=", H5v, "g10 match:", match)
    n_ok += int(match)
print("MATCHES:", n_ok, "/", n_trials)

# --- 2. Resultant retry with a different engine ------------------------
sage_available = subprocess.run(
    ["which", "sage"], capture_output=True
).returncode == 0
if sage_available:
    P6, P10 = exceptional[6], exceptional[10]
    sage_script = f"""
R.<b,c,h,q,m,C2> = QQ[]
P6 = R({str(P6.as_expr())!r})
P10 = R({str(P10.as_expr())!r})
import time
t0 = time.time()
Res = P6.polynomial(C2).resultant(P10.polynomial(C2))
print('resultant computed in', time.time()-t0, 's')
print('resultant total degree', Res.total_degree() if Res != 0 else 'ZERO')
print('resultant nterms', len(Res.monomials()) if Res != 0 else 0)
Rf = Res.factor()
print('linear factors:')
for fac, exp in Rf:
    if fac.total_degree() == 1:
        print('  ', fac, 'exp', exp)
    elif fac.total_degree() > 1:
        print('  irreducible residual: degree', fac.total_degree(),
              'nterms', len(fac.monomials()))
"""
    with tempfile.NamedTemporaryFile("w", suffix=".sage", delete=False) as fh:
        fh.write(sage_script)
        path = fh.name
    result = subprocess.run(
        ["sage", path], capture_output=True, text=True, timeout=180
    )
    print("=== Sage resultant retry (informational only) ===")
    print(result.stdout)
    os.unlink(path)
else:
    print("Sage not found on PATH; skipping resultant retry.")
