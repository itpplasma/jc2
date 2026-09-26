#!/usr/bin/env python3
"""Exact finite controls; the universal theorem is proved in result.md."""
from collections import Counter
from itertools import combinations
from math import factorial
import json


def perm(n, *cycles):
    result = list(range(n))
    for cycle in cycles:
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            result[x - 1] = y - 1
    return tuple(result)


def compose(a, b):
    return tuple(a[x] for x in b)


def inverse(a):
    return tuple(a.index(x) for x in range(len(a)))


def commutator(a, b):
    return compose(compose(compose(a, b), inverse(a)), inverse(b))


def cycle_type(p):
    seen = set()
    lengths = []
    for x in range(len(p)):
        if x in seen:
            continue
        length = 0
        while x not in seen:
            seen.add(x)
            length += 1
            x = p[x]
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def orbits(generators):
    todo = set(range(len(generators[0])))
    result = []
    while todo:
        reached = {min(todo)}
        frontier = list(reached)
        while frontier:
            x = frontier.pop()
            for g in generators:
                y = g[x]
                if y not in reached:
                    reached.add(y)
                    frontier.append(y)
        todo -= reached
        result.append(len(reached))
    return sorted(result, reverse=True)


def enumerate_prime_order(n, prime):
    """Enumerate actual permutations, not the centralizer-size formula.

    Recursively put the least unused letter in a fixed point or an oriented
    prime-cycle. Only prime=2,3 is used. Each permutation is emitted once.
    """
    working = list(range(n))

    def visit(unused):
        if not unused:
            yield tuple(working)
            return
        x, *rest = unused
        working[x] = x
        yield from visit(rest)
        for others in combinations(rest, prime - 1):
            orientations = [others] if prime == 2 else [others, others[::-1]]
            remaining = [y for y in rest if y not in others]
            for orientation in orientations:
                cycle = (x,) + orientation
                for a, b in zip(cycle, cycle[1:] + cycle[:1]):
                    working[a] = b
                yield from visit(remaining)
            for y in others:
                working[y] = y
        working[x] = x

    yield from visit(list(range(n)))


a = perm(11, (1, 2, 3), (4, 5, 6))
b = perm(11, (1, 2))
z = perm(11, tuple(range(1, 12)))
assert cycle_type(a) == (3, 3, 1, 1, 1, 1, 1)
assert cycle_type(b) == (2,) + (1,) * 9
assert cycle_type(commutator(a, perm(11, (3, 7)))) == (3,) + (1,) * 8
assert cycle_type(commutator(z, b)) == (3,) + (1,) * 8
assert orbits([z, b]) == [11]
assert orbits([perm(2, (1, 2))]) == [2]  # Positive sign control.

centralizers = {}
enumerated = {}
for prime in (2, 3):
    counts = Counter(cycle_type(p).count(prime)
                     for p in enumerate_prime_order(11, prime))
    assert counts[0] == 1
    values = [factorial(11) // counts[k] for k in range(1, 11 // prime + 1)]
    assert len(values) == len(set(values))
    centralizers[str(prime)] = values
    enumerated[str(prime)] = sum(counts.values())
assert centralizers['2'] == [725760, 40320, 5760, 2304, 3840]
assert centralizers['3'] == [120960, 2160, 324]

# A separate transitive A9 action, with the Q4 outer-meridian cycle type.
delta = perm(9, (1, 2), (3, 4))
s = perm(9, (3, 4, 5))
c9 = perm(9, tuple(range(1, 10)))
assert cycle_type(delta) == (2, 2) + (1,) * 5
assert commutator(delta, s) == s
assert orbits([delta, c9]) == [9]
# (identity_11,s) is in the first projection's kernel but not the second's.
assert s != perm(9)

# Deliberately mutated adapter: padding a nine-sheet action with two fixed
# sheets does not yield the transitive eleven-sheet source action.
padded_delta = perm(11, (1, 2), (3, 4))
padded_c9 = perm(11, tuple(range(1, 10)))
assert orbits([padded_delta, padded_c9]) == [9, 1, 1]
assert cycle_type(padded_delta) != cycle_type(b)

print(json.dumps({
    'status': 'PASS finite controls; universal proof is in result.md',
    'enumerated_permutations': enumerated,
    'centralizer_sizes_by_prime_cycle_count': centralizers,
    'controls': ['natural 11', 'sign 2', 'nonfactoring 9',
                 'padding rejected', 'inertia mutation rejected'],
}, indent=2))
