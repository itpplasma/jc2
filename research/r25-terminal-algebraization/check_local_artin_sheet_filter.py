#!/usr/bin/env python3
"""Exact finite regression for R25 local Artin sheet filter.

This checks only the permutation identities in note 18.  It is not a JC2
certificate and does not prove the topological van Kampen input.
"""
from itertools import permutations


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def power(p, n):
    r = tuple(range(len(p)))
    for _ in range(n):
        r = compose(p, r)
    return r


def cyc(n, entries):
    p = list(range(n))
    for a, b in zip(entries, entries[1:] + entries[:1]):
        p[a] = b
    return tuple(p)


def artin_ok(a, b, m):
    return power(compose(a, b), m) == power(compose(b, a), m)


sigma = cyc(6, [0, 1, 2])
tau_fixed = cyc(6, [3, 4])
tau_inside = cyc(6, [0, 1])
tau_bridge = cyc(6, [2, 3])

for m in range(1, 25):
    assert artin_ok(sigma, tau_fixed, m)
    assert artin_ok(sigma, tau_inside, m) == (m % 2 == 0)
    assert artin_ok(sigma, tau_bridge, m) == (m % 4 == 0)

# Two transpositions at a D1 self-intersection.
tau_same = cyc(6, [0, 1])
tau_disjoint = cyc(6, [2, 3])
tau_share = cyc(6, [1, 2])
for m in range(1, 25):
    assert artin_ok(tau_same, tau_same, m)
    assert artin_ok(tau_same, tau_disjoint, m)
    assert artin_ok(tau_same, tau_share, m) == (m % 3 == 0)

print("R25 local Artin sheet filter: 6 families PASS for m=1..24")
