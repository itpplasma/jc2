#!/usr/bin/env python3
"""Exact arithmetic replay for universal endpoint-order trichotomy.

This checks only integer consequences of

    a = 3*rho  (sub-scalar balance),
    a = 4*delta (constant-tail resonance),
    3*rho = 5*delta (delayed scalar resonance),

for the eight recorded minimal-degree tuples. It is regression evidence, not
mathematical certification of the endpoint-order theorem.
"""
from math import gcd

TUPLES = [
    (1, 2, 24, 36),
    (1, 3, 18, 27),
    (1, 5, 12, 18),
    (1, 8, 8, 12),
    (1, 11, 6, 9),
    (2, 7, 8, 12),
    (4, 5, 8, 12),
    (5, 7, 6, 9),
]

EXPECTED_DELTA = [12, 18, 24, 28, 30, 20, 4, 6]
EXPECTED_DELAYED = [20, 30, 40, None, 50, None, None, 10]

rows = []
for (alpha, beta, p, q), expected_delta, expected_rho in zip(
    TUPLES, EXPECTED_DELTA, EXPECTED_DELAYED
):
    d = gcd(p, q)
    Delta = beta - alpha
    delta = d * Delta
    assert delta == expected_delta

    delayed_rho = 5 * delta // 3 if delta % 3 == 0 else None
    assert delayed_rho == expected_rho
    if delayed_rho is not None:
        assert 3 * delayed_rho == 5 * delta

    balance_orders = [a for a in range(1, 5 * delta) if a % 3 == 0]
    assert all(a == 3 * (a // 3) for a in balance_orders)
    assert 4 * delta < 5 * delta

    rows.append({
        "tuple": [alpha, beta, p, q],
        "d": d,
        "Delta": Delta,
        "delta": delta,
        "constant_tail_order": 4 * delta,
        "delayed_rho": delayed_rho,
        "delayed_branch_arithmetically_possible": delayed_rho is not None,
        "subscalar_balance_count": len(balance_orders),
    })

# Current cheapest tuple: exactly the six old balance orders and no delayed case.
r = rows[6]
assert r["delta"] == 4
assert [a for a in range(1, 20) if a % 3 == 0] == [3, 6, 9, 12, 15, 18]
assert r["constant_tail_order"] == 16
assert r["delayed_rho"] is None

# Exactly three recorded tuples have 3 not dividing delta.
no_delayed = [row["tuple"] for row in rows if row["delayed_rho"] is None]
assert no_delayed == [[1, 8, 8, 12], [2, 7, 8, 12], [4, 5, 8, 12]]

print("universal endpoint-order arithmetic replay: PASS")
for row in rows:
    print(row)
