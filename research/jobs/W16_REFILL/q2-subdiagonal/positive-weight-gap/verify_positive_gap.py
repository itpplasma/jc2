#!/usr/bin/env python3
"""Direct Laurent-chart check of the q=2 positive-weight row repair."""
import sympy as sp

X, Y, w, c = sp.symbols("X Y w c")


def canonical_top(D, a):
    """Complete X^a Y^D in its weight block by the minimal-row member."""
    nu = 2 * a - D
    if nu <= 0:
        return X**a * Y**D
    eps = D % 2
    M = (nu + 1) // 2
    N = (D - eps) // 2 - M
    assert N >= 0
    z = sp.symbols("z")
    C = sp.expand(z**eps * (z**2 - 1) ** M * (z**2) ** N)
    out = 0
    for (j,), coeff in sp.Poly(C, z).terms():
        assert (nu + j) % 2 == 0
        xdegree = (nu + j) // 2
        assert xdegree >= 0
        out += coeff * X**xdegree * Y**j
    return sp.expand(out)


def direct_chart_member(F):
    pullback = sp.expand(F.subs({X: w**2, Y: (c - w**2) / w**3}))
    # Clear only the finite Laurent pole; membership in C[w^-1,c] means
    # no exponent of w exceeds the clearing exponent.
    K = 3 * sp.Poly(F, Y).degree()
    poly = sp.Poly(sp.expand(pullback * w**K), w, c)
    return max((monom[0] for monom, _ in poly.terms()), default=-10**9) <= K


def check(d, R, h, k, kappa):
    assert d // 2 < R < d and sp.gcd(d, R) >= 3
    assert sp.gcd(h, k) == 1 and h >= 2 and k >= 2
    P0 = canonical_top(d * h, h * R)
    Q0 = canonical_top(d * k, k * R)
    assert sp.Poly(P0, Y).degree() == d * h
    assert sp.Poly(Q0, Y).degree() == d * k
    assert sp.Poly(P0, Y).coeff_monomial(Y ** (d * h)) == X ** (h * R)
    assert sp.Poly(Q0, Y).coeff_monomial(Y ** (d * k)) == X ** (k * R)
    assert sp.Poly(P0, Y).coeff_monomial(1) == 0
    assert sp.Poly(P0, Y).coeff_monomial(Y) == 0
    assert sp.Poly(Q0, Y).coeff_monomial(1) == 0
    assert sp.Poly(Q0, Y).coeff_monomial(Y) == 0
    B = X**2 * Y**2 - X
    P, Q = sp.expand(P0 - kappa * B), sp.expand(Q0 + Y)
    assert direct_chart_member(P) and direct_chart_member(Q)
    assert sp.Poly(P, Y).coeff_monomial(Y ** (d * h)) == X ** (h * R)
    assert sp.Poly(Q, Y).coeff_monomial(Y ** (d * k)) == X ** (k * R)
    J = sp.expand(sp.diff(P, X) * sp.diff(Q, Y) - sp.diff(P, Y) * sp.diff(Q, X))
    assert sp.simplify(sp.Poly(J, Y).coeff_monomial(1) - kappa) == 0
    return sp.Poly(P, Y).degree(), sp.Poly(Q, Y).degree()


if __name__ == "__main__":
    # gcd(9,6)=3; both parity cases occur, with coprime h,k.
    print("PASS", check(9, 6, 2, 3, sp.Integer(5)))
