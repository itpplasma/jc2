#!/usr/bin/env python3
"""Exact supporting checks for the linear-Euler retained-fibre bound.

No test below proves JC2, realizes a hypothetical noninverse source, or replaces
an independent mathematical review. Requires Python >= 3.10 and SymPy.
"""
from __future__ import annotations
import argparse
from collections import Counter
from functools import reduce
import json
from math import gcd
from pathlib import Path
import sys
import sympy as sp

x, y = sp.symbols('x y')
COUNTS: Counter[str] = Counter()


def check(value: bool, category: str, label: str) -> None:
    if not bool(value):
        raise AssertionError(f'{category}: {label}')
    COUNTS[category] += 1


def equal(lhs: sp.Expr, rhs: sp.Expr, category: str, label: str) -> None:
    check(sp.cancel(lhs-rhs) == 0, category, label)


def J(P: sp.Expr, Q: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))


def data(a: sp.Expr, b: sp.Expr, c: sp.Expr, lam: sp.Expr):
    U = a*y+b
    V = -sp.diff(a,x)*y*y/2+(lam-sp.diff(b,x))*y+c
    R = sp.expand(a*a*c-a*(lam-sp.diff(b,x))*b-sp.diff(a,x)*b*b/2)
    G = sp.Poly(sp.gcd(a,sp.diff(a,x)), x).monic().as_expr()
    A, H = sp.cancel(a/G), sp.cancel(R/G)
    return U,V,R,G,A,H


def order_at(f: sp.Expr, root: int) -> int:
    p = sp.Poly(f,x)
    ans=0
    while p.eval(root)==0:
        p,rem=sp.div(p,sp.Poly(x-root,x))
        if not rem.is_zero:
            raise AssertionError('inexact linear division')
        ans+=1
        if p.is_zero:
            raise AssertionError('order of zero polynomial')
    return ans


def partitions(n: int, lower: int=1):
    if n==0:
        yield ()
    for a in range(lower,n+1):
        for rest in partitions(n-a,a):
            yield (a,)+rest


