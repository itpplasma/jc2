#!/usr/bin/env python3
"""Exact regression checks for R11 global Lie/key identities.

This is a sign/algebra checker for 01-global-lie-algebra.md.  Finite fixtures
are controls only; the universal statements are proved algebraically in the
note.
"""

import sympy as sp

x, y = sp.symbols("x y")


def J(f, g):
    return sp.expand(sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x))


def apply_vec(Xx, Xy, f):
    return sp.expand(Xx * sp.diff(f, x) + Xy * sp.diff(f, y))


def comm_on(X, Y, f):
    return sp.expand(apply_vec(*X, apply_vec(*Y, f)) - apply_vec(*Y, apply_vec(*X, f)))


def assert_zero(expr, label):
    value = sp.cancel(sp.together(sp.expand(expr)))
    if value != 0:
        raise AssertionError(f"{label}: {value}")


def check_fixture(P, Q, m=2, n=3, c=sp.Rational(5, 3)):
    kappa = sp.expand(J(P, Q))
    if not kappa.is_number or kappa == 0:
        raise AssertionError(f"fixture is not Keller with scalar source: {kappa}")

    DP = (sp.diff(Q, y) / kappa, -sp.diff(Q, x) / kappa)
    DQ = (-sp.diff(P, y) / kappa, sp.diff(P, x) / kappa)
    V = (
        sp.expand(m * P * DP[0] + n * Q * DQ[0]),
        sp.expand(m * P * DP[1] + n * Q * DQ[1]),
    )

    # Coordinate frame identities.
    assert_zero(apply_vec(*DP, P) - 1, "DP(P)")
    assert_zero(apply_vec(*DP, Q), "DP(Q)")
    assert_zero(apply_vec(*DQ, P), "DQ(P)")
    assert_zero(apply_vec(*DQ, Q) - 1, "DQ(Q)")
    for z in (x, y):
        assert_zero(comm_on(DP, DQ, z), "[DP,DQ]")
        assert_zero(comm_on(V, DP, z) + m * apply_vec(*DP, z), "[V,DP]")
        assert_zero(comm_on(V, DQ, z) + n * apply_vec(*DQ, z), "[V,DQ]")

    assert_zero(apply_vec(*V, P) - m * P, "V(P)")
    assert_zero(apply_vec(*V, Q) - n * Q, "V(Q)")

    A = sp.expand((m * P * sp.diff(Q, x) - n * Q * sp.diff(P, x)) / kappa)
    B = sp.expand((m * P * sp.diff(Q, y) - n * Q * sp.diff(P, y)) / kappa)
    assert_zero(V[0] - B, "V_x-B")
    assert_zero(V[1] + A, "V_y+A")
    assert_zero(sp.diff(B, x) - sp.diff(A, y) - (m + n), "div V")

    # Terminal-key algebra, with K defined from the exact terminal relation.
    K = sp.expand(A / c - y)
    assert_zero(apply_vec(*V, y) + c * (y + K), "V(y)+c(y+K)")
    assert_zero(apply_vec(*V, y) + c * y + c * K, "(V+c)y+cK")

    DPK = apply_vec(*DP, K)
    DQK = apply_vec(*DQ, K)
    rhs_DP = apply_vec(*V, sp.diff(Q, x)) + (c + m) * sp.diff(Q, x)
    rhs_DQ = apply_vec(*V, sp.diff(P, x)) + (c + n) * sp.diff(P, x)
    assert_zero(DPK - rhs_DP / (c * kappa), "partial_P K")
    assert_zero(DQK + rhs_DQ / (c * kappa), "partial_Q K")
    rhs_VK = m * P * rhs_DP / (c * kappa) - n * Q * rhs_DQ / (c * kappa)
    assert_zero(apply_vec(*V, K) - rhs_VK, "V(K)")

    # Reconstruct S and Phi coefficientwise and check the potential normal form.
    Sx = sp.expand(n * Q * sp.diff(P, x) - m * P * sp.diff(Q, x))
    Sy = sp.expand(n * Q * sp.diff(P, y) - m * P * sp.diff(Q, y) + (m + n) * kappa * x)
    S0 = sp.integrate(Sx, x)
    gy_prime = sp.expand(Sy - sp.diff(S0, y))
    assert_zero(sp.diff(gy_prime, x), "potential y-correction depends on x")
    S = sp.expand(S0 + sp.integrate(gy_prime, y))
    Phi = sp.expand(-S / (kappa * c))
    assert_zero(sp.diff(Phi, x) - (y + K), "Phi_x")
    assert_zero(B - ((m + n) * x + c * sp.diff(Phi, y)), "B potential")
    assert_zero(V[0] - ((m + n) * x + c * sp.diff(Phi, y)), "V potential x")
    assert_zero(V[1] + c * sp.diff(Phi, x), "V potential y")


def check_top_x_coefficient():
    # Independent polynomial controls for the coefficient identity behind (24).
    for d in range(1, 5):
        for p in range(1, 5):
            k0, k1, k2, f0, f1, f2 = sp.symbols(
                f"k0_{d}_{p} k1_{d}_{p} k2_{d}_{p} f0_{d}_{p} f1_{d}_{p} f2_{d}_{p}"
            )
            k = k0 + k1 * y + k2 * y**2
            f = f0 + f1 * y + f2 * y**2
            a = k / sp.Integer(d + 1)
            # Lower terms are deliberately present; they cannot contribute to x^(p+d).
            Phi = a * x ** (d + 1) + (1 + y) * x**d + y**3
            F = f * x**p + (1 + y**2) * x ** (p - 1)
            c = sp.Rational(7, 5)
            VX = (2 + 3) * x + c * sp.diff(Phi, y)
            VY = -c * sp.diff(Phi, x)
            expr = sp.Poly(sp.expand(VX * sp.diff(F, x) + VY * sp.diff(F, y)), x)
            coeff = expr.coeff_monomial(x ** (p + d))
            expected = c * (sp.Rational(p, d + 1) * sp.diff(k, y) * f - k * sp.diff(f, y))
            assert_zero(coeff - expected, f"top-x coefficient d={d}, p={p}")


def main():
    fixtures = [
        (x + y**2, y),
        (x, y + x**3),
        (x + y**2, y + (x + y**2) ** 3),
        (2 * x + y**2, 3 * y + (2 * x + y**2) ** 2),
    ]
    for P, Q in fixtures:
        check_fixture(sp.expand(P), sp.expand(Q))
    check_top_x_coefficient()
    print("PASS: global Lie/key identities and 16 top-x coefficient controls")


if __name__ == "__main__":
    main()
