#!/usr/bin/env python3
"""Exact arithmetic controls for the finite-branch/actual-end coupling."""
from __future__ import annotations
import hashlib
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path
import sys


def divisors(n: int) -> tuple[int, ...]:
    if n < 2:
        raise ValueError('target degree >=2 required')
    return tuple(d for d in range(2, n + 1) if n % d == 0)


def candidate(p: int, q: int, A: int, r: int) -> tuple[F, F, F, F]:
    if not (2 <= p < q and math.gcd(p, q) == 1 and r >= 1
            and A >= 1 and (A == 1 or p % A == 0 or q % A == 0)):
        raise ValueError('coprime marked one-cap inputs required')
    L = p + q
    return F(p*q*r, A), F(L*r-1, A), F((L+A)*r-1, A), F((p*q-L)*r+1, A)


def bounded_cases(p: int, q: int, b: int) -> list[tuple[int, int, int]]:
    L, pq = p + q, p*q
    if b*L <= pq:
        raise ValueError('strict branch threshold required')
    out = []
    for A in (1,) + tuple(sorted(set(divisors(p) + divisors(q)))):
        for r in range(1, b // (b*L-pq) + 1):
            mu, e, alpha, d = candidate(p, q, A, r)
            if any(x.denominator != 1 for x in (mu, e, alpha, d)):
                continue
            if mu > 1 and e >= 1 and d >= 1 and b*e <= mu:
                out.append((A, r, int(mu)))
    return out


def main() -> None:
    compared = accepted = positivity = family_exclusions = 0
    for p in range(2, 15):
        for q in range(p+1, 37):
            if math.gcd(p,q) != 1:
                continue
            L, pq = p+q, p*q
            orders = tuple(sorted(set(divisors(p) + divisors(q))))
            for t in range(3):
                for old in itertools.combinations_with_replacement(orders, t):
                    for c in range(1, 12):
                        C = 2-t-c+sum((F(1,A) for A in old), F(0))
                        if C > 0:
                            assert c == 1 and t in (0,1)
                        positivity += 1
            for A in (1,) + orders:
                for r in range(1, 35):
                    mu,e,alpha,d = candidate(p,q,A,r)
                    assert e*(L+A) == alpha*L-1
                    assert mu/(pq) == alpha/(L+A)+F(1,A*(L+A))
                    assert d+e == mu
                    for b in range(1,p+2):
                        remainder = A*(mu-b*e)
                        assert remainder == b-r*(b*L-pq)
                        if mu-b*e >= 0:
                            accepted += 1
                            assert b*(L-1) <= pq
                            if b*L > pq:
                                assert r <= b//(b*L-pq)
                            if b*(L-1) == pq:
                                assert r == 1 and remainder == 0
                        compared += 1
    for k in range(501):
        mu,e = 10+12*k,6+7*k
        assert mu-2*e == -2-2*k < 0
        family_exclusions += 1
    cases34 = bounded_cases(3,4,2)
    cases35 = bounded_cases(3,5,2)
    assert cases34 == [(1,1,12),(2,1,6),(3,1,4)]
    assert cases35 == [(1,1,15),(1,2,30),(3,2,10),(5,2,6)]
    for q in range(3,100,2):
        assert bounded_cases(2,q,2) == []
    negatives = 0
    for f in (lambda: candidate(3,6,1,1), lambda: candidate(3,4,5,1),
              lambda: candidate(3,4,1,0), lambda: bounded_cases(3,7,2),
              lambda: divisors(1), lambda: candidate(3,4,0,1)):
        try:
            f()
        except ValueError:
            negatives += 1
        else:
            raise AssertionError('invalid inputs accepted')
    # Keeping only bL>pq, but dropping the shift -1, would wrongly exclude
    # this equality case. It is retained as a numerical, not geometric, case.
    mu,e,_,_ = candidate(3,4,1,1)
    assert mu == 2*e and 2*(3+4-1) == 3*4
    negatives += 1
    print(json.dumps({
        'status':'EXACT_ARITHMETIC_CONTROLS_ONLY',
        'python':sys.version.split()[0],
        'capacity_remainder_comparisons':compared,
        'nonnegative_remainders':accepted,
        'positive_C_classification_checks':positivity,
        'exterior_family_multibranch_exclusions':family_exclusions,
        'degree_34_arithmetic_cases':cases34,
        'degree_35_arithmetic_cases':cases35,
        'negative_controls':negatives,
        'actual_source_or_topology_verified':False,
        'independent_mathematical_review':'NOT_RUN',
        'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    },indent=2,sort_keys=True))


if __name__ == '__main__':
    main()
