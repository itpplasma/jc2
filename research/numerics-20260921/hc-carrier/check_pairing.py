#!/usr/bin/env python3
"""Exact paired-source-intersection check for the frozen H_C passport.

This checker tests one carrier datum only: the affine intersection matrix of
two labelled source-component pairs.  The displayed carrier is an actual
arrangement in A^2, not a claimed Keller source of degree seven.
"""

from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parent
PASSPORT = json.loads((ROOT / "passport.json").read_text(encoding="utf-8"))


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def orbit(gens):
    seen = {0}
    todo = [0]
    while todo:
        x = todo.pop()
        for g in gens:
            if g[x] not in seen:
                seen.add(g[x])
                todo.append(g[x])
    return seen


def signed_contains(weights, target):
    values = {0}
    for weight in weights:
        values = {value + sign * weight for value in values for sign in (-1, 0, 1)}
    return target in values


def passport_checks():
    h = PASSPORT
    m = h["mu"]
    assert h["source_sha256"] == "8a950c40f8af3469449b838f5a4ec2ef80c0dadf52b2000fc7dec4d32cf4b420"
    assert sum(h["p1"]) + sum(h["p2"]) + h["r"] == m - 1
    assert h["n"] == 1 + h["r"]
    assert len(h["A1"]) == len(h["A2"]) == h["n"]
    assert h["leak"] == h["n"] - len(set(h["A1"]) & set(h["A2"])) > h["r"]
    assert signed_contains(h["p1"], h["n"])
    assert signed_contains(h["p2"], h["n"])
    generators = tuple(tuple(h[key]) for key in ("a1", "b1", "a2", "b2"))
    assert len(orbit(generators)) == m
    assert compose(generators[0], generators[1]) == compose(generators[1], generators[0])
    assert compose(generators[2], generators[3]) == compose(generators[3], generators[2])


def direct_affine_carrier():
    x, y = sp.symbols("x y")
    # All four displayed carrier curves are affine lines, hence have A^1
    # normalizations.  The same-family crossings are incidental intrinsic
    # node controls and are not part of the paired datum.
    first = (y, x)
    second = (x - 1, y - 1)
    matrix = sp.zeros(2)
    points = {}
    jacobians = {}
    for i, line in enumerate(first):
        for j, curve in enumerate(second):
            roots = sp.solve((line, curve), (x, y), dict=True)
            if roots:
                assert len(roots) == 1
                root = (roots[0][x], roots[0][y])
                matrix[i, j] = 1
                points[(i, j)] = root
                jac = sp.det(sp.Matrix([
                    [sp.diff(line, x), sp.diff(line, y)],
                    [sp.diff(curve, x), sp.diff(curve, y)],
                ]))
                jacobians[(i, j)] = sp.simplify(jac.subs(roots[0]))
                assert jacobians[(i, j)] != 0
            else:
                assert sp.solve((line, curve), (x, y), dict=True) == []
    assert matrix == sp.eye(2)
    assert points == {(0, 0): (sp.Integer(1), sp.Integer(0)),
                      (1, 1): (sp.Integer(0), sp.Integer(1))}
    assert jacobians[(0, 0)] == -1 and jacobians[(1, 1)] == 1

    # The omitted same-family intersections are the transverse points (0,0)
    # and (1,1), consistent with allowing intrinsic target nodes.
    assert sp.solve((first[0], first[1]), (x, y), dict=True) == [{x: 0, y: 0}]
    assert sp.solve((second[0], second[1]), (x, y), dict=True) == [{x: 1, y: 1}]
    assert sp.det(sp.Matrix([[sp.diff(first[0], x), sp.diff(first[0], y)],
                             [sp.diff(first[1], x), sp.diff(first[1], y)]])) == -1
    assert sp.det(sp.Matrix([[sp.diff(second[0], x), sp.diff(second[0], y)],
                             [sp.diff(second[1], x), sp.diff(second[1], y)]])) == 1
    return matrix, points


def controls(matrix):
    # Changing the second family to two vertical lines destroys the prescribed
    # I_2 record.
    mutated = sp.zeros(2)
    x, y = sp.symbols("x y")
    first = (y, x)
    changed_second = (x - 1, x - 2)
    for i, line in enumerate(first):
        for j, curve in enumerate(changed_second):
            mutated[i, j] = int(bool(sp.solve((line, curve), (x, y), dict=True)))
    assert mutated == sp.Matrix([[1, 1], [0, 0]])
    assert mutated != matrix
    # Deliberately swap the two second-family labels: the carrier relation is
    # still integral, but its prescribed node pairing becomes anti-diagonal.
    swapped = matrix[:, [1, 0]]
    assert swapped == sp.Matrix([[0, 1], [1, 0]])
    assert swapped != matrix
    # A label mutation removes the fixed passport leak, so it is not the
    # frozen hit being tested.
    h = PASSPORT
    assert h["n"] - len(set(h["A1"]) & set(h["A1"])) == 0 <= h["r"]


def main():
    passport_checks()
    affine, points = direct_affine_carrier()
    controls(affine)
    payload = {
        "status": "PASS scoped uncoupled affine countercontrol",
        "mu": PASSPORT["mu"],
        "r": PASSPORT["r"],
        "A1": PASSPORT["A1"],
        "A2": PASSPORT["A2"],
        "leak": PASSPORT["leak"],
        "affine_intersection_matrix": [[int(v) for v in row] for row in affine.tolist()],
        "source_points": {str(k): [str(v) for v in point] for k, point in points.items()},
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "scope": "explicit A2 arrangement uncoupled from the finite passport; no Keller map or degree-seven cover realization",
    }
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    payload["result_sha256"] = hashlib.sha256(encoded.encode()).hexdigest()
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
