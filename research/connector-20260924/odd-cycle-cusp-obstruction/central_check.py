#!/usr/bin/env python3
"""Exact cellular checks of central-extension.md and its necessary exceptions."""
from __future__ import annotations
import argparse
from collections import Counter
from math import gcd
import json
from pathlib import Path
from check import (Perm, require, mul, power, cycles, validate, partners,
                   cellular_columns, rank_mod2, integral_h1)

def quotient(p: Perm, blocks: list[list[int]]) -> Perm:
    owner = {s:i for i, block in enumerate(blocks) for s in block}
    out = []
    for block in blocks:
        image = {owner[p[s]] for s in block}
        require(len(image) == 1, 'central blocks not preserved')
        out.append(image.pop())
    return tuple(out)

def central_invariants(a: Perm, b: Perm, n: int) -> dict:
    N,e,c = validate(a,b,n)
    h = power(c,n)
    blocks = cycles(h)
    d = N//gcd(N,n)
    require(all(len(block) == d for block in blocks), 'nonuniform fibre orbits')
    require(e % d == 0 and (N-e) % d == 0, 'fibre order does not divide support')
    N0,e0 = N//d,e//d
    abar,cbar = quotient(a,blocks),quotient(c,blocks)
    xbar = quotient(mul(power(c,(n-1)//2),a),blocks)
    require(power(xbar,2) == tuple(range(N0)), 'quotient x not involutive')
    require(len(cycles(cbar)) == 1, 'quotient product not a full cycle')
    require(sorted(map(len,cycles(abar))) == sorted([e0]+[1]*(N0-e0)), 'quotient meridian shape')
    r = sum(i == j for i,j in enumerate(xbar))
    s0 = 2*e0-N0
    require(s0 >= r >= 1 and (s0-r) % 4 == 0, 'invalid orbifold genus')
    g = (s0-r)//4
    predicted = 2*g+r-1
    require((predicted == 0) == (d == 2*e-N), 'saturation equivalence failed')
    require(predicted == 0 or predicted >= 2, 'unexpected mod-two rank one')
    return {'N':N,'e':e,'n':n,'fibre_degree':d,'base_degree':N0,
            'overlap':2*e-N,'base_genus':g,'order_two_fibres':r,
            'predicted_b1_mod2':predicted}

def run() -> dict:
    rows=[]; total=0; counts=Counter()
    for N,e in [(5,3),(5,4),(7,4),(7,5),(7,6),(9,5),(9,6),(9,7),(11,7)]:
        a=tuple(list(range(1,e))+[0]+list(range(e,N)))
        accepted=0; centres=Counter()
        for b in partners(N,e):
            c=mul(a,b)
            if len(cycles(c)) != 1:continue
            for k in range(N):
                if mul(power(c,k),a) != mul(b,power(c,k)):continue
                n0=2*k+1
                if n0 == 1:n0+=2*N
                accepted+=1
                for n in (n0,n0+2*N,n0+4*N):
                    result=central_invariants(a,b,n)
                    observed=N+1-rank_mod2(cellular_columns(a,b,n))
                    require(observed == result['predicted_b1_mod2'], f'formula mismatch {result}')
                    total+=1
                centres[result['fibre_degree']]+=1
                counts['excluded_profiles' if result['predicted_b1_mod2'] else 'not_excluded_profiles']+=1
        rows.append({'N':N,'e':e,'pair_exponent_residues':accepted,'central_orders':dict(centres)})
    # Exceptional diagonal profile: its fibre order equals overlap three.
    a=(1,2,3,4,5,0,6,7,8); b=(6,1,7,3,8,5,2,4,0)
    exception=[]
    for n in (3,15,21,33,39):
        invs=central_invariants(a,b,n)
        hom=integral_h1(a,b,n)
        require(invs['fibre_degree'] == 3 and hom == {'free_rank':0,'torsion':[]}, 'exception control changed')
        exception.append({**invs,**hom})
    # Dropping the full-product condition is also invalid: a genuine cyclic-H1 cover.
    a2=(1,2,3,4,5,6,0,7,8); b2=(7,4,0,3,8,1,6,5,2)
    c2=mul(a2,b2)
    require(mul(c2,a2) == mul(b2,c2), 'nonfull control not a trefoil action')
    require(sorted(map(len,cycles(c2))) == [3,3,3], 'nonfull product changed')
    hom2=integral_h1(a2,b2,3)
    require(hom2 == {'free_rank':0,'torsion':[3]}, 'nonfull control homology changed')
    try:central_invariants(a2,b2,3)
    except ValueError as exc:require(str(exc) == 'product is not a full cycle', 'wrong nonfull rejection')
    else:raise ValueError('nonfull product incorrectly admitted')
    return {'status':'PASS','proof_status':'AUTHOR-PROOF; independent review pending',
            'scope':'finite exact regression, not the all-degree proof',
            'cellular_comparisons':total,'profile_totals':dict(counts),'cases':rows,
            'central_exception':{'a':a,'b':b,'tests':exception},
            'nonfull_product_control':{'a':a2,'b':b2,'n':3,'product_shape':[3,3,3],**hom2},
            'source_application':'conditional on the exact local cusp orbit; no global R7 or JC2 closure'}

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path)
    args=parser.parse_args();text=json.dumps(run(),indent=2,sort_keys=True)+'\n'
    if args.output:args.output.write_text(text)
    print(text)
