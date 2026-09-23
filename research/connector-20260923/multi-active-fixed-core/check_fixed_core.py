#!/usr/bin/env python3
"""Exact finite-action checks for the multi-active fixed-core theorem.

No external packages, network access, or Git mutations. These checks verify
finite permutation statements only, NOT algebraic realization, source
hypotheses, connector words, or topology. Python 3.10+.
"""
from __future__ import annotations
import itertools as it
import json
import random
from collections import Counter, deque
from typing import Iterable

Perm = tuple[int, ...]
COUNTS: Counter[str] = Counter()


def require(ok: bool, label: str) -> None:
    if not ok:
        raise AssertionError(label)
    COUNTS[label] += 1


def validate(p: Perm, n: int) -> None:
    if len(p) != n or set(p) != set(range(n)):
        raise ValueError("Not a permutation of the declared sheet set")


def cycle(n: int, points: Iterable[int]) -> Perm:
    points = tuple(points)
    if len(set(points)) != len(points) or any(not 0 <= x < n for x in points):
        raise ValueError("Invalid cycle")
    p = list(range(n))
    if points:
        for x, y in zip(points, points[1:] + points[:1]):
            p[x] = y
    return tuple(p)


def support(gens: Iterable[Perm]) -> set[int]:
    return {x for p in gens for x, y in enumerate(p) if x != y}


def partition(n: int, generators: Iterable[Perm], initial=None) -> tuple[tuple[int, ...], ...]:
    """Orbits by union-find; an initial partition can be joined with cycles."""
    parent = list(range(n))
    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def join(x, y):
        x, y = root(x), root(y)
        if x != y:
            parent[y] = x
    if initial is not None:
        for block in initial:
            for x in block[1:]:
                join(block[0], x)
    for p in generators:
        validate(p, n)
        for x, y in enumerate(p):
            join(x, y)
    blocks = {}
    for x in range(n):
        blocks.setdefault(root(x), []).append(x)
    return tuple(sorted(tuple(b) for b in blocks.values()))


def compose(a: Perm, b: Perm) -> Perm:
    return tuple(a[b[x]] for x in range(len(a)))


def explicit_group(n: int, gens: list[Perm]) -> set[Perm]:
    """Independent word-enumeration oracle, used only for n<=6."""
    identity = tuple(range(n))
    seen, queue = {identity}, deque([identity])
    while queue:
        p = queue.popleft()
        for q in gens:
            r = compose(q, p)
            if r not in seen:
                seen.add(r)
                queue.append(r)
    return seen


def all_partitions(n: int):
    def rec(i, blocks):
        if i == n:
            yield tuple(tuple(b) for b in blocks)
            return
        for j in range(len(blocks)):
            blocks[j].append(i)
            yield from rec(i + 1, blocks)
            blocks[j].pop()
        blocks.append([i])
        yield from rec(i + 1, blocks)
        blocks.pop()
    yield from rec(0, [])


def action_report(n: int, inertia: list[Perm], factors: list[tuple[int, list[Perm]]],
                  u: int, transports: list[Perm]) -> dict:
    if u < 0 or not inertia:
        raise ValueError("Need a nonempty active set and u>=0")
    for p in inertia:
        validate(p, n)
        if not support([p]):
            raise ValueError("An active inertia must be nontrivial")
    es = [len(support([p])) for p in inertia]
    deltas = []
    gens = list(inertia)
    for i, group_gens in factors:
        if not 0 <= i < len(inertia) or not group_gens:
            raise ValueError("Invalid branch-factor declaration")
        for p in group_gens:
            validate(p, n)
        # Actual subgroup containment is geometric. This finite support theorem
        # only needs this necessary containment, which it checks explicitly.
        if not support([inertia[i]]) <= support(group_gens):
            raise ValueError("Unaligned branch support")
        deltas.append(len(support(group_gens)) - es[i])
        gens.extend(group_gens)
    if n - sum(es) - sum(deltas) != 1 + u:
        raise ValueError("The declared saturated Euler identity fails")
    fixed = sorted(set(range(n)) - support(gens))
    require(len(fixed) >= 1 + u, "fixed_core_bound")
    blocks = partition(n, gens)
    together = partition(n, gens + transports)
    quotient = partition(n, transports, blocks)
    require(together == quotient, "orbit_graph_identity")
    indices = [n - len(partition(n, [p])) for p in transports]
    require(len(together) >= len(blocks) - sum(indices), "transport_rank_bound")
    require(len(blocks) >= 2 + u, "nontrivial_core_orbit_count")
    if len(together) == 1:
        require(sum(indices) >= len(blocks) - 1 >= 1 + u, "transitive_transport_cost")
    return {"sheets": n, "inactive_primes": u, "fixed_sheets": fixed,
            "core_orbits": [list(b) for b in blocks],
            "transport_index": sum(indices), "completed_transitive": len(together) == 1}


