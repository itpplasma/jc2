#!/usr/bin/env python3
"""Clean-room oracle for the frozen passport plus one paired carrier datum.

No project checker or SymPy is imported.  The affine equations are evaluated
directly over Fraction.  The oracle checks only the paired affine intersection
matrix; it does not add a boundary matrix or a second carrier datum.
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform


ROOT = Path(__file__).resolve().parent


def comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def orbit(gens):
    seen = {0}
    todo = [0]
    while todo:
        point = todo.pop()
        for generator in gens:
            image = generator[point]
            if image not in seen:
                seen.add(image)
                todo.append(image)
    return seen


def signed_values(weights):
    values = {0}
    for weight in weights:
        values = {value + sign * weight for value in values for sign in (-1, 0, 1)}
    return values


def affine_intersections(line_centres=(0, 1)):
    # Coefficients (A,B,C) represent A*x+B*y+C=0.  The first family is
    # y=0,x=0 and the second is x=1,y=1; all four curves are A^1 lines.
    first = ((0, 1, 0), (1, 0, 0))
    second = ((1, 0, -1), (0, 1, -1))
    matrix = []
    points = {}
    jacobians = {}
    for i, (a1, b1, c1) in enumerate(first):
        row = []
        for j, (a2, b2, c2) in enumerate(second):
            determinant = a1 * b2 - a2 * b1
            if determinant:
                row.append(1)
                points[(i, j)] = (Fraction(b1 * c2 - b2 * c1, determinant),
                                  Fraction(c1 * a2 - c2 * a1, determinant))
                jacobians[(i, j)] = Fraction(determinant)
            else:
                row.append(0)
        matrix.append(row)
    return matrix, points, jacobians


def carrier_checks():
    matrix, points, jacobians = affine_intersections()
    assert matrix == [[1, 0], [0, 1]]
    assert points == {(0, 0): (Fraction(1), Fraction(0)),
                      (1, 1): (Fraction(0), Fraction(1))}
    assert jacobians == {(0, 0): Fraction(-1), (1, 1): Fraction(1)}
    # The incidental same-family crossings (0,0) and (1,1) are transverse;
    # they can represent intrinsic target nodes and are not part of M.
    assert (0, 0) != (1, 1)
    assert 0 * 0 - 1 * 1 == -1
    assert 1 * 1 - 0 * 0 == 1

    return matrix, points


def passport_checks(data):
    assert data["source_sha256"] == "8a950c40f8af3469449b838f5a4ec2ef80c0dadf52b2000fc7dec4d32cf4b420"
    assert data["mu"] == 7 and data["r"] == 0 and data["n"] == 1
    assert data["p1"] == [1] and data["p2"] == [1, 4]
    assert data["A1"] == [6] and data["A2"] == [5] and data["leak"] == 1
    assert sum(data["p1"]) + sum(data["p2"]) + data["r"] == data["mu"] - 1
    assert data["n"] - len(set(data["A1"]) & set(data["A2"])) > data["r"]
    assert data["n"] in signed_values(data["p1"])
    assert data["n"] in signed_values(data["p2"])
    generators = [tuple(data[name]) for name in ("a1", "b1", "a2", "b2")]
    assert len(orbit(generators)) == data["mu"]
    assert comp(generators[0], generators[1]) == comp(generators[1], generators[0])
    assert comp(generators[2], generators[3]) == comp(generators[3], generators[2])


def mutation_checks():
    changed = []
    first = ((0, 1, 0), (1, 0, 0))
    second = ((1, 0, -1), (1, 0, -2))
    for a1, b1, c1 in first:
        row = []
        for a2, b2, c2 in second:
            row.append(int(a1 * b2 - a2 * b1 != 0))
        changed.append(row)
    assert changed == [[1, 1], [0, 0]]
    assert changed != [[1, 0], [0, 1]]
    swapped = [[0, 1], [1, 0]]
    assert swapped != [[1, 0], [0, 1]]


def main():
    data = json.loads((ROOT / "passport.json").read_text(encoding="utf-8"))
    passport_checks(data)
    matrix, points = carrier_checks()
    mutation_checks()
    # This is deliberately an obstruction to coupling, not a hidden claim
    # that the A^2 carrier realizes the degree-seven cover.  The carrier
    # datum contains no map from its four curve labels to the four sheet
    # permutations, so it cannot alter the already verified finite hit.
    assert set(data["A1"]) != set(data["A2"])
    payload = {
        "status": "PASS scoped uncoupled affine countercontrol",
        "mu": data["mu"],
        "r": data["r"],
        "passport_leak": data["leak"],
        "affine_intersection_matrix": matrix,
        "source_points": {str(key): [str(value) for value in point]
                          for key, point in points.items()},
        "coupling": "absent: carrier equations do not map to passport permutations",
        "python": platform.python_version(),
    }
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    payload["result_sha256"] = hashlib.sha256(encoded.encode()).hexdigest()
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
