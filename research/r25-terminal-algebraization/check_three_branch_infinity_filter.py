#!/usr/bin/env python3
"""Exact S6 regression for the R25 multiplier-one infinity braid filter.

This checks only the finite permutation consequences of the local three-branch
braid and the projective sign constraint. It is not a proof of the geometric
braid model and not a JC2 certificate.
"""
from collections import Counter
from itertools import permutations

N = 6
ID = tuple(range(N))


def compose(p, q):
    """Permutation product p*q, acting q first."""
    return tuple(p[q[i]] for i in range(N))


def inverse(p):
    q = [0] * N
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def cycle(entries):
    p = list(range(N))
    for a, b in zip(entries, entries[1:] + entries[:1]):
        p[a] = b
    return tuple(p)


def sign(p):
    inv = 0
    for i in range(N):
        for j in range(i + 1, N):
            inv += p[i] > p[j]
    return inv % 2


def cycle_type(p):
    seen = set()
    out = []
    for i in range(N):
        if i in seen:
            continue
        j = i
        length = 0
        while j not in seen:
            seen.add(j)
            length += 1
            j = p[j]
        if length > 1:
            out.append(length)
    return tuple(sorted(out, reverse=True))


def hurwitz_positive(values, i):
    """Positive Artin generator s_i, with i zero-based.

    (a,b) -> (a*b*a^-1, a).
    """
    values = list(values)
    a, b = values[i], values[i + 1]
    values[i] = compose(compose(a, b), inverse(a))
    values[i + 1] = a
    return tuple(values)


def apply_braid(values, word):
    values = tuple(values)
    for generator in word:
        assert generator > 0
        values = hurwitz_positive(values, generator - 1)
    return values


def infinity_braid(q_inf):
    """beta_q=(Delta^2)^3 A_23^(q-3)=(s1 s2)^9 s2^(2(q-3))."""
    assert q_inf >= 4
    return [1, 2] * 9 + [2] * (2 * (q_inf - 3))


sigma = cycle([0, 1, 2])
tau_F = cycle([3, 4])       # entirely on sigma-fixed sheets
tau_I = cycle([0, 1])       # entirely inside supp(sigma)
tau_B = cycle([2, 3])       # direct selected/fixed bridge

ALL = list(permutations(range(N)))
ODD = [p for p in ALL if sign(p) == 1]

# Expected odd line-at-infinity inertia cycle-type counts.
EXPECTED = {
    "F": {
        q: Counter({(2,): 3, (4,): 18, (3, 2): 33, (2, 2, 2): 3, (6,): 24})
        for q in range(4, 10)
    },
    "I": {
        4: Counter({(2,): 3}),
        5: Counter({(2,): 9, (3, 2): 24, (4,): 24, (6,): 24}),
        6: Counter({(2,): 3}),
        7: Counter({(2,): 9, (3, 2): 24, (4,): 24, (6,): 24}),
        8: Counter({(2,): 3}),
        9: Counter({(2,): 9, (3, 2): 24, (4,): 24, (6,): 24}),
    },
    "B": {
        4: Counter({(2,): 1}),
        5: Counter({(4,): 1}),
        6: Counter({(2, 2, 2): 1}),
        7: Counter({(2,): 4, (4,): 25, (3, 2): 24, (6,): 24, (2, 2, 2): 4}),
        8: Counter({(2,): 1}),
        9: Counter({(4,): 1}),
    },
}

for label, tau in (("F", tau_F), ("I", tau_I), ("B", tau_B)):
    for q_inf in range(4, 10):
        beta = infinity_braid(q_inf)
        solutions = [
            lam
            for lam in ODD
            if apply_braid((lam, sigma, tau), beta) == (lam, sigma, tau)
        ]
        actual = Counter(cycle_type(lam) for lam in solutions)
        assert actual == EXPECTED[label][q_inf], (label, q_inf, actual)

# The especially rigid direct-bridge rows used by the note.
assert EXPECTED["B"][6] == Counter({(2, 2, 2): 1})
assert EXPECTED["B"][8] == Counter({(2,): 1})
assert EXPECTED["B"][9] == Counter({(4,): 1})
assert EXPECTED["B"][5] == Counter({(4,): 1})
assert EXPECTED["B"][4] == Counter({(2,): 1})

print("R25 three-branch infinity filter: all 18 odd-inertia rows PASS")