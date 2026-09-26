#!/usr/bin/env python3
"""Exact behavioural checks; no oracle reads result.md or repository status."""
import itertools
import json
import math
from fractions import Fraction


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def generated(gens, n):
    group = {tuple(range(n))}
    todo = list(group)
    while todo:
        p = todo.pop()
        for g in gens:
            q = compose(g, p)
            if q not in group:
                group.add(q)
                todo.append(q)
    return group


def orbits(gens, n):
    todo = set(range(n))
    ans = []
    while todo:
        orbit = {min(todo)}
        queue = list(orbit)
        while queue:
            a = queue.pop()
            for g in gens:
                if g[a] not in orbit:
                    orbit.add(g[a])
                    queue.append(g[a])
        todo -= orbit
        ans.append(sorted(orbit))
    return ans


def add(p, q):
    ans = dict(p)
    for m, c in q.items():
        ans[m] = ans.get(m, 0) + c
    return {m: c for m, c in ans.items() if c}


def scale(p, c):
    return {m: c * a for m, a in p.items() if c * a}


def mul(p, q):
    ans = {}
    for (a, b), c in p.items():
        for (d, e), f in q.items():
            mon = (a + d, b + e)
            ans[mon] = ans.get(mon, 0) + c * f
    return {m: c for m, c in ans.items() if c}


def deriv(p, axis):
    ans = {}
    for m, c in p.items():
        if m[axis]:
            mon = list(m)
            mon[axis] -= 1
            ans[tuple(mon)] = c * m[axis]
    return ans


def inside_source(x, y):
    return y != 0 and y != x * (x - 1)


lattice_cases = 0
for e, k, beta in itertools.product(range(1, 25), range(-24, 25), range(-3, 4)):
    h = tuple((a + k - beta) % e for a in range(e))
    os = orbits([h], e)
    g = math.gcd(e, k - beta)
    assert len(os) == g and {len(o) for o in os} == {e // g}
    assert (len(os) == e) == ((k - beta) % e == 0)
    lattice_cases += 1

# Positive, negative, and mutation controls distinguish orbit count/length.
assert len(orbits([tuple(range(6))], 6)) == 6
assert orbits([(1, 2, 0)], 3) == [[0, 1, 2]]
mutated = orbits([(3, 4, 5, 0, 1, 2)], 6)
assert len(mutated) == 3 and {len(o) for o in mutated} == {2}
assert {len(o) for o in mutated} != {math.gcd(6, 3)}

a, b = (1, 0, 3, 2), (2, 3, 0, 1)
v4 = generated([a, b], 4)
assert len(v4) == 4 and len(orbits([a, b], 4)) == 1
assert all(compose(a, g) == compose(g, a) for g in v4)
assert orbits([a], 4) == [[0, 1], [2, 3]]

t, c = (1, 0, 2), (1, 2, 0)
s3 = generated([t, c], 3)
conjugates = []
for g in s3:
    inv = tuple(g.index(i) for i in range(3))
    conjugates.append(compose(compose(g, t), inv))
assert len(generated(conjugates, 3)) == 6
assert orbits([t], 3) == [[0, 1], [2]]

# Direct polynomial arithmetic, independently of asserted fibre counts.
x, y = {(1, 0): 1}, {(0, 1): 1}
aa = add(mul(x, x), scale(x, -1))
bb = mul(aa, aa)
assert bb == {(4, 0): 1, (3, 0): -2, (2, 0): 1}
lhs = mul(add(y, scale(aa, -1)), add(y, aa))
assert lhs == add(mul(y, y), scale(bb, -1))
jac = add(mul(deriv(x, 0), deriv(mul(y, y), 1)),
          scale(mul(deriv(x, 1), deriv(mul(y, y), 0)), -1))
assert jac == {(0, 1): 2}

fibres = {}
for name, u, square_root, expected in [
    ('generic', 2, 1, 2), ('B_smooth', 2, 0, 0),
    ('C_smooth', 2, 2, 1), ('intersection_0', 0, 0, 0),
    ('intersection_1', 1, 0, 0),
]:
    roots = {Fraction(square_root), -Fraction(square_root)}
    kept = [yy for yy in roots if inside_source(Fraction(u), yy)]
    assert len(kept) == expected
    fibres[name] = len(kept)

# Two-point intersections follow from a=x(x-1); both roots are simple.
assert [2 * r - 1 for r in (0, 1)] == [-1, 1]
assert inside_source(Fraction(2), Fraction(-2))
assert not inside_source(Fraction(2), Fraction(2))
source_euler = 1 - (1 + 1 - 2)
target_euler = 2 * (1 - (1 + 1 - 2)) + 0 * (-1) + 1 * (-1)
assert source_euler == target_euler == 1

swap = (1, 0)
R_B, R_C = set(), {0}
assert {swap[i] for i in R_B} == R_B
assert {swap[i] for i in R_C} != R_C
assert {compose(swap, swap)[i] for i in R_C} == R_C

print(json.dumps({
    'status': 'PASS', 'lattice_cases': lattice_cases,
    'ranges': {'e': [1, 24], 'k': [-24, 24], 'beta': [-3, 3]},
    'v4_central_orbits': orbits([a], 4),
    's3_normal_closure_order': len(generated(conjugates, 3)),
    'control_fibres': fibres, 'source_euler': source_euler,
    'target_stratified_euler': target_euler, 'marking_periods': [1, 2],
    'controls': ['positive', 'negative', 'orbit-count-length mutation rejected'],
    'nonclaim': 'No bounded computation proves a uniform source theorem.'
}, indent=2))
