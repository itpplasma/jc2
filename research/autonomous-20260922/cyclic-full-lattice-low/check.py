#!/usr/bin/env python3
"""Finite exact dimension/valuation oracle; not the universal proof."""
import json
from math import gcd
import sympy as s

x,y,a,b=s.symbols('x y a b', nonzero=True)
count=0
for d in range(2,13):
    for j in range(2,16):
        e=gcd(d,j-1)
        # Independent branched-cover Euler characteristic, then RR for E.
        twice_g_minus_two=-2*d+(j+1)*(d-1)+(d-e)
        assert twice_g_minus_two % 2 == 0
        g=(twice_g_minus_two+2)//2
        rr_dimension=g+(1+e)-1
        basis=[(h,k) for h in range(d)
               for k in range(-1,(h*(j-1))//d)]
        assert len(basis)==rr_dimension
        assert len([v for v in basis if v!=(0,-1)])!=rr_dimension
        for h,k in basis:
            assert d*k+d-1+h>=-1
            assert (-d*(k+1)+h*(j-1))//e-1>=-1
            assert d-1-h>=0
        count+=1

ambient=0
for n in range(1,4):
    for d in range(2,5):
        for j in range(2,5):
            z=x**n*y-a
            u=x*z**d+b*x**j
            ux,uy=s.diff(u,x),s.diff(u,y)
            assert s.expand(uy-d*x**(n+1)*z**(d-1))==0
            assert s.simplify(ux.subs(y,a/x**n)-b*j*x**(j-1))==0
            assert s.simplify(ux.subs(x,0)-(-a)**d)==0
            ambient+=1

print(json.dumps({'status':'PASS','dimension_and_all_boundary_order_cases':count,
 'ambient_cases':ambient,'negative_mutation':'omitting dx/x rejected in every case',
 'arithmetic':'integers and symbolic Q[a,b,x,y]','universal_claim':'proved in proof.md, not by this sweep'},indent=2))
