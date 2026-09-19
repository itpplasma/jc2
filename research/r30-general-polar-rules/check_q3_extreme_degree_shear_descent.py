#!/usr/bin/env python3
"""Exact bounded checks for note 100.

The universal degree implications are proved in the note.  This script
replays the coefficient extractions, arithmetic equality, legal shears, and
the s=1 reverse-shear boundary on exact polynomial controls.  The controls
with explicitly constructed P,Q are not claimed to be Keller pairs.
"""
from __future__ import annotations

import sympy as sp


x, y = sp.symbols("x y")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def jacobian(left, right):
    return sp.expand(
        sp.diff(left, x) * sp.diff(right, y)
        - sp.diff(left, y) * sp.diff(right, x)
    )


def base_source():
    """A nontrivial support/corner control with both extreme bands visible."""
    p4 = y**6 + 2 * y**4 + 3 * y + 1
    p6 = x**4 + 2 * x**3 + x + 2
    P = sp.expand(
        x**4 * p4
        + y**6 * (p6 - x**4)
        + x**3 * y**2
        + x**2 * y
        + x
        + y**3
        + 1
    )
    return P, sp.expand(p4), sp.expand(p6)


def check_source_corner():
    P, p4, p6 = base_source()
    poly = sp.Poly(P, x, y)
    require(poly.degree(x) == 4 and poly.degree(y) == 6,
            "P rectangle degrees")
    require(poly.total_degree() == 10, "P total degree")
    require(poly.coeff_monomial(x**4 * y**6) == 1,
            "normalized P corner")
    require(sp.expand(sp.Poly(P, x).coeff_monomial(x**4) - p4) == 0,
            "x-leading P band")
    require(sp.expand(sp.Poly(P, y).coeff_monomial(y**6) - p6) == 0,
            "y-leading P band")


def check_extreme_row_extraction():
    P, p4, p6 = base_source()
    for n in (2, 4, 6):
        d = 3 * n // 2
        A = sum((j + 1) * y**j for j in range(d + 1))
        Q = sp.expand(
            x**n * A
            + x**(n - 1) * (y + 1)
            + x**(n - 2) * (y**2 + 2)
        )
        coefficient = sp.Poly(jacobian(P, Q), x).coeff_monomial(x**(n + 3))
        expected = 4 * p4 * sp.diff(A, y) - n * sp.diff(p4, y) * A
        require(sp.expand(coefficient - expected) == 0,
                f"x extreme row extraction n={n}")

    for e in (3, 6, 9):
        d = 2 * e // 3
        B = sum((j + 2) * x**j for j in range(d + 1))
        Q = sp.expand(
            y**e * B
            + y**(e - 1) * (x + 1)
            + y**(e - 2) * (x**2 + 2)
        )
        coefficient = sp.Poly(jacobian(P, Q), y).coeff_monomial(y**(e + 5))
        expected = e * sp.diff(p6, x) * B - 6 * p6 * sp.diff(B, x)
        require(sp.expand(coefficient - expected) == 0,
                f"y extreme row extraction e={e}")


def check_zero_degree_branches():
    P, _, _ = base_source()
    # The universal contradiction is the UFD unit-product argument in the
    # note. These exact representatives expose the forced nonconstant factor.
    q_of_y = y**2 + y
    q_of_x = x**2 + x
    j_x_branch = jacobian(P, q_of_y)
    j_y_branch = jacobian(P, q_of_x)
    require(sp.Poly(j_x_branch, x).degree() == 3,
            "n=0 branch retains x degree")
    require(sp.Poly(j_y_branch, y).degree() == 5,
            "e=0 branch retains y degree")
    require(sp.Poly(j_x_branch, x, y).total_degree() > 0,
            "n=0 branch is not constant")
    require(sp.Poly(j_y_branch, x, y).total_degree() > 0,
            "e=0 branch is not constant")


def check_arithmetic_equalities():
    for n in range(1, 81):
        for e in range(1, 121):
            left = 3 * n <= 2 * e
            right = 2 * e <= 3 * n
            if left and right:
                require(2 * e == 3 * n, "extreme inequalities equality")
                require(n % 2 == 0 and e % 3 == 0,
                        "integral scale")


