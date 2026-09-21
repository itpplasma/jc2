#!/usr/bin/env python3
"""Exact controls for retention atoms. No geometric source is certified."""
from __future__ import annotations
from collections import deque
from itertools import combinations
import hashlib
import json
from pathlib import Path
import random
import sys


def permutation(values):
    values = tuple(values)
    if not values or any(type(v) is not int for v in values):
        raise ValueError("nonempty integer permutation required")
    if sorted(values) != list(range(len(values))):
        raise ValueError("not a permutation of range(n)")
    return values


def compose(a, b):
    if len(a) != len(b):
        raise ValueError("different permutation degrees")
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a):
    result = [0] * len(a)
    for i, j in enumerate(a):
        result[j] = i
    return tuple(result)


def checked(generators, retained):
    generators = tuple(permutation(g) for g in generators)
    if not generators or any(len(g) != len(generators[0]) for g in generators):
        raise ValueError("equal-degree generators required")
    n = len(generators[0])
    retained = tuple(frozenset(s) for s in retained)
    if any(type(i) is not int or not 0 <= i < n for s in retained for i in s):
        raise ValueError("retained sheet outside range(n)")
    orbit, queue = {0}, [0]
    for i in queue:
        for g in generators:
            if g[i] not in orbit:
                orbit.add(g[i]); queue.append(g[i])
    if len(orbit) != n:
        raise ValueError("transitivity is a theorem premise")
    return generators, retained, n


def canonical_blocks(keys):
    groups = {}
    for i, key in enumerate(keys):
        groups.setdefault(key, []).append(i)
    return tuple(sorted(tuple(v) for v in groups.values()))


def retention_atoms(generators, retained):
    """Coarsest invariant refinement; does not enumerate the group."""
    generators, retained, n = checked(generators, retained)
    moves = generators + tuple(inverse(g) for g in generators)
    blocks = canonical_blocks(tuple(i in s for s in retained) for i in range(n))
    rounds = 0
    while True:
        color = [0] * n
        for label, block in enumerate(blocks):
            for i in block:
                color[i] = label
        new = canonical_blocks((color[i], tuple(color[g[i]] for g in moves))
                               for i in range(n))
        if new == blocks:
            break
        if len(new) <= len(blocks):
            raise AssertionError("refinement did not increase the partition")
        blocks = new
        rounds += 1
        if rounds >= n:
            raise AssertionError("finite refinement failed to terminate")
    sizes = {len(b) for b in blocks}
    if len(sizes) != 1:
        raise AssertionError("transitive invariant blocks have unequal sizes")
    return blocks, rounds


def translated_set_oracle(generators, retained):
    """Different algorithm: enumerate translated subsets, then membership rows."""
    generators, retained, n = checked(generators, retained)
    family = set(retained)
    queue = deque(retained)
    while queue:
        s = queue.popleft()
        for g in generators:
            t = frozenset(g[i] for i in s)
            if t not in family:
                family.add(t); queue.append(t)
    ordered = sorted(family, key=lambda s: tuple(sorted(s)))
    return canonical_blocks(tuple(i in s for s in ordered) for i in range(n))


def local_retained_core(local_generators, branch_sets):
    """Core formula; the caller must supply actual local labels for geometry."""
    generators = tuple(permutation(g) for g in local_generators)
    if not generators or any(len(g) != len(generators[0]) for g in generators):
        raise ValueError("equal-degree local generators required")
    n = len(generators[0])
    sets = [frozenset(s) for s in branch_sets]
    if not sets or any(type(i) is not int or not 0 <= i < n for s in sets for i in s):
        raise ValueError("valid branch labels required")
    core = set.intersection(*(set(s) for s in sets))
    while True:
        new = core.intersection(*(set(g[i] for i in core) for g in generators))
        if new == core:
            break
        core = new
    if any(g[i] != i for g in generators for i in core):
        raise ValueError("local normal-generation/retention premise not supplied")
    direct = {i for i in range(n) if all(g[i] == i for g in generators)
              and all(i in s for s in sets)}
    if core != direct:
        raise AssertionError("core and fixed-sheet counts disagree")
    return frozenset(core)


