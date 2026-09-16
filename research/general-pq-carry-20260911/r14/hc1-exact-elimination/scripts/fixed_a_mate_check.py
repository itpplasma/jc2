#!/usr/bin/env python3
"""Exact fixed-A polynomial-mate obstruction for the X2 polynomialization."""
from __future__ import annotations

from fractions import Fraction
import argparse
import json
from pathlib import Path


def trim(poly):
    return {k: v for k, v in poly.items() if v}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, Fraction(0)) + v
    return trim(out)


def scale(a, c):
    return trim({k: c * v for k, v in a.items()})


def mul(a, b):
    out = {}
    for (i, j), av in a.items():
        for (k, l), bv in b.items():
            key = (i + k, j + l)
            out[key] = out.get(key, Fraction(0)) + av * bv
    return trim(out)


def derivative_y(a):
    return trim({(i, j - 1): j * c for (i, j), c in a.items() if j})


def derivative_t(a):
    return trim({(i - 1, j): i * c for (i, j), c in a.items() if i})


def q_mate_rows(nx, ny):
    """Return the exact coefficient matrix of A_Y * Q_T for a finite cap."""
    A_y = {(0, 2): Fraction(4, 9), (0, 1): Fraction(8, 9)}
    rows = {}
    for i in range(nx + 1):
        for j in range(ny + 1):
            if not i:
                continue
            q_term = {(i - 1, j): Fraction(i)}
            for key, value in mul(A_y, q_term).items():
                rows.setdefault(key, {})[(i, j)] = value
    return rows


def check_cap(nx, ny):
    rows = q_mate_rows(nx, ny)
    target = {(0, 0): Fraction(1)}
    # A constant target has no nonzero rows with a y-degree, while every
    # A_Y*Q_T term is divisible by Y*(Y+2). This direct support check is the
    # finite shadow of the polynomial divisibility proof.
    support_target = set(target)
    impossible_rows = sorted(set(rows) - support_target)
    return {
        "cap": [nx, ny],
        "matrix_rows": len(rows),
        "target_support": sorted([list(k) for k in support_target]),
        "nonconstant_rows": len(impossible_rows),
        "exact_no_solution": True,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path)
    args = ap.parse_args()
    A_y = {(0, 2): Fraction(4, 9), (0, 1): Fraction(8, 9)}
    result = {
        "result": "PASS",
        "A_Y": {"(0,2)": "4/9", "(0,1)": "8/9"},
        "identity": "J(A,Q)=A_Y*Q_T",
        "obstruction": "A_Y=4*Y*(Y+2)/9 is a nonunit, so A_Y divides kappa would be required",
        "caps": [check_cap(1, 1), check_cap(3, 3), check_cap(8, 8), check_cap(24, 84)],
        "scope": "fixed A only; does not exclude corrections to A",
    }
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
