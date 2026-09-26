#!/usr/bin/env python3
"""Exact rational checks for the fixed-profile control and first rows.

This is not a solver for the required nonzero-J system. The finite control
checks every t/z/u row at kappa=0; a separate exact symbolic calculation
checks compatibility of the nonzero-kappa first rows only.
"""

import sympy as sp


s, t, u, z = sp.symbols("s t u z")


def membership_rows(F, N):
    """Return all H_j rows and require each to be in Q[u]."""
    p = sp.Poly(sp.expand(F), t)
    rows = []
    for j in range(N + 1):
        row = sp.Integer(0)
        for ell in range(j, N + 1):
            a_ell = p.coeff_monomial(t**ell).subs(s, 1 / u)
            row += (
                (-1) ** (ell - j)
                * sp.binomial(ell, j)
                * u ** (2 * ell + j)
                * a_ell
            )
        row = sp.cancel(sp.expand(row))
        # Poly raises if a negative power of u remains. Rational coefficients
        # such as 3/2 are allowed because the target ring is C[u].
        sp.Poly(row, u)
        rows.append(row)
    return rows


def check():
    r = s**3 * (s - 1)
    X = r * t**2
    P = sp.expand(X**2 + 1)
    Q = sp.expand(X**3 + sp.Rational(3, 2) * X)
    W = sp.expand(Q**2 - P**3)

    assert sp.Poly(P, t).degree() == 4
    assert sp.Poly(Q, t).degree() == 6
    assert sp.Poly(W, t).degree() == 4
    assert sp.expand(sp.Poly(P, t).coeff_monomial(t**4) - r**2) == 0
    assert sp.expand(sp.Poly(Q, t).coeff_monomial(t**6) - r**3) == 0
    assert sp.expand(W + sp.Rational(3, 4) * X**2 + 1) == 0

    # Check every literal membership row for P, Q and the derived W.
    hp = membership_rows(P, 4)
    hq = membership_rows(Q, 6)
    hw = membership_rows(W, 4)
    assert (len(hp), len(hq), len(hw)) == (5, 7, 5)

    A = sp.expand(z**4 * P.subs(t, 1 / z))
    B = sp.expand(z**6 * Q.subs(t, 1 / z))
    G = sp.expand(z**4 * W.subs(t, 1 / z))
    assert sp.expand(B**2 - A**3 - z**8 * G) == 0

    # Check all coefficient rows of J(P,W)=2*kappa*Q at kappa=0.
    A_i = [sp.Poly(A, z).nth(i) for i in range(5)]
    G_j = [sp.Poly(G, z).nth(j) for j in range(5)]
    for m in range(9):
        lhs = sum(
            (4 - j) * sp.diff(A_i[i], s) * G_j[j]
            - (4 - i) * A_i[i] * sp.diff(G_j[j], s)
            for i in range(5)
            for j in range(5)
            if i + j == m
        )
        assert sp.expand(lhs) == 0, (m, sp.factor(lhs))
    jac = sp.diff(P, s) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, s)
    assert sp.expand(jac) == 0

    first_rows = check_nonzero_kappa_first_rows(r)

    return {
        "profile": "d=2,h=2,k=3,r=s^3(s-1),p=4,q=6,w=4,D=8",
        "membership_rows_checked": {"P": len(hp), "Q": len(hq), "W": len(hw)},
        "power_identity": "PASS, full polynomial identity",
        "jacobian_rows": "PASS for kappa=0, m=0..8 (later rows vanish by support)",
        "jacobian": "0; this is not a kappa!=0 solution",
        "nonzero_kappa_first_rows": first_rows,
    }


def check_nonzero_kappa_first_rows(r):
    """Check R_1, E_0/E_1, ODE, and top two membership rows exactly."""
    kappa, c0 = sp.symbols("kappa c0", nonzero=True)
    A0, B0, G0 = r**2, r**3, c0 * r**2
    A1 = 4 * r**2 / s**2
    B1 = 6 * r**3 / s**2
    G1 = (4 * c0 - kappa) * r**2 / s**2
    for name, value in (("A1", A1), ("B1", B1), ("G1", G1)):
        sp.Poly(value, s)

    # The z^1 coefficient of B^2-A^3 is zero.
    assert sp.cancel(2 * B0 * B1 - 3 * A0**2 * A1) == 0

    # The complete J_0 and J_1 rows for h=2, p=w=4.
    E0 = 4 * sp.diff(A0, s) * G0 - 4 * A0 * sp.diff(G0, s)
    E1 = (
        3 * sp.diff(A0, s) * G1
        - 4 * A0 * sp.diff(G1, s)
        + 4 * sp.diff(A1, s) * G0
        - 3 * A1 * sp.diff(G0, s)
    )
    assert sp.cancel(E0) == 0
    assert sp.cancel(E1 - 2 * kappa * B0) == 0

    Z = sp.cancel(G1 / G0 - A1 / A0)
    assert sp.cancel(Z + kappa / (c0 * s**2)) == 0
    assert sp.cancel(2 * r * sp.diff(Z, s) + sp.diff(r, s) * Z + kappa / c0) == 0

    # These are exactly the top two membership rows expressed as their
    # coefficient combinations and degree bounds.
    U_P = sp.expand(s**2 * A1 - 4 * A0)
    U_Q = sp.expand(s**2 * B1 - 6 * B0)
    U_W = sp.expand(s**2 * G1 - 4 * G0)
    assert U_P == 0
    assert U_Q == 0
    assert sp.expand(U_W + kappa * r**2) == 0
    assert sp.Poly(A0, s).degree() <= 12
    assert sp.Poly(B0, s).degree() <= 18
    assert sp.Poly(G0, s).degree() <= 12
    assert sp.Poly(U_P, s).degree() == -sp.oo
    assert sp.Poly(U_Q, s).degree() == -sp.oo
    assert sp.Poly(U_W, s).degree() <= 11
    return "PASS; compatible through R_1, E_0/E_1, ODE, and top two membership rows"


if __name__ == "__main__":
    print(check())
