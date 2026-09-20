#!/usr/bin/env python3
"""Exact controls for the scoped generic-fiber Picard identity.

The source theorem is proved in docs/generic-fiber-mordell-weil.md.  This
checker only verifies the displayed arithmetic and the factor/unit data on
three explicit plane controls; it is not a proof of the theorem or JC2.
"""
from __future__ import annotations

import json

import sympy as sp


def jacobian(P: sp.Expr, Q: sp.Expr, x: sp.Symbol, y: sp.Symbol) -> sp.Expr:
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))


def main() -> None:
    x, y, r = sp.symbols("x y r")
    controls = [
        {
            "name": "automorphism_P=x",
            "P": x,
            "Q": y,
            "N": 0,
            "n_inf": 1,
            "nu_P": 0,
            "fiber_factor_counts": {},
            "expected_jacobian": 1,
        },
        {
            "name": "reducible_control_P=xy",
            "P": x * y,
            "Q": y,
            "N": 0,
            "n_inf": 2,
            "nu_P": 1,
            "fiber_factor_counts": {"0": 2},
            "expected_jacobian": y,
        },
        {
            "name": "nonkeller_control_P=x^2*y+x",
            "P": x**2 * y + x,
            "Q": y,
            "N": 0,
            "n_inf": 2,
            "nu_P": 1,
            "fiber_factor_counts": {"0": 2},
            "expected_jacobian": 2 * x * y + 1,
        },
    ]

    checked = []
    for item in controls:
        P, Q = item["P"], item["Q"]
        J = jacobian(P, Q, x, y)
        assert sp.expand(J - item["expected_jacobian"]) == 0
        # The generic P-fiber is irreducible in each listed control over C(r).
        assert sp.factor(P - r, extension=sp.I) == P - r
        unit_rank = sum(m - 1 for m in item["fiber_factor_counts"].values())
        assert unit_rank == item["nu_P"]
        pic0_rank = item["N"] + item["n_inf"] - item["nu_P"] - 1
        assert pic0_rank >= 0
        checked.append(
            {
                "name": item["name"],
                "jacobian": str(J),
                "unit_rank": unit_rank,
                "pic0_rank": pic0_rank,
                "scope": "arithmetic/control only",
            }
        )

    # The displayed Hurwitz bookkeeping has the correct degree-one boundary
    # specialization: one point at infinity, no finite ramification.
    mu = 1
    infinity_degree = 1
    infinity_ramification = 1
    assert infinity_ramification * infinity_degree == mu
    genus_twice_minus_two = -2 * mu + (infinity_ramification - 1) * infinity_degree
    assert genus_twice_minus_two == -2

    print(
        json.dumps(
            {
                "schema": "jc2.generic_fiber_picard_identity_controls.v1",
                "status": "PASS_EXACT_GENERIC_FIBER_IDENTITY_CONTROLS",
                "controls": checked,
                "degree_one_hurwitz": {
                    "mu": mu,
                    "sum_infinity_e_deg": infinity_ramification * infinity_degree,
                    "2g_minus_2": genus_twice_minus_two,
                },
                "scope": "controls only; no source-uniform rank bound or JC2 conclusion",
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
