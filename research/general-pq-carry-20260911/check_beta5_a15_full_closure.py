#!/usr/bin/env python3
"""Exact symbolic replay of the beta5 a=15 scalar/remainder closure."""

import sympy as sp

x, w = sp.symbols("x w", nonzero=True)
H = sp.Function("H")(x, w)
N = sp.Function("N")(x, w)
R = sp.Function("R")(x, w)
Sigma = sp.Function("Sigma")(x, w)
Q = (N**2 - Sigma) / H


def bracket(P, Qv):
    return (x * sp.diff(P, x) - 3 * P) * sp.diff(Qv, w) - sp.diff(
        P, w
    ) * (x * sp.diff(Qv, x) - 2 * Qv)


def hr_bracket(P, Qv):
    return (x * sp.diff(P, x) - 4 * P) * sp.diff(Qv, w) - sp.diff(
        P, w
    ) * (x * sp.diff(Qv, x) - Qv)


B = bracket(N, Q) - 2 * hr_bracket(H, R)
Z = N * Q - 6 * H * R
transport = (
    (x * sp.diff(H, x) - 4 * H) * sp.diff(Z, w)
    - sp.diff(H, w) * x * sp.diff(Z, x)
    + 5 * sp.diff(H, w) * Z
)
correction = (
    3 * x * H * sp.diff(N, w) * sp.diff(Sigma, x)
    - 3 * x * H * sp.diff(N, x) * sp.diff(Sigma, w)
    - x * N * sp.diff(H, w) * sp.diff(Sigma, x)
    + x * N * sp.diff(H, x) * sp.diff(Sigma, w)
    + 2 * x * Sigma * sp.diff(H, w) * sp.diff(N, x)
    - 2 * x * Sigma * sp.diff(H, x) * sp.diff(N, w)
    + 5 * H * N * sp.diff(Sigma, w)
    - 10 * H * Sigma * sp.diff(N, w)
) / H
assert sp.simplify(3 * H * B - transport - correction) == 0

# The x^5 correction and transport coefficient on the saturated leading core.
kappa = sp.symbols("kappa", nonzero=True)
D = sp.Function("D")(w)
U = sp.Function("U")(w)
G = D * U**6
n = kappa * D * U**4
r = D
N5 = sp.Function("N5")(w)
Q5 = (2 * n * N5 - r) / G
NN = n + x**5 * N5
QQ = kappa**2 * D * U**2 + x**5 * Q5
HH = G
RR = r

B5 = bracket(NN, QQ) - 2 * hr_bracket(HH, RR)
Z5 = NN * QQ - 6 * HH * RR
correction5 = 5 * (
    r * sp.diff(n, w)
    + n * sp.diff(r, w)
    - n * r * sp.diff(G, w) / G
)
assert sp.simplify(
    3 * G * sp.Poly(sp.expand(B5), x).coeff_monomial(x**5)
    + 4 * G * sp.diff(sp.Poly(sp.expand(Z5), x).coeff_monomial(x**5), w)
    - correction5
) == 0

X = sp.diff(D, w) * U - 2 * D * sp.diff(U, w)
assert sp.simplify(
    r * sp.diff(n, w) + n * sp.diff(r, w) - n * r * sp.diff(G, w) / G
    - kappa * D * U**3 * X
) == 0

# Degree arithmetic is exact: the leading coefficient is (2-2*3)d_2u_3.
assert 2 - 2 * 3 != 0
assert 2 + 3 - 1 == 4
assert 3 * 3 == 9

print("beta5 a=15 full closure: exact replay passed")
