#!/usr/bin/env python3
"""Exact controls for the smooth retained-companion corollary."""
from __future__ import annotations

import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
NOTE = HERE / "189-smooth-companion-rigidity.md"
RECEIPT = HERE / "smooth-companion-rigidity-receipt.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hurwitz_no_finite_branch(degree: int) -> dict[str, int]:
    assert degree >= 1
    infinity_bound = degree - 1
    rhs_bound = -2 * degree + infinity_bound
    if degree >= 2:
        assert rhs_bound < -2
    return {
        "degree": degree,
        "infinity_ramification_upper_bound": infinity_bound,
        "2g_minus_2_upper_bound": rhs_bound,
    }


def main() -> None:
    started = time.monotonic()
    s, t = sp.symbols("s t")

    # The power-cover model has a finite critical point whenever e>1, so it
    # cannot be a no-finite-ramification component of a smooth companion.
    power_models = []
    for e in (1, 2, 3, 5):
        derivative = sp.factor(sp.diff(s**e, s))
        if e == 1:
            assert derivative == 1
        else:
            assert derivative.subs(s, 0) == 0
        power_models.append({"e": e, "derivative": str(derivative)})

    degree_bounds = [hurwitz_no_finite_branch(n) for n in (1, 2, 3, 7)]
    # A degree-two or higher connected component cannot be unramified over all
    # finite points; only degree one survives the smooth-companion filter.
    assert degree_bounds[0]["2g_minus_2_upper_bound"] == -2
    assert all(item["2g_minus_2_upper_bound"] < -2 for item in degree_bounds[1:])

    # The retained degree identity is independent of the component splitting.
    mu = 9
    missing_degree = 5
    component_degrees = [1, 1, 1, 1]
    assert sum(component_degrees) == mu - missing_degree
    assert all(n == 1 for n in component_degrees)

    profiles = [
        {"name": "smooth-selected", "m": 1, "e": 4, "k": 1, "b": 0},
        {"name": "singular-selected", "m": 2, "e": 2, "k": 1, "b": 1},
    ]
    for profile in profiles:
        bound = profile["e"] * profile["k"] * (profile["m"] - 1)
        assert 0 <= profile["b"] <= bound
    assert profiles[0]["b"] == 0

    # Behavioral mutation: a positive correction on a smooth selected branch
    # violates the reviewed point-correction inequality.
    bad_smooth = {"m": 1, "e": 4, "k": 1, "b": 1}
    assert bad_smooth["b"] > bad_smooth["e"] * bad_smooth["k"] * (bad_smooth["m"] - 1)

    receipt = {
        "schema": "jc2.smooth-companion-rigidity-receipt.v1",
        "status": "PASS_EXACT_SMOOTH_COMPANION_RIGIDITY_CONTROLS",
        "power_cover_models": power_models,
        "degree_bounds": degree_bounds,
        "retained_degree_control": {
            "mu": mu,
            "missing_degree": missing_degree,
            "component_degrees": component_degrees,
        },
        "correction_profiles": profiles,
        "bad_smooth_profile_rejected": True,
        "scope": "curve/arithmetic controls only; no source-uniform adapter or JC2 conclusion",
        "note_sha256": sha256(NOTE),
        "checker_sha256": sha256(Path(__file__)),
        "python": sys.version,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.monotonic() - started, 6),
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(receipt["status"])
    print("note_sha256=" + receipt["note_sha256"])
    print("checker_sha256=" + receipt["checker_sha256"])
    print("receipt_sha256=" + sha256(RECEIPT))


if __name__ == "__main__":
    main()
