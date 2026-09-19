#!/usr/bin/env python3
"""Exact replay for the total-degree-two Keller component note.

This is a behavioral checker for the displayed parameterization and controls,
not a proof by sampling of the component theorem in the accompanying note.
All coefficients are exact rationals; the independent Keller certifier checks
the four inverse identities on the controls.
"""
from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp

# The independent certifier lives one directory above this lane.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from keller_pair_certificates import certify_keller_pair  # noqa: E402


x, y, U, V = sp.symbols("x y U V")


def parameterized_pair(S, M, lam, p0, q0):
    """Build (1) from exact matrix entries.

    S and M are row-major 2x2 matrices with determinant one.
    """
    a, b, c, d = S
    p, r, q, u = M
    L = sp.expand(a*x + b*y)
    T = sp.expand(c*x + d*y)
    Tlam = sp.expand(T + lam*L**2)
    P = sp.expand(p*L + r*Tlam + p0)
    Q = sp.expand(q*L + u*Tlam + q0)
    return P, Q


def check_symbolic_parameterization() -> None:
    # Use determinant-one charts, so no numerical or floating assumptions enter.
    a, b, c, p, r, q, lam, p0, q0 = sp.symbols(
        "a b c p r q lam p0 q0")
    d = (1 + b*c)/a
    u = (1 + r*q)/p
    L = a*x + b*y
    T = c*x + d*y
    Tlam = T + lam*L**2
    P = sp.expand(p*L + r*Tlam + p0)
    Q = sp.expand(q*L + u*Tlam + q0)
    jac = sp.factor(sp.diff(P, x)*sp.diff(Q, y)
                    - sp.diff(P, y)*sp.diff(Q, x))
    assert jac == 1, jac

    # The inverse displayed in the note, checked as polynomial identities.
    Linv = sp.expand(u*(U - p0) - r*(V - q0))
    Tlam_inv = sp.expand(-q*(U - p0) + p*(V - q0))
    Tinv = sp.expand(Tlam_inv - lam*Linv**2)
    xinv = sp.factor(d*Linv - b*Tinv)
    yinv = sp.factor(-c*Linv + a*Tinv)
    assert sp.expand(xinv.subs({U: P, V: Q}, simultaneous=True) - x) == 0
    assert sp.expand(yinv.subs({U: P, V: Q}, simultaneous=True) - y) == 0
    assert sp.expand(P.subs({x: xinv, y: yinv}, simultaneous=True) - U) == 0
    assert sp.expand(Q.subs({x: xinv, y: yinv}, simultaneous=True) - V) == 0


def check_top_quadratic_equations() -> None:
    a, b, c, d, e, f = sp.symbols("a b c d e f")
    P2 = a*x**2 + b*x*y + c*y**2
    Q2 = d*x**2 + e*x*y + f*y**2
    jac2 = sp.Poly(sp.expand(sp.diff(P2, x)*sp.diff(Q2, y)
                            - sp.diff(P2, y)*sp.diff(Q2, x)), x, y)
    assert jac2.coeff_monomial(x**2) == 2*(a*e - b*d)
    assert jac2.coeff_monomial(x*y) == 4*(a*f - c*d)
    assert jac2.coeff_monomial(y**2) == 2*(b*f - c*e)


def check_exact_controls() -> list[dict]:
    controls = [
        # Generic quadratic, nontrivial source and target frames.
        ((1, 2, 3, 7), (1, 4, 2, 9), sp.Integer(3), 5, -7),
        # Degree drop: P is a coordinate and Q is quadratic.
        ((1, 0, 0, 1), (1, 0, 0, 1), sp.Integer(2), 0, 0),
        # Coordinate-swapped triangular orientation.
        ((1, 0, 0, 1), (0, -1, 1, 0), -sp.Integer(1), 2, 3),
        # Rational parameter and a nontrivial source shear.
        ((1, 2, 0, 1), (1, 0, 5, 1), sp.Rational(1, 2), -3, 4),
    ]
    rows = []
    for S, M, lam, p0, q0 in controls:
        P, Q = parameterized_pair(S, M, lam, p0, q0)
        jac = sp.expand(sp.diff(P, x)*sp.diff(Q, y)
                        - sp.diff(P, y)*sp.diff(Q, x))
        assert jac == 1
        result, _ = certify_keller_pair(P, Q)
        assert result["status"] == "CERTIFIED_POLYNOMIAL_AUTOMORPHISM"
        assert result["generic_degree"] == 1
        rows.append({"P": str(P), "Q": str(Q),
                     "inverse_identities_verified": result[
                         "inverse_identities_verified"]})
    return rows


def main() -> None:
    check_symbolic_parameterization()
    check_top_quadratic_equations()
    rows = check_exact_controls()
    print("PASS degree-two Keller component exact replay")
    print(sp.pretty(sp.Integer(len(rows))) + " independent QQ controls")
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
