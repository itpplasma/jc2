#!/usr/bin/env python3
"""Exact regression checker for r8-terminal-h5-ramified-image-congruence.

Predictions frozen before the first run:
P1. Every coefficient in u=alpha+v*tau^(-a), t=tau^b obeys L+a*k=0 mod b.
P2. The first sourced binomial-defect exponent has denominator Z=(p+1)E-W.
P3. One adapter reduces its image congruence to b | (mn-m-n)(E-E0).
P4. Family A has mn-m-n nonzero mod 3 for every integer m.
P5. Family B has mn-m-n nonzero mod 3 for every permitted odd m.
P6. The H5 A/B terminal monomial therefore violates the primary b=3 image.
P7. Family C is a hostile control: the same congruence is allowed for m=2 mod 3.

The universal proof is in the note. Finite loops below are regressions only.
"""
from math import gcd
import sympy as S

C=0
def ck(v,msg):
    global C
    if not bool(v):
        raise AssertionError(msg)
    C+=1

# P1: combinatorial expansion with cancellations retained.
for a in range(1,5):
    for b in range(2,8):
        if gcd(a,b)!=1:
            continue
        alpha=2
        out={}
        for i in range(7):
            for j in range(-4,5):
                coeff=((7*i+11*j+3*a+5*b)%9)-4
                if coeff==0:
                    continue
                for k in range(i+1):
                    c=coeff*S.binomial(i,k)*alpha**(i-k)
                    L=b*j-a*k
                    out[(k,L)]=S.expand(out.get((k,L),0)+c)
        for (k,L),coeff in out.items():
            if coeff!=0:
                ck((L+a*k)%b==0,('P1',a,b,k,L))

# P2-P3: symbolic exponent identities.
m,n,E,W,p=S.symbols('m n E W p', integer=True, positive=True)
a,b=S.symbols('a b', integer=True, positive=True)
E0,W0,p0=S.symbols('E0 W0 p0', integer=True)
q=m*n-m-n
A=q*E+1
B=q*W+p+1
Z=(p+1)*E-W
ck(S.simplify(E*B-W*A-Z)==0,'P2 denominator')
D=b*W-a*E
ck(S.simplify(b*B-a*A-(q*D+b*(p+1)-a))==0,'P2 contact weight')
W1=b*W0-a*E0
p1p1=b*(p0+1)-a
A1=q*E+1
B1=q*W1+p1p1
ck(S.simplify(B1+a*A1-(a*q*(E-E0)+b*(q*W0+p0+1)))==0,'P3 lift congruence')

# P4-P6: large exact integer regression ranges; proofs are the mod-3 formulas.
for mm in range(2,5000):
    nn=4*mm-1
    qq=mm*nn-mm-nn
    ck(qq%3!=0,('P4 A',mm,qq))
for mm in range(3,5000,2):
    nn=(5*mm-1)//2
    qq=mm*nn-mm-nn
    ck(qq%3!=0,('P5 B',mm,qq))
for mm in range(2,2000):
    nn=4*mm-1; qq=mm*nn-mm-nn
    k=4*qq+1; L=3*qq+2
    ck((L+k)%3!=0,('P6 A terminal',mm,k,L))
for mm in range(3,2000,2):
    nn=(5*mm-1)//2; qq=mm*nn-mm-nn
    k=5*qq+1; L=3*qq+2
    ck((L+k)%3!=0,('P6 B terminal',mm,k,L))

# P7: family C must not be falsely declared empty by this congruence.
allowed=[]
for mm in range(2,50):
    nn=3*mm-1; qq=mm*nn-mm-nn
    if qq%3==0:
        allowed.append(mm)
ck(allowed[:4]==[2,5,8,11],('P7 family C',allowed))

print(f'PASS: {C} exact audits')
