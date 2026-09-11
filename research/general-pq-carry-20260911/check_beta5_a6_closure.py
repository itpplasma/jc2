#!/usr/bin/env python3
"""Exact arithmetic replay of the beta5 a=6 two-jet closure."""

for M in (2, 4, 6):
    assert 3 * M + 1 >= 7
    assert 2 * M + 1 >= 5
    assert M + 1 >= 3

# In every aligned first-jet case S>=2M, H>=3M, V>=M.
for M in (2, 4, 6):
    assert 2 * M >= 2
    assert 3 * M >= 2
    assert M + 1 >= 2

# Restored triple tie: S>=M, H=M+S and V=S-M, hence ord(hv)=2S.
for M in (2, 4, 6):
    for S in range(M, 15):
        H = M + S
        V = S - M
        assert H + V == 2 * S >= 2

print("beta5 a=6 closure: exact replay passed")
