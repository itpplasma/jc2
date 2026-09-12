#!/usr/bin/env python3
"""Exact replay of the universal balanced Sigma-transport identity."""

import sympy as sp


x, w = sp.symbols("x w")
H = sp.Function("H")(x, w)
N = sp.Function("N")(x, w)
R = sp.Function("R")(x, w)
Sigma = sp.Function("Sigma")(x, w)
delta, rho = sp.symbols("delta rho")
k = 5 * delta - 3 * rho
Q = (N**2 - Sigma) / H


def bracket(P, Qv, left_shift, right_shift):
    return (
        (x * sp.diff(P, x) - left_shift * P) * sp.diff(Qv, w)
        - sp.diff(P, w) * (x * sp.diff(Qv, x) - right_shift * Qv)
    )


B = bracket(N, Q, 2 * delta - rho, 3 * delta - 2 * rho) - 2 * bracket(
    H, R, delta, 4 * delta - 3 * rho
)
Z = N * Q - 6 * H * R
L = (
    (x * sp.diff(H, x) - delta * H) * sp.diff(Z, w)
    - sp.diff(H, w) * x * sp.diff(Z, x)
    + k * sp.diff(H, w) * Z
)
K = (
    3 * x * H * sp.diff(N, w) * sp.diff(Sigma, x)
    - 3 * x * H * sp.diff(N, x) * sp.diff(Sigma, w)
    - x * N * sp.diff(H, w) * sp.diff(Sigma, x)
    + x * N * sp.diff(H, x) * sp.diff(Sigma, w)
    + 2 * x * Sigma * sp.diff(H, w) * sp.diff(N, x)
    - 2 * x * Sigma * sp.diff(H, x) * sp.diff(N, w)
    + k * H * N * sp.diff(Sigma, w)
    - 2 * k * H * Sigma * sp.diff(N, w)
) / H
assert sp.simplify(3 * H * B - L - K) == 0

# The apparent denominator cancels after the defining relation for Sigma is
# substituted.  This is the polynomial representative used by the scalar
# coincidence x-adic argument.
K_poly = (
    x * sp.diff(H, w) * sp.diff(N, x) * Q
    + x * sp.diff(H, w) * sp.diff(Q, x) * N
    - k * sp.diff(H, w) * N * Q
    - x * sp.diff(H, x) * sp.diff(N, w) * Q
    - x * sp.diff(H, x) * sp.diff(Q, w) * N
    - 3 * x * H * sp.diff(N, w) * sp.diff(Q, x)
    + 2 * k * H * sp.diff(N, w) * Q
    + 3 * x * H * sp.diff(N, x) * sp.diff(Q, w)
    - k * H * sp.diff(Q, w) * N
)
assert sp.simplify(K - K_poly) == 0


D = sp.Function("D")(w)
T = sp.Function("T")(w)
S = sp.Function("S")(w)
gamma = sp.symbols("gamma", nonzero=True)
kap = gamma**2 / 6
G = D * T**3
r = D * S**3
n = kap * D * T**2 * S
leading = (3 * rho - 2 * k) * r * sp.diff(n, w) + k * n * sp.diff(r, w)
leading -= rho * n * r * sp.diff(G, w) / G
expected = 5 * kap * (
    (rho - delta) * D * sp.diff(D, w) * T**2 * S**4
    + (3 * rho - 4 * delta) * D**2 * T * sp.diff(T, w) * S**4
    + delta * D**2 * T**2 * S**3 * sp.diff(S, w)
)
assert sp.simplify(leading - expected) == 0

special = sp.simplify(expected.subs(rho, 5 * delta / 4))
special_expected = (
    5 * gamma**2 * delta / 24
    * D * T * S**3
    * (
        sp.diff(D, w) * T * S
        - D * sp.diff(T, w) * S
        + 4 * D * T * sp.diff(S, w)
    )
)
assert sp.simplify(special - special_expected) == 0

U = sp.Function("U")(w)
assert sp.simplify(
    special_expected.subs({T: U**2, S: 1})
    - 5 * gamma**2 * delta / 24 * D * U**3
    * (sp.diff(D, w) * U - 2 * D * sp.diff(U, w))
) == 0

E = sp.diff(D, w) * T * S - D * sp.diff(T, w) * S + 4 * D * T * sp.diff(S, w)
assert sp.simplify(
    sp.diff(D * S**4 / T, w) - S**3 * E / T**2
) == 0

print("universal Sigma-transport identity: exact replay passed")
