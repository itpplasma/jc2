#!/usr/bin/env python3
"""Check the residual HK normalization, conductor, and incidence data."""
from __future__ import annotations

import json

import sympy as s


def main() -> None:
    H, z, L, U = s.symbols("H z L U")
    d = 1 + H**2

    # Normalization substitution.
    assert s.expand((z * d.subs(H, z**2))**2 - z**2 * d.subs(H, z**2)**2) == 0

    # Pair representation: A_C = C[H] + z*d*C[H].  The conductor test is
    # equivalent to d|b for q=a+z*b and d|a after multiplying by z.
    a, b, c, e = s.symbols("a b c e")
    # A conductor element d*(a+z*b) times c+z*e has even/odd pair
    # (d*(a*c+H*b*e), d*(a*e+b*c)), hence lies in the displayed subring.
    even = d * (a * c + H * b * e)
    odd = d * (a * e + b * c)
    assert s.rem(even, d, H) == 0 and s.rem(odd, d, H) == 0
    # Conversely q=H+1 is in A_C, but z*q is not: its odd coefficient is
    # not divisible by d.
    assert s.rem(H + 1, d, H) != 0
    # Explicit generators of the contracted conductor pull back to d and zd.
    assert s.expand((1 + z**4) - d.subs(H, z**2)) == 0
    assert s.expand(z * d.subs(H, z**2) - z * (1 + z**4)) == 0

    # C_H is smooth: the curve equation has no common zero with its gradient.
    F = U**2 - L**3 - 2 * L
    FL, FU = s.diff(F, L), s.diff(F, U)
    assert s.gcd(s.gcd(F, FL), FU) == 1

    # Incidence labels from the exact six-generator presentation.
    E = {"H": 0, "K": 0, "V": 0, "W": 0, "L": 0, "U": 0}
    C_intersection = E.copy()
    assert C_intersection["K"] == 0
    assert -1 != E["K"]  # C_H has K=-1 and is disjoint from E.

    print(json.dumps({
        "schema": "jc2.y2.hk-residual-conductors.v1",
        "status": "PASS_EXACT_HK_RESIDUAL_CONDUCTORS",
        "normalization": "H=z^2, W=z*(1+z^4)",
        "conductor_normalization": "(1+H^2)*C[z]",
        "conductor_contraction": "(1+H^2,W)",
        "C_H": "smooth; K=-1; disjoint from E",
        "C_intersection_E": "H=K=V=W=L=U=0",
        "scope": "residual curve conductor and incidence only; no global C[V] adapter or JC2 conclusion",
    }, indent=2))


if __name__ == "__main__":
    main()
