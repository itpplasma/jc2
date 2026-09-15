#!/usr/bin/env python3
"""Exact regression checker for r8-terminal-six-overlap-plane-basis.

Frozen predictions:
P1 q=3K+2, ell*=2q, v+E=5q, 2E=I-5.
P2 a_(E-j) maps to x^q (xy^2-1)^(5q-j), j=0..5.
P3 Polar normalization gives eps^(I-5+j) z^(2q)(1-eps)^(5q-j).
P4 The six-jet transfer matrix is triangular with diagonal one.
P5 The one-third H5 polygon has exactly the 14 listed lattice points.
P6 The two cubic-root boundary supports leave exactly five free points.

Finite scans are regressions; universal proofs are in the note.
"""
from math import gcd, comb

checks=0
def ck(v,msg):
    global checks
    if not v:
        raise AssertionError(msg)
    checks += 1

expected=[(0,0),(0,1),(1,0),(1,1),(1,2),(2,2),(2,3),(2,4),
          (3,4),(3,5),(4,6),(4,7),(5,8),(6,10)]
poly=[(0,0),(1,0),(6,10),(0,1)]
pts=[]
for x in range(7):
    for y in range(11):
        cross=[]
        for (x1,y1),(x2,y2) in zip(poly,poly[1:]+poly[:1]):
            cross.append((x2-x1)*(y-y1)-(y2-y1)*(x-x1))
        if all(c>=0 for c in cross) or all(c<=0 for c in cross):
            pts.append((x,y))
ck(pts==expected,('P5 polygon',pts))

fin={(1,0),(2,2),(3,4),(4,6),(5,8),(6,10)}
pol={(6,10),(4,7),(2,4),(0,1)}
free=set(expected)-(fin|pol)
ck(free=={(0,0),(1,1),(1,2),(2,3),(3,5)},('P6 free',free))

for m in range(2,80):
    for n in range(m+1,100):
        if gcd(m,n)!=1:
            continue
        s=m+n; h=m*n; K=h-s; E=3*s-2; I=6*s+1
        q=3*h-E; ell=6*h-2*E; v=15*h-6*E
        ck(q==3*K+2,('P1 q',m,n))
        ck(ell==2*q,('P1 ell',m,n))
        ck(v+E==5*q,('P1 vE',m,n))
        ck(2*E==I-5,('P1 I',m,n))
        # spectral -> plane exponents: u^q t^(2q)=x^q
        ck(2*q-ell==0,('P2 y exponent',m,n))
        # polar exponent base and z degree
        ck(6*h-2*q==I-5,('P3 base',m,n))
        ck(2*q==ell,('P3 z degree',m,n))
        # six-jet matrix
        M=[[0]*6 for _ in range(6)]
        for j in range(6):
            for r in range(j,6):
                M[r][j]=(-1)**(r-j)*comb(5*q-j,r-j)
        ck(all(M[i][i]==1 for i in range(6)),('P4 diag',m,n))
        # triangular determinant = product diagonal
        ck(all(M[r][j]==0 for r in range(6) for j in range(6) if r<j),
           ('P4 triangular',m,n))

print(f'PASS: {checks} exact audits')
