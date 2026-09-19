#!/usr/bin/env python3
"""Exact bounded checker for R30 note 10.

It verifies the newest-band pivots on the literal [3,2,1] smooth double-root
branch and the finite quadratic Hermite compatibility relation.  It does not
claim a two-root obstruction or a general contact-capacity theorem.
"""
from __future__ import annotations

import contextlib
import io
import runpy

import sympy as sp


HERE = __file__.rsplit("/", 1)[0]
BASE = HERE + "/../r29-local-repeated-root-polar/check_triple_root_3_2_1_double_root_partial.py"
with contextlib.redirect_stdout(io.StringIO()):
    D = runpy.run_path(BASE)

u, t, s = D["u"], D["t"], D["s"]
c, h, q = D["c"], D["h"], D["q"]
m, b = D["m"], D["b"]
C0, C1, C2, d0 = D["C0"], D["C1"], D["C2"], D["d0"]
A_global, C, E = D["A_global"], D["C"], D["E"]
coefficient_lists = D["coefficient_lists"]
total_coefficient = D["total_coefficient"]
smooth_branch = D["smooth_branch"]

# The fixed packet-13 [3,2,1] simple-zero smooth branch at c.
base_B = m * t + b * t**2
base_D = d0 - b * (c + t)
g = smooth_branch(base_B, base_D, 5)
assert sp.factor(sp.diff(g[2], C0) - 2) == 0
assert sp.factor(sp.diff(g[3], d0) - 1) == 0
assert sp.diff(g[4], C0) == 0
assert sp.diff(g[4], d0) == 0


def branch_with_extra(order: int, band: sp.Expr, max_order: int):
    psi = sp.expand(
        A_global.subs(u, c + t)
        + s * base_B
        + s**2 * C
        + s**3 * base_D
        + s**4 * E
        + s**order * band
    )
    F = sp.diff(psi, t)
    G = sp.expand(4 * psi - s * sp.diff(psi, s))
    f_coeffs = coefficient_lists(F)
    g_coeffs = coefficient_lists(G)
    f_t = sp.factor(f_coeffs[0].coeff_monomial(t))
    assert sp.factor(f_t + 2 * h**3 * q) == 0
    branch = [sp.S.Zero]
    for n in range(1, max_order + 1):
        branch.append(
            sp.cancel(-total_coefficient(f_coeffs, branch, n) / f_t)
        )
    return {
        n: sp.cancel(total_coefficient(g_coeffs, branch, n))
        for n in range(1, max_order + 1)
    }


# Test the nonresonant/resonant shifts with polynomial bands, not just
# constants.  Only the newest value at t=0 may affect the newest coefficient.
r20, r21, r22 = sp.symbols("r20 r21 r22")
g2_extra = branch_with_extra(2, r20 + r21 * t + r22 * t**2, 2)
assert sp.factor(g2_extra[2] - g[2] - 2 * r20) == 0

r30, r31 = sp.symbols("r30 r31")
g3_extra = branch_with_extra(3, r30 + r31 * t, 3)
assert sp.factor(g3_extra[3] - g[3] - r30) == 0

r40, r41 = sp.symbols("r40 r41")
g4_extra = branch_with_extra(4, r40 + r41 * t, 4)
assert sp.factor(g4_extra[4] - g[4]) == 0

r50, r51, r52 = sp.symbols("r50 r51 r52")
g5_extra = branch_with_extra(5, r50 + r51 * t + r52 * t**2, 5)
assert sp.factor(g5_extra[5] - g[5] + r50) == 0

# Explicit quadratic Hermite evaluation matrix at a and c=a+h.
aa, hh = sp.symbols("aa hh", nonzero=True)
cc = aa + hh
hermite_matrix = sp.Matrix(
    [
        [1, aa, aa**2],
        [1, cc, cc**2],
        [0, 1, 2 * aa],
        [0, 1, 2 * cc],
    ]
)
left_product = sp.Matrix([2 / hh, -2 / hh, 1, 1]).T * hermite_matrix
assert left_product.applyfunc(sp.factor) == sp.zeros(1, 3)

beta0, beta1, beta2 = sp.symbols("beta0 beta1 beta2")
B_global = beta0 + beta1 * u + beta2 * u**2
B_a = B_global.subs(u, aa)
B_c = B_global.subs(u, cc)
Bpa = sp.diff(B_global, u).subs(u, aa)
Bpc = sp.diff(B_global, u).subs(u, cc)
assert sp.factor(2 * (B_a - B_c) + hh * (Bpa + Bpc)) == 0

# Position-honest q=3 band identity, including the shared allocation.
B_local = m * t + b * t**2
B_at_a = sp.factor(B_local.subs(t, -h))
B_at_c = sp.factor(B_local.subs(t, 0))
Bp_at_a = sp.factor(sp.diff(B_local, t).subs(t, -h))
Bp_at_c = sp.factor(sp.diff(B_local, t).subs(t, 0))
assert sp.factor(B_at_a - h * (b * h - m)) == 0
assert B_at_c == 0
assert sp.factor(2 * (B_at_a - B_at_c) + h * (Bp_at_a + Bp_at_c)) == 0
assert sp.factor(Bp_at_a.subs(m, b * h) + b * h) == 0
assert sp.factor(Bp_at_c.subs(m, b * h) - b * h) == 0

print("PASS R30 smooth contact staircase/Hermite compatibility checkpoint")
print("newest-band shifts: n=2 -> +2R(c), n=3 -> +R(c), n=4 -> 0, n=5 -> -R(c)")
print("quadratic Hermite relation: 2(B(a)-B(c))+h(B'(a)+B'(c))=0")
print("q3 position-honest shared data satisfy the relation identically")
print("scope: smooth double-root branch and degree-two band only")
