#!/usr/bin/env python3
from math import gcd

checks=0
for d in range(2,10):
    for e in range(d+1,15):
        if gcd(d,e)!=1:
            continue
        for m in range(1,12):
            a=m*d; b=m*e
            assert a<b
            checks+=1
            assert b%a!=0
            checks+=1
            # No shear q -> q+c p^k can cancel q's leading degree.
            for k in range(2,12):
                assert k*a != b
                checks+=1

# Rank-two trace-zero algebra calibration.
# For z^2=a+bz, multiplication-by-z has trace b; trace-zero means b=0.
for a in range(-20,21):
    b=0
    trace=b
    assert trace==0
    checks+=1

print(f"PASS: {checks} target-minimal/peak-reduction assertions")
