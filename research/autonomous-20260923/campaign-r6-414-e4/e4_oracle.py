#!/usr/bin/env python3
"""Exact bounded census of the (4,14), I=1, e=4 cable/companion records."""

from itertools import product

E_VALUES = (14, 7, 2, -5)
LEVELS = (1, 5, 9, 13, 17, 21)
TOTAL_COMPANION_DEGREE = 8
MAX_EDGE_DEGREE = 8  # N(G+k), with G=4 and 0<=k<=4.

# Direct integer search for 9r = 5q + E. The bounds are exact:
# q <= sum L_i <= 8, and r <= (5*8+14)/9 = 6.
equation_records = []
for q in range(1, MAX_EDGE_DEGREE + 1):
    for r in range(0, 7):
        for E in E_VALUES:
            if 9 * r == 5 * q + E:
                equation_records.append((q, r, E))

# An independent divisibility formulation of the same small arithmetic
# check: solve for r from each E, without looping over r.
solved_records = []
for q in range(1, MAX_EDGE_DEGREE + 1):
    for E in E_VALUES:
        numerator = 5 * q + E
        if numerator >= 0 and numerator % 9 == 0:
            solved_records.append((q, numerator // 9, E))
assert sorted(equation_records) == sorted(solved_records)

# A one-boundary ordinary companion (r=0) has q=1 and odd total degree.
companions = []
for q, r, E in equation_records:
    for n in range(1, TOTAL_COMPANION_DEGREE + 1):
        L = n * q
        D = n * (q + r)
        if L <= MAX_EDGE_DEGREE and D <= TOTAL_COMPANION_DEGREE:
            if r == 0 and D % 2 == 0:
                continue
            companions.append((q, r, E, n, L, D))

profiles = []
for j in (1, 5, 9, 13, 21):
    A = (17 - j) // 4
    allowed_v = (0,) if abs(A) in (2, 4) else (0, 1)
    for k in range(5):
        for t in range(1, 4):
            for v in allowed_v:
                if 2 * (t - 1) + v == 4 - k:
                    profiles.append((j, k, t, v))

# B=0 fibre filling: D_* = 2(e-t+1), D_*=4+k.
for t in range(1, 4):
    k = 6 - 2 * t
    if 0 <= k <= 4:
        profiles.append((17, k, t, None))

survivors = []
for j, k, t, v in profiles:
    target_L = 4 + k
    for record_tuple in product(companions, repeat=t):
        if sum(record[4] for record in record_tuple) != target_L:
            continue
        if sum(record[5] for record in record_tuple) != TOTAL_COMPANION_DEGREE:
            continue
        marked_records = tuple(sorted(record_tuple))
        item = (j, k, t, v, marked_records)
        if item not in survivors:
            survivors.append(item)

print("exact equation records (q,r,E):", sorted(equation_records))
print("allowed cap profiles (j,k,t,v):", profiles)
print("surviving full-sheet arithmetic records:")
for survivor in survivors:
    print(survivor)
