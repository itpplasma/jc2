#!/usr/bin/env python3
"""Exact finite regression for proof.md, not a substitute for its all-degree proof."""
from __future__ import annotations
import argparse
from collections import Counter
from itertools import combinations, permutations
import json
from pathlib import Path
from typing import Iterable

Perm = tuple[int, ...]

def require(test: bool, message: str) -> None:
    if not test:
        raise ValueError(message)

def mul(a: Perm, b: Perm) -> Perm:
    """Right action: apply a, then b."""
    return tuple(b[a[i]] for i in range(len(a)))

def inverse(a: Perm) -> Perm:
    b = [0] * len(a)
    for i, j in enumerate(a):
        b[j] = i
    return tuple(b)

def power(a: Perm, k: int) -> Perm:
    if k < 0:
        return power(inverse(a), -k)
    r = tuple(range(len(a)))
    while k:
        if k & 1:
            r = mul(r, a)
        a = mul(a, a)
        k //= 2
    return r

def cycles(a: Perm) -> list[list[int]]:
    unseen = set(range(len(a)))
    answer = []
    while unseen:
        i = min(unseen)
        block = []
        while i in unseen:
            unseen.remove(i)
            block.append(i)
            i = a[i]
        answer.append(block)
    return answer

def long_length(a: Perm) -> int:
    lengths = [len(c) for c in cycles(a) if len(c) > 1]
    require(len(lengths) == 1, 'meridian must have exactly one nontrivial cycle')
    return lengths[0]

def validate(a: Perm, b: Perm, n: int) -> tuple[int, int, Perm]:
    N = len(a)
    require(N >= 3 and N % 2 == 1 and n >= 3 and n % 2 == 1, 'odd N,n required')
    require(len(b) == N and sorted(a) == list(range(N)) and sorted(b) == list(range(N)), 'invalid permutations')
    e = long_length(a)
    require(long_length(b) == e, 'cycle lengths differ')
    c = mul(a, b)
    require(len(cycles(c)) == 1, 'product is not a full cycle')
    k = (n - 1) // 2
    require(mul(power(c, k), a) == mul(b, power(c, k)), 'cusp relation fails')
    return N, e, c

def trivial_center_invariants(a: Perm, b: Perm, n: int) -> dict:
    N, e, c = validate(a, b, n)
    require(power(c, n) == tuple(range(N)), 'fiber monodromy not trivial')
    x = mul(power(c, (n - 1) // 2), a)
    require(power(x, 2) == tuple(range(N)), 'half-twist not an involution')
    r = sum(i == j for i, j in enumerate(x))
    s = 2 * e - N
    require((s - r) % 4 == 0 and s >= r >= 1, 'invalid base genus')
    g = (s - r) // 4
    return {'N': N, 'e': e, 'n': n, 'overlap': s, 'genus': g,
            'order_two_fibres': r, 'predicted_b1_mod2': 2*g+r-1}

def cellular_columns(a: Perm, b: Perm, n: int) -> list[list[int]]:
    """Lift the two-meridian relator and every a-cycle filling disc."""
    N = len(a)
    perms = (a, b)
    inverses = (inverse(a), inverse(b))
    word = [(i % 2, 1) for i in range(n)]
    word += [((i+1) % 2, -1) for i in reversed(range(n))]
    columns = []
    for start in range(N):
        v = [0] * (2*N)
        current = start
        for generator, sign in word:
            if sign == 1:
                v[generator*N+current] += 1
                current = perms[generator][current]
            else:
                current = inverses[generator][current]
                v[generator*N+current] -= 1
        require(current == start, 'relator does not close')
        columns.append(v)
    for block in cycles(a):
        v = [0] * (2*N)
        for i in block:
            v[i] = 1
        columns.append(v)
    return columns

def rank_mod2(columns: list[list[int]]) -> int:
    pivots: dict[int, int] = {}
    for column in columns:
        v = sum((x % 2) << i for i, x in enumerate(column))
        while v:
            p = v.bit_length()-1
            if p not in pivots:
                pivots[p] = v
                break
            v ^= pivots[p]
    return len(pivots)

def integral_h1(a: Perm, b: Perm, n: int) -> dict:
    from sympy import Matrix, ZZ
    from sympy.matrices.normalforms import smith_normal_form
    matrix = Matrix(cellular_columns(a, b, n)).T
    snf = smith_normal_form(matrix, domain=ZZ)
    diag = [abs(int(snf[i, i])) for i in range(min(snf.shape))]
    return {'free_rank': len(a)+1-sum(d != 0 for d in diag),
            'torsion': [d for d in diag if d > 1]}

def partners(N: int, e: int) -> Iterable[Perm]:
    """Every e-cycle b with supp(a) union supp(b) equal to all N sheets."""
    fixed = N-e
    for shared in combinations(range(e), e-fixed):
        support = tuple(shared)+tuple(range(e, N))
        start = min(support)
        for tail in permutations(i for i in support if i != start):
            block = (start,)+tail
            b = list(range(N))
            for i, j in zip(block, block[1:]+block[:1]):
                b[i] = j
            yield tuple(b)

def run() -> dict:
    cases = []
    smith = []
    total = 0
    for N, e in [(5,3),(5,4),(7,4),(7,5),(7,6),(9,5),(9,6),(9,7),(11,7)]:
        a = tuple(list(range(1,e))+[0]+list(range(e,N)))
        count = 0
        genera: Counter = Counter()
        first = None
        for b in partners(N, e):
            c = mul(a,b)
            if len(cycles(c)) != 1:
                continue
            k = (N-1)//2
            if mul(power(c,k),a) != mul(b,power(c,k)):
                continue
            count += 1
            first = first or b
            for n in (N,3*N,5*N):
                row = trivial_center_invariants(a,b,n)
                observed = N+1-rank_mod2(cellular_columns(a,b,n))
                require(observed == row['predicted_b1_mod2'], f'homology mismatch {row}')
                require(row['overlap'] == 1 or observed >= 2, 'missed obstruction')
                total += 1
            genera[row['genus']] += 1
        require(count > 0 and first is not None, 'empty calibration case')
        cases.append({'N':N,'e':e,'pairs':count,'genera':dict(genera)})
        smith.append({'N':N,'e':e,'n':N,'a':a,'b':first,**integral_h1(a,first,N)})
    # This is a real center-three representation: rejection tests the exact hypothesis.
    a = (1,2,3,4,5,0,6,7,8)
    b = (6,1,7,3,8,5,2,4,0)
    validate(a,b,3)
    try:
        trivial_center_invariants(a,b,3)
    except ValueError as exc:
        require(str(exc) == 'fiber monodromy not trivial', 'wrong rejection')
    else:
        raise ValueError('center-three countercontrol accepted')
    return {'status':'PASS','proof_status':'AUTHOR-PROOF; independent review pending',
            'scope':'finite exact regression only; universal argument is in proof.md',
            'cases':cases,'cellular_comparisons':total,'smith_examples':smith,
            'nontrivial_center_hypothesis_test':'correctly rejected'}

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = run()
    text = json.dumps(result, indent=2, sort_keys=True)+'\n'
    if args.output:
        args.output.write_text(text)
    print(text)
