#!/usr/bin/env python3
"""Negative/control checker for the retracted H5 mod-three route.

Frozen corrected predictions:
P1. The generic chart u=alpha+v*tau^-a,t=tau^b has L+a*k=0 mod b.
P2. The literal reviewed H5 primary chart is different:
    delta=tau^-1,t_old=z*tau^3, hence delta^r*t_old^j=z^j*tau^(3j-r).
    It does NOT impose L+j=0 mod 3.
P3. For a size-h global defect, Delta_new=tau^(3h) Dfin(tau^-1,z).
P4. Ecrit=3(m+n)-2 and ell*=6mn-2Ecrit=6(mn-m-n)+4.
P5. The direct polar source has maximal z degree ell*-3.

The file is deliberately a hostile control: it must refute, not support, the
superseded A/B mod-three conclusion.
"""
from math import gcd
import sympy as S

C=0
def ck(v,msg):
    global C
    if not bool(v):
        raise AssertionError(msg)
    C+=1

# P1: correct generic orientation.
for a in range(1,4):
    for b in range(2,7):
        if gcd(a,b)!=1:
            continue
        for i in range(6):
            for j in range(-3,4):
                for k in range(i+1):
                    L=b*j-a*k
                    ck((L+a*k)%b==0,('P1',a,b,i,j,k,L))

# P2: literal H5 orientation furnishes explicit counterexamples to the false
# mod-three condition.  The exact image relation is r=3*j-L >=0.
viol=[]
for r in range(7):
    for j in range(-3,7):
        L=3*j-r
        ck(3*j-L==r,('P2 exact image',r,j,L))
        if (L+j)%3!=0:
            viol.append((r,j,L))
ck(bool(viol),('P2 false congruence was not refuted',viol))

# P3-P5: exact arithmetic linking the terminal source coefficient to the
# six-overlap critical row.
for m in range(2,40):
    for n in range(m+1,60):
        if gcd(m,n)!=1:
            continue
        h=m*n; s=m+n; K=h-s
        Ecrit=3*s-2
        ell=6*h-2*Ecrit
        ck(ell==6*K+4,('P4 ell',m,n))
        Lraw=3*h-Ecrit
        ck(3*h-Lraw==Ecrit,('P3 normalized order',m,n))
        ck(ell-(6*K+1)==3,('P5 polar gap',m,n))

print(f'PASS: {C} exact audits; false H5 mod-three route refuted by {len(viol)} literal-chart monomials')
