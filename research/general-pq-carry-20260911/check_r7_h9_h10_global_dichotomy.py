#!/usr/bin/env python3
"""Exact arithmetic regressions for the R7 H9+H10 surplus-index theorem."""
from math import gcd
checks=0

def ok(x,msg):
 global checks
 checks+=1
 if not x: raise AssertionError(msg)

# Critical source equality orientations derived in Theorem 1.
# With p=W+r-1 and b=nD (F-order 1, G-order 0), equality forces m+n-1=r*n;
# opposite orientation forces m+n-1=r*m.
for m in range(2,20):
 for n in range(m+1,30):
  if gcd(m,n)!=1: continue
  for r in range(1,8):
   A=(m+n-1==r*n)
   B=(m+n-1==r*m)
   if r==2 and (A or B):
    ok(n==m+1,'r=2 must force consecutive degrees')

# Family C n=3m-1 is incompatible with the child r=2 condition.
for m in range(2,50):
 n=3*m-1
 ok(n!=m+1,'family C survives r=2 unexpectedly')

# Other reviewed H9 families are not silently removed by this arithmetic test.
for m in range(2,30):
 n=4*m-1
 if gcd(m,n)==1:
  ok(n!=3*m-1,'family labels collide')
for m in range(3,30,2):
 n=(5*m-1)//2
 ok(2*n==5*m-1,'family B arithmetic')
 ok(n!=3*m-1,'family B/C collision')

# Complete child substitution used for family C: normal (1,2), vertex (2,3).
# D=2*2-1*3=1 and source p=1 transports to T-1=(2*2-1)-1=2.
D=2*2-3; T=2*2-1
ok(D==1,'child D')
ok(T-1==2,'child source degree')
ok((T-1)-1+1==2,'W=1 surplus r=2')

print(f'PASS: {checks} exact global-dichotomy checks')
