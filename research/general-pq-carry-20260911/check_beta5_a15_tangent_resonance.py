#!/usr/bin/env python3
"""Exact replay of the beta5 a=15 pre-scalar tangent resonance."""

import sympy as sp

x, w, lam, gamma = sp.symbols("x w lam gamma")


def reduce_gamma(expr):
    """Reduce all gamma powers modulo the exact relation gamma^3=36."""
    relation = sp.Poly(gamma**3 - 36, gamma)
    return sp.rem(sp.Poly(sp.expand(expr), gamma), relation).as_expr()


H = sp.Function("H")(x, w)
N = sp.Function("N")(x, w)
R = sp.Function("R")(x, w)
Q = N**2 / H


def b_nq(Nv, Qv):
    return ((x * sp.diff(Nv, x) - 3 * Nv) * sp.diff(Qv, w)
            - sp.diff(Nv, w) * (x * sp.diff(Qv, x) - 2 * Qv))


def b_hr(Hv, Rv):
    return ((x * sp.diff(Hv, x) - 4 * Hv) * sp.diff(Rv, w)
            - sp.diff(Hv, w) * (x * sp.diff(Rv, x) - Rv))


# Exact transport identity on the determinant-zero pre-scalar locus N^2=HQ.
B = sp.simplify(b_nq(N, Q) - 2 * b_hr(H, R))
Z = sp.simplify(N * Q - 6 * H * R)
transport = ((x * sp.diff(H, x) - 4 * H) * sp.diff(Z, w)
             - sp.diff(H, w) * x * sp.diff(Z, x)
             + 5 * sp.diff(H, w) * Z)
assert sp.simplify(3 * H * B - transport) == 0

# The indicial powers at first relative order m=1,2,3,4.
assert [sp.Rational(5 - m, 4) for m in range(1, 5)] == [
    1,
    sp.Rational(3, 4),
    sp.Rational(1, 2),
    sp.Rational(1, 4),
]

# x*H is an exact kernel direction of the transport operator.
kernel = ((x * sp.diff(H, x) - 4 * H) * sp.diff(x * H, w)
          - sp.diff(H, w) * x * sp.diff(x * H, x)
          + 5 * sp.diff(H, w) * x * H)
assert sp.simplify(kernel) == 0

# Exact tangent survivor for arbitrary D(x,w),T(x,w), with gamma^3=36.
D = sp.Function("D")(x, w)
T = sp.Function("T")(x, w)
Hs = D * T**3
Ns = gamma**2 * D * T**2 / 6
Qs = gamma * D * T
Rs = D - lam * x / 6

square = reduce_gamma(sp.expand(Ns**2 - Hs * Qs))
assert sp.factor(square) == 0

Zs = reduce_gamma(sp.expand(Ns * Qs - 6 * Hs * Rs))
assert sp.factor(Zs - lam * x * Hs) == 0

Bs = reduce_gamma(sp.expand(b_nq(Ns, Qs) - 2 * b_hr(Hs, Rs)))
assert sp.factor(Bs) == 0

print("beta5 a=15 tangent resonance: exact replay passed")
