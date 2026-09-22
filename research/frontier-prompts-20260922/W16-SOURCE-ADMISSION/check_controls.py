#!/usr/bin/env python3
"""Exact behavioral controls for W16 source admission, not a proof checker.

Coefficient field QQ. Laurent variables (c,u); source variables (x,y).
No saturation, numerical tolerance, or search cutoff is used. The main
geometric theorem is not encoded. Expected identities below come from the
explicit quadric and elementary power maps, independently of a chart-ring
implementation. This is author checking, not independent mathematical review.
"""

import sympy as sp

c, u, x, y, w, r, z, t = sp.symbols("c u x y w r z t")


def jac(first, second, first_var, second_var):
    return sp.expand(
        sp.diff(first, first_var) * sp.diff(second, second_var)
        - sp.diff(first, second_var) * sp.diff(second, first_var)
    )


def equal(first, second):
    assert sp.cancel(first - second) == 0, (first, second)


def run():
    # The retained power cover ramifies at w=0. This is the exact mutation
    # that rejects the old global-etale claim, and includes the q=1 control.
    equal(jac(w, y, w, y), 1)
    equal(jac(w**3, y, w, y), 3 * w**2)
    assert jac(w**3, y, w, y).subs(w, 0) == 0
    # In the boundary unit-root chart, z^3=1+t. On 1+t!=0, z is a unit,
    # so 3*z^2 is a unit. The singular-looking equation u^3=r^3*(1+t)
    # is normalized by u=r*z, not by declaring u a source uniformizer.
    equal((u**3 - r**3 * (1 + t)).subs(u, r * z),
          r**3 * (z**3 - (1 + t)))
    equal(sp.diff(z**3 - (1 + t), z), 3 * z**2)
    print("retained branch and boundary unit-root identities: PASS")

    # A carrier control: the finite quadric z^2-z=P*Q is the normalization
    # for the non-Keller pair P=y, Q=x^2*y-x, z=x*y. Its chart maps the
    # WHOLE (c,u) plane to the quadric and u=0 is its omitted affine line.
    P, Q, Z = y, x**2 * y - x, x * y
    equal(Z**2 - Z, P * Q)
    P_chart, Q_chart, Z_chart = c * u**2 + u, c, 1 + c * u
    equal(Z_chart**2 - Z_chart, P_chart * Q_chart)
    assert (P_chart.subs(u, 0), Q_chart.subs(u, 0),
            Z_chart.subs(u, 0)) == (0, c, 1)
    X, Y = u**-1, c * u**2 + u
    equal(P.subs({x: X, y: Y}, simultaneous=True), P_chart)
    equal(Q.subs({x: X, y: Y}, simultaneous=True), Q_chart)
    equal(jac(P_chart, Q_chart, c, u), -1 - 2 * c * u)
    equal(jac(X, Y, c, u), 1)
    equal(jac(X, Y, u, c), -1)
    assert sp.diff(jac(P_chart, Q_chart, c, u), c) != 0
    print("actual quadric carrier; regular target is not Keller: PASS")

    # The W14 e=2 control has correct boundary order but an interior factor.
    g = x**3 * y + x
    P, Q = g**2 + y, g**3
    X, Y = u**-1, c * u**3 - u**2
    A, B = c**2 + c * u**3 - u**2, c**3
    equal(P.subs({x: X, y: Y}, simultaneous=True), A)
    equal(Q.subs({x: X, y: Y}, simultaneous=True), B)
    equal(jac(A, B, c, u), -3 * c**2 * u * (3 * c * u - 2))
    assert sp.diff(sp.cancel(jac(A, B, c, u) / u), c) != 0
    print("normal-order control retains its interior critical factor: PASS")

    # High-degree beta must remain in original source coordinates.
    # q=2,n=3,beta=w+w^4 gives y=c*u^3-u^2-u^-1. Its top term w^4
    # cannot be subtracted by w^3*p(w^2), since 4-3 is odd.
    X, Y = u**-2, c * u**3 - u**2 - u**-1
    equal(jac(X, Y, c, u), 2)
    equal(jac(X, Y, u, c), -2)
    equal(sp.expand(Y).coeff(u, -1), -1)
    assert (4 - 3) % 2 == 1
    beta = w + w**4
    beta_translate = -beta.subs(w, -w)  # zeta=-1, n=3
    equal(beta_translate, w - w**4)
    equal(beta_translate - beta, -2 * w**4)
    # Removing w^4 would make these translates coincide. The retained
    # difference is what distinguishes their boundary valuations.
    assert -w.subs(w, -w) == w
    print("high-degree beta and distinct boundary valuations: PASS")

    # A genuine monomial chart Jacobian alone does not give regular target
    # pullbacks. The identity Keller pair has a pole in its first image.
    assert sp.denom(sp.cancel(X)) == u**2
    equal(jac(X, Y, c, u), 2)
    # Likewise order_u>=0 without the Laurent-polynomial coefficient
    # hypothesis does not ensure regularity at every c.
    rational = (c + u) / c
    assert sp.denom(sp.cancel(rational)) == c
    print("polynomiality and coefficient-ring mutations: PASS")

    # Residue-one boundary data has no coprime-degree implication.
    boundary_P, boundary_Q = c**2, c**4 + c
    equal(boundary_Q - boundary_P**2, c)
    assert sp.gcd(sp.degree(boundary_P, c), sp.degree(boundary_Q, c)) == 2
    print("birational boundary does not force coprime degrees: PASS")


if __name__ == "__main__":
    run()
