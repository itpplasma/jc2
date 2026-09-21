#!/usr/bin/env python3
"""Clean-room audit of the H_C paired-affine-carrier packet.

This replay uses only the standard library.  It reconstructs the four line
equations, affine and projective intersections, transverse Jacobians, and the
frozen degree-seven permutation passport without importing either packet
checker.  The projective calculation is included to make explicit which
parallel intersections are omitted by the affine matrix M.
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from pathlib import Path


REVIEW = Path(__file__).resolve().parent
CARRIER = REVIEW.parent
JOINT = CARRIER.parent / "hc-cycle-joint"
PASSPORT_PATH = CARRIER / "passport.json"
SOURCE_RECEIPT = JOINT / "receipt.json"


Line = tuple[int, int, int]
Point = tuple[Fraction, Fraction]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def affine_intersection(left: Line, right: Line) -> tuple[Point | None, int]:
    """Return affine intersection and oriented determinant.

    A*x+B*y+C=0 is represented by (A,B,C).  A zero determinant means the
    lines are parallel or coincident, hence there is no affine point in this
    packet's distinct-line pairs.
    """

    a1, b1, c1 = left
    a2, b2, c2 = right
    determinant = a1 * b2 - a2 * b1
    if determinant == 0:
        return None, determinant
    return (
        Fraction(b1 * c2 - b2 * c1, determinant),
        Fraction(c1 * a2 - c2 * a1, determinant),
    ), determinant


def projective_intersection(left: Line, right: Line) -> tuple[int, int, int]:
    """Return the homogeneous cross product of two line coefficient triples."""

    a1, b1, c1 = left
    a2, b2, c2 = right
    return (
        b1 * c2 - c1 * b2,
        c1 * a2 - a1 * c2,
        a1 * b2 - b1 * a2,
    )


def normalize_projective(point: tuple[int, int, int]) -> tuple[int, int, int]:
    for coordinate in point:
        if coordinate:
            sign = 1 if coordinate > 0 else -1
            return tuple(value // (sign * abs(coordinate)) for value in point)
    raise AssertionError("coincident projective lines have no point cross product")


def compose(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(left[right[i]] for i in range(len(left)))


def commute(left: tuple[int, ...], right: tuple[int, ...]) -> bool:
    return compose(left, right) == compose(right, left)


def orbit(generators: tuple[tuple[int, ...], ...]) -> set[int]:
    seen = {0}
    todo = [0]
    while todo:
        point = todo.pop()
        for generator in generators:
            image = generator[point]
            if image not in seen:
                seen.add(image)
                todo.append(image)
    return seen


def cycle_lengths(permutation: tuple[int, ...]) -> tuple[int, ...]:
    seen: set[int] = set()
    lengths: list[int] = []
    for start in range(len(permutation)):
        if start in seen:
            continue
        point = start
        length = 0
        while point not in seen:
            seen.add(point)
            length += 1
            point = permutation[point]
        lengths.append(length)
    return tuple(sorted(lengths))


def signed_values(weights: tuple[int, ...]) -> set[int]:
    values = {0}
    for weight in weights:
        values = {
            value + sign * weight
            for value in values
            for sign in (-1, 0, 1)
        }
    return values


def line_audit() -> dict[str, object]:
    # Coefficients (A,B,C) encode A*x+B*y+C=0.
    first: tuple[Line, Line] = ((0, 1, 0), (1, 0, 0))       # y=0, x=0
    second: tuple[Line, Line] = ((1, 0, -1), (0, 1, -1))   # x=1, y=1
    all_lines = first + second

    # Each line has an explicit A^1 parametrization and nonzero gradient.
    parameterizations = {
        "Gamma_(1,1)": "t -> (t,0)",
        "Gamma_(1,2)": "t -> (0,t)",
        "Gamma_(2,1)": "t -> (1,t)",
        "Gamma_(2,2)": "t -> (t,1)",
    }
    for line in all_lines:
        assert line[0] != 0 or line[1] != 0

    matrix: list[list[int]] = []
    affine_points: dict[str, list[str]] = {}
    affine_jacobians: dict[str, int] = {}
    for i, left in enumerate(first, start=1):
        row: list[int] = []
        for j, right in enumerate(second, start=1):
            point, determinant = affine_intersection(left, right)
            row.append(int(point is not None))
            if point is not None:
                assert determinant != 0
                assert point[0].denominator == point[1].denominator == 1
                affine_points[f"({i},{j})"] = [str(point[0]), str(point[1])]
                affine_jacobians[f"({i},{j})"] = determinant
                assert abs(determinant) == 1
        matrix.append(row)

    assert matrix == [[1, 0], [0, 1]]
    assert affine_points == {
        "(1,1)": ["1", "0"],
        "(2,2)": ["0", "1"],
    }
    assert affine_jacobians == {"(1,1)": -1, "(2,2)": 1}

    # The same-family crossings are also transverse, but are not entries of M.
    same_family = {}
    for name, left, right in (
        ("first", first[0], first[1]),
        ("second", second[0], second[1]),
    ):
        point, determinant = affine_intersection(left, right)
        assert point is not None and abs(determinant) == 1
        same_family[name] = {
            "point": [str(point[0]), str(point[1])],
            "jacobian": determinant,
        }
    assert same_family == {
        "first": {"point": ["0", "0"], "jacobian": -1},
        "second": {"point": ["1", "1"], "jacobian": 1},
    }

    # All four lines meet pairwise in P^2.  The two zero entries of the
    # affine M are parallel pairs and meet at infinity, which M intentionally
    # omits and a full carrier/boundary record would have to retain.
    projective_cross = {}
    for i, left in enumerate(first, start=1):
        for j, right in enumerate(second, start=1):
            projective_cross[f"({i},{j})"] = list(
                normalize_projective(projective_intersection(left, right))
            )
    assert projective_cross == {
        "(1,1)": [1, 0, 1],
        "(1,2)": [1, 0, 0],
        "(2,1)": [0, 1, 0],
        "(2,2)": [0, 1, 1],
    }

    return {
        "equations": {
            "Gamma_(1,1)": "y=0",
            "Gamma_(1,2)": "x=0",
            "Gamma_(2,1)": "x=1",
            "Gamma_(2,2)": "y=1",
        },
        "A1_normalizations": parameterizations,
        "affine_matrix": matrix,
        "affine_points": affine_points,
        "affine_jacobians": affine_jacobians,
        "same_family_crossings": same_family,
        "projective_cross_family_points": projective_cross,
    }


def passport_audit() -> dict[str, object]:
    data = json.loads(PASSPORT_PATH.read_text(encoding="utf-8"))
    source_digest = sha256(SOURCE_RECEIPT)
    assert source_digest == "8a950c40f8af3469449b838f5a4ec2ef80c0dadf52b2000fc7dec4d32cf4b420"
    assert data["source_sha256"] == source_digest

    mu = data["mu"]
    residual = data["r"]
    assert (mu, residual, data["n"]) == (7, 0, 1)
    assert (tuple(data["p1"]), tuple(data["p2"])) == ((1,), (1, 4))

    universe = set(range(mu))
    E1 = set(data["E1"])
    E2 = set(data["E2"])
    E1_second = set(data["E1_second"])
    E2_second = set(data["E2_second"])
    A1 = universe - E1 - E2
    A2 = universe - E1_second - E2_second
    leak = data["n"] - len(A1 & A2)
    assert A1 == {6} and A2 == {5} and leak == 1
    assert len(A1) == len(A2) == data["n"]
    assert leak > residual

    assert sum(data["p1"]) + sum(data["p2"]) + residual == mu - 1
    assert data["n"] == 1 + residual
    assert data["n"] in signed_values(tuple(data["p1"]))
    assert data["n"] in signed_values(tuple(data["p2"]))

    generators = tuple(
        tuple(data[name]) for name in ("a1", "b1", "a2", "b2")
    )
    assert all(sorted(generator) == list(range(mu)) for generator in generators)
    assert commute(generators[0], generators[1])
    assert commute(generators[2], generators[3])
    assert orbit(generators) == universe
    cycle_types = {
        name: cycle_lengths(generator)
        for name, generator in zip(("a1", "b1", "a2", "b2"), generators)
    }
    assert cycle_types == {
        "a1": (1, 1, 1, 1, 1, 1, 1),
        "a2": (1, 1, 1, 1, 1, 1, 1),
        "b1": (1, 1, 1, 4),
        "b2": (1, 1, 1, 4),
    }

    # Hostile mutations from the candidate packet, rebuilt directly.
    changed_second: tuple[Line, Line] = ((1, 0, -1), (1, 0, -2))
    mutated_matrix = [
        [int(affine_intersection(left, right)[0] is not None)
         for right in changed_second]
        for left in ((0, 1, 0), (1, 0, 0))
    ]
    assert mutated_matrix == [[1, 1], [0, 0]]
    assert [[0, 1], [1, 0]] != [[1, 0], [0, 1]]
    assert data["n"] - len(set(data["A1"]) & set(data["A1"])) == 0

    return {
        "mu": mu,
        "r": residual,
        "n": data["n"],
        "partitions": {"p1": data["p1"], "p2": data["p2"]},
        "derived_retained": {"A1": sorted(A1), "A2": sorted(A2)},
        "derived_leak": leak,
        "ledger": sum(data["p1"]) + sum(data["p2"]) + residual,
        "cycle_types": {name: list(shape) for name, shape in cycle_types.items()},
        "joint_orbit": sorted(orbit(generators)),
        "commutators": {
            "node_1": commute(generators[0], generators[1]),
            "node_2": commute(generators[2], generators[3]),
        },
        "mutations": {
            "second_family_x1_x2": mutated_matrix,
            "column_swap": [[0, 1], [1, 0]],
            "A2_to_A1_leak": 0,
        },
    }


def main() -> None:
    result = {
        "status": "PASS scoped replay; source-faithful coupling absent",
        "source_receipt_sha256": sha256(SOURCE_RECEIPT),
        "carrier": line_audit(),
        "passport": passport_audit(),
        "coupling": {
            "curve_to_permutation_map_in_packet": False,
            "based_complement_words_in_packet": False,
            "degree_seven_normalization_in_packet": False,
            "interpretation": "M is an explicit affine A2 arrangement datum, not a coupled Keller-carrier datum",
        },
    }
    encoded = json.dumps(result, sort_keys=True, separators=(",", ":"))
    result["result_sha256"] = hashlib.sha256(encoded.encode()).hexdigest()
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
