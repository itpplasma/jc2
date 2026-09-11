#!/usr/bin/env python3
"""Exact rational replay of the two modularly consistent beta=3 samples.

Run with ``uv run --with sympy python replay_massive_survivor.py``.  This
replays the scalar tail matrix only; it is not a Keller-pair or descent test.
"""
import hashlib
import json
from pathlib import Path

import sympy as sp


def add(a, b):
    size = max(len(a), len(b))
    out = [(a[i] if i < len(a) else 0) +
           (b[i] if i < len(b) else 0) for i in range(size)]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def power(a, exponent):
    out = [1]
    while exponent:
        if exponent & 1:
            out = mul(out, a)
        a = mul(a, a)
        exponent //= 2
    return out


def series(a, numerator, denominator, limit):
    degree = len(a) - 1
    tail = [0] * (limit + 1)
    for j in range(1, min(limit, degree) + 1):
        tail[j] = a[degree - j]
    exponent = sp.Rational(numerator, denominator)
    out = [0] * (limit + 1)
    out[0] = 1
    for k in range(1, limit + 1):
        total = sum(((exponent + 1) * j - k) * tail[j] * out[k - j]
                    for j in range(1, min(k, degree) + 1))
        out[k] = sp.factor(total / k)
    return out


def replay(c):
    p, q, beta = 6, 9, 3
    d = [0, c, 0, 1]                 # D=t^3+c*t
    ell = [c, 0, 1]                  # L=t^2+c, so D=t*L
    a = add(power(d, p), mul(ell, d))
    rows = p * beta - 2
    indices = [r for r in range(1 - p, q) if r % p] + [q]
    columns = [series(a, r, p, max(rows + r * beta, 0)) for r in indices]
    matrix = sp.Matrix([
        [column[row + r * beta] if row + r * beta >= 0 else 0
         for r, column in zip(indices, columns)]
        for row in range(1, rows + 1)
    ])
    coefficient_matrix = matrix[:, :-1]
    rhs = -matrix[:, -1]
    solution_set = sp.linsolve((coefficient_matrix, rhs))
    solution = next(iter(solution_set))
    expected = (0, sp.Rational(1, 16), 0, 0, 0, 0, 0, 0,
                -sp.Rational(9, 16) * c, 0, 0, 0)
    assert matrix.shape == (16, 13)
    assert coefficient_matrix.rank() == matrix.rank() == 12
    assert tuple(solution) == expected
    return {
        "c": int(c),
        "D": "t^3+%s*t" % c,
        "L": "t^2+%s" % c,
        "indices": indices,
        "rows": rows,
        "coefficient_rank": coefficient_matrix.rank(),
        "augmented_rank": matrix.rank(),
        "solution": [str(value) for value in solution],
        "exact_tail_status": "CONSISTENT",
        "source_descent_status": "NOT_TESTED",
    }


def main():
    cases = [replay(sp.Integer(c)) for c in (1, 525, 606)]
    result = {
        "schema": "jc2-massive-survivor-exact-replay/1",
        "status": "PASS",
        "cases": cases,
        "scope": "Exact scalar-tail replay of modular survivors; no Keller or source-descent conclusion.",
    }
    result["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
