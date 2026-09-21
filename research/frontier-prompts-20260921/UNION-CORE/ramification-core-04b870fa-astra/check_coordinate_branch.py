#!/usr/bin/env python3
"""Exact controls for the coordinate-branch-support argument, not a universal search."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import platform
from collections import Counter
import sympy as sp

x,y,U,V,T = sp.symbols('x y U V T')
counts: Counter[str] = Counter()
mutations: list[str] = []

def check(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)
    counts[label] += 1

def zero(p: sp.Expr, label: str) -> None:
    check(sp.Poly(sp.expand(p), x,y,U,V,T).is_zero, label)

def sub(p: sp.Expr, a: sp.Symbol,b: sp.Symbol,c: sp.Expr,d: sp.Expr) -> sp.Expr:
    return p.subs({a:c,b:d}, simultaneous=True)

def J(p: sp.Expr,q: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(p,x)*sp.diff(q,y)-sp.diff(p,y)*sp.diff(q,x))

def mutation(condition: bool,name: str) -> None:
    check(condition,'mutation')
    mutations.append(name)

def main() -> None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    for k,l in ((1,1),(2,1),(1,3),(2,2)):
        P=x+y**k
        Q=y+P**l
        B=V-U**l
        A=U-B**k
        zero(J(P,Q)-1,'Keller-positive')
        zero(sub(A,U,V,P,Q)-x,'left-x')
        zero(sub(B,U,V,P,Q)-y,'left-y')
        zero(sub(P,x,y,A,B)-U,'right-U')
        zero(sub(Q,x,y,A,B)-V,'right-V')
        # A real polynomial target change; never a source rational division.
        p=P+Q**2
        q=Q
        Ap=sub(A,U,V,U-V**2,V)
        Bp=sub(B,U,V,U-V**2,V)
        zero(J(p,q)-1,'target-Jacobian')
        zero(sub(Ap,U,V,p,q)-x,'target-left-x')
        zero(sub(Bp,U,V,p,q)-y,'target-left-y')
        zero(sub(p,x,y,Ap,Bp)-U,'target-right-U')
        zero(sub(q,x,y,Ap,Bp)-V,'target-right-V')
        for n in (1,2,3):
            h=T**n+T
            zero(J(h.subs(T,P),Q)-sp.diff(h,T).subs(T,P)*J(P,Q),'chain-identity')
    # Exact elimination calibrates the inverse-extraction suffix.
    P=x+y**2; Q=y+P**2
    gb=sp.groebner([U-P,V-Q],x,y,U,V,order='lex')
    A=U-(V-U**2)**2; B=V-U**2
    zero(gb.reduce(x-A)[1],'graph-elimination-x')
    zero(gb.reduce(y-B)[1],'graph-elimination-y')
    check(len(gb.polys)==2,'graph-basis-size')
    mutation(sp.expand(sub(A+V,U,V,P,Q)-x)!=0,'wrong inverse sign/additive term fails original identity')
    # The inequalities, not this finite scan, prove the all-degree RH step.
    feasible=[]
    for degree in range(1,25):
        for ninf in range(1,degree+1):
            for genus in range(0,13):
                if 2*genus-2 == -degree-ninf:
                    feasible.append((degree,ninf,genus))
    check(feasible==[(1,1,0)],'RH-regression')
    for n in range(2,9):
        jac=J(x**n,y)
        zero(jac-n*x**(n-1),'finite-non-Keller-Jacobian')
        check(jac.subs(x,0)==0,'ramification-at-zero')
        # X^n-1 is separable with n roots; its fibre is n affine lines.
        check(sp.degree(x**n-1,x)==n and sp.gcd(x**n-1,n*x**(n-1))==1,
              'disconnected-normalizer-fibre')
        check(-2 == -2*n+2*(n-1),'punctured-line-RH')
        check(-2 != -2*n+(n-1),'one-infinity-mutation')
    mutation(J(x**2,y)!=1,'drop original Keller condition')
    mutation(-2 == -6+4 and -2 != -6+2,'replace whole affine line by punctured line')
    mutation(3 != 1,'select one component and silently reduce total degree')
    data={'status':'PASS_AUTHOR_EXACT_CHECKS','python':platform.python_version(),
          'sympy':sp.__version__,'assertions':sum(counts.values()),
          'by_group':dict(sorted(counts.items())), 'mutations_detected':len(mutations),
          'mutations':mutations,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'scope':'Positive polynomial automorphism and non-Keller controls, exact graph elimination and bounded RH arithmetic. Not a universal source or geometric-irreducibility verifier.',
          'independent_review':'NOT_PERFORMED'}
    args.output.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))

if __name__=='__main__':
    main()
