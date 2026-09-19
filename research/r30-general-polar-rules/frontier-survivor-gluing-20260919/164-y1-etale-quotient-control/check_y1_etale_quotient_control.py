#!/usr/bin/env python3
"""Exact finite-algebra/S3 control for the literal Y1 source.

This is deliberately not a Keller certificate.  It ties a finite etale
degree-three quotient to the literal source equation and critical image, and
records the exact source-level obstruction to consuming it as a Keller
common-source record.
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
RECEIPT = HERE / "y1-etale-quotient-control.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    P, Q, y, T, t = sp.symbols("P Q y T t")

    # Literal Y1 source.
    x = P
    q = x
    w = 1 + x * y
    r = y * (1 + x * y)
    s = y * (y * (1 + x * y) - 1)
    assert sp.expand(q - x) == 0
    assert sp.expand(w - (1 + x * y)) == 0
    assert sp.expand(r - y * (1 + x * y)) == 0
    assert sp.expand(s - (x * y**3 + y**2 - y)) == 0

    # The same boundary path used by the literal Y1 control.
    x_path = -1 / T + 1 / T**2 + t / T**3
    boundary = [
        sp.simplify(expr.subs({x: x_path, y: T}, simultaneous=True))
        for expr in (q, w, r, s)
    ]
    expected = [
        -1 / T + 1 / T**2 + t / T**3,
        1 / T + t / T**2,
        1 + t / T,
        t,
    ]
    assert all(sp.simplify(a - b) == 0 for a, b in zip(boundary, expected))
    assert [sp.limit(value, T, sp.oo) for value in boundary] == [0, 0, 1, t]

    # Source relation and exact critical image.
    F = sp.expand(P * y**3 + y**2 - y - Q)
    Fy = sp.diff(F, y)
    h = sp.expand(27 * P**2 * Q**2 - 18 * P * Q - 4 * P - 4 * Q - 1)
    discriminant = sp.factor(sp.discriminant(F, y))
    resultant = sp.factor(sp.resultant(F, Fy, y))
    assert discriminant == -h
    assert resultant == P * h

    # The inverse derivative identity makes etaleness on P*h != 0 exact.
    A = -6 * P**2 - 2 * P
    B = 9 * P**2 * Q - 7 * P - 2
    C = 3 * P * Q + 4 * P + 1
    assert sp.rem(sp.expand((A * y**2 + B * y + C) * Fy), F, y) == h

    # Non-Keller scope is explicit and behaviorally checked.
    jacobian = sp.expand(sp.diff(q, x) * sp.diff(s, y) - sp.diff(q, y) * sp.diff(s, x))
    assert jacobian == 3 * x * y**2 + 2 * y - 1
    assert jacobian != 1

    # Irreducibility/Galois certificate data.  F has degree one in Q, and
    # its coefficient of Q is -1; a Q-independent factor would be a unit.
    assert sp.Poly(F, Q).degree() == 1
    assert sp.Poly(F, y).degree() == 3
    assert sp.Poly(F, Q).coeff_monomial(Q) == -1

    # A quadratic in Q is a square only if its Q-discriminant vanishes.
    q_poly = sp.Poly(h, Q)
    q_discriminant = sp.factor(sp.discriminant(q_poly.as_expr(), Q))
    assert q_discriminant == 16 * (3 * P + 1) ** 3
    assert q_discriminant != 0

    output = {
        "status": "PASS_EXACT_LITERAL_Y1_FINITE_ETale_S3_CONTROL_WITH_SCOPE",
        "source_id": "literal-Y1-a1-q-s-source-v1",
        "source_pair": {
            "P": "q=x",
            "Q": "s=x*y^3+y^2-y",
            "jacobian": str(jacobian),
            "source_pair_is_keller": False,
        },
        "source_relation": "F=P*y^3+y^2-y-Q",
        "nonproper_divisor": "P=0",
        "critical_image": {
            "equation": "h=27*P^2*Q^2-18*P*Q-4*P-4*Q-1",
            "discriminant_y_F": "-h",
            "resultant_y_F_Fy": "P*h",
        },
        "localized_finite_etale_algebra": {
            "base": "C[P,Q,1/(P*h)]",
            "presentation": "base[y]/(F)",
            "rank": 3,
            "derivative_certificate": "(A*y^2+B*y+C)*F_y == h mod F",
        },
        "finite_quotient": {
            "group": "S3",
            "action": "natural degree-three action",
            "reason": "irreducible cubic with nonsquare discriminant",
            "pi1_quotient": "pi1(U) ->> S3",
        },
        "first_unsupported_bridge": (
            "Transfer this literal non-Keller finite quotient to a genuine "
            "Keller source whose branch locus is contained in its nonproper "
            "divisor, with based Gamma/H paths and retained labels."
        ),
        "nonclaims": [
            "This is not a Keller pair or a JC2 counterexample.",
            "No based Hurwitz path assignment is certified.",
            "No H_fill quotient or source-uniform independence theorem follows.",
            "The synthetic common-record fixture remains unrealized.",
        ],
    }
    RECEIPT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))
    print("checker_sha256=" + sha256(Path(__file__)))
    print("receipt_sha256=" + sha256(RECEIPT))
    print("python=" + platform.python_version())


if __name__ == "__main__":
    main()
