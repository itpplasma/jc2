#!/usr/bin/env python3
"""Exact behavioral oracle: explicit peripheral permutations versus (T).

Information target: test every primitive slope in the stated finite box,
including negative coordinates, against the actual cycle decomposition of
independently constructed longitude/meridian permutations. No source claim.
"""
from math import gcd, lcm
import json


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def power(p, exponent):
    if exponent < 0:
        inv = [0] * len(p)
        for i, j in enumerate(p):
            inv[j] = i
        return power(tuple(inv), -exponent)
    answer = tuple(range(len(p)))
    for _ in range(exponent):
        answer = compose(p, answer)
    return answer


def cycles(p):
    unseen = set(range(len(p)))
    sizes = []
    while unseen:
        i = min(unseen)
        length = 0
        while i in unseen:
            unseen.remove(i)
            length += 1
            i = p[i]
        sizes.append(length)
    return sorted(sizes)


def peripheral(n, e, k):
    labels = [(i, j) for i in range(n) for j in range(e)]
    index = {label: z for z, label in enumerate(labels)}
    # n longitude steps equal -k meridian steps in the quotient.
    longitude = tuple(index[((i + 1) % n, (j - k * (i == n - 1)) % e)]
                      for i, j in labels)
    meridian = tuple(index[(i, (j + 1) % e)] for i, j in labels)
    return longitude, meridian


def observed(n, e, k, a, b):
    longitude, meridian = peripheral(n, e, k)
    action = compose(power(longitude, a), power(meridian, b))
    lengths = cycles(action)
    assert len(set(lengths)) == 1
    return lcm(*lengths), lengths


checked = 0
for n in range(1, 7):
    for e in range(1, 9):
        for k in range(e):
            for a in range(-5, 6):
                for b in range(-5, 6):
                    if gcd(a, b) != 1:
                        continue
                    order, lengths = observed(n, e, k, a, b)
                    prediction = n * e // gcd(n * e, a * e, a * k - b * n)
                    assert order == prediction, (n, e, k, a, b, order, prediction)
                    gate = (a % n == 0 and (b - k * (a // n)) % e == 0)
                    assert (order == 1) == gate
                    assert order % (n // gcd(n, a)) == 0
                    checked += 1

controls = []
for name, n, e, k, a, b, expected in [
    ("positive_residue_one_gate", 1, 2, 19, -1, -3, 1),
    ("negative_deep_twist", 1, 19, 19, -1, -3, 19),
    ("higher_residue_inertia_three", 2, 3, 0, -1, 0, 2),
    ("fixed_meridians_still_move_longitudinally", 2, 1, 0, -1, 0, 2),
    ("outer_slope_allows_residue_two", 2, 3, 1, 2, 1, 1),
]:
    order, lengths = observed(n, e, k, a, b)
    assert order == expected
    controls.append(dict(name=name, n=n, e=e, k=k, a=a, b=b,
                         order=order, cycle_lengths=lengths))

# Mutations encode the two rejected extensions, not the implementation.
assert observed(1, 19, 19, -1, -3)[0] != 19 // gcd(19, 19)
assert observed(2, 3, 0, -1, 0)[0] != 3 // gcd(3, 0)

# Exact root-of-unity separation: q is the order of the root, hence
# zeta**j=1 iff q divides j. Multiplicities are Euler phi(q).
root_separation = []
for q in (2, 3, 4, 6, 12):
    exponent = 0 if 8 % q else next(j for j in (2, 3) if j % q)
    root_separation.append(dict(root_order=q, first_difference=exponent,
                                root_count=sum(gcd(i, q) == 1 for i in range(1, q + 1))))
assert sum(row["root_count"] for row in root_separation) == 11
assert next(r for r in root_separation if r["root_order"] == 2)["first_difference"] == 3

print(json.dumps(dict(status="PASS", checked_slopes=checked,
                     range=dict(n=[1, 6], e=[1, 8], k="0..e-1",
                                a=[-5, 5], b=[-5, 5], primitive=True),
                     rejected_mutations=2, controls=controls,
                     root_separation=root_separation,
                     nonclaims="No actual Keller source, cap, support, or global centrality is constructed."),
                 indent=2))
