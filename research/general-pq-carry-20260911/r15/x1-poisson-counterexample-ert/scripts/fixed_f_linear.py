#!/usr/bin/env python3
"""Exact fixed-F linear mate searches in B_n with left-kernel witnesses."""
from __future__ import annotations

from fractions import Fraction
import argparse
import json
from pathlib import Path

from poisson_engine import add_term, bracket, pair_is_zero, pair_rows


TEMPLATES = {
    "q_plus_r_plus_w": [(1, 0, 0, 1), (0, 1, 0, 1), (0, 0, 1, 1)],
    "q_r_plus_qw_plus_rw": [(1, 1, 0, 1), (1, 0, 1, 1), (0, 1, 1, 1)],
    "q_plus_2r_plus_3w_plus_q2r_plus_wr2": [
        (1, 0, 0, 1), (0, 1, 0, 2), (0, 0, 1, 3),
        (1, 2, 0, 1), (0, 2, 1, 1),
    ],
    "qr_plus_q2r2_plus_wq_plus_wr": [
        (1, 1, 0, 1), (2, 2, 0, 1), (1, 0, 1, 1), (0, 1, 1, 1),
    ],
    "mixed_nonhomogeneous": [
        (2, 0, 0, 1), (0, 2, 0, -1), (1, 1, 0, 2),
        (1, 0, 1, 1), (0, 1, 1, -2),
    ],
}


def make_f(terms):
    out = ({}, {})
    for qdeg, rdeg, wpart, coeff in terms:
        out = add_term(out, qdeg, rdeg, wpart, coeff)
    return out


def row_label(key):
    part, qdeg, rdeg = key
    return f"{'w' if part else '1'}:q^{qdeg}r^{rdeg}"


def linear_system(f, n, qcap, rcap):
    columns = []
    names = []
    for wpart in (0, 1):
        for qdeg in range(qcap + 1):
            for rdeg in range(rcap + 1):
                names.append(f"{'w' if wpart else '1'}q{qdeg}r{rdeg}")
                columns.append(pair_rows(bracket(f, (({(qdeg, rdeg): Fraction(1)} if not wpart else {}), ({(qdeg, rdeg): Fraction(1)} if wpart else {})), n)))
    supports = set().union(*(set(column) for column in columns)) | {(0, 0, 0)}
    supports = sorted(supports)
    index = {key: i for i, key in enumerate(supports)}
    matrix = [[Fraction(0) for _ in columns] for _ in supports]
    for j, column in enumerate(columns):
        for key, value in column.items():
            matrix[index[key]][j] = value
    rhs = [Fraction(1) if key == (0, 0, 0) else Fraction(0) for key in supports]
    return supports, names, matrix, rhs


def inconsistency_certificate(matrix, rhs, names, supports):
    rows = [list(row) + [rhs[i]] for i, row in enumerate(matrix)]
    combinations = []
    for i in range(len(rows)):
        c = [Fraction(0)] * len(rows)
        c[i] = Fraction(1)
        combinations.append(c)
    rank = 0
    for col in range(len(names)):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        combinations[rank], combinations[pivot] = combinations[pivot], combinations[rank]
        factor = rows[rank][col]
        rows[rank] = [x / factor for x in rows[rank]]
        combinations[rank] = [x / factor for x in combinations[rank]]
        for i in range(len(rows)):
            if i == rank or not rows[i][col]:
                continue
            factor = rows[i][col]
            rows[i] = [a - factor * b for a, b in zip(rows[i], rows[rank])]
            combinations[i] = [a - factor * b for a, b in zip(combinations[i], combinations[rank])]
        rank += 1
    for i, row in enumerate(rows):
        if all(value == 0 for value in row[:-1]) and row[-1]:
            weights = {
                row_label(supports[j]): str(value)
                for j, value in enumerate(combinations[i]) if value
            }
            return {
                "result": "EXACT_NO_MATE",
                "certificate": {
                    "linear_combination_of_rows": weights,
                    "zero_coefficient_side": True,
                    "right_hand_side": str(row[-1]),
                },
            }
    return {"result": "CONSISTENT_OR_UNCERTIFIED"}


def run(n, qcap, rcap):
    outputs = []
    for name, terms in TEMPLATES.items():
        f = make_f(terms)
        supports, names, matrix, rhs = linear_system(f, n, qcap, rcap)
        outcome = inconsistency_certificate(matrix, rhs, names, supports)
        outcome.update({
            "n": n,
            "fixed_F": name,
            "q_cap": qcap,
            "r_cap": rcap,
            "normal_form_equations": len(supports),
            "G_variables": len(names),
            "nonzero_matrix_entries": sum(bool(x) for row in matrix for x in row),
        })
        outputs.append(outcome)
    return outputs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", nargs="+", type=int, default=[2, 4, 6])
    parser.add_argument("--q-cap", type=int, default=4)
    parser.add_argument("--r-cap", type=int, default=4)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {
        "result": "PASS",
        "algorithm": "exact Fraction sparse normal-form linear algebra",
        "supports": list(TEMPLATES),
        "records": [record for n in args.n for record in run(n, args.q_cap, args.r_cap)],
        "scope": "named fixed-F families and named finite G cap; no unbounded conclusion",
    }
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
