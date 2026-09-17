#!/usr/bin/env python3
"""Exact regressions for R12-09 note 08.

These finite symbolic checks test Keller-frame identities and hostile connection
controls. They do not prove Gauss--Manin regularity, finite generation, or JC2.
"""
from __future__ import annotations

import sympy as sp

x, y, t = sp.symbols("x y t")
assertions = 0


def check_pair(P, Q):
    global assertions
    kappa = sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))
    assert kappa.is_number and kappa != 0
    assertions += 1

    def dP(f):
        return sp.expand((sp.diff(Q, y) * sp.diff(f, x) - sp.diff(Q, x) * sp.diff(f, y)) / kappa)

    def dQ(f):
        return sp.expand((-sp.diff(P, y) * sp.diff(f, x) + sp.diff(P, x) * sp.diff(f, y)) / kappa)

    for got, want in [(dP(P), 1), (dP(Q), 0), (dQ(P), 0), (dQ(Q), 1)]:
        assert sp.expand(got - want) == 0
        assertions += 1

    for a in range(5):
        for b in range(5):
            f = x**a * y**b
            assert sp.expand(dP(dQ(f)) - dQ(dP(f))) == 0
            assertions += 1


check_pair(x, y)
check_pair(x + y**3, y)
U = x + y**2
check_pair(U, y + U**3)

# In the coordinate automorphism fixture P=x, Q=y+x^2, delta_Q=partial_y.
# Every monomial has a polynomial antiderivative, so the sampled quotient M_P is zero.
P, Q = x, y + x**2
kappa = sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x)
for a in range(7):
    for b in range(7):
        mon = x**a * y**b
        primitive = x**a * y ** (b + 1) / (b + 1)
        dQ_primitive = sp.expand((-sp.diff(P, y) * sp.diff(primitive, x) + sp.diff(P, x) * sp.diff(primitive, y)) / kappa)
        assert sp.expand(dQ_primitive - mon) == 0
        assertions += 1

# Hostile control: D+1 is bijective on every degree filtration of C[t],
# but corresponds to exp(-t) and is irregular at infinity.
for N in range(0, 25):
    # columns are images of 1,t,...,t^N in that basis
    M = sp.zeros(N + 1)
    for j in range(N + 1):
        M[j, j] += 1
        if j > 0:
            M[j - 1, j] += j
    assert M.det() == 1
    assertions += 1

# By contrast d/dt is surjective on polynomials but has constants in its kernel.
for N in range(0, 20):
    for j in range(N + 1):
        primitive = t ** (j + 1) / (j + 1)
        assert sp.expand(sp.diff(primitive, t) - t**j) == 0
        assertions += 1
assert sp.diff(sp.Integer(1), t) == 0
assertions += 1

print(f"PASS: {assertions} Brieskorn/Keller-frame assertions")
