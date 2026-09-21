#!/usr/bin/env python3
"""Finite controls for canonical Seifert cap templates; no source certification."""
from __future__ import annotations
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import gcd, prod
import json
import sys


def divisors(n):
    return tuple(d for d in range(2, n+1) if n % d == 0)


def target_sum(existing, added, c):
    t, r = len(existing), len(added)
    if t+r > 2 or c < max(1, r):
        raise ValueError('invalid cone/cap count')
    if any(a < 2 for a in existing+added):
        raise ValueError('invalid cone order')
    if t == 2:
        A, B = existing
        return 2*c*A*B-A-B
    if t == 1 and r == 0:
        return (2*c-1)*existing[0]-1
    if t == 1:
        A, B = existing[0], added[0]
        return abs(2*(1-c)*A*B+B-A)
    if r == 0:
        return 2*abs(c-1)
    if r == 1:
        return abs((3-2*c)*added[0]-1)
    A, B = added
    return 2*(c-2)*A*B+A+B


def direct_target_sum(existing, added, c):
    return prod(existing)*prod(added)*abs(
        2-c-sum((1-Q(1,a) for a in existing), Q(0))
        -(c-len(added))-sum((Q(1,a) for a in added), Q(0)))


def cap_seed(s, a):
    if s < 5 or a < 1 or gcd(s,a) != 1:
        raise ValueError('invalid canonical cap')
    alpha = 1 if a == 1 else pow(s, -1, a)
    return alpha, (alpha*s-1)//a


def negative_cf(alpha, beta):
    if alpha == 1 and beta == 0:
        return ()
    if not (0 < beta < alpha and gcd(alpha,beta) == 1):
        raise ValueError('invalid tail fraction')
    out = []
    while beta:
        b = (alpha+beta-1)//beta
        out.append(b)
        alpha, beta = beta, b*beta-alpha
    return tuple(out)


def templates(p,q):
    if not (2 <= p < q and gcd(p,q) == 1):
        raise ValueError('not the coprime scope')
    s=p+q; pool=tuple(sorted(set(divisors(p)+divisors(q))))
    for t in range(3):
        for existing in combinations_with_replacement(pool,t):
            for r in range(3-t):
                for added in combinations_with_replacement(range(2,s+q+1),r):
                    if t+r == 2 and gcd(*(existing+added)) != 1:
                        continue
                    for c in range(max(1,r),(s+2)//2+1):
                        if target_sum(existing,added,c) != s:
                            continue
                        orders=(1,)*(c-r)+added
                        if any(gcd(a,s) != 1 for a in orders):
                            continue
                        seeds=tuple(cap_seed(s,a) for a in orders)
                        E0=sum(e for _,e in seeds)
                        mu0=Q(p*q,s)*(E0+2-c-sum((1-Q(1,A) for A in existing),Q(0)))
                        if mu0.denominator != 1:
                            continue
                        yield existing,orders,seeds,E0,int(mu0)


def collision_candidates(p,q,b):
    if b*(p+q) <= p*q:
        raise ValueError('no upper bound in this branch-count scope')
    out=[]
    for existing,orders,seeds,E0,mu0 in templates(p,q):
        bound=(mu0-b*E0)//(b*(p+q)-p*q)
        for K in range(bound+1):
            mu=mu0+p*q*K; E=E0+(p+q)*K
            if mu <= 1 or mu-E < 1 or E < 2:
                continue
            # Any surviving shorter cone cycle must have a nonnegative full-cycle remainder.
            if any((mu-sum(n//A for A in existing if n%A==0))%n or
                   mu < sum(n//A for A in existing if n%A==0) for n in (p,q)):
                continue
            out.append({'existing':existing,'cap_orders':orders,'K':K,'mu':mu,'missing':E})
    return out


def main():
    counts={'table_cases':0,'tail_cases':0,'template_bound_checks':0,'collision_barrier_checks':0}
    for t in range(3):
        for r in range(3-t):
            for existing in combinations_with_replacement(range(2,9),t):
                for added in combinations_with_replacement(range(2,9),r):
                    for c in range(max(1,r),12):
                        s=target_sum(existing,added,c)
                        assert s == direct_target_sum(existing,added,c)
                        counts['table_cases']+=1
                        if s >= 5 and all(A < s for A in existing):
                            assert c <= (s+2)//2
                            assert all(a <= s+max(existing,default=1) for a in added)
                            counts['template_bound_checks']+=1
    for s in range(5,32):
        for a in range(1,2*s+1):
            if gcd(s,a)!=1: continue
            alpha0,e0=cap_seed(s,a)
            for k in range(26):
                alpha=alpha0+a*k; e=e0+s*k
                assert e*a == alpha*s-1 and gcd(e,alpha)==1
                beta=a%alpha
                tail=negative_cf(alpha,beta)
                assert len(tail)<=a
                if tail:
                    value=Q(tail[-1])
                    for entry in reversed(tail[:-1]):value=entry-1/value
                    assert value==Q(alpha,beta)
                if a>1 and k>=1:
                    assert tail == (k+1,)+negative_cf(a,a-alpha0)
                if a==1:
                    assert tail == (() if k==0 else (k+1,))
                counts['tail_cases']+=1
    controls={}
    for p,q,b in [(2,3,2),(2,5,2),(3,4,2),(3,5,2),(3,7,3)]:
        controls[f'{p},{q};b={b}']=collision_candidates(p,q,b)
        for existing,orders,seeds,E0,mu0 in templates(p,q):
            for K in (0,1,2,17):
                mu=mu0+p*q*K; E=E0+(p+q)*K
                assert (p+q-1)*mu<=p*q*E
                counts['collision_barrier_checks']+=1
    bad=[lambda:templates(2,4).__next__(),lambda:cap_seed(7,7),
         lambda:negative_cf(3,3),lambda:target_sum((2,3),(5,),1),
         lambda:collision_candidates(3,7,2)]
    for f in bad:
        try:f()
        except ValueError:pass
        else:raise AssertionError('invalid input accepted')
    print(json.dumps({'python':sys.version.split()[0], 'counts':counts,
        'numerical_collision_candidates':controls,'invalid_inputs_rejected':len(bad),
        'universal_source_realization_or_JC2_proved':False},indent=2,sort_keys=True))

if __name__=='__main__':main()
