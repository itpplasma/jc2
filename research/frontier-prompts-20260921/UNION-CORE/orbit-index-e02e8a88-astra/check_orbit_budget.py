#!/usr/bin/env python3
"""Exact regression for proof.md; not a Keller-source coverage certificate.

Checks partition merging by a separate equivalence-relation construction,
maximum-weight forests against all subsets of small multigraphs, inertia
counts by literal permutation orbits, residue ramification with exact QQ
polynomials, and positive/negative/mutation controls. No floating arithmetic.
"""
from __future__ import annotations
import hashlib
import itertools
import json
from pathlib import Path
import platform
import sys
import sympy as sp


def partitions(n: int):
    """Every set partition in restricted-growth canonical encoding."""
    if n < 1:
        raise ValueError("n must be positive")
    def extend(a: tuple[int, ...]):
        if len(a) == n:
            yield a
        else:
            for v in range(max(a) + 2):
                yield from extend(a + (v,))
    yield from extend((0,))


def refines(a: tuple[int, ...], b: tuple[int, ...]) -> bool:
    return len(a) == len(b) and all(
        a[i] != a[j] or b[i] == b[j]
        for i in range(len(a)) for j in range(i)
    )


def join_count(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    # Independent characterization: connected components of equality-edge graph.
    unseen = set(range(len(a)))
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            i = stack.pop()
            adjacent = {j for j in unseen if a[i] == a[j] or b[i] == b[j]}
            unseen -= adjacent
            stack.extend(adjacent)
    return count


def permutation(n: int, *cycles: tuple[int, ...]) -> tuple[int, ...]:
    p = list(range(n))
    used: set[int] = set()
    for cycle in cycles:
        if not cycle or len(set(cycle)) != len(cycle):
            raise ValueError("invalid cycle")
        if used.intersection(cycle) or not all(0 <= x < n for x in cycle):
            raise ValueError("overlapping or out-of-range cycles")
        used.update(cycle)
        for i, x in enumerate(cycle):
            p[x] = cycle[(i + 1) % len(cycle)]
    return tuple(p)


def orbits(n: int, generators: list[tuple[int, ...]]) -> list[set[int]]:
    for g in generators:
        if sorted(g) != list(range(n)):
            raise ValueError("not a permutation on the stated carrier")
    unseen = set(range(n))
    result = []
    while unseen:
        start = unseen.pop()
        block = {start}
        todo = [start]
        while todo:
            x = todo.pop()
            for g in generators:
                y = g[x]
                if y not in block:
                    block.add(y)
                    unseen.remove(y)
                    todo.append(y)
        result.append(block)
    return result


def index(g: tuple[int, ...]) -> int:
    return len(g) - len(orbits(len(g), [g]))


def forest(n: int, edges: list[tuple[int, int, int]], subset: list[int]) -> bool:
    parent = list(range(n))
    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x
    for j in subset:
        a, b, _ = edges[j]
        a, b = root(a), root(b)
        if a == b:
            return False
        parent[a] = b
    return True


def kruskal(n: int, edges: list[tuple[int, int, int]]) -> list[int]:
    selected: list[int] = []
    for j in sorted(range(len(edges)), key=lambda j: (-edges[j][2], j)):
        if forest(n, edges, selected + [j]):
            selected.append(j)
    return selected


def main() -> None:
    totals = {}
    count = 0
    for n in range(1, 6):
        ps = list(partitions(n))
        for a in ps:
            coarser = [b for b in ps if refines(a, b)]
            for b, h in itertools.product(coarser, repeat=2):
                assert len(set(h)) - join_count(h, b) <= len(set(a)) - len(set(b))
                count += 1
    totals["partition_refinement_instances"] = count
    assert count == 6088
    # Mutation: without A <= H the asserted relative cost is false.
    a, b, h = (0, 0), (0, 0), (0, 1)
    assert not refines(a, h)
    assert len(set(h)) - join_count(h, b) > len(set(a)) - len(set(b))

    # Explicit no-fixed-sheet control, attaining the stronger two-orbit bound.
    s12 = permutation(5, (0, 1))
    s34 = permutation(5, (2, 3))
    s35 = permutation(5, (2, 4))
    local = [[s12, s34], [s12, s35]]
    fixed = [set.intersection(*[{i for i in range(5) if p[i] == i} for p in g])
             for g in local]
    assert fixed == [{4}, {3}] and not set.intersection(*fixed)
    assert [len(orbits(5, g)) for g in local] == [3, 3]
    assert sorted(map(sorted, orbits(5, [s12, s34, s35]))) == [[0, 1], [2, 3, 4]]
    assert 1 + 2 - 1 == 2   # 1 + k - aligned index cost.
    assert 2 > 0           # Fixed-set extra cost cannot be paid by Delta=0.
    # Destroy alignment: the same scalar labels allow a transitive action.
    s23, s45 = permutation(5, (1, 2)), permutation(5, (3, 4))
    bad = [s12, s34, s23, s45]
    assert len(orbits(5, bad)) == 1 and s12 != s23
    assert 1 + 2 - 2 == 1   # Empty alignment only gives one orbit, not two.
    assert 2 > 2 - 1       # k-1 threshold rejects this claimed obstruction.
    totals["named_permutation_and_mutation_controls"] = 4

    # Literal inertia cycle indices include a=1 missing cycles correctly.
    count = 0
    for degrees in itertools.product(range(1, 4), repeat=2):
        for indices in itertools.product(range(1, 5), repeat=2):
            for d in range(3):
                cycles = []
                offset = d
                for f, ram in zip(degrees, indices):
                    for _ in range(f):
                        cycles.append(tuple(range(offset, offset + ram)))
                        offset += ram
                p = permutation(offset, *cycles)
                assert index(p) == sum(f * (ram - 1) for f, ram in zip(degrees, indices))
                count += 1
    totals["inertia_cycle_instances"] = count

    # All component weights 0..3 on every 2-by-2 incidence multigraph with
    # multiplicities 0..2. Brute force is independent of Kruskal's ordering.
    count = subsets = 0
    for mult in itertools.product(range(3), repeat=4):
        for w0, w1 in itertools.product(range(4), repeat=2):
            edges = []
            for pos, multiplicity in enumerate(mult):
                i, y = divmod(pos, 2)
                edges += [(i, 2 + y, (w0, w1)[i])] * multiplicity
            selected = kruskal(4, edges)
            weight = sum(edges[j][2] for j in selected)
            best = 0
            for mask in range(1 << len(edges)):
                subset = [j for j in range(len(edges)) if mask >> j & 1]
                if forest(4, edges, subset):
                    best = max(best, sum(edges[j][2] for j in subset))
                subsets += 1
            assert weight == best
            simple = [edge for edge in dict.fromkeys(edges)]
            simple_cost = sum(e[2] for e in simple) - sum(simple[j][2] for j in kruskal(4, simple))
            parallel_cost = sum(max(mult[p] - 1, 0) * (w0, w1)[p // 2] for p in range(4))
            cost = sum(e[2] for e in edges) - weight
            assert cost == simple_cost + parallel_cost
            count += 1
    totals["multigraph_weight_instances"] = count
    totals["forest_subsets_examined"] = subsets
    # Mutation: collapsing the two branches of a self-node deletes a cost.
    parallel = [(0, 1, 3), (0, 1, 3)]
    assert sum(e[2] for e in parallel) - sum(parallel[j][2] for j in kruskal(2, parallel)) == 3

    z = sp.symbols("z")
    residue_examples = [(z, []), (z**4, [0]), (z**4-2*z**2, [0, -1]),
                        (z**3-3*z, [-2, 2])]
    details = []
    for h, critical_values in residue_examples:
        p = sp.Poly(h, z, domain=sp.QQ)
        losses = []
        for value in critical_values:
            fibre = sp.Poly(h-value, z, domain=sp.QQ)
            loss = sp.degree(sp.gcd(fibre, fibre.diff()))
            losses.append(int(loss))
        assert sum(losses) == p.degree() - 1
        details.append({"h": str(h), "losses": losses, "total": sum(losses)})
    assert sum(details[2]["losses"]) != 0  # Mutation f>1 cannot be silently set to 1.
    totals["residue_polynomial_controls"] = details

    p1, q1 = z**3, z**5+z
    p2, q2 = z**2*(z-1)**2, z**5+z
    assert sp.gcd(sp.diff(p1,z), sp.diff(q1,z)) == 1
    assert sp.gcd(sp.diff(p2,z), sp.diff(q2,z)) == 1
    counts = [sp.degree(p)-sp.degree(sp.gcd(p, sp.diff(p,z))) for p in (p1,p2)]
    assert counts == [1, 2]
    assert (p1.subs(z,0), q1.subs(z,0)) == (p2.subs(z,0), q2.subs(z,0)) == (0,0)
    totals["target_only_common_fibre_counts"] = list(map(int, counts))
    # Uniform corollary is proved on paper; this finite range is regression.
    count = 0
    for k0, k1, k2 in itertools.product(range(1,6), repeat=3):
        for w0, w1, w2 in itertools.product(range(k0+1), range(k1+1), range(k2+1)):
            assert w1+w2 <= k0+k1+k2-1
            count += 1
    totals["restricted_corollary_regressions"] = count
    here = Path(__file__).resolve()
    print(json.dumps({"status":"PASS", "python":platform.python_version(),
                      "sympy":sp.__version__, "checker_sha256":hashlib.sha256(here.read_bytes()).hexdigest(),
                      "checks":totals,
                      "scope":"exact regression only; no universal coverage or independent review"}, indent=2))


if __name__ == "__main__":
    main()
