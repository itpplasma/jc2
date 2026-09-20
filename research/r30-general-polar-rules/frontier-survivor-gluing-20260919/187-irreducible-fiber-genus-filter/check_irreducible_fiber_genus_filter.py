#!/usr/bin/env python3
"""Exact controls for the scoped irreducible-fiber genus filter."""
from __future__ import annotations

import json

import sympy as sp


def jacobian(P: sp.Expr, Q: sp.Expr, x: sp.Symbol, y: sp.Symbol) -> sp.Expr:
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))


def main() -> None:
    x, y, t, r = sp.symbols("x y t r")

    # Linear automorphism: every P-c fiber is an affine line.
    P1, Q1 = x, y
    assert jacobian(P1, Q1, x, y) == 1
    assert sp.expand(P1.subs({x: t, y: 0}) - r) == t - r

    # A nonlinear automorphism family.  With T=x+y^2, P=y+T^2, Q=-T,
    # every P-c fiber is parametrized polynomially by T.
    T = x + y**2
    P2, Q2 = y + T**2, -T
    assert jacobian(P2, Q2, x, y) == 1
    y_of_t = r - t**2
    x_of_t = t - y_of_t**2
    assert sp.expand(P2.subs({x: x_of_t, y: y_of_t}) - r) == 0
    assert sp.expand(Q2.subs({x: x_of_t, y: y_of_t}) + t) == 0

    # Reducible-fiber/non-Keller control: P=xy has C* generic fiber and
    # P=0 has two irreducible factors, hence nu_P=1.
    P3, Q3 = x * y, y
    assert sp.factor(P3) == x * y
    assert sp.factor(P3 - r) == x * y - r
    assert jacobian(P3, Q3, x, y) == y
    nu_p = 2 - 1
    n_inf = 2
    N = 0
    pic0_rank = N + n_inf - nu_p - 1
    assert pic0_rank == 0

    controls = [
        {"name": "linear_automorphism", "jacobian": "1", "fiber_genus": 0},
        {"name": "nonlinear_graph_automorphism", "jacobian": "1", "fiber_genus": 0},
        {
            "name": "reducible_non_keller",
            "jacobian": str(jacobian(P3, Q3, x, y)),
            "nu_P": nu_p,
            "pic0_rank": pic0_rank,
        },
    ]
    print(
        json.dumps(
            {
                "schema": "jc2.irreducible_fiber_genus_filter_controls.v1",
                "status": "PASS_EXACT_IRREDUCIBLE_FIBER_GENUS_CONTROLS",
                "controls": controls,
                "scope": "controls only; Kaliman reduction and genus>=2 obstruction remain open",
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
