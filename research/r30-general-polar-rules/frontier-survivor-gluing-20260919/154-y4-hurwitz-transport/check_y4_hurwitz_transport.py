#!/usr/bin/env python3
"""Exact replay of the bounded Y4 Hurwitz-transport rank control.

The frozen record is synthetic.  It exercises the signed/unimodular Hurwitz
column convention, local equal-transposition relations, exact transport, and
the resulting dependence.  It is not a source-faithful Y_a braid computation
and must not be read as one.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Iterable, Sequence


ROOT = Path(__file__).resolve().parent
NOTE = ROOT / "154-y4-hurwitz-transport.md"
RECEIPT = ROOT / "y4-hurwitz-transport.json"
N = 3
D = 5

# One-based labels are used in the record; internal vectors use zero-based
# coordinates.  The tuple is transitive on the three sheets.
BASE_TRANSPOSITIONS = ((1, 2), (2, 3), (1, 2), (2, 3), (1, 2))

# Each H operation is (kind, zero-based adjacent index, expected pairing).
# The final S operation is an orientation flip of column five.  The four
# paths terminate in equal unoriented adjacent transpositions.
PATHS = (
    {
        "name": "z1",
        "ops": (("H", 1, -1),),
        "cluster": (0, 1),
        "expected_transpositions": ((1, 2), (1, 2), (1, 3), (2, 3), (1, 2)),
        "expected_relation": (1, 0, -1, 0, 0),
    },
    {
        "name": "z2",
        "ops": (("H", 2, -1),),
        "cluster": (1, 2),
        "expected_transpositions": ((1, 2), (2, 3), (2, 3), (1, 3), (1, 2)),
        "expected_relation": (0, 1, 0, -1, 0),
    },
    {
        "name": "z3",
        "ops": (("H", 3, -1),),
        "cluster": (2, 3),
        "expected_transpositions": ((1, 2), (2, 3), (1, 2), (1, 2), (1, 3)),
        "expected_relation": (0, 0, 1, 0, -1),
    },
    {
        "name": "z4",
        "ops": (("H", 0, -1), ("H", 1, 1), ("H", 1, -1), ("H", 2, 1), ("S", 4, 0)),
        "cluster": (3, 4),
        "expected_transpositions": ((2, 3), (2, 3), (2, 3), (1, 2), (1, 2)),
        "expected_relation": (1, 1, 0, -1, -1),
    },
)


def root(transposition: tuple[int, int]) -> tuple[int, ...]:
    a, b = (value - 1 for value in transposition)
    result = [0] * N
    result[a] += 1
    result[b] -= 1
    return tuple(result)


def dot(left: Sequence[int], right: Sequence[int]) -> int:
    return sum(a * b for a, b in zip(left, right))


def apply_transposition(transposition: tuple[int, int], value: int) -> int:
    a, b = transposition
    if value == a:
        return b
    if value == b:
        return a
    return value


def conjugate(
    conjugating: tuple[int, int], transposition: tuple[int, int]
) -> tuple[int, int]:
    image = tuple(apply_transposition(conjugating, value) for value in transposition)
    return tuple(image)  # type: ignore[return-value]


def identity(size: int) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(int(row == column) for column in range(size)) for row in range(size))


def matrix_multiply(
    left: tuple[tuple[int, ...], ...], right: tuple[tuple[int, ...], ...]
) -> tuple[tuple[int, ...], ...]:
    rows = len(left)
    inner = len(right)
    columns = len(right[0])
    return tuple(
        tuple(sum(left[row][k] * right[k][column] for k in range(inner)) for column in range(columns))
        for row in range(rows)
    )


def hurwitz_matrix(index: int, pairing: int) -> tuple[tuple[int, ...], ...]:
    """Return H with Q_new=Q_old H for (alpha,beta)->(beta,alpha-c beta)."""

    matrix = [list(row) for row in identity(D)]
    matrix[index][index] = 0
    matrix[index][index + 1] = 1
    matrix[index + 1][index] = 1
    matrix[index + 1][index + 1] = -pairing
    return tuple(tuple(row) for row in matrix)


def sign_matrix(index: int) -> tuple[tuple[int, ...], ...]:
    matrix = [list(row) for row in identity(D)]
    matrix[index][index] = -1
    return tuple(tuple(row) for row in matrix)


def matrix_vector(
    matrix: tuple[tuple[int, ...], ...], vector: Sequence[int]
) -> tuple[int, ...]:
    return tuple(sum(entry * value for entry, value in zip(row, vector)) for row in matrix)


def transpose(matrix: Sequence[Sequence[int]]) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(row[column] for row in matrix) for column in range(len(matrix[0])))


def determinant(matrix: Sequence[Sequence[int]]) -> Fraction:
    work = [[Fraction(value) for value in row] for row in matrix]
    size = len(work)
    result = Fraction(1)
    for column in range(size):
        pivot = next((row for row in range(column, size) if work[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result = -result
        pivot_value = work[column][column]
        result *= pivot_value
        for row in range(column + 1, size):
            factor = work[row][column] / pivot_value
            for entry in range(column + 1, size):
                work[row][entry] -= factor * work[column][entry]
    return result


def rank(matrix: Sequence[Sequence[int]]) -> int:
    if not matrix:
        return 0
    work = [[Fraction(value) for value in row] for row in matrix]
    rows = len(work)
    columns = len(work[0])
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        pivot_value = work[pivot_row][column]
        work[pivot_row] = [value / pivot_value for value in work[pivot_row]]
        for row in range(rows):
            if row == pivot_row or not work[row][column]:
                continue
            factor = work[row][column]
            work[row] = [a - factor * b for a, b in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def matrix_to_lists(matrix: Iterable[Iterable[int]]) -> list[list[int]]:
    return [list(row) for row in matrix]


def root_matrix(roots: Sequence[Sequence[int]]) -> tuple[tuple[int, ...], ...]:
    return transpose(roots)


def run_record() -> dict:
    base_roots = tuple(root(transposition) for transposition in BASE_TRANSPOSITIONS)
    q_matrix = root_matrix(base_roots)
    current_transpositions = BASE_TRANSPOSITIONS
    current_roots = base_roots
    path_results = []

    for path in PATHS:
        transpositions = BASE_TRANSPOSITIONS
        roots = base_roots
        transport = identity(D)
        operation_records = []
        for operation in path["ops"]:
            kind, index, expected_pairing = operation
            if kind == "H":
                actual_pairing = dot(roots[index], roots[index + 1])
                if actual_pairing != expected_pairing:
                    raise AssertionError(
                        f"{path['name']}: H{index + 1} pairing {actual_pairing} != {expected_pairing}"
                    )
                old_first = transpositions[index]
                old_second = transpositions[index + 1]
                transpositions_list = list(transpositions)
                transpositions_list[index] = old_second
                transpositions_list[index + 1] = conjugate(old_second, old_first)
                transpositions = tuple(transpositions_list)

                roots_list = list(roots)
                roots_list[index] = roots[index + 1]
                roots_list[index + 1] = tuple(
                    left - actual_pairing * right
                    for left, right in zip(roots[index], roots[index + 1])
                )
                roots = tuple(roots_list)
                local_matrix = hurwitz_matrix(index, actual_pairing)
                if determinant(local_matrix) not in (Fraction(1), Fraction(-1)):
                    raise AssertionError(f"{path['name']}: non-unimodular H matrix")
                transport = matrix_multiply(transport, local_matrix)
                operation_records.append(
                    {
                        "kind": "H",
                        "one_based_index": index + 1,
                        "pairing": actual_pairing,
                        "matrix": matrix_to_lists(local_matrix),
                    }
                )
            elif kind == "S":
                if expected_pairing != 0:
                    raise AssertionError(f"{path['name']}: malformed S operation")
                roots_list = list(roots)
                roots_list[index] = tuple(-value for value in roots[index])
                roots = tuple(roots_list)
                local_matrix = sign_matrix(index)
                if determinant(local_matrix) not in (Fraction(1), Fraction(-1)):
                    raise AssertionError(f"{path['name']}: non-unimodular S matrix")
                transport = matrix_multiply(transport, local_matrix)
                operation_records.append(
                    {
                        "kind": "S",
                        "one_based_index": index + 1,
                        "matrix": matrix_to_lists(local_matrix),
                    }
                )
            else:
                raise AssertionError(f"{path['name']}: unknown operation {kind}")

        if transpositions != path["expected_transpositions"]:
            raise AssertionError(f"{path['name']}: final transposition record changed")
        if matrix_multiply(q_matrix, transport) != root_matrix(roots):
            raise AssertionError(f"{path['name']}: Q*M does not equal transported roots")
        first, second = path["cluster"]
        if set(transpositions[first]) != set(transpositions[second]):
            raise AssertionError(f"{path['name']}: final cluster is not one transposition")
        if roots[first] == roots[second]:
            local_relation = [0] * D
            local_relation[first] = 1
            local_relation[second] = -1
        elif roots[first] == tuple(-value for value in roots[second]):
            local_relation = [0] * D
            local_relation[first] = 1
            local_relation[second] = 1
        else:
            raise AssertionError(f"{path['name']}: cluster roots are not equal up to sign")
        transported = matrix_vector(transport, local_relation)
        if tuple(transported) != path["expected_relation"]:
            raise AssertionError(f"{path['name']}: unexpected transported relation")
        if matrix_vector(q_matrix, transported) != (0, 0, 0):
            raise AssertionError(f"{path['name']}: Qr is not zero")
        path_results.append(
            {
                "name": path["name"],
                "operations": operation_records,
                "final_transpositions": [list(pair) for pair in transpositions],
                "local_relation": local_relation,
                "transport_matrix": matrix_to_lists(transport),
                "transported_relation": list(transported),
                "Qr": [0, 0, 0],
            }
        )

    # The base transpositions connect all sheets, so the root matrix has rank
    # N-1.  The four relation rows are deliberately one over the kernel
    # dimension, with a nontrivial dependence involving every row.
    relation_rows = [entry["transported_relation"] for entry in path_results]
    dependency = [1, 1, 1, -1]
    dependency_sum = tuple(
        sum(coefficient * row[column] for coefficient, row in zip(dependency, relation_rows))
        for column in range(D)
    )
    q_rank = rank(q_matrix)
    relation_rank = rank(relation_rows)
    if q_rank != N - 1:
        raise AssertionError(f"base Q rank {q_rank} != {N - 1}")
    if relation_rank != D - q_rank:
        raise AssertionError("transported relations do not span the kernel in this control")
    if dependency_sum != (0, 0, 0, 0, 0):
        raise AssertionError("explicit relation dependence failed")

    return {
        "schema": "jc2.y4.hurwitz-transport.v1",
        "result": "PASS_EXACT_SYNTHETIC_HURWITZ_DEPENDENCE_CONTROL",
        "scope": {
            "N": N,
            "d": D,
            "base_transpositions": [list(pair) for pair in BASE_TRANSPOSITIONS],
            "base_Q": matrix_to_lists(q_matrix),
            "base_Q_rank": q_rank,
            "kernel_dimension": D - q_rank,
        },
        "paths": path_results,
        "aggregate": {
            "relation_count": len(relation_rows),
            "relation_rank": relation_rank,
            "dependency_coefficients": dependency,
            "dependency_sum": list(dependency_sum),
            "all_Qr_zero": True,
            "all_transport_matrices_unimodular": True,
        },
        "interpretation": {
            "candidate_count": "d-N+2=4",
            "kernel_bound": "d-N+1=3",
            "meaning": "The four exact transported relations are dependent and span the three-dimensional root kernel.",
            "first_unsupported_bridge": "No source-level retained-label theorem has been supplied that rules out or controls this dependence for an actual Y_a/Keller source.",
        },
        "nonclaims": [
            "This is a synthetic transposition record, not an actual boundary parametrization or braid computation from Y_a.",
            "It does not prove source-uniform transport independence or a JC2 contradiction.",
            "It does not use or establish the finite-normalizer hypotheses of the projection packet.",
        ],
    }


def main() -> None:
    result = run_record()
    result["code_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result["note_sha256"] = hashlib.sha256(NOTE.read_bytes()).hexdigest() if NOTE.exists() else None
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if "--write-receipt" in __import__("sys").argv:
        RECEIPT.write_text(encoded, encoding="utf-8")
    print(encoded, end="")


if __name__ == "__main__":
    main()
