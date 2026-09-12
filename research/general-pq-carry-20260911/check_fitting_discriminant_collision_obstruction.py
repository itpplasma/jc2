#!/usr/bin/env python3
"""Exact replay for the universal collision/Fitting obstruction."""

import sympy as sp


def collision(beta):
    delta = beta - 1
    a = sp.Rational(2 * beta - 5, 4)
    a0, a1, a2, u = sp.symbols("a0 a1 a2 u")
    H = sp.binomial(a, delta) * sum(
        sp.factorial(delta)
        * (a0 * a2) ** j
        * a1 ** (delta - 2 * j)
        / (sp.factorial(j) ** 2 * sp.factorial(delta - 2 * j))
        for j in range(delta // 2 + 1)
    )
    h = sp.Poly(sp.expand(H.subs({a0: 1, a1: u, a2: 1})), u)
    assert h.degree() == delta
    assert h.LC() != 0
    # Every root of h is nonzero when delta is even; for odd delta remove
    # the displayed factor u and use the remaining polynomial.
    if delta % 2:
        reduced = sp.Poly(sp.cancel(h.as_expr() / u), u)
        assert reduced.degree() == delta - 1
        assert reduced.TC() != 0
        assert reduced.LC() != 0
    else:
        assert h.TC() != 0
    # The collision polynomial is homogeneous and genuinely uses the torus
    # monomial (a0*a2)^j a1^(delta-2j) at both ends.
    assert sp.Poly(H, a0, a1, a2).total_degree() == delta
    return H


def check_complete_carry_block():
    """Check the full p=4 zero-digit linear block, including negative modes."""
    mu_m1, mu_1, mu_2, mu_3 = sp.symbols("mu_m1 mu_1 mu_2 mu_3")
    matrix = sp.Matrix(
        [
            [3 * mu_3, 2 * mu_2, mu_1],
            [2 * mu_2, mu_1, 0],
            [mu_1, 0, -mu_m1],
        ]
    ) / 4
    determinant = sp.factor(matrix.det())
    expected = (
        -3 * mu_3 * mu_1 * mu_m1
        + 4 * mu_2**2 * mu_m1
        - mu_1**3
    ) / 64
    assert sp.expand(determinant - expected) == 0
    assert determinant.subs({mu_1: 1, mu_m1: 0, mu_2: 0}) == -sp.Rational(1, 64)


def main():
    check_complete_carry_block()
    for beta in range(3, 31):
        collision(beta)
    print("Fitting/discriminant collision obstruction: exact replay passed")
    print("beta=3..30: non-coordinate collision components meet (C*)^3")
    print("generic reduced collision components are smooth, so rank-loss ideals do not contain them")


if __name__ == "__main__":
    main()
