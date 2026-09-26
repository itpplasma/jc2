#!/usr/bin/env python3
"""Exact SymPy checks for three profiles of the symbolic control family."""
import sympy as s

X, Y, z = s.symbols('X Y z')


def build_H(rho, d):
    H = 0
    for a in range(s.degree(rho, X) + 1):
        ra = s.expand(rho).coeff(X, a)
        if ra == 0:
            continue
        nu = 2*a-d
        if nu <= 0:
            H += ra*X**a*Y**d
        else:
            M = (nu+1)//2
            C = s.Poly(z**(d-2*M)*(z**2-1)**M, z)
            for (j,), coeff in C.terms():
                assert (nu+j) % 2 == 0
                H += ra*coeff*X**((nu+j)//2)*Y**j
    return s.expand(H)


def check_member(F):
    blocks = {}
    for (a, j), coeff in s.Poly(F, X, Y).terms():
        nu = 2*a-j
        blocks[nu] = blocks.get(nu, 0) + coeff*z**j
    for nu, C in blocks.items():
        if nu > 0:
            assert s.rem(C, (z+1)**((nu+1)//2), z) == 0, (nu, C)


def jac(F, G):
    return s.expand(s.diff(F, X)*s.diff(G, Y)-s.diff(F, Y)*s.diff(G, X))


profiles = [
    (6, 0, 2, 3, 1),
    (6, 3, 2, 3, X**3 + 2*X + 1),
]
for d, R, h, k, rho in profiles:
    rho = s.sympify(rho)
    H = build_H(rho, d)
    assert s.degree(H, Y) == d
    assert s.Poly(H, Y).coeff_monomial(Y**d) == rho
    check_member(H)
    B = X**2*Y**2-X
    P, Q = s.expand(H**h-B), s.expand(H**k+Y)
    check_member(P)
    check_member(Q)
    p, q = d*h, d*k
    assert s.expand(s.Poly(P, Y).coeff_monomial(Y**p) - rho**h) == 0
    assert s.expand(s.Poly(Q, Y).coeff_monomial(Y**q) - rho**k) == 0
    assert s.Poly(P, Y).coeff_monomial(Y**(p-1)) == 0
    assert s.Poly(Q, Y).coeff_monomial(Y**(q-1)) == 0
    J = jac(P, Q)
    assert s.Poly(J, Y).coeff_monomial(1) == 1
    print(f"PASS profile d={d}, R={R}: J0=1, A=B=0, exact membership")
    if (d, R) == (6, 3):
        print("  coefficient [Y^2]J =", s.factor(s.Poly(J, Y).coeff_monomial(Y**2)))
        assert s.Poly(J, Y).coeff_monomial(Y**2) != 0
