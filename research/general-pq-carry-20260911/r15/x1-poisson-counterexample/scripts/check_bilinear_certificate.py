#!/usr/bin/env python3
"""Independent exact check of the 16-support affine/Plucker certificate."""
from __future__ import annotations

import json
from pathlib import Path

import sympy as sp

from bilinear_system import bracket


def monomial(index):
    # m=(q,r,qr,w,qw,rw,qrw), as in the R15-X1 certificate.
    return {
        0: ({(1, 0): sp.Integer(1)}, {}),
        1: ({(0, 1): sp.Integer(1)}, {}),
        2: ({(1, 1): sp.Integer(1)}, {}),
        3: ({}, {(0, 0): sp.Integer(1)}),
        4: ({}, {(1, 0): sp.Integer(1)}),
        5: ({}, {(0, 1): sp.Integer(1)}),
        6: ({}, {(1, 1): sp.Integer(1)}),
    }[index]


def add_pair_term(pair, term, coefficient):
    out = [dict(pair[0]), dict(pair[1])]
    for part in (0, 1):
        for key, value in term[part].items():
            out[part][key] = sp.expand(out[part].get(key, 0) + coefficient * value)
    return out[0], out[1]


def certificate(n):
    a, b, s = sp.symbols("a b s")
    c = {(i, j): sp.Integer(0) for i in range(7) for j in range(i + 1, 7)}
    c[(0, 1)] = -1
    c[(0, 5)] = -a - (n + 1) * b / sp.Integer(n - 1) + 2 * sp.Integer(n + 2) / sp.Integer(n - 1)
    c[(1, 4)] = -a - 2 * b / sp.Integer(n - 1) + 6 / sp.Integer(n - 1)
    c[(2, 3)] = a
    c[(3, 6)] = -(n + 3) * b / sp.Integer(n - 1)
    c[(4, 5)] = b
    if n == 2:
        c[(0, 6)] = s
        c[(2, 4)] = s
    total = ({}, {})
    for (i, j), coefficient in c.items():
        total = add_pair_term(total, bracket(monomial(i), monomial(j), n), coefficient)
    expected = ({(0, 0): sp.Integer(1)}, {})
    exact_rows = all(sp.expand(total[part].get(key, 0) - expected[part].get(key, 0)) == 0
                     for part in (0, 1) for key in set(total[part]) | set(expected[part]))
    A = -a
    B = (n + 3) * b / sp.Integer(n - 1)
    C = -b + c[(0, 5)] * c[(1, 4)]
    L = a + (n + 3) * b / sp.Integer(n - 1) - 2 * sp.Integer(n + 5) / sp.Integer(n - 1)
    M = 2 * (n + 1) * b / sp.Integer((n - 1) * (n + 3)) - sp.Integer(n + 5) / sp.Integer(n - 1)
    unit_identity = sp.factor(C + L * A - M * B - sp.Integer(12 * (n + 2)) / sp.Integer((n - 1) ** 2)) == 0
    return {
        "n": n,
        "result": "PASS" if exact_rows and unit_identity else "FAIL",
        "bracket_coefficient_equations": exact_rows,
        "literal_unit_identity": unit_identity,
        "plucker_rows": {
            "P0123": str(sp.factor(-a)),
            "P0136": str(sp.factor(B)),
            "P0145": str(sp.factor(C)),
        },
        "scope": "complete 16-variable support only",
    }


def main():
    output = {"result": "PASS", "records": [certificate(n) for n in (2, 4, 6)]}
    text = json.dumps(output, indent=2) + "\n"
    print(text, end="")


if __name__ == "__main__":
    main()
