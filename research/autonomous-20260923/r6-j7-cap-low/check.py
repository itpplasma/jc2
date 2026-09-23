#!/usr/bin/env python3
"""Exact corroboration of the j7 cap argument, not its proof."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import json


def euler_records(q):
    out = []
    for r, a2, a5 in product(range(10), range(2), range(2)):
        raw = -F(3 * (q + r), 10)
        filled = 1 - F(a2, 2) - F(4 * a5, 5)
        if raw + r == filled:
            out.append((r, a2, a5))
    return out


assert euler_records(1) == [(0, 1, 1)]
assert euler_records(7) == []
assert euler_records(3) == [(2, 1, 0)]  # positive nearby control
# Literal torus monodromy: hC is identity, d is an L-cycle, h0=d^7.
orders = []
for L in range(1, 13):
    d = tuple((i + 1) % L for i in range(L))
    h0 = tuple((i + 7) % L for i in range(L))
    j, n = 0, 0
    while True:
        j = h0[j]
        n += 1
        if j == 0:
            break
    assert L // n == gcd(L, 7)
    orders.append((L, n, L // n))
assert 7 * 2 - 13 == 1
assert (7 * 7 - 3 * 13, 7 - 3 * 2) == (10, 1)
# Regular A=1 cap permits v=1 initially; retaining it cannot save e6.
regular_cap_records = [(k, t, v) for k, t, v in
                       product(range(7), range(1, 6), range(2))
                       if 2 * (t - 1) + v == 6 - k]
assert any(v == 1 for _, _, v in regular_cap_records)
after_totals = [record for record in regular_cap_records if record[0] == 6]
assert after_totals == [(6, 1, 0)]
print(json.dumps(dict(status='PASS', torus_orders=orders,
    q1=euler_records(1), q7=euler_records(7),
    positive_q3=euler_records(3), regular_cap_records=regular_cap_records,
    after_degree_totals=after_totals), indent=2))