def check_even_target_shears():
    P, _, _ = base_source()
    beta = sp.Integer(3)
    for r in (1, 2, 3):
        s = 2 * r
        remainder = x**(4 * r - 1) * y**(6 * r - 1)
        Q = sp.expand(beta * P**r + remainder)
        qpoly = sp.Poly(Q, x, y)
        require(qpoly.degree(x) == 2 * s and qpoly.degree(y) == 3 * s,
                f"even-scale Q degrees s={s}")
        require(qpoly.coeff_monomial(x**(2 * s) * y**(3 * s)) == beta,
                f"even-scale Q corner s={s}")
        q_new = sp.expand(Q - beta * P**r)
        require(q_new == remainder, f"target shear cancellation s={s}")
        require(sp.Poly(q_new, x, y).degree(x) < 2 * s,
                f"x degree drop s={s}")
        require(sp.Poly(q_new, x, y).degree(y) < 3 * s,
                f"y degree drop s={s}")
        require(jacobian(P, q_new) == jacobian(P, Q),
                f"Jacobian preservation s={s}")
        require(sp.expand(q_new + beta * P**r - Q) == 0,
                f"target shear inverse s={s}")


def check_s1_reverse_shear():
    # Construct P with p4=R^2 and p6=S^2, and Q with the compatible
    # s=1 extreme bands. This is an exact support control, not a Keller pair.
    R = y**3 + 2 * y + 1
    S = x**2 + x + 1
    p4 = sp.expand(R**2)
    p6 = sp.expand(S**2)
    P = sp.expand(x**4 * p4 + y**6 * (p6 - x**4))
    beta = sp.Integer(3)
    Q = sp.expand(beta * (x**2 * R + y**3 * S - x**2 * y**3))

    p_poly = sp.Poly(P, x, y)
    q_poly = sp.Poly(Q, x, y)
    require(p_poly.total_degree() == 10 and q_poly.total_degree() == 5,
            "s=1 total degrees")
    require(p_poly.coeff_monomial(x**4 * y**6) == 1,
            "s=1 P corner")
    require(q_poly.coeff_monomial(x**2 * y**3) == beta,
            "s=1 Q corner")
    require(sp.expand(sp.Poly(Q, x).coeff_monomial(x**2) - beta * R) == 0,
            "s=1 x-leading Q band")
    require(sp.expand(sp.Poly(Q, y).coeff_monomial(y**3) - beta * S) == 0,
            "s=1 y-leading Q band")

    x_row = 4 * p4 * sp.diff(beta * R, y) - 2 * sp.diff(p4, y) * beta * R
    y_row = 3 * sp.diff(p6, x) * beta * S - 6 * p6 * sp.diff(beta * S, x)
    require(sp.expand(x_row) == 0, "s=1 x extreme row")
    require(sp.expand(y_row) == 0, "s=1 y extreme row")

    p_new = sp.expand(P - sp.Rational(1, beta**2) * Q**2)
    require(p_new != 0, "reverse shear nonzero")
    require(sp.Poly(p_new, x, y).total_degree() < 10,
            "s=1 reverse shear degree drop")
    require(jacobian(p_new, Q) == jacobian(P, Q),
            "reverse shear Jacobian preservation")
    require(sp.expand(p_new + sp.Rational(1, beta**2) * Q**2 - P) == 0,
            "reverse shear inverse")


def main():
    check_source_corner()
    print("PASS normalized P rectangle and attained corner")
    check_extreme_row_extraction()
    print("PASS exact x/y extreme Jacobian row extraction")
    check_zero_degree_branches()
    print("PASS n=0/e=0 axis controls expose nonconstant Jacobian factors")
    check_arithmetic_equalities()
    print("PASS extreme inequalities force n=2s,e=3s in tested arithmetic range")
    check_even_target_shears()
    print("PASS even-scale target shear preserves J/subalgebra identities and drops degrees")
    check_s1_reverse_shear()
    print("PASS s=1 compatible-face reverse shear and degree-sum edge")
    print("scope: exact degree/shear algebra; controls are not Keller pairs and no passport bridge")


if __name__ == "__main__":
    main()
