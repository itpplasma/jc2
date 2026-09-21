#!/usr/bin/env python3
"""Exact finite-set/permutation controls for the forest-core author packet.

This tests the combinatorial specification by independent membership scans;
it does not prove geometric tube transport or actual Keller realization.
Standard Python only. No files, network, or external code are used.
"""

from itertools import product


def is_component_simple_forest(branch_counts):
    """Branch-count matrix: rows are selected points, columns components."""
    if not branch_counts:
        return True
    h = len(branch_counts[0])
    if any(len(row) != h or any(b not in (0, 1) for b in row)
           or not any(row) for row in branch_counts):
        return False
    parent = {}

    def root(v):
        parent.setdefault(v, v)
        while parent[v] != v:
            v = parent[v]
        return v

    for y, row in enumerate(branch_counts):
        for i, b in enumerate(row):
            if not b:
                continue
            a, c = root(("c", i)), root(("p", y))
            if a == c:
                return False
            parent[a] = c
    return True


def subsets(mask):
    sub = mask
    while True:
        yield sub
        if not sub:
            return
        sub = (sub - 1) & mask


def defects_with_budget(available, budget):
    if not available:
        yield ()
        return
    for v in subsets(available[0]):
        cost = v.bit_count()
        if cost <= budget:
            for rest in defects_with_budget(available[1:], budget - cost):
                yield (v,) + rest


def exhaustive_set_oracle():
    """All E_i and all defect sets allowed by B, mu<=5, h<=3.

    Repeated unibranch leaves and a path of mutual contacts test overlapping
    defects, repeated component appearances, and nonincident overlapping E_i.
    """
    cases = 0
    for mu in range(2, 6):
        full = (1 << mu) - 1
        for h in range(1, min(3, mu - 1) + 1):
            incidences = [(i,) for i in range(h)] + [(0,)]
            incidences += [(i, i + 1) for i in range(h - 1)]
            matrix = [tuple(int(i in row) for i in range(h))
                      for row in incidences]
            assert is_component_simple_forest(matrix)
            for missing in product(range(1, full + 1), repeat=h):
                total_e = sum(e.bit_count() for e in missing)
                if total_e > mu - 1:
                    continue
                if any(missing[i] & missing[j]
                       for row in incidences for i in row for j in row if i < j):
                    continue
                retained = []
                for row in incidences:
                    local_missing = 0
                    for i in row:
                        local_missing |= missing[i]
                    retained.append(full ^ local_missing)
                for defects in defects_with_budget(retained, mu - 1 - total_e):
                    delta = sum(v.bit_count() for v in defects)
                    reserve = mu - 1 - total_e - delta
                    actual = [r & ~v for r, v in zip(retained, defects)]
                    # Independent oracle: inspect membership of each sheet in
                    # each actual-source set, not the proof's union-size bound.
                    common = {s for s in range(mu)
                              if all(a & (1 << s) for a in actual)}
                    assert len(common) >= 1 + reserve
                    cases += 1
    return cases


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def transposition(n, a, b):
    p = list(range(n))
    p[a], p[b] = p[b], p[a]
    return tuple(p)


def group(gens):
    n = len(gens[0])
    seen = {tuple(range(n))}
    frontier = list(seen)
    while frontier:
        x = frontier.pop()
        for s in gens:
            y = compose(s, x)
            if y not in seen:
                seen.add(y)
                frontier.append(y)
    return seen


def fixed(gens):
    return {i for i in range(len(gens[0])) if all(g[i] == i for g in gens)}


def controls():
    # Repetition: unrestricted-connector cost fails, forest reuse succeeds.
    missing = [{0}, {1}]
    incidence = [(0,), (0,), (0, 1), (1,)]
    assert is_component_simple_forest([(1, 0), (1, 0), (1, 1), (0, 1)])
    raw_cost = sum(sum(len(missing[i]) for i in row) for row in incidence)
    actual = [{0, 1, 2}.difference(set().union(*(missing[i] for i in row)))
              for row in incidence]
    assert raw_cost == 5 > 3 - 1
    assert set.intersection(*actual) == {2}

    # A four-cycle has locally valid branch data but no shared fixed sheet.
    a, b = transposition(5, 0, 1), transposition(5, 2, 3)
    c, d = transposition(5, 1, 2), transposition(5, 3, 4)
    k0, k1 = (a, b), (c, d)
    assert fixed(k0) == {4} and fixed(k1) == {0}
    assert len(group(k0)) == len(group(k1)) == 4
    assert len(group(k0 + k1)) == 120 and fixed(k0 + k1) == set()
    assert 2 + 2 == 5 - 1  # e1+e2=mu-1, both selected Delta=0
    assert not is_component_simple_forest([(1, 1), (1, 1)])

    theta1 = (1, 2, 0, 3, 4)  # (123), one-based
    theta2 = (0, 1, 3, 4, 2)  # (345), one-based
    assert {theta1[i] for i in (0, 1)} == {1, 2}
    assert {theta2[i] for i in (2, 3)} == {3, 4}
    holonomy = compose(inverse(theta1), theta2)
    assert {holonomy[i] for i in (2, 3)} != {2, 3}

    # Independent rewhiskering aligns labels but changes generation.
    g = (4, 0, 1, 2, 3)
    aligned = tuple(compose(compose(g, p), inverse(g)) for p in k1)
    assert set(aligned) == set(k0)
    assert len(group(k0 + aligned)) == 4
    assert fixed(k0 + aligned) == {4}

    # Collapsing two intrinsic branches to one incidence is illegal.
    assert not is_component_simple_forest([(2,), (2,)])
    assert is_component_simple_forest([(1,), (1,)])  # mutant passes topology
    assert 2 + 2 == 5 - 1  # e=2 plus unselected defect reserve 2
    assert fixed(k0 + k1) == set()  # mutant conclusion still fails


if __name__ == "__main__":
    count = exhaustive_set_oracle()
    controls()
    print(f"PASS: {count} exact finite-set instances (2<=mu<=5, 1<=h<=3)")
    print("PASS: repeated-cost strict improvement, cycle, holonomy, rewhiskering")
    print("PASS: intrinsic-multibranch mutation rejected")
    print("SCOPE: combinatorial controls only; geometric theorem needs review")
