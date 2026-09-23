"""Exact arithmetic check for the r=4 abstract branch-cycle control.

This verifies only the stated cover-of-a-line control, not an R4 source.
The manually displayed cycle decomposition in proof.md is the independent
readable check on this short permutation calculation.
"""

N = 11


def from_cycles(*cycles):
    p = list(range(N))
    for cycle in cycles:
        c = [x - 1 for x in cycle]
        for i, x in enumerate(c):
            p[x] = c[(i + 1) % len(c)]
    return p


def compose(*permutations):
    """Return left-to-right written product, acting rightmost first."""
    out = list(range(N))
    for p in permutations:
        out = [out[x] for x in p]
    return out


def cycle_decomposition(p):
    seen = set()
    cycles = []
    for x in range(N):
        if x in seen:
            continue
        c = []
        y = x
        while y not in seen:
            seen.add(y)
            c.append(y + 1)
            y = p[y]
        cycles.append(c)
    return cycles


def branch_index(p):
    return N - len(cycle_decomposition(p))


def orbit_partition(generators):
    unseen = set(range(N))
    parts = []
    while unseen:
        seed = min(unseen)
        orbit = {seed}
        frontier = [seed]
        while frontier:
            x = frontier.pop()
            for g in generators:
                for y in (g[x], next(i for i, z in enumerate(g) if z == x)):
                    if y not in orbit:
                        orbit.add(y)
                        frontier.append(y)
        unseen.difference_update(orbit)
        parts.append(sorted(x + 1 for x in orbit))
    return parts


a = from_cycles((1, 2, 3), (4, 5, 6))
b = from_cycles((2, 7, 5), (3, 4, 8))
identity = list(range(N))
assert compose(a, b, a) == compose(b, a, b)
assert sorted(map(len, cycle_decomposition(a))) == [1, 1, 1, 1, 1, 3, 3]
assert sorted(map(len, cycle_decomposition(b))) == [1, 1, 1, 1, 1, 3, 3]
assert orbit_partition((a, b)) == [list(range(1, 9)), [9], [10], [11]]

taus = [from_cycles((1, 9)), from_cycles((1, 10)), from_cycles((1, 11)), from_cycles((1, 2))]
all_generators = (a, b, *taus)
assert orbit_partition(all_generators) == [list(range(1, 12))]
product = compose(a, b, *taus)
cycles = cycle_decomposition(product)
assert cycles == [[1, 7, 6, 4, 8], [2, 11, 10, 9], [3, 5]]
finite_index = branch_index(a) + branch_index(b) + sum(branch_index(t) for t in taus)
infinity_index = branch_index(product)
assert finite_index == 12
assert infinity_index == 8
assert -2 * N + finite_index + infinity_index == -2
print("PASS: cusp braid, marked orbits, transitivity, product cycles, branch indices, genus")
