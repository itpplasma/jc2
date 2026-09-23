#!/usr/bin/env python3
"""Exact independent permutation oracle; no scalar fibre-shift test is used."""
from itertools import permutations, product
from collections import Counter
from math import gcd
import json


def mul(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def power(a, k):
    if k < 0:
        inv = [0] * len(a)
        for i, j in enumerate(a):
            inv[j] = i
        return power(tuple(inv), -k)
    out = tuple(range(len(a)))
    for _ in range(k):
        out = mul(out, a)
    return out


def cycles(a):
    seen, out = set(), []
    for i in range(len(a)):
        if i in seen:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = a[j]
        out.append(c)
    return out


y = tuple((i + 1) % 15 for i in range(15))
h = power(y, 5)
required = (1,) * 6 + (3,) * 3
relaxed = (1,) * 6 + (9,)
counts, positive = Counter(), []
total = 0
for p in permutations(range(5)):
    if any(p[p[i]] != i for i in range(5)):
        continue
    if sum(p[i] == i for i in range(5)) != 1:
        continue
    for a in product(range(3), repeat=5):
        if any((a[i] + a[p[i]]) % 3 != 1 for i in range(5)):
            continue
        x = tuple(p[i % 5] + 5 * ((i // 5 + a[i % 5]) % 3)
                  for i in range(15))
        assert power(x, 2) == power(y, 5) == h
        assert len(cycles(y)) == 1  # actual action is transitive
        m = mul(x, power(y, -2))
        shape = tuple(sorted(map(len, cycles(m))))
        counts[shape] += 1
        total += 1
        if shape == relaxed:
            outer = next(c for c in cycles(m) if len(c) == 9)
            hc = mul(power(h, 2), power(m, -1))
            assert all(power(hc, 9)[i] == i for i in outer)
            assert any(power(hc, 3)[i] != i for i in outer)
            positive.append(dict(x=x, y=y, meridian=m, cable_fibre=hc))
assert total == 135
assert counts[required] == 0
assert len(positive) == 5

# A second exact check computes orders by walking literal quotient vertices,
# not by the closed expression for the order of d in the written proof.
lattice_checks = 0
for N in range(1, 10):
    for ell in range(1, 13):
        for beta in range(N):
            def reduce(u, v):
                k, u = divmod(u, ell)
                return u, (v - k * beta) % N
            state, order = (0, 0), 0
            while True:
                state = reduce(state[0] + 1, state[1])
                order += 1
                if state == (0, 0):
                    break
            assert N * ell // order == gcd(N, beta)
            lattice_checks += 1

print(json.dumps(dict(
    status="PASS", candidates=total, prohibited_actions=counts[required],
    relaxed_marking_controls=len(positive), witness=positive[0],
    lattice_order_checks=lattice_checks,
    meridian_shapes={str(k): v for k, v in sorted(counts.items())}), indent=2))
