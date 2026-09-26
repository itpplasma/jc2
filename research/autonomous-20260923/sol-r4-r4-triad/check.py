"""Exact independent permutation audit for the R4 r=4 fibre passport.

This checks the printed cycles through SymPy's permutation and group
implementations.  The proof packet gives separate hand cycle and
Riemann--Hurwitz calculations; this script is not a source-realization test.
"""

from sympy.combinatorics.permutations import Permutation
from sympy.combinatorics.perm_groups import PermutationGroup
from sympy import Rational, diff, expand, symbols


def permutation(*cycles):
    return Permutation([tuple(i - 1 for i in cycle) for cycle in cycles], size=11)


def nontrivial_cycles(perm):
    return sorted(tuple(i + 1 for i in cycle) for cycle in perm.cyclic_form)


def ramification(perm, support):
    restricted = [perm(i - 1) + 1 for i in support]
    assert set(restricted) == set(support)
    seen = set()
    cycles = 0
    for start in support:
        if start in seen:
            continue
        cycles += 1
        point = start
        while point not in seen:
            seen.add(point)
            point = perm(point - 1) + 1
    return len(support) - cycles


a = permutation((1, 2, 3), (4, 5, 6))
b = permutation((2, 7, 5), (3, 4, 8))
tau = [permutation((6, 10)), permutation((9, 10)),
       permutation((1, 6)), permutation((2, 11))]

# SymPy multiplies permutations left-to-right; reverse printed products.
assert a * b * a == b * a * b
assert sorted(len(c) for c in a.cyclic_form) == [3, 3]
assert sorted(len(c) for c in b.cyclic_form) == [3, 3]
assert all(sorted(len(c) for c in t.cyclic_form) == [2] for t in tau)
assert sorted(PermutationGroup(a, b, *tau).orbit(0)) == list(range(11))

central = b * a
assert sorted(len(c) for c in central.cyclic_form) == [2, 6]
assert nontrivial_cycles(central) == [(1, 2, 7, 6, 4, 8), (3, 5)]

infinity_inverse = central
for t in tau:
    infinity_inverse = t * infinity_inverse
assert sorted(len(c) for c in infinity_inverse.cyclic_form) == [2, 4, 5]
assert nontrivial_cycles(infinity_inverse) == [
    (1, 10, 9, 4, 8), (2, 11, 7, 6), (3, 5)
]

central_group = PermutationGroup(central, *tau)
central_orbits = sorted((set(i + 1 for i in orbit)
                         for orbit in central_group.orbits()), key=len)
assert central_orbits == [
    {3, 5}, {1, 2, 4, 6, 7, 8, 9, 10, 11}
]

# The two independent Riemann--Hurwitz calculations produce genus zero.
generic_finite = sum(ramification(p, set(range(1, 12))) for p in [a, b, *tau])
generic_infinity = ramification(infinity_inverse, set(range(1, 12)))
assert (generic_finite, generic_infinity) == (12, 8)
assert -22 + generic_finite + generic_infinity == -2

degree_two, degree_nine = central_orbits
assert (ramification(central, degree_two),
        sum(ramification(t, degree_two) for t in tau),
        ramification(infinity_inverse, degree_two)) == (1, 0, 1)
assert -4 + 1 + 1 == -2
assert (ramification(central, degree_nine),
        sum(ramification(t, degree_nine) for t in tau),
        ramification(infinity_inverse, degree_nine)) == (5, 4, 7)
assert -18 + 5 + 4 + 7 == -2

# A mutated partner meridian would join the two central orbits.  The
# checker must notice that the marked rank-zero split has been lost.
mutation = PermutationGroup(central, *tau[:2], permutation((1, 3)), tau[3])
assert len(mutation.orbits()) == 1

# A separate exact polynomial calculation checks compatibility with the
# reviewed C3 rank-zero control, without asserting a global source glue.
h, j = symbols("h j")
local_u = h * j
local_v = h**2 - 2 * h * j**3 - Rational(1, 3) * j**6
local_jacobian = expand(diff(local_v, h) * diff(local_u, j)
                        - diff(local_v, j) * diff(local_u, h))
assert expand(local_jacobian - 2 * (h + j**3)**2) == 0
assert local_v.subs(j, 0) == h**2
assert local_v.subs(h, 0) == -j**6 / 3
assert local_u.subs(h, -j**3) == -j**4
assert local_v.subs(h, -j**3) == Rational(8, 3) * j**6
assert expand(local_v.subs(h, -j**3)**2
              + Rational(64, 9) * local_u.subs(h, -j**3)**3) == 0

print("PASS: braid, full transitivity, 5+4+2 poles, 9+2 central split, genus zero")
