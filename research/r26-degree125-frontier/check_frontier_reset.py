#!/usr/bin/env python3
"""Exact integer regression for the R26 degree-frontier reset.

This checks only the arithmetic deductions recorded in
00-72-108-external-audit-and-reset.md.  It does NOT verify the external
(72,108) certificate, the GGHV reduction, or JC2.
"""
from math import gcd

checks = []


def check(name, cond):
    ok = bool(cond)
    checks.append((name, ok))
    if not ok:
        raise AssertionError(name)


def packets(g):
    hi = 3 * g - 10
    out = []
    for u in range(1, g):
        v = g - u
        if u > 0 and u % 2 == 0 and v > u and v <= 5 * u - 8:
            e = 2 * v - u - 1
            out.append((u, v, e, 2 * e, hi))
    return out


check(
    "g36 inherited packets",
    packets(36)
    == [
        (8, 28, 47, 94, 98),
        (10, 26, 41, 82, 98),
        (12, 24, 35, 70, 98),
        (14, 22, 29, 58, 98),
        (16, 20, 23, 46, 98),
    ],
)

check(
    "g42 packets",
    packets(42)
    == [
        (10, 32, 53, 106, 116),
        (12, 30, 47, 94, 116),
        (14, 28, 41, 82, 116),
        (16, 26, 35, 70, 116),
        (18, 24, 29, 58, 116),
        (20, 22, 23, 46, 116),
    ],
)

check(
    "next integer g in rs23 after sub125 closure",
    min(g for g in range(37, 100) if 3 * g >= 125) == 42,
)

for mu in (114, 115, 116):
    max_c_other = 126 - 6 - (mu + 1)
    possible = list(range(3, max_c_other + 1, 3))
    check(f"mu={mu} forces C_other=3", possible == [3])

A_inf = 117
mu = 116
c_inf = A_inf - mu
check("mu=116 forces c_inf=1", c_inf == 1)

e_inf = mu
f_inf = 1
a_inf = e_inf + 1
k_inf = 3 * a_inf - 2 * e_inf - 1
check(
    "mu=116 infinity packet",
    (e_inf, f_inf, a_inf, k_inf) == (116, 1, 117, 118),
)

check(
    "degree-(75,125) reduced ratio",
    (gcd(75, 125), 75 // 25, 125 // 25) == (25, 3, 5),
)

print(f"R26_FRONTIER_RESET_PASS {sum(ok for _, ok in checks)}/{len(checks)}")
for name, ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
