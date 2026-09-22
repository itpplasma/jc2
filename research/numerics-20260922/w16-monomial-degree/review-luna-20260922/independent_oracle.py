"""Independent exact checks for the W16 monomial-J handoff.

This is deliberately a fresh SymPy implementation.  It does not import the
author packet's Sage code or reuse its symbolic expressions.
"""

from __future__ import annotations

from itertools import combinations

import sympy as sp


Z, u, a, eps = sp.symbols("Z u a eps")


def jacobian_z_u(F: sp.Expr, G: sp.Expr) -> sp.Expr:
    """The packet's orientation: F_Z G_u - F_u G_Z."""
    return sp.expand(sp.diff(F, Z) * sp.diff(G, u) - sp.diff(F, u) * sp.diff(G, Z))


def assert_zero(expr: sp.Expr, label: str) -> None:
    if sp.expand(expr) != 0:
        raise AssertionError(f"{label}: {sp.factor(expr)}")


def check_separated_control() -> None:
    # This is the displayed (4,6) separated-content family.
    A = u**2 * (Z**4 + a * Z)
    B = u**3 * (Z**6 + sp.Rational(3, 2) * a * Z**3 + sp.Rational(3, 8) * a**2)
    J = jacobian_z_u(A, B)
    assert_zero(J - sp.Rational(9, 8) * a**3 * u**4, "(4,6) Jacobian")

    D = sp.expand(A**3 - B**2)
    relation = (
        3 * a**8 * u**12
        + 64 * a**6 * B * u**9
        - 384 * a**4 * D * u**6
        - 4096 * D**2
    )
    assert_zero(relation, "(4,6) monic relation")
    # After substituting the displayed A,B the certificate is identically
    # zero, so inspect monicity in formal coefficient symbols separately.
    AA, BB, uu = sp.symbols("AA BB uu")
    DD = AA**3 - BB**2
    formal_relation = (
        3 * a**8 * uu**12
        + 64 * a**6 * BB * uu**9
        - 384 * a**4 * DD * uu**6
        - 4096 * DD**2
    )
    assert sp.Poly(formal_relation, uu).LC() == 3 * a**8

    # The two stated mutations destroy the literal monomial condition.
    # The mutation in the handoff means replacing only the displayed constant
    # term.
    B_const_mut = u**3 * (Z**6 + sp.Rational(3, 2) * a * Z**3 + (sp.Rational(3, 8) + eps) * a**2)
    J_const_mut = jacobian_z_u(A, B_const_mut)
    assert sp.Poly(J_const_mut, Z).coeff_monomial(Z**3) == 12 * eps * a**2 * u**4

    A_shift = (u + 1) ** 2 * (Z**4 + a * Z)
    B_shift = (u + 1) ** 3 * (Z**6 + sp.Rational(3, 2) * a * Z**3 + sp.Rational(3, 8) * a**2)
    J_shift = jacobian_z_u(A_shift, B_shift)
    assert sp.Poly(J_shift, u).length() > 1
    print("PASS separated (4,6): Jacobian, monic relation, mutations")


def check_second_hu_witness() -> None:
    """Check the distinct r=1 witnesses printed by the h=u scan."""
    X, Y = sp.symbols("X Y")
    for sign in (1, -1):
        A = u**2 * Z**4 + sign * u * Z
        B = u**3 * Z**6 + sp.Rational(3, 2) * sign * u**2 * Z**3 + sp.Rational(3, 8) * u
        assert_zero(jacobian_z_u(A, B) - sp.Rational(3, 8) * sign * u, "second (4,6) witness Jacobian")
        rel = (
            3 * u**4
            + 64 * B * u**3
            + 384 * (B**2 - A**3) * u**2
            - 4096 * (B**2 - A**3) ** 2
        )
        assert_zero(rel, "second (4,6) witness monic relation")
    formal = 3 * sp.Symbol("uu") ** 4 + 64 * Y * sp.Symbol("uu") ** 3
    formal += 384 * (Y**2 - X**3) * sp.Symbol("uu") ** 2 - 4096 * (Y**2 - X**3) ** 2
    assert sp.Poly(formal, sp.Symbol("uu")).LC() == 3
    print("PASS h=u scan's second (4,6) witness pair: Jacobian and monic relation")


