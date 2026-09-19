#!/usr/bin/env python3
"""Exact replay of the opposite-face full-J(P,Q) coupling.

The checker uses literal x-leading source bands for the rectangles
[0,4]x[0,6] and [0,2*m]x[0,3*m].  It verifies the first transformed
Jacobian coefficient, odd-scale impossibility for [3,3]/[3,2,1], and the
even-scale face survivors H0=beta*A0**(m/2).  It does not claim a full Keller
pair from a compatible leading face and does not use generic rank.
"""
from __future__ import annotations

import sympy as sp


u, tau = sp.symbols("u tau")
beta = sp.symbols("beta", nonzero=True)


def generic_leading_identity(m: int) -> None:
    """Lower x-bands cancel from the first transformed-Jacobian row."""
    a = sp.symbols("a0:6")
    h = sp.symbols(f"h0:{3*m}")
    p = sp.symbols("p0:7")
    q = sp.symbols(f"q0:{3*m + 1}")
    A = sum(a[i] * u**i for i in range(6)) + u**6
    H = sum(h[i] * u**i for i in range(3*m)) + beta * u**(3*m)
    P1 = sum(p[i] * u**i for i in range(7))
    Q1 = sum(q[i] * u**i for i in range(3*m + 1))
    P = tau**-4 * (A + tau * P1)
    Q = tau**(-2*m) * (H + tau * Q1)
    J_tau_u = sp.expand(
        sp.diff(P, tau) * sp.diff(Q, u)
        - sp.diff(P, u) * sp.diff(Q, tau)
    )
    leading = sp.expand(J_tau_u * tau**(2*m + 5)).subs(tau, 0)
    expected = 2 * (m * sp.diff(A, u) * H - 2 * A * sp.diff(H, u))
    assert sp.expand(leading - expected) == 0


def profile_polynomials() -> tuple[sp.Expr, sp.Expr]:
    # Distinct exact roots make the [3,3] and [3,2,1] profiles literal.
    A33 = sp.expand((u - 1)**3 * (u - 2)**3)
    A321 = sp.expand((u - 1)**3 * (u - 2)**2 * (u - 3))
    return A33, A321


def odd_profile_impossibility(A: sp.Expr, m: int) -> None:
    """Solve the exact leading-face coefficient equations with beta=1."""
    assert m % 2 == 1
    h = sp.symbols(f"h0:{3*m}")
    H = sum(h[i] * u**i for i in range(3*m)) + u**(3*m)
    equations = sp.Poly(
        sp.expand(m * sp.diff(A, u) * H - 2 * A * sp.diff(H, u)), u
    ).all_coeffs()
    assert sp.solve(equations, h, dict=True) == []

    # The exact local valuation obstruction is visible directly from the
    # factor multiplicities: 2*ord(H)=m*ord(A) is necessary at every root.
    factors = sp.factor_list(A, u)[1]
    assert any((m * multiplicity) % 2 for _, multiplicity in factors)


def even_face_survivor(A: sp.Expr, m: int) -> None:
    """Check H=beta*A^(m/2), including degree and the full leading identity."""
    assert m % 2 == 0
    H = sp.expand(beta * A**(m // 2))
    assert sp.degree(A, u) == 6
    assert sp.degree(H, u) == 3 * m
    assert sp.Poly(H, u).LC() == beta
    assert sp.expand(m * sp.diff(A, u) * H - 2 * A * sp.diff(H, u)) == 0


def support_face_check(A: sp.Expr, H: sp.Expr, m: int) -> None:
    """Embed the bands in their literal x-leading monomial rectangles."""
    x, y = sp.symbols("x y")
    P_face = sp.expand(x**4 * A.subs(u, y))
    Q_face = sp.expand(x**(2*m) * H.subs(u, y))
    for monomial, coefficient in sp.Poly(P_face, x, y).terms():
        i, j = monomial
        assert 0 <= i <= 4 and 0 <= j <= 6
        assert coefficient != 0
    for monomial, coefficient in sp.Poly(Q_face, x, y).terms():
        i, j = monomial
        assert 0 <= i <= 2*m and 0 <= j <= 3*m
        assert coefficient != 0


def main() -> int:
    for m in (1, 2, 3, 4):
        generic_leading_identity(m)
    A33, A321 = profile_polynomials()
    for m in (1, 3, 5):
        odd_profile_impossibility(A33, m)
        odd_profile_impossibility(A321, m)
    for m in (2, 4):
        even_face_survivor(A33, m)
        even_face_survivor(A321, m)
        support_face_check(A33, beta * A33**(m // 2), m)
        support_face_check(A321, beta * A321**(m // 2), m)

    print("PASS q=3 opposite-face full Keller leading coupling")
    print("odd m=1,3,5: [3,3] and [3,2,1] impossible at nonzero Q corner")
    print("even m=2,4: H0=beta*A0^(m/2) survives the leading row")
    print("lower Keller rows, degree drops, and source bridge: OPEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
