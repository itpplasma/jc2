#!/usr/bin/env python3
"""Exact replay of the beta5 a=18 non-scalar-bracket closure."""

import sympy as sp

w = sp.symbols("w")
gamma = sp.symbols("gamma", nonzero=True)
D = sp.Function("D")(w)
T = sp.Function("T")(w)
n1 = sp.Function("n1")(w)
q1 = sp.Function("q1")(w)
r1 = sp.Function("r1")(w)

G = D * T**3
n = gamma**2 * D * T**2 / 6
q = gamma * D * T
r = D

# First square row, using 1/gamma = gamma^2/36 when gamma^3=36.
h1 = gamma * T * n1 / 3 - gamma**2 * T**2 * q1 / 36


def b_nq(i, j, f, g):
    return (i - 8) * f * sp.diff(g, w) + (12 - j) * sp.diff(f, w) * g


def b_hr(i, j, f, g):
    return (i - 4) * f * sp.diff(g, w) + (16 - j) * sp.diff(f, w) * g


row1 = (
    b_nq(6, 13, n, q1)
    + b_nq(7, 12, n1, q)
    - 2 * b_hr(0, 19, G, r1)
    - 2 * b_hr(1, 18, h1, r)
)

# Reduce exactly modulo gamma^3-36.
num, den = sp.together(sp.expand(row1)).as_numer_denom()
rem = sp.rem(
    sp.Poly(num, gamma, domain="EX"),
    sp.Poly(gamma**3 - 36, gamma, domain="EX"),
).as_expr() / den
rem = sp.factor(rem)

expected = -(
    4 * gamma**2 * D * T**2 * sp.diff(q1, w)
    + 5 * gamma**2 * D * T * q1 * sp.diff(T, w)
    + 3 * gamma**2 * sp.diff(D, w) * T**2 * q1
    - 12 * gamma * D * T * sp.diff(n1, w)
    - 3 * gamma * D * sp.diff(T, w) * n1
    - 9 * gamma * sp.diff(D, w) * T * n1
    - 72 * D * T**3 * sp.diff(r1, w)
    - 162 * D * T**2 * sp.diff(T, w) * r1
    - 54 * sp.diff(D, w) * T**3 * r1
) / 9
assert sp.simplify(rem - expected) == 0

# Valuation discriminator. If S<M, the n1 group is uniquely lowest and has
# coefficient -3*gamma*(4S+M+3C), never zero. Degree bounds give C<=2,M<=6;
# V=W=0 minimize the competing q1/r1 group orders.
for C in range(3):
    for M in range(1, 7):
        for S in range(M):
            assert 4 * S + M + 3 * C > 0
            n_order = C + M + S - 1
            q_order = C + 2 * M - 1
            r_order = C + 3 * M - 1
            assert n_order < q_order
            assert n_order < r_order

# Divisibility propagation after T|n1.
Ts, Ds, gs = sp.symbols("T D gamma", nonzero=True)
N1, Q1, N2, Q2, R1, R2, H2, K = sp.symbols(
    "N1 Q1 N2 Q2 R1 R2 H2 K"
)
G0 = Ds * Ts**3
n0 = gs**2 * Ds * Ts**2 / 6
n1_alg = Ts * N1
h1_alg = Ts**2 * (gs * N1 / 3 - gs**2 * Q1 / 36)

square2_without_h2q = sp.expand(
    n1_alg**2 + 2 * n0 * N2 - G0 * Q2 - h1_alg * Q1
)
assert sp.rem(
    sp.Poly(square2_without_h2q, Ts), sp.Poly(Ts**2, Ts)
).as_expr() == 0

# Since q*h2=gamma*D*T*h2 equals the expression above, write D*h2=T*K.
F = sp.expand(
    -2 * n0 * Q2
    - n1_alg * Q1
    + 8 * G0 * R2
    + 6 * h1_alg * R1
    + 4 * Ts * K
)
assert sp.rem(sp.Poly(F, Ts), sp.Poly(Ts, Ts)).as_expr() == 0

print("beta5 a=18 closure: exact replay passed")
