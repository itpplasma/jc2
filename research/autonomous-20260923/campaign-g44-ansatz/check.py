#!/usr/bin/env python3
"""Exact QQ support and bracket checks for the scoped G44 ansatz control."""
import sympy as sp

U, V = sp.symbols("U V")
G = V * (V**2 * U - 1)
F = G**11
P = sp.expand(F**2)
Q0 = sp.expand(F**3)
Qrat = -sp.Rational(1, 44) / (V**2 * G**21)

def bracket(A, B):
    return sp.cancel(sp.diff(A, U) * sp.diff(B, V) - sp.diff(A, V) * sp.diff(B, U))

assert sp.expand(P - V**22 * (V**2 * U - 1)**22) == 0
assert sp.expand(bracket(P, Q0)) == 0
assert bracket(P, Qrat) == 1
assert bracket(G, -sp.Rational(1, 2) / V**2) == 1

poly = sp.Poly(P, U, V, domain=sp.QQ)
qpoly = sp.Poly(Q0, U, V, domain=sp.QQ)
coeffs = poly.as_dict()
assert poly.total_degree() == 88
assert qpoly.total_degree() == 132
assert coeffs[(22, 66)] == 1
assert qpoly.as_dict()[(33, 99)] == 1
assert coeffs.get((22, 65), 0) == 0
assert set(coeffs) == {(22 - L, 66 - 2 * L) for L in range(23)}

for L in range(23):
    a, b = 22 - L, 66 - 2 * L
    coefficient = coeffs[(a, b)]
    assert coefficient == sp.binomial(22, L) * (-1)**L
    assert a <= 22 and b <= 44 + a
    assert 44 - (b - a) == L

assert sp.denom(sp.together(Qrat)) != 1
print("PASS QQ: upper-face layers L=0..22 are nonzero; envelope/top/depressed term hold")
print("PASS QQ: [P,F^3]=0 and [P,Qrat]=1 with a nonpolynomial rational mate")
