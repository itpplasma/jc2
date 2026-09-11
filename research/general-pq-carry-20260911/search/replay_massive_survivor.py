#!/usr/bin/env python3
"""Exact rational replay of the two modularly consistent beta=3 samples.

Run with ``uv run --with sympy python replay_massive_survivor.py``.  This
replays the scalar tail matrix and probes beyond the searched rows.  It is not
a Keller-pair or source-descent test.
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


def tail_probe(a, coefficients, max_order=40):
    """Return the exact negative-tail coefficients of the replayed S.

    The finite-field search only used rows 1,...,16.  The scalar relation is
    S=A^(3/2)+(1/16)A^(-2/3)-(9c/16)A^(2/3), so a genuine full tail must have
    every coefficient of t^(-ell) equal to zero.  This probes rows through
    ``max_order`` over Q.
    """
    p, beta = 6, 3
    powers = ((-4, sp.Rational(1, 16)),
              (4, -sp.Rational(9, 16) * coefficients),
              (9, sp.Integer(1)))
    series_by_power = {
        r: series(a, r, p, max_order + r * beta)
        for r, _ in powers
    }
    tails = []
    for ell in range(1, max_order + 1):
        value = sp.Integer(0)
        for r, multiplier in powers:
            index = ell + r * beta
            if index >= 0:
                value += multiplier * series_by_power[r][index]
        tails.append(sp.factor(value))
    first = next(((ell, value) for ell, value in enumerate(tails, 1)
                  if value != 0), None)
    return {
        "probe_through_order": max_order,
        "vanishes_through_order": first[0] - 1 if first else max_order,
        "first_nonzero_order": first[0] if first else None,
        "first_nonzero_coefficient": str(first[1]) if first else None,
        "tail_coefficients_1_to_40": [str(value) for value in tails],
        "full_scalar_tail_status": (
            "FAILS_AT_ORDER_%d" % first[0] if first else "UNRESOLVED")
    }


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
    probe = tail_probe(a, c)
    assert probe["first_nonzero_order"] == 25
    assert probe["first_nonzero_coefficient"] == "-7/384"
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
        "composition_shape": "D=t*L and E=0",
        "source_descent_status": "NOT_APPLICABLE_AFTER_FULL_TAIL_FAILURE",
        "tail_probe": probe,
    }


def main():
    cases = [replay(sp.Integer(c)) for c in (1, 525, 606)]
    result = {
        "schema": "jc2-massive-survivor-exact-replay/2",
        "status": "PASS",
        "cases": cases,
        "scope": "Exact finite-tail replay plus a characteristic-zero negative-tail probe; no Keller-pair conclusion.",
    }
    result["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
