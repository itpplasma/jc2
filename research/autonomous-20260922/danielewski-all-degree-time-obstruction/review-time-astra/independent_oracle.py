#!/usr/bin/env python3
"""Independent cyclic-cover calibration, not an all-coefficient proof.

For F=v*w**M and x**n*w=v*(v-a), the generic curve is
x**q=v**(M+1)*(v-a)**M/T, q=n*M.  Compute normalization
orders from this Kummer cover of the v-line, independently of parameter onset.
"""
from math import gcd


def data(n, M):
    q, A, B = n*M, M+1, M
    # Connected because gcd(q,A,B)=1. Ramification over 0,a,infinity.
    assert gcd(gcd(q,A),B) == 1
    branch_gcds = [gcd(q,A), gcd(q,B), gcd(q,A+B)]
    twice_genus_minus_two = -2*q + sum(q-g for g in branch_gcds)
    assert (twice_genus_minus_two+2) % 2 == 0
    genus = (twice_genus_minus_two+2)//2
    # eta=x**(q-n) dx / d_v(v**A*(v-a)**B).
    # These orders use ramification indices of the v projection directly.
    zero = (q-(n-1)*A)//gcd(q,A)-1
    other_zero = (q-(n-1)*B)//gcd(q,B)-1
    infinity = ((n-1)*(A+B)-q)//gcd(q,A+B)-1
    return genus, (zero, other_zero, infinity)


assert data(2,1) == (0, (-1,0,0))
assert data(3,1) == (0, (-2,0,0))
for M in range(2,31):
    genus, orders = data(2,M)
    assert genus >= 1 and min(orders) >= 0
    assert genus == (M+1-gcd(2*M,M+1))//2
print("PASS: independent Kummer normalization/genus oracle; repeated-root equality,")
print("      M=2..30 positive-genus samples, and n=3 escaping double-pole control")
