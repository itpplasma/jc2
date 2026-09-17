#!/usr/bin/env python3
"""Exact arithmetic checks for R25 note 23.

This checks only deductions from the imported degree theorems and the current
R25 inequalities. It is not a JC2 proof checker.
"""

from math import gcd


def terminal_degrees(g: int) -> tuple[int, int]:
    return 2 * g, 3 * g


def gghv_low_degree_allowed(g: int) -> bool:
    """GGHV22-125 specialized to ordered terminal (r,s)=(2,3)."""
    dp, dq = terminal_degrees(g)
    if max(dp, dq) >= 125:
        return True
    return (dp, dq) == (72, 108)


def low_g_values() -> list[int]:
    return [g for g in range(1, 42) if gghv_low_degree_allowed(g)]


def r25_g36_packets() -> list[tuple[int, int, int, int, int]]:
    out = []
    g = 36
    mu_max = 3 * g - 10
    for u in range(1, g):
        v = g - u
        if u % 2 != 0:
            continue
        if not (v > u):
            continue
        if not (v <= 5 * u - 8):
            continue
        e = 2 * v - u - 1
        mu_min = 2 * e
        if mu_min <= mu_max:
            out.append((u, v, e, mu_min, mu_max))
    return out


def main() -> None:
    # RNS degree translation.
    for g in range(1, 100):
        dp, dq = terminal_degrees(g)
        assert gcd(dp, dq) == g

    # Below max degree 125, GGHV leaves only (72,108), hence g=36.
    assert low_g_values() == [36]
    assert terminal_degrees(36) == (72, 108)
    assert max(terminal_degrees(41)) == 123 < 125
    assert max(terminal_degrees(42)) == 126 >= 125

    # Heitmann's g>=16 immediately excludes the stale (u,v)=(4,5) packet.
    assert 4 + 5 == 9 < 16

    expected = [
        (8, 28, 47, 94, 98),
        (10, 26, 41, 82, 98),
        (12, 24, 35, 70, 98),
        (14, 22, 29, 58, 98),
        (16, 20, 23, 46, 98),
    ]
    assert r25_g36_packets() == expected

    # Each packet satisfies the exact inequalities used to enumerate it.
    for u, v, e, mu_min, mu_max in expected:
        assert u + v == 36
        assert u > 0 and u % 2 == 0
        assert v > u
        assert v <= 5 * u - 8
        assert e == 2 * v - u - 1
        assert mu_min == 2 * e
        assert mu_max == 3 * (u + v) - 10
        assert mu_min <= mu_max

    print("R25 degree-filter reset: exact arithmetic checks PASS")
    print("terminal low-degree frontier: g=36 or g>=42")
    print("g=36 packets:")
    for row in expected:
        print(row)


if __name__ == "__main__":
    main()
