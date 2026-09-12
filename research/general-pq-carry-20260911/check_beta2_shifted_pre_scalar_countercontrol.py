#!/usr/bin/env python3
"""Exact replay of the beta-two shifted pre-scalar countercontrol.

The calculation is a finite negative control.  It is not a search for a
Keller map and it does not certify a universal implication.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import sympy as sp


def main() -> None:
    z, D, u = sp.symbols("z D u")
    checks = 0

    def require(value: object, label: str) -> None:
        nonlocal checks
        if not bool(value):
            raise AssertionError(label)
        checks += 1

    scalar = sp.series(
        (1 + u) ** sp.Rational(1, 2) * (1 + u / 4), u, 0, 4
    ).removeO().expand()
    require(scalar.coeff(u, 0) == 1, "constant scalar coefficient")
    require(scalar.coeff(u, 1) == sp.Rational(3, 4),
            "linear scalar coefficient")
    require(scalar.coeff(u, 2) == 0, "quadratic scalar cancellation")
    require(scalar.coeff(u, 3) == sp.Rational(1, 32),
            "first non-polynomial scalar coefficient")

    reports = []
    for d in range(2, 7):
        # The concrete generic-looking monic root keeps the replay fully
        # exact while avoiding a symbolic expansion whose size is irrelevant
        # to the order claim.
        # Omitting D^(d-1) keeps D=t^2 as the normalized approximate root of
        # F(D), rather than moving that coefficient into a different root.
        G = D ** d + sum((j + 2) * D ** j for j in range(d - 1))
        e = sp.Integer(-4)
        a = sp.Integer(3)
        G_at_infinity = sp.expand(z ** d * G.subs(D, 1 / z))
        u_at_infinity = sp.expand(
            e * z ** (2 * d) / G_at_infinity ** 2
        )
        shifted_factor = sp.sqrt(1 + u_at_infinity) * (
            1 + u_at_infinity / 4
        )
        expression = sp.series(
            z ** (-3 * d) * G_at_infinity ** 3 * shifted_factor,
            z, 0, 3 * d + 1,
        ).removeO().expand()
        bad_orders = [
            k for k in range(1, 2 * d + 1)
            if expression.coeff(z, k) != 0
        ]
        require(not bad_orders, f"zero rows d={d}")
        require(expression.coeff(z, 3 * d) == -2,
                f"first tail coefficient d={d}")
        F = sp.expand(G ** 2 + e)
        factors = sp.factor_list(F)[1]
        require(any(multiplicity % 2 for _, multiplicity in factors),
                f"non-square shifted polynomial d={d}")
        # The scalar coefficient is a=3 and e=-4, so 3e/4=-a; this is the
        # polynomial cancellation used in the note.
        require(sp.Rational(3, 4) * e == -a,
                f"shift relation d={d}")
        reports.append({
            "d": d,
            "pre_scalar_zero_through": 2 * d,
            "first_tail_order": 3 * d,
            "first_tail_coefficient": -2,
        })

    result = {
        "status": "pass",
        "assertions": checks,
        "reports": reports,
        "scope": (
            "exact beta=2 constant-digit shifted family for p=2d,q=3d, "
            "d=2,...,6; finite negative control only"
        ),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "independent_review": False,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