def test_euler() -> None:
    # Direct stratum sum versus collapsed branch-support expression, arbitrary
    # component incidence multiplicities (including self-branches).
    rng = random.Random(20260923)
    for _ in range(1500):
        h = rng.randint(1, 5)
        n = rng.randint(12, 35)
        es = [rng.randint(1, 4) for _ in range(h)]
        singular = []
        for __ in range(rng.randint(0, 7)):
            branch_components = [rng.randrange(h) for ___ in range(rng.randint(1, 5))]
            deltas = [rng.randint(0, 2) for ___ in branch_components]
            singular.append((branch_components, deltas))
        incidences = Counter(i for bs, _ in singular for i in bs)
        chi_complement = 1 - h + sum(len(bs)-1 for bs, _ in singular)
        direct = n*chi_complement + sum((n-es[i])*(1-incidences[i]) for i in range(h))
        direct += sum(n-sum(es[i]+d for i,d in zip(bs,ds)) for bs,ds in singular)
        collapsed = n-sum(es)-sum(sum(ds) for _,ds in singular)
        require(direct == collapsed, "Euler_stratification_identity")


def test_supports() -> list[dict]:
    rng = random.Random(82147)
    reports = []
    for _ in range(1200):
        h, u = rng.randint(1, 4), rng.randint(0, 5)
        es = [rng.randint(2, 4) for __ in range(h)]
        factor_deltas = [[rng.randint(0, 3) for ___ in range(rng.randint(0, 4))] for __ in range(h)]
        n = 1+u+sum(es)+sum(map(sum, factor_deltas))
        inertia, factors = [], []
        for i,e in enumerate(es):
            base = rng.sample(range(n), e)
            sigma = cycle(n, base)
            inertia.append(sigma)
            for delta in factor_deltas[i]:
                additions = rng.sample(sorted(set(range(n))-set(base)), delta)
                factors.append((i, [sigma]+[cycle(n, [base[0], x]) for x in additions]))
        transports = [cycle(n, rng.sample(range(n), rng.randint(2, min(n,5))))
                      for __ in range(rng.randint(0,4))]
        action_report(n, inertia, factors, u, transports)
    # Sharp controls: several nontrivial active inertia groups and inactive cost.
    for h in range(1,5):
        for u in range(5):
            n = 2*h+1+u
            inertia = [cycle(n, [2*i,2*i+1]) for i in range(h)]
            transports = [cycle(n,[0,2*i]) for i in range(1,h)]
            transports += [cycle(n,[0,x]) for x in range(2*h,n)]
            r = action_report(n,inertia,[],u,transports)
            require(r['completed_transitive'], "sharp_connected_control")
            require(r['transport_index'] == len(r['core_orbits'])-1, "sharp_index_control")
            reports.append(r)
    return reports


def test_mergers() -> None:
    for n in range(1,6):
        permutations = list(it.permutations(range(n)))
        for blocks in all_partitions(n):
            for p in permutations:
                index = n-len(partition(n,[p]))
                merged = partition(n,[p],blocks)
                require(len(merged) >= len(blocks)-index, "exhaustive_partition_merger")


def test_independent_oracle() -> None:
    rng=random.Random(6902)
    for n in range(2,7):
        for _ in range(16):
            gens=[tuple(rng.sample(range(n),n)) for __ in range(rng.randint(1,3))]
            group=explicit_group(n,gens)
            seen=set()
            orbits=[]
            for x in range(n):
                if x not in seen:
                    orbit={g[x] for g in group}
                    seen |= orbit
                    orbits.append(tuple(sorted(orbit)))
            require(tuple(sorted(orbits)) == partition(n,gens), "independent_word_orbits")
            fixed={x for x in range(n) if all(g[x]==x for g in group)}
            require(fixed == set(range(n))-support(gens), "independent_word_fixed_sets")
    # Normal generation is NOT generation by the chosen aligned factor.
    n=4
    sigma=cycle(n,[0,1])
    full=explicit_group(n,[cycle(n,[0,1]),cycle(n,[1,2]),cycle(n,[2,3])])
    def inverse(p):
        return tuple(p.index(x) for x in range(len(p)))
    conjugates=[compose(g,compose(sigma,inverse(g))) for g in full]
    require(len(partition(n,conjugates))==1 and len(partition(n,[sigma]))==3,
            "mutation_normal_generation_not_generation")
    # Arbitrary rewhiskering can lose a fixed sheet and alignment must reject it.
    try:
        action_report(3,[cycle(3,[0,1])],[(0,[cycle(3,[1,2])])],0,[])
    except ValueError:
        require(True,"mutation_misaligned_support_rejected")
    else:
        raise AssertionError("Misalignment accepted")
    try:
        action_report(3,[cycle(3,[0,1])],[],1,[])
    except ValueError:
        require(True,"mutation_false_Euler_value_rejected")
    else:
        raise AssertionError("False source Euler accepted")


def main() -> None:
    test_euler()
    examples=test_supports()
    test_mergers()
    test_independent_oracle()
    print(json.dumps({"status":"PASS", "counts":dict(sorted(COUNTS.items())),
                      "total_assertions":sum(COUNTS.values()),
                      "scope":"Finite-action checks only; no source or topology certification",
                      "sharp_multi_active_example":examples[7]},indent=2))


if __name__ == '__main__':
    main()
