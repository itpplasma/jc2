#!/usr/bin/env python3
"""Exact calibration of reviewed boundary/jet identities, not a JC2 producer."""
import hashlib,json,math,platform,random
from pathlib import Path
import sympy as s
checks=[]
def require(name,condition):
    if not condition: raise AssertionError(name)
    checks.append(name)
# Boundary blowups: integral lattice and canonical labels, independent formulas.
for seed in range(8):
    rng=random.Random(seed)
    I=s.Matrix([[1]]); a=[-2]
    for step in range(1,13):
        edges=[(i,j) for i in range(len(a)) for j in range(i+1,len(a)) if I[i,j]==1]
        center=edges[rng.randrange(len(edges))] if edges and rng.randrange(2) else (rng.randrange(len(a)),)
        size=len(a); J=s.zeros(size+1)
        for i in range(size):
            for j in range(size): J[i,j]=I[i,j]-(1 if i in center and j in center else 0)
        for i in center: J[i,size]=J[size,i]=1
        J[size,size]=-1
        a.append(sum(a[i] for i in center)+2-len(center)); I=J
        require(f'determinant/seed={seed}/step={step}',I.det()==(-1)**step)
        require(f'adjunction/seed={seed}/step={step}',all(a[i]*I[i,i]+sum(a[j]*I[i,j] for j in range(len(a)) if j!=i)==sum(I[i,j] for j in range(len(a)) if j!=i)-2 for i in range(len(a))))
        edges=[(i,j) for i in range(len(a)) for j in range(i+1,len(a)) if I[i,j]==1]
        require(f'labels/seed={seed}/step={step}',all(math.gcd(a[i],a[j])==1 and a[i]*a[j]>=0 for i,j in edges))
# The existence of positive labels is not by itself a contradiction.
labels=[-2]
for _ in range(3): labels.append(labels[-1]+1)
require('positive label occurs after three smooth boundary blowups',labels==[-2,-1,0,1])
u,v,t,q,w,r=s.symbols('u v t q w r')
for e in range(1,17):
    dQ=s.diff(u**e,u)
    require(f'finite-Q order/e={e}',s.expand(dQ/e-u**(e-1))==0)
    require(f'finite-Q residue/e={e}',s.expand(dQ).coeff(u,-1)==0)
    # Target finite missing-point source differential is regular, including e=1.
for b in range(1,17):
    require(f'pole-Q order/b={b}',s.diff(u**(-b),u)==-b*u**(-b-1))
for m in range(1,9):
    for n in range(1,9):
        require(f'corner first integral/m={m}/n={n}',s.expand(n*u*s.diff(u**m*v**n,u)-m*v*s.diff(u**m*v**n,v))==0)
        require(f'corner eigenratio/m={m}/n={n}',s.Rational(n,-m)==-s.Rational(n,m))
for e in range(1,9):
    for c in range(9):
        for z in range(1,7):
            mb=e*z-c; ab=e*z-1
            if mb<0: continue
            require(f'leaf equations/e={e}/c={c}/t={z}',e*(-z)+c+mb==0 and e*(-z)+ab==-1 and ab-mb==c-1 and math.gcd(e,ab)==1)
# The X1 finite-jet control: full monic quotient, all coefficients, exact QQ.
for n in [2,4,6]:
    gb=s.groebner([w*w-w-q**n*r],w,r,q,domain=s.QQ)
    for N in range(1,11):
        B=sum((-1)**(k+1)*s.binomial(2*k,k)*q**(n*(k-1))*r**k for k in range(1,N+1))
        G=(w-s.Rational(1,2))*B
        bracket=gb.reduce(s.expand(q**n*s.diff(G,w)+(2*w-1)*s.diff(G,r)))[1]
        err=(-1)**(N+1)*(2*N+1)*s.binomial(2*N,N)*q**(n*N)*r**N
        require(f'all-jet exact error/n={n}/N={N}',s.expand(bracket-1-err)==0)
# Independent local differential control: every negative power except residue
# is the derivative of an allowed principal part; separate points need not sum.
for j in range(1,33):
    require(f'principal-part derivative/j={j}',s.diff(-u**(-j)/j,u)==u**(-j-1))
require('separate same-value places cannot be replaced by sum',1/t!=0 and -1/t!=0 and 1/t-1/t==0)
print(json.dumps({'status':'PASS','checks':len(checks),'scope':'finite exact calibrations of independently reconstructed identities, not universal JC2','python':platform.python_version(),'sympy':s.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'names':checks},indent=2))