def centralizer(generators):
    """Equivariant maps are determined by the image of one transitive sheet."""
    generators, _, n = checked(generators, [])
    out = []
    for target in range(n):
        image = {0: target}; queue = [0]; consistent = True
        for i in queue:
            if not consistent:
                break
            for g in generators:
                j, value = g[i], g[image[i]]
                if j in image and image[j] != value:
                    consistent = False; break
                if j not in image:
                    image[j] = value; queue.append(j)
        if consistent and len(set(image.values())) == n:
            out.append(tuple(image[i] for i in range(n)))
    return tuple(out)


def transposition(n, a, b):
    p = list(range(n)); p[a], p[b] = p[b], p[a]
    return tuple(p)


def wreath_example(inner, outer):
    n = inner * outer
    generators, labels = [], []
    for i in range(inner - 1):
        generators.append(transposition(n, i, i + 1))
        labels.append(frozenset(range(inner, n)))
    for j in range(outer - 1):
        g = list(range(n))
        for i in range(inner):
            a, b = j * inner + i, (j + 1) * inner + i
            g[a], g[b] = g[b], g[a]
        generators.append(tuple(g))
        labels.append(frozenset(i for i in range(n) if i // inner not in (j, j + 1)))
    if not all(s and all(g[i] == i for i in s) for g, s in zip(generators, labels)):
        raise AssertionError("bad synthetic retained labels")
    return tuple(generators), tuple(labels)


def run():
    rng = random.Random(20260921)
    tested = local_checks = 0
    for n in range(2, 9):
        for _ in range(120):
            gs = [list(range(n)) for _ in range(3)]
            for g in gs:
                rng.shuffle(g)
            rs = [{i for i in range(n) if g[i] == i and rng.randrange(2)} for g in gs]
            try:
                blocks, _ = retention_atoms(gs, rs)
            except ValueError:
                continue
            if blocks != translated_set_oracle(gs, rs):
                raise AssertionError("two atom algorithms disagree")
            a = len(blocks[0])
            for width in range(1, 4):
                for selected in combinations(range(3), width):
                    count = len(local_retained_core([gs[j] for j in selected],
                                                     [rs[j] for j in selected]))
                    if count % a:
                        raise AssertionError("local count not atom divisible")
                    local_checks += 1
            tested += 1
    wreath = []
    for inner in range(3, 6):
        for outer in range(3, 6):
            gs, rs = wreath_example(inner, outer)
            blocks, rounds = retention_atoms(gs, rs)
            assert blocks == tuple(tuple(range(inner*j, inner*(j+1))) for j in range(outer))
            assert len(centralizer(gs)) == 1
            assert translated_set_oracle(gs, rs) == blocks
            for _ in range(50):
                selected = rng.sample(range(len(gs)), rng.randint(1, len(gs)))
                count = len(local_retained_core([gs[j] for j in selected],
                                                 [rs[j] for j in selected]))
                assert count % inner == 0
                local_checks += 1
            wreath.append({"mu": inner*outer, "atom_size": inner,
                           "deck_group_order": 1, "rounds": rounds,
                           "Euler_one_excluded_at_source_count_scope": True})
    s3 = (transposition(3, 0, 1), transposition(3, 1, 2))
    assert retention_atoms(s3, [{2}])[0] == ((0,), (1,), (2,))
    assert canonical_blocks((i in {2},) for i in range(3)) == ((0, 1), (2,))
    degree_one = retention_atoms([(0,)], [{0}])[0]
    assert degree_one == ((0,),)
    failures = 0
    for gs, rs in [([(0, 0)], []), ([(False, 1)], []), ([(0, 1)], []),
                   ([(1, 0)], [{2}]), ([(1, 0), (0,)], [])]:
        try:
            retention_atoms(gs, rs)
        except ValueError:
            failures += 1
        else:
            raise AssertionError("invalid input accepted")
    try:
        local_retained_core([(1, 0)], [{0, 1}])
    except ValueError:
        failures += 1
    else:
        raise AssertionError("unsupported local core accepted")
    return {"status": "PASS_SCOPED_FINITE_CHECKS", "python": sys.version.split()[0],
            "random_transitive_actions": tested, "local_counts": local_checks,
            "wreath_controls": wreath, "invalid_inputs_rejected": failures,
            "transport_refinement_negative_control": True,
            "degree_one_control": True, "source_realization_certified": False,
            "independent_mathematical_review": "NOT_RUN", "JC2_proved": False,
            "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
