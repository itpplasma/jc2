#!/usr/bin/env python3
"""Exact arithmetic controls for the binomial pole-clearance no-go."""
from fractions import Fraction
import math

PASS=0

def ok(c,msg=''):
    global PASS
    if not c:
        raise AssertionError(msg)
    PASS+=1

# Exhaustively check representative integer ranges and many rational c.
for m in range(2,11):
    for n in range(m+1,14):
        if math.gcd(m,n)!=1:
            continue
        for E in range(1,9):
            rho=(m+n)*E-1
            ok(m*n*E>rho,('P6',m,n,E))
            for H in range(1,31):
                for D in range(1,13):
                    c=Fraction(H,D)
                    # exact ceil(E*c/rho)
                    q=Fraction(E*H,D*rho)
                    s0=(q.numerator+q.denominator-1)//q.denominator
                    ok(s0*rho*D>=E*H,('P3',m,n,E,H,D,s0))
                    ok(Fraction(s0*m*n,1)>c,('P7',m,n,E,H,D,s0))
                    ok(-c+Fraction(s0*m*n,1)>0,'positive corrected weight')

print(f'PASS {PASS}')
