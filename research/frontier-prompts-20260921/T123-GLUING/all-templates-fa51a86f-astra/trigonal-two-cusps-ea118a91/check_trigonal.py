#!/usr/bin/env python3
"""Exact finite consumer of the bound D<=267 proved in proof.md.
No assertion here proves that actual sources satisfy the cap interfaces.
"""
from __future__ import annotations
from fractions import Fraction as F
from itertools import combinations_with_replacement as pairs
from math import gcd, prod
import json
import platform
from pathlib import Path

BOUND = 267

def divisors(n: int) -> list[int]:
    if n <= 0:
        raise ValueError('positive integer required')
    return [d for d in range(1, n + 1) if n % d == 0]

def cone_tuples(q: int, count: int) -> list[tuple[int, ...]]:
    allowed = sorted(set([3] + [a for a in divisors(q) if a > 1]))
    if count == 0:
        return [()]
    if count == 1:
        return [(a,) for a in allowed]
    return [(a, b) for a, b in pairs(allowed, 2) if gcd(a, b) == 1]

def regular_count(D: int, old: tuple[int, ...], new: tuple[int, ...]) -> F:
    t, u = len(old), len(new)
    if (t, u) == (0, 0):
        return F(D + 3, 2)
    if (t, u) == (1, 0):
        return F(D + 2 + old[0], 2 * old[0])
    if (t, u) == (2, 0):
        return F(D + 1 + sum(old), 2 * prod(old))
    if (t, u) == (0, 1):
        a = new[0]
        return F(D + a, 2 * a)
    if (t, u) == (1, 1):
        C, a = old[0], new[0]
        return F(D + 1 - C + a, 2 * C * a)
    raise ValueError('unsupported template')

def verify_record(q: int, U: int, V: int, old: tuple[int, ...],
                  new: tuple[int, ...], v: int, require_nori: bool = True) -> dict[str, bool]:
    D, L = q + 2, q + 3
    orders = old + new
    es = [D] * v + [D // a for a in new]
    if not es:
        return {'nonempty': False}
    M = sum(es)
    c = len(es)
    d = 1 + M * (2 - F(1, U) - F(1, V))
    mu = M + d
    Q = prod(orders)
    S = sum((F(1, a) for a in new), F(v))
    result = {
        'degree_pair': q > 3 and gcd(q, 3) == 1,
        'cusps': U >= 2 and V >= 2,
        'genus': U + V <= q + 1,
        'nori': not require_nori or 2 * (U + V) >= D,
        'orders': all(a > 1 for a in orders) and len(orders) <= 2
            and (len(orders) < 2 or gcd(*orders) == 1),
        'old_orders': all(3 % a == 0 or q % a == 0 for a in old),
        'canonical_and_local': all(e >= 2 and e % U == 0 and e % V == 0 for e in es)
            and all(D % a == 0 for a in new),
        'degrees': mu.denominator == 1 and d.denominator == 1 and mu > M,
        'orbifold': mu * F(L, 3*q) == M-c+2-len(old)+sum((F(1,C) for C in old), F(0)),
        'signed_filling': abs(Q * (mu / (3*q) - S)) == 1,
    }
    return result

def main() -> None:
    counts = {'degrees': 0, 'cusp_profiles': 0, 'templates': 0,
              'integral_cap_counts': 0, 'full_records': 0}
    survivors = []
    # The loops use the paper's proved uniform bound, not an empirical cutoff.
    for D in range(6, BOUND + 1):
        q = D - 2
        if gcd(q, 3) != 1:
            continue
        counts['degrees'] += 1
        uv = [z for z in divisors(D) if z >= 2]
        for U, V in pairs(uv, 2):
            if U+V > D-1 or 2*(U+V) < D:
                continue
            r, s = sorted((D//U, D//V))
            R = r+s
            if R > 11:
                continue  # This bound is also proved in the paper.
            counts['cusp_profiles'] += 1
            g = gcd(r, s)
            for t, u in [(0,0),(1,0),(2,0),(0,1),(1,1)]:
                ns = [()] if u == 0 else [(a,) for a in divisors(g) if a > 1]
                for old in cone_tuples(q, t):
                    for new in ns:
                        if len(old+new) == 2 and gcd(*(old+new)) != 1:
                            continue
                        counts['templates'] += 1
                        v = regular_count(D, old, new)
                        if v.denominator != 1 or v < 1:
                            continue
                        counts['integral_cap_counts'] += 1
                        tests = verify_record(q,U,V,old,new,int(v))
                        counts['full_records'] += 1
                        if all(tests.values()):
                            survivors.append([q,U,V,list(old),list(new),int(v)])
    assert not survivors, survivors

    # A numerical assembly with genuine individual local-germ calibrations.
    # It passes the algebra/end ledger but fails the indispensable Nori cost.
    control = verify_record(10,2,3,(2,),(),4,require_nori=False)
    assert all(control.values()), control
    original = verify_record(10,2,3,(2,),(),4)
    assert [k for k,v in original.items() if not v] == ['nori']
    assert 2*(2+3) == 10 < 12
    assert F(105,30)-4 == F(-1,2)
    assert abs(2*(F(105,30)+4)) == 15  # wrong cap sign is detected
    assert not all(verify_record(10,2,3,(2,),(),3,False).values())
    assert not all(verify_record(10,2,4,(2,),(),4,False).values())
    # Universal algebra identities, checked as rational identities at selected inputs.
    for q,U,V,old,new,v in [(10,2,3,(2,),(),4),(13,3,3,(),(5,),2)]:
        D=q+2; r=D//U; s=D//V; S=F(v)+sum((F(1,a) for a in new),F(0))
        M=D*S; mu=1+(3*D-r-s)*S
        assert mu-M-1 == M*(2-F(1,U)-F(1,V))
        assert mu/F(3*q)-S == (1+(6-r-s)*S)/(3*q)
    # The excluded R=12 two-old-cone resonance has exactly these unordered roots.
    resonance = [(C,E) for C in range(2,25) for E in range(C,25)
                 if (C-3)*(E-3)==18]
    assert resonance == [(4,21),(5,12),(6,9)]
    assert all(any(z%3==0 and z!=3 for z in row) for row in resonance)
    out = {'status':'PASS_EXACT_CONSUMER_NOT_SOURCE_REVIEW',
           'python':platform.python_version(), 'proved_D_bound':BOUND,
           'proved_R_bound':11, 'counts':counts, 'survivors':survivors,
           'weakened_control':{'q':10,'U':2,'V':3,'old':[2],'new':[],
                               'regular_caps':4,'M':48,'d':57,'mu':105,
                               'only_failed_required_test':'nori'},
           'mutations':['drop Nori admits control','reverse cap sign gives 15',
                        'change cap count rejected','change cusp denominator rejected'],
           'not_verified':['actual-source cap producer','local analytic transfer',
                           'Nori applicability review','independent review','JC2']}
    Path('checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__ == '__main__':
    main()