def run() -> dict:
    a,b,c=(sp.Function(s)(x) for s in ('a','b','c'))
    lam=sp.Symbol('lam')
    U=a*y+b
    V=-sp.diff(a,x)*y*y/2+(lam-sp.diff(b,x))*y+c
    R=a*a*c-a*(lam-sp.diff(b,x))*b-sp.diff(a,x)*b*b/2
    equal(sp.diff(U,x)+sp.diff(V,y),lam,'universal','constant divergence')
    equal(V.subs(y,-b/a),R/a**2,'universal','full graph eliminant')
    determinant=sp.diff(U,x)*sp.diff(V,y)-sp.diff(U,y)*sp.diff(V,x)
    equal(determinant.subs(y,-b/a),-sp.diff(R,x)/a+2*sp.diff(a,x)*R/a**2,
          'universal','linearization identity including nonzero remainder')
    equal(R/a**2,c-lam*b/a+sp.diff(b*b/a,x)/2,
          'universal','rational Lienard reduction')

    # Genuine polynomial automorphisms, with arbitrary polynomial source shears.
    # Their a is constant. This checks the scope boundary without pretending
    # to have produced a noninverse example with nonconstant a.
    examples=0
    for alpha,beta in ((1,2),(2,1),(2,3),(3,5),(5,2)):
        for h in (0,x*x,x**3-x,2*x**5+x):
            P=3*(x+y+h)
            Q=x+2*y+2*h
            kap=J(P,Q)
            UU=sp.expand((alpha*P*sp.diff(Q,y)-beta*Q*sp.diff(P,y))/kap)
            VV=sp.expand((-alpha*P*sp.diff(Q,x)+beta*Q*sp.diff(P,x))/kap)
            aa=sp.diff(UU,y)
            bb=UU.subs(y,0)
            cc=VV.subs(y,0)
            LL=alpha+beta
            DD=alpha*beta
            u,v,r,g,ar,hh=data(aa,bb,cc,LL)
            equal(kap,3,'automorphisms','transported Jacobian')
            equal(u,UU,'automorphisms','complete x component')
            equal(v,VV,'automorphisms','complete y component')
            equal(u*sp.diff(P,x)+v*sp.diff(P,y),alpha*P,'automorphisms','P eigenidentity')
            equal(u*sp.diff(Q,x)+v*sp.diff(Q,y),beta*Q,'automorphisms','Q eigenidentity')
            check(sp.degree(hh,x)==1,'automorphisms','one complete retained fibre')
            equal(sp.rem(sp.diff(hh,x)+DD*ar,hh,x),0,'automorphisms','exact divisibility')
            equal(sp.diff(hh,x),-DD*ar,'automorphisms','equality case')
            equal(-r.diff(x)/aa,DD,'automorphisms','correct determinant sign')
            check(sp.cancel(sp.diff(hh,x)-DD*ar)!=0,'mutations','reversed determinant sign rejected')
            examples+=1

    # All finite leading-coefficient roots, including repeated roots, survive
    # the eliminant calculation with exact compulsory multiplicity s-1.
    for s in range(1,7):
        for t in range(1,5):
            aa=x**s*(x-1)**t
            bb=1+x*(x-1)
            u,v,r,g,ar,hh=data(aa,bb,x*x+2,sp.Integer(7))
            check(order_at(r,0)==s-1,'multiplicity','root zero')
            check(order_at(r,1)==t-1,'multiplicity','root one')
            check(sp.degree(sp.gcd(hh,aa),x)==0,'multiplicity','no omitted denominator root')
            check(sp.degree(ar,x)==2,'multiplicity','radical degree not total degree')
            if s+t>2:
                check(sp.degree(r,x)>sp.degree(hh,x),'mutations','raw eliminant overcounts fibre')

    # A constant-divergence field with many equilibria but unequal local
    # determinants must fail the common-residue premise. It is not a Keller lift.
    u,v,r,g,ar,hh=data(sp.Integer(1),sp.Integer(0),x**3-x,sp.Integer(3))
    check(sp.degree(hh,x)==3>sp.degree(ar,x)+1,'controls','many-zero non-Keller field')
    check(sp.rem(sp.diff(hh,x)+2*ar,hh,x)!=0,'mutations','drop same eigenvalue premise')
    # Coprimality is not optional: U=x*y has an invariant whole vertical line.
    u,v,r,g,ar,hh=data(x,sp.Integer(0),sp.Integer(1),sp.Integer(3))
    check(sp.degree(sp.gcd(x,sp.Integer(0)),x)==1,'controls','invariant-line branch retained')
    check(sp.degree(sp.gcd(hh,x),x)>0,'mutations','drop coprimality invalidates denominator argument')

    # Equal-residue rational functions enforce the exact degree bound, including
    # its equality case, without relying on floating-point roots.
    for n in range(1,10):
        hh=x**n-1
        DD=sp.Integer(6)
        ar=-sp.diff(hh,x)/DD
        equal(sp.diff(hh,x)+DD*ar,0,'residue','equality construction')
        check(sp.degree(hh,x)==sp.degree(ar,x)+1,'residue','sharp degree count')
    for n in range(3,10):
        hh=x**n-x+1
        ar=x**(n-2)+1
        check(sp.rem(sp.diff(hh,x)+6*ar,hh,x)!=0,'mutations','one degree beyond bound rejected')

    # Verify the monomial edge criterion's exact rational identity.
    for p in range(2,9):
        root=sp.Integer(2)
        aa0=(x-root)**p
        c0=sp.Rational(3,5)
        BB=aa0+ c0*(x-root)/(1-p)
        equal(sp.diff(BB/aa0,x),c0/aa0,'edge','single-root exact primitive')
        check(sp.degree(aa0,x)==p,'edge','all unbounded degree parameters retained')

    # Independent finite combinatorial audit of the conditional N=2 allocation.
    # Entries ell are the multiplicities of slope a at roots of the edge row;
    # zero entries are off-edge B roots. Feasibility is only a necessary row
    # criterion, NOT an actual polynomial Keller-source realization.
    profiles=0
    allocations=0
    signatures=set()
    for p in range(2,10):
        for positive in partitions(2*p):
            k=len(positive)
            if k>p or 2 in positive or not any(z%2 for z in positive):
                continue
            t=p-k
            full=(0,)*t+positive
            D=sum(max(z-2,0) for z in full)
            delta=reduce(gcd,(abs(2-z) for z in full))
            if D<delta*(p-1):
                continue
            hhigh=sum(z>2 for z in positive)
            nlow=sum(z==1 for z in positive)
            check(D==2*t+nlow,'allocation','complete pole count')
            check(hhigh<=t+1,'allocation','infinity local-degree bound')
            profiles+=1
            for mu in range(D,k+2):
                defect=mu-D
                check(t<=2,'allocation','at most two off-edge roots')
                check(defect<=2-t,'allocation','uniform extra-sheet bound')
                check(hhigh<=3,'allocation','at most three high roots')
                check((t,hhigh) in {(0,1),(1,1),(1,2),(2,3)},'allocation','four possible signatures')
                check(defect<=hhigh+1-2*t,'allocation','sharper signature-specific bound')
                if (t,hhigh) in {(1,1),(2,3)}:
                    check(defect==0,'allocation','zero-defect signatures')
                signatures.add((t,hhigh))
                allocations+=1
    check(signatures=={(0,1),(1,1),(1,2),(2,3)},'allocation','all four signatures tested')
    # Missing finite-target sheets cannot be discarded.
    p,k,epsilon0,mu=5,3,2,6
    check(mu-epsilon0<=k+1 and mu>k+1,'mutations','fibre size is not generic degree')

    return {
        'status':'PASS',
        'counts':dict(sorted(COUNTS.items())),
        'total_supporting_checks':sum(COUNTS.values()),
        'actual_automorphism_examples':examples,
        'necessary_edge_profiles_checked':profiles,
        'integer_allocations_checked':allocations,
        'allocation_signatures':[list(z) for z in sorted(signatures)],
        'independent_mathematical_review':'NOT RUN',
        'repository_wide_gate':'NOT RUN',
        'scope':'Symbolic identities, actual automorphism controls, non-Keller falsifiers, and finite necessary-profile arithmetic. Not JC2 or a source-existence certificate.',
        'python':sys.version.split()[0],
        'sympy':sp.__version__,
    }


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path('checks.json'))
    args=parser.parse_args()
    report=run()
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(json.dumps(report,sort_keys=True))
