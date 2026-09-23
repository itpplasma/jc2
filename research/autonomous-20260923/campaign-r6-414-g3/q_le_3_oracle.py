#!/usr/bin/env python3
"""Exact enumeration of the s=7 companion equation for q <= 3."""

E_values = (14, 7, 2, -5)
matches = []

# For q <= 3, r >= 4 would give 9*r - 5*q >= 36 - 15 = 21 > max(E).
for q in range(1, 4):
    for r in range(0, 4):
        for E in E_values:
            if 9 * r == 5 * q + E:
                matches.append((q, r, E))

print("solutions with 1<=q<=3:", matches)
positive_r = [row for row in matches if row[1] > 0]
print("positive-r solutions:", positive_r)
assert matches == [(1, 0, -5)]
assert not positive_r
