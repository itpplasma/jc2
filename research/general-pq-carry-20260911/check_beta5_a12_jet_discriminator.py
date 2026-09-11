#!/usr/bin/env python3
"""Exact replay of the beta5 a=12 pre-remainder jet discriminator."""

from fractions import Fraction
import sympy as sp

M, S, V, H, ell, y = sp.symbols("M S V H ell y")
A = 2 * (4 - ell) * M - 4 * V
B = (ell - 4) * M + 4 * S
E = -8 * H

strict_i = sp.factor((B + E / 3).subs(H, M + S))
strict_ii = sp.factor((2 * A + B).subs(V, S - M))
strict_iii = sp.factor((A - E / 6).subs(H, 2 * M + V))
triple = sp.factor((A * y + B + E * (2 - y) / 6).subs({V: S - M, H: M + S}))

assert sp.simplify(strict_i - (4 * S - (20 - 3 * ell) * M) / 3) == 0
assert sp.simplify(strict_ii - ((20 - 3 * ell) * M - 4 * S)) == 0
assert sp.simplify(strict_iii - ((32 - 6 * ell) * M - 8 * V) / 3) == 0
assert sp.simplify(triple + (2 * y - 1) * (3 * M * ell - 20 * M + 4 * S) / 3) == 0
assert triple.subs(y, sp.Rational(1, 2)) == 0

found = {1: [], 2: [], 3: []}
for ell_v in range(1, 4):
    for m_v in range(1, 7):
        s_v = Fraction((20 - 3 * ell_v) * m_v, 4)
        if s_v.denominator == 1 and 0 <= s_v <= 14:
            found[ell_v].append((m_v, "S", int(s_v)))
        v_v = Fraction((16 - 3 * ell_v) * m_v, 4)
        if v_v.denominator == 1 and 0 <= v_v <= 8:
            found[ell_v].append((m_v, "V", int(v_v)))

assert found == {
    1: [],
    2: [(2, "S", 7), (2, "V", 5), (4, "S", 14)],
    3: [(4, "S", 11), (4, "V", 7)],
}

for ell_v in range(1, 4):
    for m_v in range(1, 7):
        for w_v in range(3):
            assert 8 * w_v != 6 * (4 - ell_v) * m_v

# Exact nonlinear minimal triple-tie cascade.
x, t, b = sp.symbols("x t b")
H_poly = t**3 + sp.Rational(3, 2) * b * x * t**2 + sp.Rational(3, 4) * b**2 * x**2 * t + sp.Rational(1, 8) * b**3 * x**3
N_poly = x**4 * (t**2 + b * x * t + sp.Rational(1, 4) * b**2 * x**2)
Q_poly = x**8 * (t + sp.Rational(1, 2) * b * x)
R_poly = x**12 / 6
square = sp.expand(N_poly**2 - H_poly * Q_poly - R_poly)
for k in range(4):
    assert sp.expand(square).coeff(x, 8 + k) == 0
assert sp.expand(square).coeff(x, 12) == -sp.Rational(1, 6)

def bracket_term(i, j, f, g, left_shift, right_shift):
    return ((i - left_shift) * f * sp.diff(g, t)
            + (right_shift - j) * sp.diff(f, t) * g)

hs = [sp.expand(H_poly).coeff(x, i) for i in range(4)]
ns = [sp.expand(N_poly).coeff(x, 4 + i) for i in range(3)]
qs = [sp.expand(Q_poly).coeff(x, 8 + i) for i in range(2)]
for k in range(8):
    row = 0
    for i in range(3):
        j = k - i
        if 0 <= j < 2:
            row += bracket_term(4 + i, 8 + j, ns[i], qs[j], 8, 12)
    for i in range(4):
        j = k - i
        if j == 0:
            row -= 2 * bracket_term(i, 12, hs[i], sp.Rational(1, 6), 4, 16)
    assert sp.expand(row) == 0

# Exact all-orders square lift and its nonzero bracket normal component.
gamma, r_unit, b_unit = sp.symbols("gamma r_unit b_unit", nonzero=True)
H_lift = r_unit * (t**3 + b_unit * x * t**2 + b_unit**2 * x**2 * t + b_unit**3 * x**3)
N_lift = x**4 * gamma**2 * r_unit * t**2 / 6
Q_lift = x**8 * gamma * r_unit * (t - b_unit * x)
R_lift = x**12 * r_unit
square_lift = sp.expand(N_lift**2 - H_lift * Q_lift - R_lift)
square_lift = square_lift.subs(gamma**4, 36 * gamma).subs(gamma * b_unit**4 * r_unit, 1)
assert sp.expand(square_lift) == 0

hl = [sp.expand(H_lift).coeff(x, i) for i in range(4)]
nl = [gamma**2 * r_unit * t**2 / 6]
ql = [gamma * r_unit * t, -gamma * r_unit * b_unit]
expected = [0, -52 * b_unit * r_unit**2 * t, -8 * b_unit**2 * r_unit**2, 0]
for k in range(4):
    row = 0
    if k < 2:
        row += bracket_term(4, 8 + k, nl[0], ql[k], 8, 12)
    row -= 2 * bracket_term(k, 12, hl[k], r_unit, 4, 16)
    row = sp.expand(row).subs(gamma**3, 36)
    assert sp.simplify(row - expected[k]) == 0

print("beta5 a=12 jet discriminator: exact replay passed")
