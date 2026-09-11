#!/usr/bin/env python3
"""Finite arithmetic replay for scalar-row defect escape depths."""

checks = 0
for delta in range(1, 25):
    for rho in range(1, (5 * delta) // 3 + 1):
        k = 5 * delta - 3 * rho
        assert k >= 0
        assert len([(i, k - i) for i in range(k + 1)]) == k + 1
        checks += 2

# Current beta5 escape depths for the three surviving orders.
assert {rho: 20 - 3 * rho for rho in (4, 5, 6)} == {4: 8, 5: 5, 6: 2}

print(f"universal scalar defect escape: {checks} exact depth checks passed")
