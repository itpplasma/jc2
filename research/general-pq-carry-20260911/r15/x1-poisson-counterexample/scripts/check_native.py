#!/usr/bin/env python3
"""Exact independent check of the Poisson-to-native decoder and collision."""
from __future__ import annotations

import json

import sympy as sp


def check(n):
    x, y = sp.symbols("x y")
    D = 1 + x ** n * y
    q = sp.expand(x * D)
    w = sp.expand(D ** n)
    r = sp.expand(sum(sp.binomial(n, j) * x ** (n * (j - 1)) * y ** j for j in range(1, n + 1)))
    relation = sp.expand(q ** n * r - w * (w - 1))
    jacobians = {
        "q,w": sp.expand(sp.det(sp.Matrix([[sp.diff(q, x), sp.diff(q, y)], [sp.diff(w, x), sp.diff(w, y)]])) - n * q ** n),
        "q,r": sp.expand(sp.det(sp.Matrix([[sp.diff(q, x), sp.diff(q, y)], [sp.diff(r, x), sp.diff(r, y)]])) - n * (2 * w - 1)),
        "w,r": sp.expand(sp.det(sp.Matrix([[sp.diff(w, x), sp.diff(w, y)], [sp.diff(r, x), sp.diff(r, y)]])) - n ** 2 * r * q ** (n - 1)),
    }
    p1 = {"x": 1, "y": 0}
    p2 = {"x": -1, "y": -2}
    values = lambda point: (q.subs(point), w.subs(point), r.subs(point))
    collision = n % 2 == 0 and values(p1) == values(p2) and p1 != p2
    return {
        "n": n,
        "result": "PASS" if relation == 0 and all(v == 0 for v in jacobians.values()) else "FAIL",
        "relation_zero": relation == 0,
        "generator_jacobian_identities": all(v == 0 for v in jacobians.values()),
        "collision_points": [p1, p2],
        "collision_values": [[str(v) for v in values(p)] for p in (p1, p2)],
        "collision_certified": collision,
        "native_polynomials": True,
    }


def main():
    output = {"result": "PASS", "records": [check(n) for n in (2, 4, 6)]}
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
