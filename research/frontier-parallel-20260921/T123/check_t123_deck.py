#!/usr/bin/env python3
"""Exact label-preserving deck-group controls; no source is reconstructed.

For a transitive permutation action an equivariant map is determined by the
image of one sheet. Breadth-first propagation tests each possible image,
without enumerating the factorial-size symmetric group.
"""
from __future__ import annotations
import json
from collections import deque
from typing import Iterable, Sequence
from check_t123_seifert import (
    Perm, perm, mul, inverse, power, is_transitive, fixed_meridian_family,
)


def commutant(generators: Sequence[Perm]) -> list[Perm]:
    gs = tuple(perm(g) for g in generators)
    if not gs or len({len(g) for g in gs}) != 1:
        raise ValueError('Nonempty generators of one common degree required')
    if not is_transitive(gs):
        raise ValueError('This algorithm requires a transitive action')
    n = len(gs[0])
    result = []
    for target in range(n):
        tau = [-1] * n
        tau[0] = target
        queue = deque([0])
        consistent = True
        while queue and consistent:
            x = queue.popleft()
            for g in gs:
                a, b = g[x], g[tau[x]]
                if tau[a] < 0:
                    tau[a] = b
                    queue.append(a)
                elif tau[a] != b:
                    consistent = False
                    break
        if consistent:
            t = perm(tau)
            if not all(mul(t,g) == mul(g,t) for g in gs):
                raise AssertionError('Propagation produced a nonequivariant map')
            result.append(t)
    return result


def retained_deck(generators: Sequence[Perm], retained: Iterable[set[int]]) -> list[Perm]:
    sets = tuple(frozenset(s) for s in retained)
    n = len(generators[0]) if generators else 0
    if any(any(type(x) is not int or not 0 <= x < n for x in s) for s in sets):
        raise ValueError('Invalid retained sheet label')
    return [t for t in commutant(generators)
            if all(frozenset(t[x] for x in s) == s for s in sets)]


def fixed(g: Perm) -> set[int]:
    return {i for i in range(len(g)) if g[i] == i}


def validate_deck_group(ds: Sequence[Perm]) -> None:
    if not ds:
        raise AssertionError('Identity deck transformation is absent')
    known = set(ds)
    identity = tuple(range(len(ds[0])))
    assert identity in known
    for a in ds:
        assert inverse(a) in known
        assert a == identity or not fixed(a)
        for b in ds:
            assert mul(a,b) in known


def run_checks() -> dict:
    # Full commutant can be destroyed by the retained labels. Do not omit R.
    c4 = (1,2,3,0)
    full = commutant([c4])
    coloured = retained_deck([c4],[{0}])
    assert len(full) == 4 and len(coloured) == 1
    validate_deck_group(full)
    validate_deck_group(coloured)
    # Natural transitive S3 has trivial commutant, unlike regular C3.
    assert len(commutant([(1,0,2),(0,2,1)])) == 1
    c3 = (1,2,0)
    assert len(commutant([c3])) == 3
    rows = []
    for N in (1,5,7,11,13):
        x,y,h = fixed_meridian_family(N)
        m = mul(x,y)
        R = fixed(m)
        ds = retained_deck([x,y,h],[R])
        validate_deck_group(ds)
        assert len(ds) == N
        assert set(ds) == {power(h,i) for i in range(N)}
        assert len(R) % len(ds) == 0
        # Transported retained sets and local fixed-sheet intersections are
        # invariant under D_R; every such set is therefore a union of free orbits.
        transported = [{g[w] for w in R} for g in (x,y,m,inverse(x))]
        strata = []
        for S in transported:
            for g in (x,y,m,power(m,2)):
                C = S & fixed(g)
                assert all({t[w] for w in C} == C for t in ds)
                assert len(C) % len(ds) == 0
                strata.append(len(C))
        rows.append({'N':N,'degree':13*N,'retained_deck_order':len(ds),
                     'retained_count':len(R),'local_counts':strata})
    x10=(1,2,0,4,5,3,7,8,6,9)
    y10=(9,2,3,5,1,7,8,6,4,0)
    d10=retained_deck([x10,y10],[fixed(mul(x10,y10))])
    assert len(d10) == 1
    # A nontransitive input would invalidate the one-image propagation proof.
    try:
        commutant([(1,0,2)])
    except ValueError:
        pass
    else:
        raise AssertionError('Nontransitive input was silently accepted')
    return {'status':'EXACT_SYNTHETIC_CONTROLS_ONLY',
            'regular_C4_commutant_order':len(full),
            'singleton_colour_preserving_order':len(coloured),
            'degree_10_retained_deck_order':len(d10),
            'families':rows,'actual_source_realization':'NOT_SUPPLIED',
            'independent_proof_review':'PENDING'}


if __name__ == '__main__':
    print(json.dumps(run_checks(),indent=2,sort_keys=True))
