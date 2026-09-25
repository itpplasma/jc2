#!/usr/bin/env python3
"""Full Taylor-row check for the m=6 correction and m>=7 cut."""

import sympy as sp

x = sp.symbols("x")


def E(A, G, p, w, n):
    """Build the complete E_n left side from every i+j=n pair."""
    return sp.expand(sum(
        (w - j) * sp.diff(A[i], x) * G[j]
        - (p - i) * A[i] * sp.diff(G[j], x)
        for i in range(n + 1)
        for j in (n - i,)
        if i < len(A) and j < len(G)
    ))


def coefficient(expr, degree):
    return sp.Poly(sp.expand(expr), x).coeff_monomial(x**degree)


alpha, beta, gamma, c1, kappa = sp.symbols(
    "alpha beta gamma c1 kappa", nonzero=True
)
c24, c25, c11, a30, a31 = sp.symbols("c24 c25 c11 a30 a31")
g4, g20, g21, g30, g31 = sp.symbols("g4 g20 g21 g30 g31")

for m in (6, 7, 8, 12):
    p, w = 4*m, 2*m+2
    g3 = gamma*(m+1)*c1/(2*m*alpha)
    A = [
        alpha*x**(2*m),
        c1*x**(m+2)+c11*x**(m+3),
        c24*x**4+c25*x**5,
        a30+a31*x,
    ]
    G = [
        gamma*x**(m+1),
        g3*x**3+g4*x**4,
        g20+g21*x,
        g30+g31*x,
    ]
    B0 = beta*x**(3*m)
    A0 = alpha*x**(2*m)
    B1 = sp.Rational(3, 2)*(B0/A0) * A[1]
    B2 = (sp.Rational(3, 2)*(B0/A0) * A[2]
          + sp.Rational(3, 8)*(B0/A0**2) * A[1]**2)

    # Complete E2 extraction: no omitted coefficient-array terms can enter.
    e2 = coefficient(E(A, G, p, w, 2)-2*kappa*B1, m+4)
    expected_e2 = (2*m-5)*(-2*(m+1)*gamma*c24+(m-1)*c1*g3)
    assert sp.factor(e2-expected_e2) == 0

    # Complete E3 extraction includes (i,j)=(3,0), (1,2), and (0,3).
    # The generic A3, G2, and G3 Taylor coefficients catch omitted terms.
    e3 = coefficient(E(A, G, p, w, 3)-2*kappa*B2, 6)
    expected_e3 = 2*(5-2*m)*c24*g3
    if m == 6:
        expected_e3 -= 147*gamma*a30
    assert sp.factor(e3-expected_e3) == 0
    assert sp.factor(coefficient(B2, 6)) == 0

    c24_solution = (m-1)*c1**2/(4*m*alpha)
    assert sp.factor(expected_e2.subs(c24, c24_solution)) == 0
    if m == 6:
        a30_solution = sp.solve(
            sp.Eq(expected_e3.subs(c24, c24_solution), 0), a30
        )
        assert a30_solution == [-35*c1**3/(3024*alpha**2)]
        assert sp.factor(expected_e3.subs(
            {c24: c24_solution, a30: a30_solution[0]}
        )) == 0
    else:
        residual = sp.factor(expected_e3.subs(c24, c24_solution))
        closed = ((5-2*m)*(m**2-1)*gamma*c1**3
                  /(4*m**2*alpha**2))
        assert sp.factor(residual-closed) == 0
        assert sp.factor(closed) != 0  # m is an explicit integer >= 7.

print("PASS: full E3 retains the m=6 A3*G0' term; m=6 solves for A3(a), "
      "and m=7,8,12 have the nonzero coefficient required by the cut.")
