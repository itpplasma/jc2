#!/usr/bin/env python3
"""Independent Singular replay of the omitted C0=0 fourfold chart."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("local_polar", HERE / "local_polar.py")
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load local_polar.py")
local_polar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(local_polar)


def global_substitution(a, d, e, b, C0, C1, C2, D0):
    """Translate local fourfold coefficients back to packet-13 globals."""
    u = local_polar.u
    v = u - a
    A0 = sp.expand(v**4 * (v**2 + d * v + e))
    b2 = b
    b1 = -2 * a * b
    b0 = a**2 * b
    c2 = C2 + 38 * a**3 - 18 * a**2 * d + 6 * a * e
    c1 = C1 - 2 * a * C2 - 24 * a**4 + 14 * a**3 * d - 6 * a**2 * e
    c0 = C0 - a * C1 + a**2 * C2 + 6 * a**5 - 4 * a**4 * d + 2 * a**3 * e
    d0 = D0 + a * b
    return A0, {
        local_polar.b0: b0,
        local_polar.b1: b1,
        local_polar.b2: b2,
        local_polar.c0: c0,
        local_polar.c1: c1,
        local_polar.c2: c2,
        local_polar.d0: d0,
    }


# Both examples have b*e != 0 and nonzero packet-13 leakage.
A0_7, sub_7 = global_substitution(0, 0, 1, 1, 0, 0, 0, 1)
assert sub_7[local_polar.b1] + sub_7[local_polar.d0] == 1
assert local_polar.I_alpha(A0_7, 0, params=(), subs=sub_7) == 7

A0_9, sub_9 = global_substitution(1, 0, 1, 1, 0, 0, 0, 0)
assert sub_9[local_polar.b1] + sub_9[local_polar.d0] == -1
assert local_polar.I_alpha(A0_9, 1, params=(), subs=sub_9) == 9

print("PASS omitted C0=0 fourfold chart: exact local intersections 7 and 9")
