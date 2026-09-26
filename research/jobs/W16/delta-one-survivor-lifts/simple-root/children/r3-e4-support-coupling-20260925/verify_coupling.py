#!/usr/bin/env python3
"""Exact coefficient oracle for the simple-root R3/E4 continuation."""

import sympy as sp

x = sp.symbols("x")


def E(A, G, p, w, n):
    return sp.expand(sum(
        (w - j) * sp.diff(A[i], x) * G[j]
        - (p - i) * A[i] * sp.diff(G[j], x)
        for i in range(n + 1)
        for j in (n - i,)
        if i < len(A) and j < len(G)
    ))


def B_rows(A, B0):
    return [
        B0,
        sp.Rational(3, 2) * (B0 / A[0]) * A[1],
        sp.Rational(3, 2) * (B0 / A[0]) * A[2]
        + sp.Rational(3, 8) * (B0 / A[0] ** 2) * A[1] ** 2,
        sp.Rational(3, 2) * (B0 / A[0]) * A[3]
        + sp.Rational(3, 4) * (B0 / A[0] ** 2) * A[1] * A[2]
        - sp.Rational(1, 16) * (B0 / A[0] ** 3) * A[1] ** 3,
    ]


def coefficient(expr, degree):
    return sp.Poly(sp.expand(expr), x).coeff_monomial(x**degree)


alpha, beta, gamma, c1, kappa = sp.symbols(
    "alpha beta gamma c1 kappa", nonzero=True
)
c2, g20, a30 = sp.symbols("c2 g20 a30")
g2 = 2 * gamma * c1 / (3 * alpha)
A = [alpha * x**6, c1 * x**4, c2 * x**2, a30, 0]
G = [gamma * x**4, g2 * x**2, g20, 0, 0]
B = B_rows(A, beta * x**9)
eqs = [
    coefficient(E(A, G, 12, 8, 2) - 2 * kappa * B[1], 5),
    coefficient(E(A, G, 12, 8, 3) - 2 * kappa * B[2], 3),
    coefficient(E(A, G, 12, 8, 4) - 2 * kappa * B[3], 1),
]
expected = [
    36 * alpha * g20 + 4 * gamma * c1**2 / alpha - 24 * gamma * c2,
    24 * c1 * g20 - 4 * gamma * c1 * c2 / alpha - 36 * gamma * a30,
    12 * c2 * g20 - 12 * gamma * c1 * a30 / alpha,
]
assert all(sp.factor(e - q) == 0 for e, q in zip(eqs, expected))
solutions = sp.solve(eqs, [c2, g20, a30], dict=True)
assert solutions == [{
    c2: c1**2 / (3 * alpha),
    g20: gamma * c1**2 / (9 * alpha**2),
    a30: c1**3 / (27 * alpha**2),
}]
solution = solutions[0]
assert sp.factor(coefficient(B[3], 3).subs(solution)
                 - 35 * beta * c1**3 / (144 * alpha**3)) == 0

# For m=3, the support-order E4 coefficient has the asserted A4(a) multiplier.
a40, a41 = sp.symbols("a40 a41")
A_with_A4 = A[:4] + [a40 + a41 * x]
own_A4 = E(A_with_A4, G, 12, 8, 4) - E(A, G, 12, 8, 4)
assert sp.factor(coefficient(own_A4, 3) + 32 * gamma * a40) == 0

# The m=3, v>=5 branch forces A2's quadratic coefficient and G2(a) to zero.
g3 = sp.symbols("g3", nonzero=True)
A_hi = [alpha * x**6, c1 * x**5, c2 * x**2, a30, 0]
G_hi = [gamma * x**4, g3 * x**3, g20, 0, 0]
B_hi = B_rows(A_hi, beta * x**9)
eq2 = coefficient(E(A_hi, G_hi, 12, 8, 2) - 2 * kappa * B_hi[1], 5)
eq4 = coefficient(E(A_hi, G_hi, 12, 8, 4) - 2 * kappa * B_hi[3], 1)
assert sp.factor(eq2 - (36 * alpha * g20 - 24 * gamma * c2)) == 0
assert sp.factor(eq4 - 12 * c2 * g20) == 0
assert sp.solve([eq2, eq4], [c2, g20], dict=True) == [{c2: 0, g20: 0}]

