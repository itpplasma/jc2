#!/usr/bin/env python3
"""Exact finite controls, not a universal theorem or a source-realization check."""

from math import gcd
import sys

import sympy as sp


checks = 0


def check(condition, label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1


def cycle(n, labels):
    p = list(range(n))
    for a, b in zip(labels, labels[1:] + labels[:1]):
        p[a] = b
    return tuple(p)


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def power(p, k):
    if k < 0:
        inv = [0] * len(p)
        for a, b in enumerate(p):
            inv[b] = a
        return power(tuple(inv), -k)
    result = tuple(range(len(p)))
    for _ in range(k):
        result = compose(p, result)
    return result


def orbits(generators):
    remaining = set(range(len(generators[0])))
    result = []
    while remaining:
        found = {min(remaining)}
        frontier = list(found)
        while frontier:
            a = frontier.pop()
            for p in generators:
                b = p[a]
                if b not in found:
                    found.add(b)
                    frontier.append(b)
        result.append(found)
        remaining -= found
    return result


u, v, t, y, s = sp.symbols("u v t y s")
sharp = []
for m in range(2, 7):
    for kap in range(1, 7):
        H = sum(sp.binomial(kap, l) * u ** (kap - l) * v ** (m*l + 1)
                / sp.Integer(m*l + 1) for l in range(kap + 1))
        const = sp.integrate((s**m - 1)**kap, (s, 0, 1))
        check(sp.expand(sp.diff(H, v) - (u + v**m)**kap) == 0,
              ("jacobian", m, kap))
        critical_value = sp.expand(H.subs({u: -t**m, v: t}))
        check(critical_value == const * t**(m*kap + 1),
              ("discriminant_parameter", m, kap))
        check(const != 0 and gcd(m, m*kap + 1) == 1,
              ("primitive_full_germ", m, kap))
        # Direct map degree and critical multiplicity give the retained count.
        degree = sp.degree(H, v)
        alpha = kap + 1
        retained = degree - alpha
        check(retained == (m-1)*kap, ("retained_count", m, kap))
        check(m*(alpha-1) - degree + 1 == 0, ("zero_surplus", m, kap))
        sharp.append((m, kap, int(degree), int(retained)))
        if m <= 3 and kap <= 3:
            # Eliminate the critical parameter, independently of its image formula.
            resultant = sp.resultant(H-y, sp.diff(H, v), v)
            reduced = sp.Poly(resultant, y, u).sqf_part().monic()
            expected = sp.Poly(y**m - const**m * (-u)**(m*kap+1), y, u)
            check(reduced == expected, ("independent_discriminant", m, kap))

# Positive A2 and hostile higher-cusp control against the false half-bound.
check((2, 1, 3, 1) in sharp, "A2_equality")
check((2, 2, 5, 2) in sharp and 2*2 > 3, "A4_rejects_half_bound_mutation")
H4 = v**5/5 + 2*u*v**3/3 + u**2*v
check(sp.expand(5*H4.subs(u, 3*t/10)
                - (v**5+t*v**3+sp.Rational(9, 20)*t**2*v)) == 0,
      "reviewed_A4_coordinate_transport")

# Full polynomial residue maps: gcd(h-a,h') counts finite multiplicity loss.
residue_cases = [(s**d, [0]) for d in range(1, 9)]
residue_cases += [(s**3-3*s, [-2, 2]), ((s**2-1)**2, [0, 1])]
for h, branch_values in residue_cases:
    d = sp.degree(h, s)
    losses = [sp.degree(sp.gcd(h-a, sp.diff(h, s)), s) for a in branch_values]
    check(sum(losses) == d-1, ("finite_RH", h))
    # The pole order contributes d-1 at the sole infinity point.
    check(sum(losses)+(d-1) == 2*d-2, ("projective_RH", h))
h = (s**2-1)**2
omitted = sp.degree(sp.gcd(h, sp.diff(h, s)), s)
check(omitted != sp.degree(h, s)-1, "omit_finite_branch_value_mutation_rejected")
check(3 != 2*4-2, "count_infinity_twice_mutation_rejected")

# Test the actual Artin relation on concrete overlapping cycles, not a table
# that merely restates the divisibility predicate.
artin_pairs = 0
for e in range(2, 10):
    n = 2*e-1
    a = cycle(n, list(range(e)))
    b = cycle(n, list(range(e-1, n)))
    product = compose(a, b)
    check(len(orbits([a, b])) == 1, ("actual_local_transitivity", e))
    for q in range(3, 102, 2):
        h = (q-1)//2
        relation = compose(compose(power(product, h), a), power(product, -h)) == b
        check(relation == (q % n == 0), ("Artin_relation", e, q))
        artin_pairs += 1
check(len(orbits([tuple(range(2))])) == 2,
      "unramified_two_sheet_orbit_mutation_rejected")

# Threshold control: b=3, I_out=3, e=2 survives local/source counting.
# These are compatible local actions, NOT a representation of an actual curve.
edges = [cycle(6, [a, (a+1) % 6]) for a in range(6)]
node_groups = [edges[0], edges[2], edges[4]]
check(sorted(map(len, orbits(node_groups))) == [2, 2, 2], "triple_orbits")
for a, b in [(edges[0], edges[1]), (edges[2], edges[3]), (edges[4], edges[5])]:
    check(sorted(map(len, orbits([a, b]))) == [1, 1, 1, 3], "A2_orbits")
    check(compose(compose(a, b), a) == compose(compose(b, a), b), "A2_relation")
check(len(orbits(edges)) == 1, "compatible_action_is_transitive")
check(2+3 == 6-1 and 6-3*2 == 0, "threshold_ledger")
check(not (3 <= 3-1), "strict_threshold_excludes_false_extension")

print("PASS_EXACT_CONTROLS")
print(f"checks={checks}, sharp_maps={len(sharp)}, Artin_pairs={artin_pairs}")
print(f"Python={sys.version.split()[0]}, SymPy={sp.__version__}")
print("No universal topology, actual-source realization, or H_B closure tested.")
