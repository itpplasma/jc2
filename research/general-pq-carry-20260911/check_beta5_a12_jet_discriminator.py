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

print("beta5 a=12 jet discriminator: exact replay passed")
