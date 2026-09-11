#!/usr/bin/env python3
"""Exact refutation control for the retired leading-degree proxy.

The old proxy located the first binomial term with negative LEADING degree.
That is not the first Laurent-tail row once a negative power of nonmonomial D
appears. This checker records the first failure; it proves no exclusion.
"""
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path


def proxy_row(p, beta, delta, r):
    g = p*beta-delta
    j = (r*beta)//g + 1
    return j, j*g-r*beta


def inv_one_plus_xm(m, max_order):
    # Laurent coefficients of 1/(1+t^-m), keyed by positive tail order.
    out = {}
    k = 0
    while k*m <= max_order:
        if k:
            out[k*m] = Q((-1)**k)
        k += 1
    return out


checks = 0
p, beta, delta, r = 6, 9, 16, 5
j, row = proxy_row(p, beta, delta, r)
assert (j, row) == (2, 31)
checks += 1

# D=t^9+1, R=t^16.  The j=1 term is
# (5/6)t^7/(1+t^-9) = (5/6)(t^7-t^-2+t^-11-...).
# Multiplying the inverse series by t^7 shifts the first negative term to row 2.
inv = inv_one_plus_xm(9, 40)
shifted = {order-7: Q(5,6)*coeff for order, coeff in inv.items() if order-7 > 0}
assert shifted[2] == -Q(5,6)
assert min(shifted) == 2
checks += 2
assert 2 < row
checks += 1

# The arithmetic proxy is internally consistent; the failure is exactly the
# inference from nonnegative leading degree to absence of negative Laurent tail.
g = p*beta-delta
assert r*beta-g == 7 >= 0
assert r*beta-2*g == -31
checks += 2

result = {
    "status": "PASS_REFUTATION",
    "checks": checks,
    "countercontrol": {
        "p": p, "beta": beta, "delta": delta, "r": r,
        "D": "t^9+1", "R": "t^16",
        "proxy_j": j, "proxy_row": row,
        "actual_j1_tail_first_row": 2,
        "actual_j1_tail_coefficient": "-5/6"
    },
    "scope": "refutes the retired leading-degree proxy; proves no tail-family exclusion"
}
result["checker_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
print(json.dumps(result, indent=2, sort_keys=True))
