#!/usr/bin/env python3
"""Predictions: reverse bound b<=K^2-1; exactly two K=3 types.
Independent integer enumeration from the original central-order equations.
Finite regressions, not the uniform proof. No Groebner bases.
"""
from math import gcd
from time import perf_counter
from sympy import divisors


def main():
    start = perf_counter()
    count = 0
    k3 = set()
    for b in range(3, 121):
        C = b * (b - 1) - 1
        for a in range(1, b - 1):
            c = b - 1 - a
            for e in (0, 1):
                if not (c > a or (c == a and e == 1)):
                    continue
                for P in divisors(C):
                    if (b * a - e) % P or (b * c - 1 + e) % P:
                        continue
                    K, L = (b*a-e)//P, (b*c-1+e)//P
                    assert b <= K*K-1
                    assert (e == 0 and b <= K) or (e == 1 and a*(c//P) < K)
                    count += 1
                    if K == 3:
                        k3.add((b, a, c, e, P, K, L))
    assert k3 == {(4,1,2,1,1,3,8), (8,2,5,1,5,3,8)}
    print(f'PASS: {count} central labels and complete K=3 regression through b=120')
    for Q in range(1, 301):
        assert (gcd(3*Q+1,8*Q+2)==1) == (Q%2==0)
        assert gcd(3*Q+2,8*Q+5)==1
    print('PASS: Q restrictions checked independently through Q=300')
    for K in range(2, 101):
        b, a, P = K*K-1, K-1, K*K-K-1
        c, L = P, b
        assert a+c == b-1 and b*a-1 == P*K and b*c == P*L
        assert K*c-L*a == -1
    print('PASS: sharp-bound family through K=100')
    print(f'PASS: all checks in {perf_counter()-start:.3f}s')


if __name__ == '__main__':
    main()
