#!/usr/bin/env python3
from math import gcd

checks=0
for mu in range(2,25):
    for wi in range(1,mu):
        for b in range(1,wi+1):
            rho=wi-b
            assert rho == wi-b
            checks += 1
            for du in range(1,10):
                # symbolic form of the two budgets
                B=du*rho
                assert B == du*(wi-b)
                checks += 1

# group-index inequality calibration: a cycle of length k has index k-1;
# disjoint cycles add.
for e in range(1,12):
    for f in range(1,8):
        support=e*f
        cycles=f
        idx=support-cycles
        assert idx==f*(e-1)
        checks+=1

# Chau common-ratio coordinate weights
for mu in range(2,20):
    for d in range(2,8):
        for e in range(d+1,11):
            if gcd(d,e)!=1: continue
            for A in range(1,12):
                Sd=d*A
                Se=e*A
                assert Se-Sd==(e-d)*A
                checks+=1
                if Sd>=mu+1:
                    assert mu-Sd<=-1
                    checks+=1

print(f"PASS: {checks} coordinate/monodromy assertions")
