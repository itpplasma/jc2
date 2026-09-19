#!/usr/bin/env python3
"""Exact g9 filter for the [3,2,1] simple-zero chart.

This extends the reviewed note-26 checker by one contact layer.  It keeps
H5!=0 and H5=0 separate and makes no closure claim.
"""
from __future__ import annotations

import contextlib
import io
import runpy

import sympy as sp


HERE = __file__.rsplit("/", 1)[0]
BASE = HERE + "/check_triple_root_3_2_1_simple_zero_g8_filter.py"
with contextlib.redirect_stdout(io.StringIO()):
    D = runpy.run_path(BASE)

u, t, s = D["u"], D["t"], D["s"]
c, h, q = D["c"], D["h"], D["q"]
m, b = D["m"], D["b"]
C0, C1, C2, d0 = D["C0"], D["C1"], D["C2"], D["d0"]
A_global, C, E = D["A_global"], D["C"], D["E"]
fast_branch = D["fast_branch"]
coefficient_lists = D["coefficient_lists"]
total_coefficient = D["total_coefficient"]
C0_forced, d0_forced = D["C0_forced"], D["d0_forced"]
K5, R5_0 = D["K5"], D["R5_0"]
C1_h5, J5 = D["C1_h5"], D["J5"]
exceptional = D["exceptional"]

g = fast_branch(m * t + b * t**2, d0 - b * (c + t), 9)

# Generic H5!=0: build the C2-degree-three cleared evaluation.
num9, den9 = sp.together(g[9].subs(d0, d0_forced)).as_numer_denom()
assert sp.factor(den9 - 32768 * h**31 * q**15) == 0
P9 = sp.Poly(
    sp.expand(num9), C2,
    domain=sp.QQ.frac_field(C1, b, c, h, q, m)
)
assert P9.degree() == 3
E9 = sp.expand(
    sum(
        coefficient
        * (-R5_0) ** monomial[0]
        * K5 ** (P9.degree() - monomial[0])
        for monomial, coefficient in P9.terms()
    )
)
variables = (C1, b, c, h, q, m)
content9, primitive9 = sp.Poly(E9, *variables, domain=sp.QQ).primitive()
assert content9 == 20480
Q9 = sp.Poly(
    sp.cancel(primitive9.as_expr() / (h**15 * q**9 * m)),
    *variables,
    domain=sp.QQ,
)
assert (Q9.total_degree(), len(Q9.terms())) == (75, 2535)
assert tuple(Q9.degree(v) for v in variables) == (7, 9, 9, 49, 23, 17)
assert Q9.content() == 1

shared9 = sp.Poly(
    sp.cancel(Q9.as_expr().subs(m, b * h) / (b**3 * h**17)),
    C1, b, c, h, q,
    domain=sp.QQ,
)
assert (shared9.total_degree(), len(shared9.terms())) == (56, 783)
assert tuple(shared9.degree(v) for v in (C1, b, c, h, q)) == (7, 14, 9, 34, 23)
assert shared9.content() == 1

# Exceptional H5=0: P9 remains cubic in C2, with an explicit leading pivot.
num9_h5, den9_h5 = sp.cancel(
    g[9].subs({C0: C0_forced, d0: d0_forced, C1: C1_h5})
).as_numer_denom()
assert sp.factor(den9_h5 - 2048 * h**31 * q**13) == 0
P9_h5 = sp.Poly(
    sp.expand(num9_h5), C2,
    domain=sp.QQ.frac_field(b, c, h, q, m)
)
assert P9_h5.degree() == 3
assert sp.factor(
    P9_h5.coeff_monomial(C2**3)
    + 1280 * h**15 * m**2 * q**7
    * (4 * b * h * q + 7 * h * m - 21 * m * q)
) == 0

P6_h5 = exceptional[6]
R69 = sp.resultant(P6_h5, P9_h5, C2)
R69_residual = sp.Poly(
    sp.cancel(R69 / (102400 * h**30 * q**14 * m**2)),
    b, c, h, q, m,
    domain=sp.QQ,
)
assert (R69_residual.total_degree(), len(R69_residual.terms())) == (102, 2073)
assert tuple(R69_residual.degree(v) for v in (b, c, h, q, m)) == (6, 12, 74, 28, 22)
assert R69_residual.content() == 1
assert sp.gcd(
    R69_residual,
    sp.Poly(J5, b, c, h, q, m, domain=sp.QQ),
).total_degree() == 0

R69_shared = sp.Poly(
    sp.cancel(R69_residual.as_expr().subs(m, b * h) / (b**2 * h**22)),
    b, c, h, q,
    domain=sp.QQ,
)
J5_shared = sp.Poly(
    sp.cancel(J5.subs(m, b * h) / (b * h**5)),
    b, c, h, q,
    domain=sp.QQ,
)
assert (R69_shared.total_degree(), len(R69_shared.terms())) == (78, 614)
assert tuple(R69_shared.degree(v) for v in (b, c, h, q)) == (20, 12, 54, 28)
assert R69_shared.content() == 1
assert sp.gcd(R69_shared, J5_shared).total_degree() == 0

print("PASS R29 [3,2,1] simple-zero g9 filter")
print("H5!=0: Q9 degree/terms", Q9.total_degree(), len(Q9.terms()))
print("shared m=b*h: Q9 residual", shared9.total_degree(), len(shared9.terms()))
print("H5=0: P9 degree", P9_h5.degree())
print("Res_C2(P6,P9) residual degree/terms", R69_residual.total_degree(), len(R69_residual.terms()))
print("scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1], contacts through g9")