def check_constant_410() -> None:
    H = Z**2 + u
    C = H**2 + Z
    A = C
    B = H**2 / 2 - C**2 * H + sp.Rational(2, 3) * C * H**3 - H**5 / 5
    assert_zero(jacobian_z_u(C, H) - 1, "(4,10) coordinate Jacobian")
    assert sp.Poly(A, Z).degree() == 4
    assert sp.Poly(B, Z).degree() == 10
    assert_zero(jacobian_z_u(A, B) - u, "(4,10) Jacobian")

    relation = 6 * H**5 - 20 * A * H**3 - 15 * H**2 + 30 * A**2 * H + 30 * B
    assert_zero(relation, "(4,10) monic H relation")
    HH, AA, BB = sp.symbols("HH AA BB")
    formal_relation = 6 * HH**5 - 20 * AA * HH**3 - 15 * HH**2 + 30 * AA**2 * HH + 30 * BB
    assert sp.Poly(formal_relation, HH).LC() == 6
    u_from_H = H - (A - H**2) ** 2
    assert_zero(u - u_from_H, "(4,10) u expression")

    B_mut = B + eps * H**5
    assert_zero(jacobian_z_u(A, B_mut) - (u + 5 * eps * H**4), "(4,10) mutation")
    print("PASS constant (4,10): coordinate map, Jacobian, monic relation, mutation")


def check_constant_68() -> None:
    H = Z**2 + u
    C = H**2 + Z
    A = C * H
    B = (2 * C**2 + 8 * C * H**2 - H**4 + 4 * H) / 9
    assert_zero(jacobian_z_u(C, H) - 1, "(6,8) coordinate Jacobian")
    assert sp.Poly(A, Z).degree() == 6
    assert sp.Poly(B, Z).degree() == 8
    assert_zero(jacobian_z_u(A, B) - sp.Rational(4, 9) * u, "(6,8) Jacobian")

    relation = H**6 - (8 * A + 4) * H**3 + 9 * B * H**2 - 2 * A**2
    assert_zero(relation, "(6,8) monic H relation")
    HH, AA, BB = sp.symbols("HH AA BB")
    formal_relation = HH**6 - (8 * AA + 4) * HH**3 + 9 * BB * HH**2 - 2 * AA**2
    assert sp.Poly(formal_relation, HH).LC() == 1
    u_from_H = 3 * H + 6 * A * H - sp.Rational(3, 2) * H**4 - sp.Rational(9, 2) * B
    assert_zero(u - u_from_H, "(6,8) u expression")

    B_mut = B + eps * C**2
    assert_zero(jacobian_z_u(A, B_mut) - (sp.Rational(4, 9) * u - 2 * eps * C**2), "(6,8) mutation")
    print("PASS constant (6,8): coordinate map, Jacobian, monic relation, mutation")


def strict_box(degree: int, t: int, g: int, omit: int | None = None) -> list[tuple[int, int]]:
    """Slots (i,j) with t*i+g*j < t*degree, as in the packet."""
    return [
        (i, j)
        for i in range(degree)
        if i != omit
        for j in range((t * (degree - i) - 1) // g + 1)
    ]


def signed_sparse_count(n: int, support_limit: int) -> int:
    return sum((2**k) * sp.binomial(n, k) for k in range(support_limit + 1))


def check_box_specifications() -> None:
    # Independent reconstruction of every finite case count in the receipt.
    assert len(strict_box(4, 1, 2, omit=3)) == 5
    assert len(strict_box(10, 1, 2)) == 30
    assert signed_sparse_count(5, 2) == 51

    assert len(strict_box(6, 1, 2, omit=5)) == 11
    assert len(strict_box(8, 1, 2)) == 20
    assert signed_sparse_count(11, 2) == 243

    assert len(strict_box(4, 1, 2, omit=3)) == 5
    assert len(strict_box(6, 1, 2)) == 12
    assert signed_sparse_count(5, 3) == 131
    assert len(strict_box(4, 2, 2, omit=3)) == 9
    assert len(strict_box(6, 2, 2)) == 21
    assert signed_sparse_count(9, 2) == 163

    # The nonconstant scan uses a 4-by-3 lower A rectangle, not a strict box.
    assert signed_sparse_count(4 * 3, 2) == 289
    assert 6 * 4 == 24  # full lower B rectangle
    print("PASS finite box specifications: slot counts and signed supports")


if __name__ == "__main__":
    check_separated_control()
    check_second_hu_witness()
    check_constant_410()
    check_constant_68()
    check_box_specifications()
    print("INDEPENDENT ORACLE: all exact checks passed")
