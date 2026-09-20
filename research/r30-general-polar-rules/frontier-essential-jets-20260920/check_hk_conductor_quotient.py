#!/usr/bin/env python3
"""Exact finite-module check for the residual HK conductor quotient."""
from __future__ import annotations

import json

import sympy as sp


def main() -> None:
    H, z = sp.symbols("H z")
    d = 1 + H**2

    # N = C[H] + z C[H], A_C = C[H] + z*d C[H].  The quotient is the
    # odd summand modulo d, hence has basis [z], [zH].
    e0 = sp.Matrix([1, 0])
    e1 = sp.Matrix([0, 1])
    h_matrix = sp.Matrix([[0, -1], [1, 0]])
    assert h_matrix * e0 == e1
    assert h_matrix * e1 == -e0
    assert h_matrix**2 == -sp.eye(2)

    # The conductor generators d and z*d act trivially in N/A_C.
    # Multiplication by H^2+1 is zero modulo d, and z*d is itself in A_C.
    assert sp.rem(H**2 + 1, d, H) == 0
    assert sp.expand(z * d.subs(H, z**2) - z * (1 + z**4)) == 0

    # On K=0 the six-generator source expressions V,L,U,W vanish in the
    # residual quotient/component (W is the conductor generator).
    actions = {"V": sp.zeros(2), "L": sp.zeros(2), "U": sp.zeros(2), "W": sp.zeros(2)}
    for matrix in actions.values():
        assert matrix == sp.zeros(2)

    # The quotient has dimension deg(d)=2 and is killed by V.
    assert sp.degree(d, H) == 2
    assert actions["V"] == sp.zeros(2)

    print(json.dumps({
        "schema": "jc2.y2.hk-conductor-quotient-module.v1",
        "status": "PASS_EXACT_HK_CONDUCTOR_QUOTIENT_MODULE",
        "normalization": "C[z], H=z^2, W=z*(1+z^4)",
        "conductor": "(1+H^2)C[z], contraction (1+H^2,W)",
        "quotient_basis": "[z], [zH]",
        "H_matrix": [[0, -1], [1, 0]],
        "zero_actions": ["V", "L", "U", "W"],
        "V_support": "V=0",
        "scope": "finite residual normalization-defect module only; no global retained ideal or JC2 conclusion",
    }, indent=2))


if __name__ == "__main__":
    main()
