#!/usr/bin/env python3
"""Exact checks for packet 08: terminal orbit residue / leakage bridge."""

import sympy as sp


def leakage_identity() -> None:
    # Algebra behind
    # (A1' A' - A1 A'')/(A')^3 = (h/g)'/A'
    # under A'=g*a and A1=a*h.
    g, a, h, gp, ap, hp = sp.symbols("g a h gp ap hp", nonzero=True)
    Apr = g * a
    Asec = gp * a + g * ap
    A1 = a * h
    A1pr = ap * h + a * hp

    lhs = sp.cancel((A1pr * Apr - A1 * Asec) / Apr**3)
    rhs = sp.cancel((g * hp - h * gp) / (g**3 * a))
    assert sp.simplify(lhs - rhs) == 0


def first_fibre_coefficient() -> None:
    # Direct first-order branch calculation on a concrete D0=0 jet.
    # A'=g*a, B'=g*b and A1=a*h, B1=b*h.
    w, t, w0 = sp.symbols("w t w0", nonzero=True)
    A = w**3
    B = w**5 + w**4
    Apr = sp.diff(A, w)
    Bpr = sp.diff(B, w)
    g = w**2
    a = sp.cancel(Apr / g)                 # 3
    b = sp.cancel(Bpr / g)                 # w*(5*w+4)
    h = 1 + w                              # leakage: g does not divide h
    A1 = sp.expand(a * h)
    B1 = sp.expand(b * h)
    assert sp.expand(A1 * Bpr - B1 * Apr) == 0

    # W(t)=w0+t*w1+... on P=A+t*A1=p.
    w1 = sp.cancel(-A1.subs(w, w0) / Apr.subs(w, w0))
    PW = sp.diff(A + t * A1, w)
    PW_branch = sp.series(PW.subs(w, w0 + t * w1), t, 0, 2).removeO()
    inv_coeff = sp.expand(sp.series(1 / PW_branch, t, 0, 2).removeO()).coeff(t, 1)

    predicted = -sp.cancel(
        (sp.diff(A1, w) * Apr - A1 * sp.diff(Apr, w)) / Apr**3
    ).subs(w, w0)
    assert sp.simplify(inv_coeff - predicted) == 0


def kummer_pushforward(r: int, s: int) -> None:
    assert 1 < r < s and sp.gcd(r, s) == 1
    w, p, D, beta = sp.symbols("w p D beta")
    mod = w**r - p
    domain = sp.QQ.frac_field(p, D, beta)

    # Lagrange: coefficient w^(r-1) of the inverse is
    # sum 1/(A'(w_i)(D-B(w_i))).
    inv = sp.invert(D - beta * w**s, mod, domain=domain)
    coeff = sp.Poly(inv, w).coeff_monomial(w ** (r - 1))

    n0 = next(n for n in range(r) if (s * n + 1) % r == 0)
    q0 = (s * n0 - r + 1) // r
    expected = (
        beta**n0
        * p**q0
        * D ** (r - n0 - 1)
        / (D**r - beta**r * p**s)
    )
    assert sp.simplify(coeff - expected) == 0

    # Reduce before resultant: this avoids a SymPy sign pathology for
    # unreduced D-w^s when s>r while preserving the resultant mathematically.
    bred = sp.rem(beta * w**s, mod, w, domain=domain)
    norm = sp.resultant(mod, D - bred, w)
    assert sp.simplify(norm - (D**r - beta**r * p**s)) == 0


def tangent_degree_bound() -> None:
    # If deg A1<=r and A'=g*a with deg g=e, then deg h<=e+1;
    # if g|h the quotient is affine. Check the integer arithmetic generally.
    for r in range(2, 12):
        for e in range(0, r):
            deg_a = r - 1 - e
            deg_h_max = r - deg_a
            assert deg_h_max == e + 1
            assert deg_h_max - e <= 1


def main() -> None:
    leakage_identity()
    first_fibre_coefficient()
    tangent_degree_bound()
    for pair in [(2, 3), (3, 4), (3, 5), (4, 5), (5, 7), (5, 8), (7, 9)]:
        kummer_pushforward(*pair)
    print("terminal orbit leakage checks: PASS")


if __name__ == "__main__":
    main()
