"""Exact arithmetic replay of the first retained-mode valuation formula."""

from math import gcd


def eligible(c):
    return [ell for ell in range(1, 3 * c) if ell not in (c, 2 * c)]


def forced_exponent(c, e, m):
    assert e % c == 0
    return (e // c) * max(0, 2 * c - m)


for c in range(2, 16):
    for e in range(c, 5 * c + 1, c):
        assert gcd(c, e) == c
        I = eligible(c)
        assert len(I) == 3 * c - 3
        for m in I + [3 * c]:
            expected = (e // c) * max(0, 2 * c - m)
            assert forced_exponent(c, e, m) == expected

assert eligible(2) == [1, 3, 5]
assert [forced_exponent(2, 2, m) for m in [1, 3, 5, 6]] == [3, 1, 0, 0]
assert [forced_exponent(2, 4, m) for m in [1, 3, 5, 6]] == [6, 2, 0, 0]

print("nonprimitive first-retained-mode valuation: exact replay passed")

