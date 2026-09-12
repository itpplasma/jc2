"""Exact replay for the Keller-kernel vertical-pole criterion.

This is an independent behavioral check of the conditional statement.  It
uses two nontrivial triangular Keller coordinates, arbitrary constant target
Jacobian lambda, and rational h(P) with exact denominator multiplicities.
It does not check repository text or infer a JC2 conclusion.
"""

import sympy as sp


def jacobian(f, g, x, y):
    return sp.expand(sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x))


def pole_case(P, Q, kappa, x, y):
    t = sp.symbols("t")
    lam = sp.Rational(3, 2)
    a = t + 1
    b = (t - 2) ** 2 * (t + 3)
    h = a / b
    T = lam / kappa * Q + h.subs(t, P)

    assert jacobian(P, Q, x, y) == kappa
    assert jacobian(P, T, x, y) == lam
    assert sp.simplify(T - lam / kappa * Q - h.subs(t, P)) == 0

    numerator, denominator = sp.cancel(T).as_numer_denom()
    denominator = sp.factor(denominator)
    # SymPy keeps a harmless scalar in the reduced denominator.
    assert sp.factor(denominator - 2 * (P - 2) ** 2 * (P + 3)) == 0

    # For P=x+y^2 the fibre P=c is x=c-y^2.  The numerator remains a
    # nonzero unit modulo each vertical prime, so the predicted valuations
    # are exactly -2 at c=2 and -1 at c=-3.
    for c, expected_order in [(2, 2), (-3, 1)]:
        fibre_substitution = {x: c - y**2} if P == x + y**2 else {x: c}
        reduced_num = sp.factor(numerator.subs(fibre_substitution))
        assert reduced_num != 0
        fibre = sp.expand(P - c)
        assert sp.rem(denominator, fibre**expected_order, x) == 0
        assert sp.rem(denominator, fibre ** (expected_order + 1), x) != 0

    # A point on a denominator fibre cannot be a regular point of T: the
    # nonzero numerator modulo that fibre prevents local cancellation.
    bad_point_num = sp.simplify(numerator.subs({x: 2, y: 0}))
    assert bad_point_num != 0
    assert sp.simplify(denominator.subs({x: 2, y: 0})) == 0

    # A fibre away from the denominator has a regular point.
    assert sp.simplify(denominator.subs({x: -y**2, y: 0})) != 0


def polynomial_case(P, Q, kappa, x, y):
    t = sp.symbols("t")
    lam = sp.Rational(-7, 3)
    h = t**3 - 2 * t + 1
    T = lam / kappa * Q + h.subs(t, P)
    assert jacobian(P, Q, x, y) == kappa
    assert jacobian(P, T, x, y) == lam
    assert sp.denom(sp.cancel(T)) == 1


def zero_jacobian_case(P, Q, kappa, x, y):
    t = sp.symbols("t")
    h = (t + 4) / (t - 1)
    T = h.subs(t, P)
    assert jacobian(P, Q, x, y) == kappa
    assert jacobian(P, T, x, y) == 0
    assert sp.simplify(T - h.subs(t, P)) == 0
    numerator, denominator = sp.cancel(T).as_numer_denom()
    assert sp.factor(denominator - (P - 1)) == 0
    assert sp.rem(numerator, P - 1, x) != 0


def main():
    x, y = sp.symbols("x y")

    # P=x+y^2, Q=y is a genuine nonlinear triangular Keller pair.
    P1, Q1, k1 = x + y**2, y, sp.Integer(1)
    pole_case(P1, Q1, k1, x, y)
    polynomial_case(P1, Q1, k1, x, y)
    zero_jacobian_case(P1, Q1, k1, x, y)

    # Reverse triangular orientation, with kappa=-1.
    P2, Q2, k2 = y, x + y**3, sp.Integer(-1)
    polynomial_case(P2, Q2, k2, x, y)

    print("Keller-kernel vertical-pole criterion: exact replay passed")
    print("constant-Jacobian kernel form, exact vertical pole orders, and no-cancellation controls verified")


if __name__ == "__main__":
    main()
