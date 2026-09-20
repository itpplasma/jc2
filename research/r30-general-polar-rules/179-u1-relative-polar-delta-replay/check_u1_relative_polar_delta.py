#!/usr/bin/env python3
"""Exact local replay for the U1 relative-polar/delta identity."""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parent
s, v = sp.symbols("s v")


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def order_at_zero(expr: sp.Expr) -> int | None:
    expr = sp.expand(expr)
    if expr == 0:
        return None
    poly = sp.Poly(expr, s)
    return min(power[0] for power, coefficient in poly.terms() if coefficient != 0)


def polar_order(f: sp.Expr) -> int | None:
    result = sp.resultant(sp.Poly(f, v), sp.Poly(sp.diff(f, v), v), v)
    return order_at_zero(result)


def transverse_order(f: sp.Expr) -> int:
    section = sp.Poly(sp.expand(f.subs(s, 0)), v)
    check(section.as_expr() != 0, "s is not a component of f")
    return min(power[0] for power, coefficient in section.terms() if coefficient != 0)


def binomial_delta(p: int, q: int) -> int:
    d = gcd(p, q)
    numerator = p * q - p - q + d
    check(numerator % 2 == 0, "binomial delta integrality")
    return numerator // 2


def check_identity(f: sp.Expr, branches: int, expected_delta: int, label: str) -> dict:
    m = transverse_order(f)
    J = polar_order(f)
    check(J is not None, f"{label}: finite polar intersection")
    check((J - m + branches) % 2 == 0, f"{label}: parity")
    delta = (J - m + branches) // 2
    check(delta == expected_delta, f"{label}: delta")
    return {"label": label, "J": J, "m": m, "b": branches, "delta": delta}


def main() -> None:
    results: list[dict] = []

    # Binomial family v^2+s^k: J=k, m=2, b=gcd(2,k), delta=floor(k/2).
    for k in range(1, 9):
        f = v**2 + s**k
        branches = gcd(2, k)
        results.append(check_identity(f, branches, k // 2, f"v^2+s^{k}"))

    # The ramified/non-Morse control from the guidance.
    ramified = v**4 / 4 - s**2 * v
    results.append(check_identity(ramified, 2, 3, "v^4/4-s^2*v"))
    check(results[-1]["J"] == 8, "ramified J=8")
    check(results[-1]["m"] == 4, "ramified m=4")
    check(results[-1]["b"] == 2, "ramified b=2")
    check(results[-1]["delta"] != results[-1]["J"] // 2, "ramified shortcut is false")

    # Family v^m/m-s^k*v: one v branch plus gcd(m-1,k) binomial branches.
    family_results = []
    for m in range(2, 8):
        for k in range(1, 6):
            f = v**m / sp.Integer(m) - s**k * v
            d = gcd(m - 1, k)
            branches = 1 + d
            delta = binomial_delta(m - 1, k) + k
            family_results.append(check_identity(f, branches, delta, f"m={m},k={k}"))
            check(family_results[-1]["J"] == m * k, "family J=m*k")

    # Smooth germ, a reduced repeated-polar-factor example, and a reducible
    # node all pass the identity at their actual hypotheses.
    results.append(check_identity(v - s, 1, 0, "smooth-v-s"))
    repeated_polar = v**3 + s**4  # f_v=3v^2 has a repeated polar factor.
    results.append(check_identity(repeated_polar, 1, 3, "repeated-polar-v^3+s^4"))
    reducible = v**2 - s**2
    results.append(check_identity(reducible, 2, 1, "reducible-node-v^2-s^2"))

    # Invalid strata are detected rather than silently assigned a finite J.
    nonreduced = v**2
    check(polar_order(nonreduced) is None, "nonreduced common polar component")
    forbidden_s = s * (v + s)
    check(sp.expand(forbidden_s.subs(s, 0)) == 0, "s is a component")
    check(sp.gcd(forbidden_s, sp.diff(forbidden_s, v)) == s,
          "s-component gives a common polar component")

    receipt = {
        "status": "PASS_EXACT_U1_RELATIVE_POLAR_DELTA_WITH_SCOPE",
        "binomial_controls": results[:8],
        "ramified_control": results[8],
        "family_control_count": len(family_results),
        "family_control_first": family_results[0],
        "family_control_last": family_results[-1],
        "extra_controls": results[9:],
        "invalid_strata": ["nonreduced", "s-component", "infinite/common polar"],
        "scope": [
            "local reduced germs with finite polar intersection",
            "exact binomial and family controls",
            "no all-branch RNS/Keller source adapter",
            "no global polar-capacity or JC2 conclusion",
        ],
        "first_unsupported_bridge": (
            "local relative-polar identity -> complete actual-source branch adapter "
            "including vertical, nonreduced, infinite and missing-boundary strata"
        ),
    }
    (ROOT / "u1-relative-polar-delta-receipt.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8"
    )
    print(receipt["status"])


if __name__ == "__main__":
    main()
