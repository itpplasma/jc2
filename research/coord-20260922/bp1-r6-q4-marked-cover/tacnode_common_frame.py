#!/usr/bin/env python3
"""Exact finite-permutation check of the Q4 tacnode local constraints.

This is a local compatibility witness only; it is not a representation of the
complete affine-complement group.
"""

def compose(p, q):
    """Return p after q; permutations are tuples of images of 0,...,8."""
    return tuple(p[q[i]] for i in range(9))


def inverse(p):
    q = [0] * 9
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def cycles(p):
    seen = set()
    out = []
    for i in range(9):
        if i in seen:
            continue
        j, c = i, []
        while j not in seen:
            seen.add(j)
            c.append(j + 1)
            j = p[j]
        if len(c) > 1:
            out.append(tuple(c))
    return tuple(sorted((len(c) for c in out), reverse=True))


def transpositions(*pairs):
    p = list(range(9))
    for a, b in pairs:
        p[a - 1], p[b - 1] = b - 1, a - 1
    return tuple(p)


def orbit_sizes(generators):
    remaining = set(range(9))
    sizes = []
    while remaining:
        seed = next(iter(remaining))
        orbit = {seed}
        todo = [seed]
        while todo:
            i = todo.pop()
            for g in generators:
                j = g[i]
                if j not in orbit:
                    orbit.add(j)
                    todo.append(j)
        remaining -= orbit
        sizes.append(len(orbit))
    return sorted(sizes, reverse=True)


def artin_sigma(a, b):
    """Artin half twist on two meridians: (a,b) -> (aba^-1,a)."""
    return compose(compose(a, b), inverse(a)), a


# The two smooth tacnode branches have separate missing-branch supports.
# Each generic meridian is the product of the two index-two inertia cycles.
alpha = transpositions((1, 2), (3, 4))
beta = transpositions((5, 6), (7, 8))

assert cycles(alpha) == cycles(beta) == (2, 2)
assert {i for i in range(9) if alpha[i] != i}.isdisjoint(
    {i for i in range(9) if beta[i] != i}
)
assert compose(alpha, beta) == compose(beta, alpha)
gamma = transpositions((1, 5), (2, 6), (3, 7), (4, 8))
assert compose(compose(gamma, alpha), inverse(gamma)) == beta

# At a cusp, the two missing local orbits have size 3 and the source-count
# ledger leaves three retained singleton orbits. The two cusp meridians act
# by overlapping transpositions on each missing triple.
cusp_a = transpositions((1, 2), (4, 5))
cusp_b = transpositions((2, 3), (5, 6))
cusp_gamma = (1, 2, 0, 4, 5, 3, 6, 7, 8)
assert cycles(cusp_a) == cycles(cusp_b) == (2, 2)
assert compose(compose(cusp_gamma, cusp_a), inverse(cusp_gamma)) == cusp_b
assert compose(compose(cusp_a, cusp_b), cusp_a) == compose(
    compose(cusp_b, cusp_a), cusp_b
)
assert orbit_sizes((cusp_a, cusp_b)) == [3, 3, 1, 1, 1]

# Reuse the same common-frame pair at each of the eight node germs.
for _ in range(8):
    assert compose(alpha, beta) == compose(beta, alpha)
assert orbit_sizes((alpha, beta)) == [2, 2, 2, 2, 1]

# A tacnode has contact order two: the two-point fibre braid is sigma^4.
# For commuting branch meridians, sigma exchanges their common-frame images,
# so sigma^4 fixes them.
alpha0, beta0 = alpha, beta
for _ in range(4):
    alpha, beta = artin_sigma(alpha, beta)

assert cycles(alpha) == cycles(beta) == (2, 2)
assert (alpha, beta) == (alpha0, beta0)
assert compose(alpha, beta) == compose(beta, alpha)

print("degree 9 local frame: PASS")
print("meridian cycle type on every branch: 2^2 1^5")
print("two-branch moved supports: disjoint, sizes 4 and 4; one common fixed sheet")
print("same irreducible-meridian conjugacy class: explicit conjugator PASS")
print("two cusps: B3 relation and 3+3+1+1+1 local orbits: PASS")
print("eight nodes: commutator and 2+2+2+2+1 local orbits: PASS each")
print("one tacnode: sigma^4 common-frame relation: PASS")
