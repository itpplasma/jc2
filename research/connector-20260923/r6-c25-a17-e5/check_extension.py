#!/usr/bin/env python3
"""Exact author cross-checks for extension.md, not an independent proof review.
Requires SymPy. Source/cap admission and S3 embedding are mathematical inputs.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, comb
import json
import sympy as sp

counts={'boundary_lattices':0,'raw_companion_records':0,'cable_shapes':0}

def torus_order(ell,N,beta):
    """Order of (3,-1) by literal translation in Z^2/<(ell,beta),(0,N)>.
    This does not use the closed formula in the manuscript.
    """
    x=y=0
    for n in range(1,ell*N+1):
        x+=3;y-=1
        q,x=divmod(x,ell)
        y=(y-q*beta)%N
        if x==0 and y==0:return n
    raise AssertionError('translation did not close')

def rows(N,ell,mu):
    L=N*ell;out=set()
    for beta in range(N):
        n=torus_order(ell,N,beta);counts['boundary_lattices']+=1
        g0=gcd(ell,3)
        assert n==(ell//g0)*N//gcd(N,-ell//g0-3*beta//g0)
        assert L%n==0
        q=L//n
        for r in range(mu//n-q+1):
            D=n*(q+r)
            for a2,a5 in product(range(2),repeat=2):
                # Raw cover Euler characteristic, then r regular disks.
                if -F(3*D,10*n)+r != 1-F(a2,2)-F(4*a5,5):continue
                if any(n%p==0 and (q+r)%p!=0 for p in (2,5)):continue
                out.add((ell,L,n,q,r,D,a2,a5))
    counts['raw_companion_records']+=len(out)
    return tuple(sorted(out))

def assemble(e):
    G=gcd(e,10);N=e//G;A=10//G;mu=2*e
    byell={ell:rows(N,ell,mu) for ell in range(1,2*G+1)}
    ans=[];shapes=0
    # Enumerate cable Euler equation, then impose homology, not G-case list.
    for k in range(G+1):
        for b,t,v in product(range(G+1),range(1,G+2),range(G+1)):
            if 4*b+2*(t-1)+v!=G-k:continue
            cones=[2]*v+([A] if A>1 else [])
            if b or any(gcd(cones[i],cones[j])>1 for i in range(len(cones)) for j in range(i)):continue
            shapes+=1;counts['cable_shapes']+=1
            edges=tuple(x for ell in range(1,G+k+1) for x in byell[ell])
            @lru_cache(None)
            def dp(j,ls,ds):
                if not j:return int(ls==0 and ds==0)
                if ls<j or ds<j:return 0
                return sum(dp(j-1,ls-x[0],ds-x[5]) for x in edges if x[0]<=ls and x[5]<=ds)
            num=dp(t,G+k,mu)
            if num:ans.append(dict(k=k,t=t,v=v,count=num))
    return dict(e=e,G=G,N=N,cable_shapes=shapes,assemblies=ans)

actual=[assemble(e) for e in range(2,13)]
assert all(not x['assemblies'] for x in actual)
# Finite calibration only. The unbounded G=1,2,5 claims use the written proof.
calibration=[assemble(e) for e in range(13,61)]
# Larger-index records are controls outside the actual geometric bound.

# Verify the sharp uniform degree-bound equality cases from raw rational Euler.
eq=[]
for q in range(1,301):
    for E in (10,5,2,-3):
        if 3*q+E<0 or (3*q+E)%7:continue
        r=(3*q+E)//7
        assert F(r,q)<=F(2,3)
        if F(r,q)==F(2,3):eq.append((q,r,E))
assert eq==[(3,2,5),(6,4,10)]

# Literal infinity change of parameter, symbolic through the first odd term.
s,u,a,b=sp.symbols('s u a b')
us=s-a*s**3/6-b*s**4/6
XX=sp.series(us**6*(1+a*us**2+b*us**3),s,0,10).removeO().expand()
assert XX==s**6
YY=sp.Poly(sp.series(us**10,s,0,14).removeO(),s)
assert YY.coeff_monomial(s**11)==0
assert YY.coeff_monomial(s**13)==-5*b/3

# Model local ring: direct finite-jet linear algebra, not conductor formula.
t=sp.symbols('t')
jet_defects={}
for K in (50,64,80):
    vectors=[]
    for i in range((K-1)//6+1):
        for j in range((K-1-6*i)//10+1):
            row=[0]*K
            for h in range(j+1):
                power=6*i+10*j+3*h
                if power<K:row[power]=comb(j,h)
            vectors.append(row)
    rank=sp.Matrix(vectors).rank()
    jet_defects[str(K)]=K-rank
assert set(jet_defects.values())=={24}
# Independent semigroup gap computation.
S={0}
for i in range(150):
    if i in S:
        for g in (6,10,33):
            if i+g<150:S.add(i+g)
gaps=[i for i in range(150) if i not in S]
assert len(gaps)==24 and max(gaps)==47
assert (6-2)*10+(2-1)*13+1-6==48
assert (10-1)*(10-2)//2-24==12
print(json.dumps(dict(status='PASS',scope='necessary diagrams and local algebra only',
    actual_degree_bound=12,actual_range=actual,calibration_range=[13,60],
    calibration_surviving_shapes=[x for x in calibration if x['assemblies']],
    calibration_not_source_realizations=True,
    counts=counts,degree_bound_equality_cases=eq,
    infinity_first_odd_coefficient='-5*b/3',jet_delta=jet_defects,
    semigroup={'generators':[6,10,33],'conductor':48,'gaps':len(gaps)},
    finite_delta_budget=12),indent=2))
