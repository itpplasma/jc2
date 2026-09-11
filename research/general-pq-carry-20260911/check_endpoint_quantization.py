#!/usr/bin/env python3
"""Exact arithmetic audit of the recorded 2:3 endpoint-order windows.

This is only an integer/Fraction replay of the window arithmetic in the
written endpoint-quantization theorem. It does not verify the theorem's
geometric hypotheses or exclude any JC2 branch.
"""
from fractions import Fraction
import json
from math import gcd


TUPLES = (
    (1, 2, 24, 36),
    (1, 3, 18, 27),
    (1, 5, 12, 18),
    (1, 8, 8, 12),
    (1, 11, 6, 9),
    (2, 7, 8, 12),
    (4, 5, 8, 12),
    (5, 7, 6, 9),
)


def window(d, delta, k):
    lower = d * delta
    upper = Fraction(4 * d - k, 3) * delta
    return list(range(lower + 1, upper.numerator // upper.denominator + 1))


rows = []
checks = 0
for alpha, beta, p, q in TUPLES:
    d = gcd(p, q)
    delta = beta - alpha
    assert p == 2 * d and q == 3 * d
    assert 0 < alpha < beta and gcd(alpha, beta) == 1
    assert delta > 0
    checks += 4
    orders = []
    for k in range(1, d):
        values = window(d, delta, k)
        assert all(d * delta < rho <= Fraction(4 * d - k, 3) * delta
                   for rho in values)
        checks += 1
        orders.append({"k": k, "rho": values})
    rows.append({
        "tuple": [alpha, beta, p, q],
        "d": d,
        "Delta": delta,
        "orders": orders,
    })

print(json.dumps({
    "status": "PASS",
    "checks": checks,
    "tuples": rows,
    "scope": "exact endpoint-window arithmetic; written theorem hypotheses remain external",
}, indent=2, sort_keys=True))
