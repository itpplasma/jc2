#!/usr/bin/env python3
"""Finite regressions for BP21; not a topology or universal-source verifier."""
from __future__ import annotations
import hashlib
import itertools
import json
import platform
from collections import Counter
from pathlib import Path

counts: Counter[str] = Counter()

def require(ok: bool, label: str) -> None:
    if not ok:
        raise AssertionError(label)
    counts[label] += 1

def support(p: tuple[int, ...]) -> set[int]:
    return {i for i, x in enumerate(p) if i != x}

def orbit_count(gens: tuple[tuple[int, ...], ...]) -> int:
    n = len(gens[0])
    parent = list(range(n))
    def root(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for g in gens:
        for i, j in enumerate(g):
            parent[root(i)] = root(j)
    return len({root(i) for i in range(n)})

def index(p: tuple[int, ...]) -> int:
    return len(p) - orbit_count((p,))

def compose(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(p[q[i]] for i in range(len(p)))

def inverse(p: tuple[int, ...]) -> tuple[int, ...]:
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)

def generated(gens: tuple[tuple[int, ...], ...]) -> set[tuple[int, ...]]:
    identity = tuple(range(len(gens[0])))
    seen, pending = {identity}, [identity]
    while pending:
        g = pending.pop()
        for h in gens:
            gh = compose(g, h)
            if gh not in seen:
                seen.add(gh)
                pending.append(gh)
    return seen

for n in range(1, 7):
    for p in itertools.permutations(range(n)):
        require(len(support(p)) != 1, 'no_single_moved_point')
        if len(support(p)) <= 1:
            require(p == tuple(range(n)), 'at_most_one_implies_identity')

for m, limit in [(2, 5), (3, 4)]:
    for n in range(1, limit + 1):
        perms = tuple(itertools.permutations(range(n)))
        for gens in itertools.product(perms, repeat=m):
            total_index = sum(index(p) for p in gens)
            components = orbit_count(gens)
            require(n - components <= total_index, 'cycle_graph_rank_bound')
            if components == 1:
                lower = max(1, max(len(support(p)) for p in gens))
                for a in range(lower, n + 1):
                    require(n - a <= (m - 1) * (a - 1),
                            'transitive_orbit_defect_capacity')

# The block estimate is checked only when the permutation preserves the partition.
for n, b in [(4, 2), (6, 2), (6, 3)]:
    blocks = tuple(frozenset(range(i, i + b)) for i in range(0, n, b))
    for p in itertools.permutations(range(n)):
        images = tuple(frozenset(p[x] for x in B) for B in blocks)
        if set(images) != set(blocks):
            continue
        if images != blocks:
            require(len(support(p)) >= 2 * b, 'moved_blocks_cost_at_least_2b')

for n in range(1, 5):
    subsets = tuple(frozenset(i for i in range(n) if mask & (1 << i))
                    for mask in range(1 << n))
    for B in itertools.product(subsets, repeat=3):
        c = [sum(i in S for S in B) for i in range(n)]
        excess = sum(max(x - 1, 0) for x in c)
        union = set().union(*B)
        require(n - len(union) == n - sum(map(len, B)) + excess,
                'exact_overlap_credit_identity')

# Mutation controls: no-fixed-sheet is weaker than transitivity;
# normal generation is not ordinary generation; connectedness is essential.
p, q = (1, 0, 2, 3), (0, 1, 3, 2)
require(orbit_count((p, q)) == 2 and support(p) | support(q) == set(range(4)),
        'fixed_point_free_but_intransitive_control')
s3 = tuple(itertools.permutations(range(3)))
t = (1, 0, 2)
conjugates = tuple(compose(g, compose(t, inverse(g))) for g in s3)
require(len(generated(conjugates)) == 6 and len(generated((t,))) == 2,
        'normal_generation_not_ordinary_control')
require(orbit_count(((0, 1),)) == 2,
        'identity_action_does_not_contradict_disconnected_cover')
require(len(generated(((0, 1), (1, 0)))) == 2,
        'one_killed_component_does_not_kill_reducible_group')
require(2 - (1 + 1) == 0 and 2 - len({0} | {0}) == 1,
        'overlap_credit_cannot_be_omitted_from_exact_identity')
require(1 - 1 == 0 and all(1 - e < 0 for e in range(2, 20)),
        'rational_residual_arithmetic_regression')

report = {
    'status': 'PASS_FINITE_REGRESSIONS_ONLY',
    'python': platform.python_version(),
    'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'counts': dict(sorted(counts.items())),
    'total_checks': sum(counts.values()),
    'not_verified': [
        'classical normal-meridian generation and local projection theorem',
        'Keller source and retained/missing sheet applicability',
        'C126 local orbit factorization or C287 source Euler ledger',
        'uniform geometric producer, independent proof review, novelty',
        'repository gate, Lean, or unrestricted JC2'
    ]
}
Path(__file__).with_name('checks.json').write_text(
    json.dumps(report, indent=2, sort_keys=True) + '\n', encoding='utf-8')
print(json.dumps(report, indent=2, sort_keys=True))
