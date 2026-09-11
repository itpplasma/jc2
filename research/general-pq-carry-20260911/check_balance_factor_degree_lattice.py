#!/usr/bin/env python3
"""Exact arithmetic replay of the primitive balance degree lattices."""

from math import floor


def ladder(g: int, s: int):
    h = 3 * s - 2 * g
    return [
        (k, h - 3 * k, s - k, 2 * s - g - 2 * k)
        for k in range(h // 3 + 1)
    ] if h >= 0 else []


assert ladder(20, 14) == [(0, 2, 14, 8)]
assert ladder(21, 15) == [(0, 3, 15, 9), (1, 0, 14, 7)]

# Every ladder row satisfies 3 deg(q)=deg(G)+2 deg(r) and
# 2 deg(n)=deg(G)+deg(q).
for g in range(3, 80):
    for s in range(1, g):
        for k, e, m, j in ladder(g, s):
            assert 3 * j == g + 2 * e
            assert 2 * m == g + j
            assert 0 <= e <= 3 * s - 2 * g

# The factor lattice uses M=floor((h-1)/3), deg(D)=h-3*(k+ell),
# deg(T)=g-s+k+ell.  Positive deg(D) eliminates h=0's only candidate.
for h in range(0, 40):
    M = floor((h - 1) / 3)
    if M < 0:
        assert h == 0
        continue
    for k in range(M + 1):
        for m_index in range(k, M + 1):
            deg_d = h - 3 * m_index
            assert deg_d > 0
            assert m_index - k >= 0

# Thus h<=3 has one primitive factor type; beta5 and beta7,s15 specialize as
# displayed in the paper notes.
assert floor((2 - 1) / 3) == 0
assert floor((3 - 1) / 3) == 0
assert (2, 6, 0) == (2, 20 - 14, 0)
assert (3, 6, 0) == (3, 21 - 15, 0)

print("primitive balance factor-degree lattice: exact replay passed")
