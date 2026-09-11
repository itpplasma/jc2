#!/usr/bin/env python3
"""Exact arithmetic replay of the nonprimitive positive-mode normal form."""

for d in range(1, 25):
    for e in range(1, d + 1):
        if d % e:
            continue
        c0 = d // e
        allowed = [(ell, 3 * d - c0 * ell) for ell in range(1, 3 * e + 1)]
        remaining = [(ell, r) for ell, r in allowed if ell not in {e, 2 * e, 3 * e}]
        assert len(remaining) == 3 * e - 3
        assert all(r not in {2 * d, d, 0} for _, r in remaining)

d, e = 4, 2
c0 = d // e
remaining = [3 * d - c0 * ell for ell in range(1, 3 * e + 1) if ell not in {e, 2 * e, 3 * e}]
assert remaining == [10, 6, 2]
print("nonprimitive positive-mode normal form: exact replay passed")
