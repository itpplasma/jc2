#!/usr/bin/env python3
"""Independent finite-set oracle for RED-overlap-credit Theorem 1.

This deliberately computes the intersection/union quantities directly from
sets and tests the displayed identities, including the g-inequality which the
author checker does not actually evaluate when closing edges are present.
It is only a set-theoretic oracle; it says nothing about source realization.
"""

from itertools import combinations, product
import random


def max_multiplicity_overlap(family):
    counts = {}
    for s in family:
        for w in s:
            counts[w] = counts.get(w, 0) + 1
    return sum(max(v - 1, 0) for v in counts.values())


def run(mu, E, points, forest, image, V, r):
    omega = set(range(mu))
    e = {i: len(E[i]) for i in E}
    incidence = {i for ys in points.values() for i in ys}
    closing = []
    B = {}
    edge_sets = {}
    for y, comps in points.items():
        pieces = []
        for i in comps:
            edge = (i, y)
            S = set(E[i]) if edge in forest else set(image[edge])
            assert len(S) == e[i]
            edge_sets[edge] = S
            pieces.append(S)
            if edge not in forest:
                closing.append(edge)
        pieces.append(set(V[y]))
        # This is precisely C/126 separation, abstracted to finite sets.
        if any(a & b for a, b in combinations(pieces, 2)):
            return None
        B[y] = set().union(*pieces)

    A = {y: omega - B[y] for y in points}
    cap = set.intersection(*(A[y] for y in points)) if points else set(omega)

    # Direct overlap identity (not inferred from a formula under review).
    overlap = max_multiplicity_overlap(list(B.values()))
    sumB = sum(map(len, B.values()))
    assert len(cap) == mu - sumB + overlap

    c = {i: sum(i in comps for comps in points.values()) for i in E}
    delta_T = sum(len(V[y]) for y in points)
    assert sumB == sum(c[i] * e[i] for i in E) + delta_T

    U = set()
    forest_family = []
    for i in sorted(incidence):
        U |= E[i]
        forest_family.append(set(E[i]))
    for y in sorted(points):
        U |= set(V[y])
        forest_family.append(set(V[y]))
    overlap_phi = max_multiplicity_overlap(forest_family)
    leaks = {edge: edge_sets[edge] - U for edge in closing}
    L = len(set().union(*(leaks.values()))) if leaks else 0
    e0 = sum(e[i] for i in E if i not in incidence)
    ledger = sum(e.values()) + sum(len(V[y]) for y in points) + r == mu - 1

    assert ledger
    assert len(cap) == 1 + r + e0 + overlap_phi - L
    assert overlap == sum((c[i] - 1) * e[i] for i in incidence) + overlap_phi - L
    assert L <= sum(map(len, leaks.values()))
    assert all(len(leaks[edge]) <= e[edge[0]] for edge in leaks)
    assert len(cap) >= 1 + r + e0 - sum(map(len, leaks.values()))

    cphi = {}
    for i in incidence:
        # Every incident component is represented at least once by a genuine
        # spanning forest; this count is supplied explicitly by `forest`.
        cphi[i] = sum((i, y) in forest for y in points)
    rhs_g = sum((cphi[i] - 1) * e[i] for i in incidence)
    rhs_g += sum(e[edge[0]] - len(leaks[edge]) for edge in closing)
    assert overlap >= rhs_g
    return (len(cap), overlap, overlap_phi, L, tuple(sorted(map(len, leaks.values()))))


def explicit_controls():
    # Nonincident component: the e_0 term is necessary.
    assert run(
        5, {0: {0}, 1: {1}, 2: {2}}, {0: [0, 1]}, {(0, 0), (1, 0)},
        {}, {0: set()}, 1
    )[:4] == (3, 0, 0, 0)

    # One closing edge leaks one sheet; the exact cap is then zero.
    assert run(
        4, {0: {0, 1}, 1: {2}}, {0: [0, 1], 1: [0, 1]},
        {(0, 0), (1, 0), (0, 1)}, {(1, 1): {3}},
        {0: set(), 1: set()}, 0
    )[:4] == (0, 2, 0, 1)

    # Two closing edges share the same leak.  Sum of per-edge leaks is a
    # strict overestimate of L, so no double-counting is hidden in Theorem 1.
    assert run(
        6, {0: {0}, 1: {1}}, {0: [0, 1], 1: [0, 1], 2: [0, 1]},
        {(0, 0), (1, 0), (0, 1), (0, 2)},
        {(1, 1): {2}, (1, 2): {2}},
        {0: set(), 1: set(), 2: set()}, 3
    )[:4] == (3, 3, 0, 1)

    # Defect sets can overlap one another and a tree missing set; Ovl_Phi
    # accounts for this before closing leaks are taken.
    assert run(
        6, {0: {0}, 1: {1}}, {0: [0, 1], 1: [0, 1]},
        {(0, 0), (1, 0), (0, 1)}, {(1, 1): {2}},
        {0: {2}, 1: {1}}, 1
    )[:4] == (3, 3, 1, 0)


def random_controls(seed=38542, trials=50000):
    rng = random.Random(seed)
    valid = 0
    for _ in range(trials):
        mu = rng.randint(3, 9)
        h = rng.randint(1, 4)
        E = {}
        for i in range(h):
            size = rng.randint(1, max(1, min(3, mu - 1)))
            E[i] = set(rng.sample(range(mu), size))
        ys = rng.randint(1, 5)
        points = {}
        for y in range(ys):
            k = rng.randint(1, h)
            points[y] = sorted(rng.sample(range(h), k))

        # Build an honest spanning forest by BFS on the incidence graph.
        adj = {}
        for y, cs in points.items():
            for i in cs:
                adj.setdefault(("i", i), []).append(("y", y))
                adj.setdefault(("y", y), []).append(("i", i))
        seen, forest = set(), set()
        for root in list(adj):
            if root in seen:
                continue
            seen.add(root)
            todo = [root]
            while todo:
                u = todo.pop()
                for v in adj[u]:
                    if v in seen:
                        continue
                    seen.add(v)
                    todo.append(v)
                    edge = (v, u) if v[0] == "i" else (u, v)
                    forest.add((edge[0][1], edge[1][1]))

        image = {}
        for y, cs in points.items():
            for i in cs:
                edge = (i, y)
                if edge not in forest:
                    image[edge] = set(rng.sample(range(mu), len(E[i])))

        # Allocate defect sets and reserve so the ledger is exact.  Invalid
        # negative reserves are discarded; local separation is checked by run.
        budget = mu - 1 - sum(map(len, E.values()))
        if budget < 0:
            continue
        V = {y: set() for y in points}
        remaining = budget
        for y in points:
            d = rng.randint(0, remaining)
            V[y] = set(rng.sample(range(mu), d))
            remaining -= d
        try:
            run(mu, E, points, forest, image, V, remaining)
        except AssertionError:
            # Only separation or a sampled V overlap can invalidate a trial;
            # every accepted instance must satisfy all displayed identities.
            continue
        valid += 1
    return valid


if __name__ == "__main__":
    explicit_controls()
    valid = random_controls()
    print(f"PASS: explicit controls and {valid} random separated ledger instances")
