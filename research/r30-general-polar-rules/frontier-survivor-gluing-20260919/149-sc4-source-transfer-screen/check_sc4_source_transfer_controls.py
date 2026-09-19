#!/usr/bin/env python3
"""Exact algebraic controls for the SC-4 source-transfer failure screen."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


NOTE_REL = (
    "research/r30-general-polar-rules/frontier-survivor-gluing-20260919/"
    "149-sc4-source-transfer-screen/149-sc4-source-transfer-screen.md"
)


def _main() -> dict[str, object]:
    x, y, u, v = sp.symbols("x y u v")

    # Finite non-etale control: G=(x^2,y), with a target meridian around u=0.
    G1, G2 = x**2, y
    jacobian_g = sp.expand(sp.diff(G1, x) * sp.diff(G2, y) - sp.diff(G1, y) * sp.diff(G2, x))
    if jacobian_g != 2 * x:
        raise AssertionError("G Jacobian control failed")
    if sp.expand(G1.subs(x, sp.sqrt(u)) - u) != 0 or sp.expand(G2.subs(y, v) - v) != 0:
        raise AssertionError("G target equations failed")

    # Triangular Keller automorphism and its exact inverse.
    T1, T2 = x, y + x**2
    jacobian_t = sp.expand(sp.diff(T1, x) * sp.diff(T2, y) - sp.diff(T1, y) * sp.diff(T2, x))
    if jacobian_t != 1:
        raise AssertionError("triangular Keller Jacobian control failed")
    inverse_t = (u, v - u**2)
    if sp.expand(T1.subs({x: inverse_t[0], y: inverse_t[1]}) - u) != 0:
        raise AssertionError("T inverse first identity failed")
    if sp.expand(T2.subs({x: inverse_t[0], y: inverse_t[1]}) - v) != 0:
        raise AssertionError("T inverse second identity failed")
    if sp.expand(inverse_t[0].subs({u: T1, v: T2}) - x) != 0:
        raise AssertionError("T inverse source first identity failed")
    if sp.expand(inverse_t[1].subs({u: T1, v: T2}) - y) != 0:
        raise AssertionError("T inverse source second identity failed")

    # D={uv-1=0} is smooth; its coordinate gradients have no common zero on D.
    divisor = u * v - 1
    if sp.gcd(sp.Poly(sp.diff(divisor, u), u, v), sp.Poly(sp.diff(divisor, v), u, v)).total_degree() != 0:
        raise AssertionError("D smoothness control failed")
    if sp.expand(divisor.subs({u: x, v: y + x**2}) - (x * (y + x**2) - 1)) != 0:
        raise AssertionError("triangular pullback divisor control failed")

    # Localized control L=(x,xy), invertible over x != 0 with J=x.
    L1, L2 = x, x * y
    jacobian_l = sp.expand(sp.diff(L1, x) * sp.diff(L2, y) - sp.diff(L1, y) * sp.diff(L2, x))
    if jacobian_l != x:
        raise AssertionError("localized control Jacobian failed")
    inverse_l = (u, v / u)
    if sp.cancel(L1.subs({x: inverse_l[0], y: inverse_l[1]}) - u) != 0:
        raise AssertionError("L inverse first identity failed")
    if sp.cancel(L2.subs({x: inverse_l[0], y: inverse_l[1]}) - v) != 0:
        raise AssertionError("L inverse second identity failed")
    if sp.cancel(inverse_l[0].subs({u: L1, v: L2}) - x) != 0:
        raise AssertionError("L inverse source first identity failed")
    if sp.cancel(inverse_l[1].subs({u: L1, v: L2}) - y) != 0:
        raise AssertionError("L inverse source second identity failed")

    note_path = Path(__file__).with_name("149-sc4-source-transfer-screen.md")
    note_hash = hashlib.sha256(note_path.read_bytes()).hexdigest()
    code_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    return {
        "schema": "jc2.sc4.source-transfer-controls.v1",
        "status": "PASS_EXACT_SC4_TRANSFER_CONTROLS",
        "note": NOTE_REL,
        "note_sha256": note_hash,
        "code_sha256": code_hash,
        "controls": {
            "finite_non_etale_G": {"map": "(x^2,y)", "jacobian": "2*x", "degree_over_u_nonzero": 2},
            "triangular_keller_T": {"map": "(x,y+x^2)", "jacobian": "1", "inverse": "(u,v-u^2)"},
            "smooth_divisor": "u*v-1",
            "localized_L": {"map": "(x,x*y)", "jacobian": "x", "inverse_over_x_nonzero": "(u,v/u)"},
        },
        "scope": (
            "Exact algebraic controls only. The topological failure of source "
            "transfer is recorded in the note; no source-uniform theorem or JC2 "
            "conclusion follows."
        ),
        "environment": {"python": platform.python_version(), "sympy": sp.__version__},
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--json-out",
        type=Path,
        default=Path(__file__).with_name("sc4-source-transfer-controls.json"),
    )
    args = parser.parse_args()
    receipt = _main()
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
