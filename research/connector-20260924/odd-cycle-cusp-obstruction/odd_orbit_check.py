#!/usr/bin/env python3
"""Exact regression of the all-odd-orbit formula; independent review is separate."""
from __future__ import annotations
import argparse
from collections import Counter
from itertools import permutations
from math import lcm
import json
from pathlib import Path
from typing import Iterator
from check import (Perm, require, mul, inverse, power, cycles,
                   cellular_columns, rank_mod2, integral_h1)


def is_transitive(a: Perm, b: Perm) -> bool:
    seen = {0}
    stack = [0]
    while stack:
        v = stack.pop()
        for w in (a[v], b[v]):
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == len(a)


def quotient(p: Perm, blocks: list[list[int]]) -> Perm:
    owner = {v: i for i, block in enumerate(blocks) for v in block}
    result = []
    for block in blocks:
        image = {owner[p[v]] for v in block}
        require(len(image) == 1, 'central blocks not preserved')
        result.append(image.pop())
    return tuple(result)


def invariants(a: Perm, b: Perm, n: int) -> dict:
    N = len(a)
    require(N >= 1 and N % 2 == 1 and n >= 3 and n % 2 == 1, 'odd N,n required')
    require(len(b) == N and sorted(a) == list(range(N)) and sorted(b) == list(range(N)), 'invalid permutations')
    c = mul(a,b)
    ck = power(c,(n-1)//2)
    require(mul(ck,a) == mul(b,ck), 'cusp relation fails')
    require(is_transitive(a,b), 'local action must be transitive')
    x,h = mul(ck,a),power(c,n)
    require(power(x,2) == h and mul(h,a) == mul(a,h), 'central identity fails')
    blocks = cycles(h)
    d = len(blocks[0])
    require(all(len(block) == d for block in blocks), 'unequal fibre lengths')
    N0 = len(blocks)
    require(d % 2 == 1 and N0 % 2 == 1, 'odd central quotient required')
    a0,c0,x0 = (quotient(p,blocks) for p in (a,c,x))
    require(power(x0,2) == tuple(range(N0)), 'x0 not involutive')
    ca,cc,cx = (len(cycles(p)) for p in (a0,c0,x0))
    r = sum(i == j for i,j in enumerate(x0))
    twice_g = 2-ca-cx-cc+N0
    require(twice_g >= 0 and twice_g % 2 == 0, 'invalid base genus')
    g = twice_g//2
    predicted = cx+1-ca-cc
    require(predicted == 2*g+r-1 and r >= 1 and r % 2 == 1, 'parity identity fails')
    require(predicted >= 0 and predicted % 2 == 0, 'invalid homology prediction')
    return {'N':N,'n':n,'fibre_order':d,'base_degree':N0,
            'cycles_a':ca,'cycles_c':cc,'cycles_x':cx,'base_genus':g,
            'half_twist_fixed_blocks':r,'predicted_b1_mod2':predicted}


def involutions(N: int) -> Iterator[Perm]:
    p = list(range(N))
    def walk(left: tuple[int, ...]) -> Iterator[Perm]:
        if not left:
            yield tuple(p)
            return
        i,*tail = left
        yield from walk(tuple(tail))
        for j in tail:
            p[i],p[j] = j,i
            yield from walk(tuple(v for v in tail if v != j))
            p[i],p[j] = i,j
    yield from walk(tuple(range(N)))


def fixed_product(shape: tuple[int, ...]) -> Perm:
    p = list(range(sum(shape)))
    offset = 0
    for length in shape:
        for j in range(length):
            p[offset+j] = offset+(j+1)%length
        offset += length
    return tuple(p)


def run() -> dict:
    small,families = [],[]
    outcomes: Counter = Counter()
    total = 0
    def compare(a: Perm,b: Perm,n: int) -> dict:
        nonlocal total
        result = invariants(a,b,n)
        observed = len(a)+1-rank_mod2(cellular_columns(a,b,n))
        require(observed == result['predicted_b1_mod2'], f'cellular disagreement: {result}')
        total += 1
        outcomes['rejected' if observed > 0 else 'survives_parity'] += 1
        return result
    for N in (3,5):
        ps = list(permutations(range(N)))
        for n in (3,5,7,9):
            count = 0
            for a in ps:
                for b in ps:
                    c = mul(a,b); ck = power(c,(n-1)//2)
                    if mul(ck,a) != mul(b,ck) or not is_transitive(a,b):
                        continue
                    compare(a,b,n)
                    count += 1
            small.append({'N':N,'n':n,'all_transitive_labelled_actions':count})
    for shape in ((9,),(3,3,3),(5,3,1),(7,1,1)):
        c = fixed_product(shape)
        n0 = lcm(*shape)
        count = 0
        for x in involutions(9):
            a = mul(power(c,-((n0-1)//2)),x)
            b = mul(inverse(a),c)
            if not is_transitive(a,b):
                continue
            count += 1
            for n in (n0,3*n0,5*n0):
                compare(a,b,n)
        families.append({'product_shape':shape,'all_involutions_giving_transitivity':count,
                         'exponents':[n0,3*n0,5*n0]})
    controls=[]
    for a,b,n in [
        ((1,2,3,4,5,0,6,7,8),(6,1,7,3,8,5,2,4,0),3),
        ((1,2,3,4,5,6,0,7,8),(7,4,0,3,8,1,6,5,2),3),
        ((1,2,3,4,0),(1,2,3,4,0),3)
    ]:
        info = compare(a,b,n)
        require(info['predicted_b1_mod2'] == 0, 'surviving control rejected')
        controls.append({**info,**integral_h1(a,b,n)})
    outcomes['survives_parity'] -= len(controls)
    return {'status':'PASS','proof_status':'AUTHOR-PROOF; independent review pending',
            'scope':'finite exact regression for the general all-degree proof',
            'cellular_comparisons':total,'exhaustive_small_actions':small,
            'fixed_product_families':families,'outcomes_excluding_controls':dict(outcomes),
            'controls':controls}


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    text=json.dumps(run(),indent=2,sort_keys=True)+'\n'
    if args.output:
        args.output.write_text(text)
    print(text)
