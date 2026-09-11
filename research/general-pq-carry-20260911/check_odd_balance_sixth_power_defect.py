#!/usr/bin/env python3
"""Exact arithmetic replay for the odd-balance sixth-power defect."""

from math import gcd


# In a branch of ramification index e_i, odd rho gives 2*v(U)=rho*e_i.
# The parity implication is tested for all small odd rho and even e_i.
for rho in range(1, 20, 2):
    for e in range(0, 24):
        if (rho * e) % 2 == 0:
            assert e % 2 == 0

# Combining A=3B with 2|A gives the sixth-power multiplicity law.
for B in range(0, 80):
    A = 3 * B
    if A % 2 == 0:
        assert A % 6 == 0
        assert B % 2 == 0

# Beta5,s14 has deg G=20 and deg r<=2.  The residual sixth-power
# defect is supported on r and has degree at most 5*deg(r).
for deg_r in range(0, 3):
    upper = 5 * deg_r
    possible = [e for e in range(upper + 1) if (20 - e) % 6 == 0]
    if deg_r == 2:
        assert possible == [2, 8]
    elif deg_r == 1:
        assert possible == [2]
    else:
        assert possible == []

# The odd beta5 balances are a=9 (rho=3) and a=15 (rho=5).
assert 9 // 3 % 2 == 1
assert 15 // 3 % 2 == 1
assert gcd(20, 6) == 2

print("odd-balance sixth-power defect: exact replay passed")