# The m=4 exceptional A2 cubic coefficient couples to G2(a) and vanishes.
c3 = sp.symbols("c3")
g3_4 = 5 * gamma * c1 / (8 * alpha)
A4case = [alpha * x**8, c1 * x**6, c2 * x**2 + c3 * x**3, 0, 0]
G4case = [gamma * x**5, g3_4 * x**3, g20, 0, 0]
B4case = B_rows(A4case, beta * x**12)
r2_6 = coefficient(E(A4case, G4case, 16, 10, 2)
                    - 2 * kappa * B4case[1], 6)
r2_7 = coefficient(E(A4case, G4case, 16, 10, 2)
                    - 2 * kappa * B4case[1], 7)
r4_2 = coefficient(E(A4case, G4case, 16, 10, 4)
                    - 2 * kappa * B4case[3], 2)
assert sp.factor(r2_6 + 50 * gamma * c2) == 0
assert sp.factor(r2_7 - 64 * alpha * g20 + 40 * gamma * c3) == 0
assert sp.factor(r4_2 - 24 * c3 * g20) == 0
assert sp.solve([r2_6, r2_7, r4_2], [c2, c3, g20], dict=True) == [
    {c2: 0, c3: 0, g20: 0}
]

# Exact generic factors for m>=5 and for the m>=6 v=m+2 contradiction.
for m in (5, 6, 8, 12):
    p, w = 4 * m, 2 * m + 2
    c23 = sp.symbols(f"c23_{m}")
    Atest = [alpha * x**(2*m), c1 * x**(m+2), c23 * x**3, 0, 0]
    Gtest = [gamma * x**(m+1),
             gamma * (m+1) * c1 / (2*m*alpha) * x**3, 0, 0, 0]
    Bt = B_rows(Atest, beta * x**(3*m))
    got = coefficient(E(Atest, Gtest, p, w, 2) - 2*kappa*Bt[1], m+3)
    assert sp.factor(got + 4*(m-2)*(m+1)*gamma*c23) == 0

for m in (6, 7, 9, 12):
    p, w = 4 * m, 2 * m + 2
    c24 = sp.symbols(f"c24_{m}")
    g3m = gamma * (m+1) * c1 / (2*m*alpha)
    Atest = [alpha * x**(2*m), c1*x**(m+2), c24*x**4, 0, 0]
    Gtest = [gamma*x**(m+1), g3m*x**3, 0, 0, 0]
    Bt = B_rows(Atest, beta*x**(3*m))
    e2 = coefficient(E(Atest, Gtest, p, w, 2)-2*kappa*Bt[1], m+4)
    e3 = coefficient(E(Atest, Gtest, p, w, 3)-2*kappa*Bt[2], 6)
    expected_e2 = (2*m-5) * (-2*(m+1)*gamma*c24
                              + (m-1)*c1*g3m)
    expected_e3 = 2*(5-2*m)*c24*g3m
    assert sp.factor(e2 - expected_e2) == 0
    assert sp.factor(e3 - expected_e3) == 0

# The support coefficient gamma multiplies A4(a) invertibly at x^m.
for m in range(3, 13):
    p, w = 4*m, 2*m+2
    a4 = sp.symbols(f"a4_{m}")
    Atest = [0, 0, 0, 0, a4]
    Gtest = [gamma*x**(m+1), 0, 0, 0, 0]
    own = E(Atest, Gtest, p, w, 4)
    assert sp.factor(coefficient(own, m)
                     + (p-4)*(m+1)*gamma*a4) == 0

print("PASS: exact R3/E2/E3/E4 Taylor coefficients, m=3 compatible branch, "
      "m>=6 valuation cut, and support-row A4 multiplier.")
