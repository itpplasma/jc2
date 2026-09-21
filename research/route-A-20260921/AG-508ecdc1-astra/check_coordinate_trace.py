#!/usr/bin/env python3
"""Exact coordinate-exposure controls; not an unrestricted JC2 proof."""
from __future__ import annotations
import argparse
from collections import Counter
from hashlib import sha256
from math import prod
from pathlib import Path
import json
import platform
import random
import sympy as sp

counts: Counter[str] = Counter()

def ck(cat: str, name: str, condition: object) -> None:
    if not bool(condition):
        raise AssertionError(f'{cat}: {name}')
    counts[cat] += 1

def cp_matrix(poly: sp.Expr, t: sp.Symbol) -> sp.Matrix:
    p = sp.Poly(poly, t).monic()
    n = p.degree()
    if n < 1:
        raise ValueError('Positive degree required')
    out = sp.zeros(n)
    for j in range(n-1):
        out[j+1,j] = 1
    for j in range(n):
        out[j,n-1] = -p.nth(j)
    return out

def gaussian_mul(x: tuple[int,int], y: tuple[int,int]) -> tuple[int,int]:
    a,b=x; c,d=y
    return a*c-b*d, a*d+b*c

def gaussian_power(x: tuple[int,int], n: int) -> tuple[int,int]:
    ans=(1,0)
    while n:
        if n & 1: ans=gaussian_mul(ans,x)
        x=gaussian_mul(x,x); n//=2
    return ans

def moment(profile: list[tuple[tuple[int,int],int]], n: int) -> tuple[int,int]:
    re=im=0
    for z,w in profile:
        a,b=gaussian_power(z,n)
        re+=w*a; im+=w*b
    return re,im

def main() -> None:
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,default=Path('coordinate-checks.json'))
    args=ap.parse_args()
    rng=random.Random(50820260922)
    roots=[(1,0),(-1,0),(0,1),(0,-1),(2,0),(-2,0),(1,1),(1,-1)]
    for case in range(180):
        profiles=[]
        for _ in range(rng.randrange(1,4)):
            profiles.append([(rng.choice(roots),rng.randrange(1,6))
                             for _ in range(rng.randrange(1,5))])
        C=prod(len(p) for p in profiles)
        M=rng.randrange(1,8)
        found=next((ell for ell in range(1,C+1)
                    if all(moment(p,M*ell)!=(0,0) for p in profiles)),None)
        ck('synchronization',f'simultaneous_{case}',found is not None)
        # Explicit tensor-product moment agrees with the product of moments.
        tensor=[((1,0),1)]
        for profile in profiles:
            tensor=[(gaussian_mul(z,w),a*b)
                    for z,a in tensor for w,b in profile]
        for ell in (1,found):
            product=(1,0)
            for profile in profiles:
                product=gaussian_mul(product,moment(profile,M*ell))
            ck('synchronization',f'tensor_{case}_{ell}',
               moment(tensor,M*ell)==product)

    x,y,U,V,t,z,w=sp.symbols('x y U V t z w')
    # Reuse the incoming worker's polynomial NON-Keller family; no new
    # ownership or source-level exclusion is claimed for this old family.
    for a in range(2,8):
        T=cp_matrix(U*t**(a+1)+t-V,t)
        ck('first_trace_shear',f'tr_y_a{a}',sp.trace(T)==0)
        ck('first_trace_shear',f'tr_y_power_a{a}',
           sp.cancel(sp.trace(T**a)+a/U)==0)
        trace_new=sp.trace(T**a)-(a+1)*U
        ck('first_trace_shear',f'pole_a{a}',
           sp.cancel(trace_new+(a+1)*U+a/U)==0)
        Z=y; W=-x+y**a
        ck('source_automorphism',f'jacobian_a{a}',
           sp.diff(Z,x)*sp.diff(W,y)-sp.diff(Z,y)*sp.diff(W,x)==1)
        ck('source_automorphism',f'inverse_a{a}',
           sp.expand(W.subs({x:z**a-w,y:z},simultaneous=True)-w)==0)
        J=sp.diff(U*t**(a+1)+t,t)
        ck('scope',f'not_keller_a{a}',sp.expand(J-1)!=0)

    # A single polynomial map with two nonproper components and different
    # missing normal indices. Its Jacobian is NOT constant.
    T=cp_matrix(U*(U-1)*t**3+U*t**2+t-V,t)
    tr1=sp.cancel(sp.trace(T)); tr2=sp.cancel(sp.trace(T**2))
    ck('two_components','first_trace',sp.cancel(tr1+1/(U-1))==0)
    ck('two_components','second_trace',
       sp.cancel(tr2-1/(U-1)**2+2/(U*(U-1)))==0)
    ck('two_components','trace_shear',
       sp.cancel(sp.trace(T**2- U*sp.eye(3))-(tr2-3*U))==0)
    ck('two_components','pole_at_zero',sp.limit(U*(tr2-3*U),U,0)==2)
    ck('two_components','pole_at_one',sp.limit((U-1)**2*(tr2-3*U),U,1)==1)
    ck('two_components','first_trace_misses_zero',sp.limit(tr1,U,0)==1)
    q=x*(x-1)*y**3+x*y**2+y
    ck('scope','two_component_not_keller',sp.diff(q,y)!=1)

    # Local pole dominance survives every term of a triangular shear.
    for m in range(1,7):
        for n in range(-2,8):
            for A in range(1,5):
                M=max(1,n//(A*m)+1)
                N=A*M
                ck('dominance',f'{m}_{n}_{A}',N*m>n)
    # Signed multiplicities can make a whole sequence zero; the actual
    # algebraic trace has positive integer ramification multiplicities.
    ck('scope','signed_weight_failure',all(moment([((1,0),1),((1,0),-1)],n)==(0,0)
                                          for n in range(1,8)))
    out={'status':'PASS_FINITE_CONTROLS_ONLY','assertions':sum(counts.values()),
         'categories':dict(sorted(counts.items())), 'python':platform.python_version(),
         'sympy':sp.__version__,'checker_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
         'independent_review':'NOT_PERFORMED','unrestricted_JC2':'NOT_PROVED'}
    args.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(out,sort_keys=True))

if __name__=='__main__': main()
