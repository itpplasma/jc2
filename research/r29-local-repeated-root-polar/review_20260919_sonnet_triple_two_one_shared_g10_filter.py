#!/usr/bin/env python3
"""Cross-model independent review script for
R29_Q3_TRIPLE_TWO_ONE_SIMPLE_SHARED_G10_FILTER (Claude Sonnet).

Two independent checks, run from the frozen checker's own output rather than
by re-deriving the source from note text a second time (the note/checker
digests are frozen and audited separately in the review file):

1. Cross-engine gcd confirmation: extract the checker's own Q9, Q10, H5
   polynomials and recompute all three pairwise gcds in SageMath (Singular/
   FLINT backend), a different multivariate-gcd algorithm than SymPy's.
2. Independent branch reconstruction: rebuild g9, g10 through an
   order-by-order sp.solve Newton recursion on a truncated series
   substitution, NOT the checker's coefficient_lists/total_coefficient
   convolution helper, at 3 random rational legal instances, and compare
   against the checker's own Q9/Q10/content/factor/K5 extraction algebra
   evaluated at the same points.
"""
from __future__ import annotations

import contextlib
import io
import os
import random
import runpy
import subprocess
import sys
import tempfile

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKER = os.path.join(
    HERE, "check_triple_root_3_2_1_simple_zero_shared_g10_filter.py"
)

with contextlib.redirect_stdout(io.StringIO()):
    D = runpy.run_path(CHECKER)

u, t, s = D["u"], D["t"], D["s"]
c, h, q = D["c"], D["h"], D["q"]
b = D["b"]
C0, C1, C2, d0 = D["C0"], D["C1"], D["C2"], D["d0"]
A_global, C, E = D["A_global"], D["C"], D["E"]
Q9, Q10 = D["Q9"], D["Q10"]
content9, factor9 = D["content9"], D["factor9"]
content10, factor10 = D["content10"], D["factor10"]
K5, H5_poly = D["K5"], D["H5_poly"]

# --- 1. Cross-engine gcd confirmation (SageMath) -----------------------
sage_script = f"""
R.<C1,b,c,h,q> = QQ[]
Q9 = R({str(Q9.as_expr())!r})
Q10 = R({str(Q10.as_expr())!r})
H5 = R({str(H5_poly.as_expr())!r})
print('degs', Q9.total_degree(), Q10.total_degree(), H5.total_degree())
print('nterms', len(Q9.monomials()), len(Q10.monomials()), len(H5.monomials()))
print('gcd(Q9,Q10) degree', gcd(Q9,Q10).total_degree())
print('gcd(Q9,H5) degree', gcd(Q9,H5).total_degree())
print('gcd(Q10,H5) degree', gcd(Q10,H5).total_degree())
"""
sage_available = subprocess.run(
    ["which", "sage"], capture_output=True
).returncode == 0
if sage_available:
    with tempfile.NamedTemporaryFile(
        "w", suffix=".sage", delete=False
    ) as fh:
        fh.write(sage_script)
        sage_path = fh.name
    result = subprocess.run(
        ["sage", sage_path], capture_output=True, text=True, timeout=120
    )
    print("=== Sage cross-engine gcd check ===")
    print(result.stdout)
    os.unlink(sage_path)
else:
    print("Sage not found on PATH; skipping cross-engine gcd step"
          " (see review file for the recorded result).")

# --- 2. Independent branch reconstruction ------------------------------
C0_forced = -b**2 / (4*h*q)
d0_forced = sp.factor(
    -C1*b/(2*h**2*q) + b*c + b**3/(8*h**4*q**2) - b**3/(8*h**3*q**3)
)


def build_psi(C2_val, params):
    subs = dict(params)
    subs[C0] = C0_forced.subs(params)
    subs[d0] = d0_forced.subs(params)
    subs[C2] = C2_val
    psi = (
        A_global.subs(u, c + t) + s*(b*h*t + b*t**2)
        + s**2*C + s**3*(d0 - b*(c + t)) + s**4*E
    )
    return sp.expand(psi.subs(subs))


def solve_branch_and_g(psi_expr, order):
    Fexpr = sp.diff(psi_expr, t)
    branch_val = sp.Integer(0)
    gsyms = sp.symbols("g1:%d" % (order + 1))
    for n in range(1, order + 1):
        trial = branch_val + gsyms[n - 1]*s**n
        Fsub = sp.expand(Fexpr.subs(t, trial))
        poly_s = sp.Poly(Fsub, s)
        coeff_n = (
            poly_s.coeff_monomial(s**n) if poly_s.degree() >= n
            else sp.Integer(0)
        )
        sol = sp.solve(sp.Eq(coeff_n, 0), gsyms[n - 1])
        assert len(sol) == 1
        branch_val = branch_val + sol[0]*s**n
    Gexpr = sp.expand(4*psi_expr - s*sp.diff(psi_expr, s))
    Gsub = sp.expand(Gexpr.subs(t, branch_val))
    poly_sG = sp.Poly(Gsub, s)
    return {
        n: (
            poly_sG.coeff_monomial(s**n) if poly_sG.degree() >= n
            else sp.Integer(0)
        )
        for n in range(1, order + 1)
    }


random.seed(20260919)
n_ok = 0
n_trials = 3
print("=== Independent branch reconstruction ===")
for trial_idx in range(n_trials):
    while True:
        C1v = sp.Rational(random.randint(-6, 6), random.randint(1, 3))
        bv = sp.Rational(random.randint(1, 6), random.randint(1, 3))
        cv = sp.Rational(random.randint(-4, 4), 1)
        hv = sp.Rational(random.randint(1, 4), 1)
        qv = sp.Rational(random.randint(1, 4), 1)
        H5v = (-4*C1v*hv**2*qv**2 + 4*hv**5*qv**3 - 3*bv**2*hv + 5*bv**2*qv)
        if hv != 0 and qv != 0 and (hv+qv) != 0 and bv != 0 and H5v != 0:
            break
    params = {C1: C1v, b: bv, c: cv, h: hv, q: qv}

    C2sym = sp.Symbol("C2sym")
    psi5 = build_psi(C2sym, params)
    g5map = solve_branch_and_g(psi5, 5)
    C2_sol = sp.solve(sp.Eq(g5map[5], 0), C2sym)
    assert len(C2_sol) == 1
    C2v = C2_sol[0]

    psi = build_psi(C2v, params)
    gmap = solve_branch_and_g(psi, 10)
    g9_indep, g10_indep = gmap[9], gmap[10]

    K5v = K5.subs(params)
    Q9v = Q9.as_expr().subs(params)
    Q10v = Q10.as_expr().subs(params)
    mono9 = params[b]**factor9[1] * params[h]**factor9[3] * params[q]**factor9[4]
    mono10 = params[b]**factor10[1] * params[h]**factor10[3] * params[q]**factor10[4]
    den9 = 32768*hv**22*qv**15
    den10 = 65536*hv**25*qv**17
    pred9 = content9 * mono9 * Q9v / (K5v**3 * den9)
    pred10 = content10 * mono10 * Q10v / (K5v**4 * den10)

    ok9 = sp.simplify(pred9 - g9_indep) == 0
    ok10 = sp.simplify(pred10 - g10_indep) == 0
    print("trial", trial_idx, "H5=", H5v, "g9 match:", ok9, "g10 match:", ok10)
    if ok9 and ok10:
        n_ok += 1

print("MATCHES:", n_ok, "/", n_trials)
if n_ok != n_trials:
    sys.exit(1)
