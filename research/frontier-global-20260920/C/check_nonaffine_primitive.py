#!/usr/bin/env python3
"""Bounded direct permutation controls, not a classification or B4 search."""

from itertools import permutations, product
from fractions import Fraction


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def even(p):
    return sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5)) % 2 == 0


s5 = list(permutations(range(5)))
a5 = [p for p in s5 if even(p)]
index = {p: i for i, p in enumerate(a5)}
one = index[tuple(range(5))]
mul = [[index[compose(p, q)] for q in a5] for p in a5]
inv = [index[inverse(p)] for p in a5]
autos = []
for t in s5:
    ti = inverse(t)
    autos.append(tuple(index[compose(compose(t, p), ti)] for p in a5))
assert len(a5) == 60 and len(set(autos)) == 120


def diagonal_action(point, alpha, pi):
    r"""Action on actual normalized left cosets D\A5^r, last coordinate 1."""
    full = point + (one,)
    transformed = tuple(alpha[full[i]] for i in inverse(pi))
    left = inv[transformed[-1]]
    return tuple(mul[left][t] for t in transformed[:-1])


def count_diagonal(r, alpha, pi):
    return sum(
        diagonal_action(p, alpha, pi) == p
        for p in product(range(60), repeat=r - 1)
    )


def cycle_count(pi):
    visited = set()
    cycles = 0
    for i in range(len(pi)):
        if i in visited:
            continue
        cycles += 1
        while i not in visited:
            visited.add(i)
            i = pi[i]
    return cycles


# Exhaust all S5-conjugation automorphisms and coordinate permutations for r=2.
# Detect order <= 2 by composing the actual permutation, not from alpha or pi.
tested_r2 = 0
max_r2 = Fraction(0)
for alpha in autos:
    for pi in permutations(range(2)):
        action = [diagonal_action((i,), alpha, pi)[0] for i in range(60)]
        if all(action[action[i]] == i for i in range(60)):
            continue
        fixed = sum(action[i] == i for i in range(60))
        assert 5 * fixed <= 60
        max_r2 = max(max_r2, Fraction(fixed, 60))
        tested_r2 += 1
print(f"r=2: {tested_r2} non-involutive actions; maximum fpr={max_r2}")

# All 120 conjugations times S3 coordinate permutations, counted directly.
tested_r3 = 0
max_moving_r3 = Fraction(0)
for alpha in autos:
    for pi in permutations(range(3)):
        fixed = count_diagonal(3, alpha, pi)
        if pi == (0, 1, 2):
            if alpha == tuple(range(60)):
                assert fixed == 3600
            else:
                assert 25 * fixed <= 3600
        else:
            cycles = cycle_count(pi)
            has_fixed_coordinate = any(i == pi[i] for i in range(3))
            exponent = cycles - 1 if has_fixed_coordinate else cycles
            assert fixed <= 60**exponent
            assert 60 * fixed <= 3600
            max_moving_r3 = max(max_moving_r3, Fraction(fixed, 3600))
        tested_r3 += 1
print(f"r=3: {tested_r3} actions; maximum moving-coordinate fpr={max_moving_r3}")

identity_alpha = tuple(range(60))
inversion_fixed = count_diagonal(2, identity_alpha, (1, 0))
cycle3_fixed = count_diagonal(3, identity_alpha, (1, 2, 0))
swap_fixed = count_diagonal(3, identity_alpha, (1, 0, 2))
double_swap_fixed = count_diagonal(4, identity_alpha, (1, 0, 3, 2))
print(f"r=2 coordinate swap involution: fixed={inversion_fixed}/60")
print(f"r=3 pure 3-cycle: fixed={cycle3_fixed}/3600")
print(f"r=3 coordinate swap with fixed coordinate: fixed={swap_fixed}/3600")
print(f"r=4 double swap with no fixed coordinate: fixed={double_swap_fixed}/216000")

# Deliberate bad bridges must fail on actual cosets.
assert 5 * inversion_fixed > 60, "The non-involution hypothesis is needed."
assert cycle3_fixed > 1, "The diagonal multiplier cannot be set to 1 without a fixed coordinate."
assert 60 * double_swap_fixed <= 216000

points = list(product(range(5), repeat=2))
base3cycle = (1, 2, 0, 3, 4)
product_swap_fixed = sum((p[1], p[0]) == p for p in points)
product_base_fixed = sum((base3cycle[p[0]], p[1]) == p for p in points)
assert product_swap_fixed == 5
assert product_base_fixed == 10 and 5 * product_base_fixed > 25
print(f"Product degree 25: moving swap fixed={product_swap_fixed}; base-only 3-cycle fixed={product_base_fixed}")
print("PASS bounded controls; no B4 representation search or universal certification performed")

