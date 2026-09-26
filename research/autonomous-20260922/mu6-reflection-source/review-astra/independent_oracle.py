#!/usr/bin/env python3
"""Exact controls for the reflection-source audit; no candidate imports.

Arithmetic is over Q, with Q(i) used for the transverse nodal fibre.
The displayed Laurent parametrizations are used only where their parameter
is nonzero. Permutations act on six labelled points. These controls do not
verify the universal completion argument or produce a Keller source.
"""

from itertools import combinations

import sympy as sp


checks = 0


def check(condition, label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1
    print("PASS", label)


def unit_ideal(polynomials, variables):
    return list(sp.groebner(polynomials, *variables)) == [1]


x, y, w, z, s, a, b = sp.symbols("x y w z s a b")
equation = w**2 - x**2 * y - 1
check(unit_ideal([equation] + [sp.diff(equation, v) for v in (x, y, w)],
                 (x, y, w)),
      "escaping-branch double cover is globally smooth")
check(unit_ideal([equation, sp.diff(equation, x), sp.diff(equation, w)],
                 (x, y, w)),
      "y is a submersion even in the disconnected-special-fibre control")
check(sp.expand(equation.subs(y, 0) - (w - 1) * (w + 1)) == 0
      and unit_ideal([w - 1, w + 1], (x, w)),
      "zero fibre is the disjoint union of two affine lines")

# Every nonzero complex y-fibre is obtained from y=1 by scaling x.
x_laurent = (z - 1 / z) / 2
w_laurent = (z + 1 / z) / 2
check(sp.expand(w_laurent**2 - x_laurent**2 - 1) == 0
      and sp.expand(w_laurent + x_laurent - z) == 0
      and sp.expand(w_laurent - x_laurent - 1 / z) == 0,
      "a general fibre has explicit mutually inverse C* coordinates")
check(sp.expand((x**2 * y + 1).subs({x: 1 / s, y: -s**2})) == 0,
      "ramification curve escapes to x-infinity as y tends to zero")

node_cover = w**2 - a * b
check(list(sp.groebner([node_cover] + [sp.diff(node_cover, v)
                                     for v in (a, b, w)], a, b, w))
      == [a, b, w],
      "same-transposition nodal double cover is singular exactly at the origin")
check(sp.expand(node_cover.subs(b, -a) - (w - sp.I * a) * (w + sp.I * a)) == 0
      and list(sp.groebner([w - sp.I * a, w + sp.I * a], a, w,
                          extension=sp.I)) == [a, w],
      "its transverse special fibre is two lines meeting at the origin")


identity = tuple(range(6))


def cycle(*entries):
    result = list(identity)
    for source, target in zip(entries, entries[1:] + entries[:1]):
        result[source] = target
    return tuple(result)


def compose(left, right):
    return tuple(left[right[i]] for i in range(6))


def parity(permutation):
    return sum(permutation[i] > permutation[j]
               for i in range(6) for j in range(i + 1, 6)) % 2


transpositions = {pair: cycle(*pair) for pair in combinations(range(6), 2)}


def noncommuting(edge_set):
    return all(compose(transpositions[p], transpositions[q])
               != compose(transpositions[q], transpositions[p])
               for p, q in combinations(edge_set, 2))


# The oracle uses permutation multiplication, independently of the edge
# intersection argument in the mathematical proof. Only 3003 five-sets.
five_sets = {frozenset(edges) for edges in combinations(transpositions, 5)
             if noncommuting(edges)}
stars = {frozenset(edge for edge in transpositions if vertex in edge)
         for vertex in range(6)}
check(five_sets == stars and len(five_sets) == 6,
      "the six vertex stars are exactly the noncommuting transposition five-sets")
four_sets = [frozenset(edges) for edges in combinations(transpositions, 4)
             if noncommuting(edges)]
check(len(four_sets) == 30 and all(any(edges <= star for star in stars)
                                 for edges in four_sets),
      "every noncommuting four-set already lies in a vertex star")
check(all(len(first & second) == 1 for first, second in combinations(stars, 2)),
      "two stars recover their unique transposition")


def pair_orbit_sizes(generators):
    remaining = {(i, j) for i in range(6) for j in range(6)}
    sizes = []
    while remaining:
        start = min(remaining)
        orbit = {start}
        frontier = [start]
        while frontier:
            i, j = frontier.pop()
            for left, right in generators:
                point = (left[i], right[j])
                if point not in orbit:
                    orbit.add(point)
                    frontier.append(point)
        sizes.append(len(orbit))
        remaining -= orbit
    return sorted(sizes)


even_generators = [cycle(0, 1, j) for j in range(2, 6)]
paired_generators = ([(p, identity) for p in even_generators]
                     + [(identity, p) for p in even_generators]
                     + [(cycle(0, 1), cycle(0, 1))])
check(all(parity(left) == parity(right) for left, right in paired_generators)
      and pair_orbit_sizes(paired_generators) == [36],
      "equal-sign product generators have one orbit on all 36 sheet pairs")
diagonal_generators = [(cycle(i, i + 1), cycle(i, i + 1)) for i in range(5)]
check(pair_orbit_sizes(diagonal_generators) == [6, 30],
      "equal-kernel diagonal mutation has two sheet-pair orbits of sizes 6 and 30")

print(f"PASS {checks} exact reflection-source controls")
