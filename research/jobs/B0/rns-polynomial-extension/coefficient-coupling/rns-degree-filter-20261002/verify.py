#!/usr/bin/env python3
"""Exact regression checks for the literal RNS Moskowicz adapter.

These finite controls do not prove the imported inverse theorem or the
unbounded source-adapter claim. No source existence is inferred from degrees.
"""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction
from math import gcd
import json
from pathlib import Path
import platform
import sympy as sp


def parameters(p: int, q: int, r: int, s: int, g: int) -> dict[str, object]:
    if min(p, q, g) <= 0 or not 1 < r < s:
        raise ValueError('Positive p,q,g and 1<r<s are required')
    if gcd(p, q) != 1 or gcd(r, s) != 1:
        raise ValueError('Both displayed exponent pairs must be coprime')
    n, u, m, v = r*g*q, r*g*p, s*g*q, s*g*p
    aa, cc = gcd(n,u), gcd(m,v)
    equal = Fraction(u,aa)==Fraction(v,cc) and Fraction(n,aa)==Fraction(m,cc)
    allowed = lambda z: z in (1,4) or bool(sp.isprime(z))
    return dict(A=aa, C=cc, common=gcd(aa,cc), equal=equal,
                t26=equal and (allowed(aa) or allowed(cc) or gcd(aa,cc) in (1,2)),
                t27=allowed(aa) or allowed(cc))


def main() -> None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', type=Path, default=Path('checks.json'))
    args=ap.parse_args()
    counts: Counter[str]=Counter()
    def check(condition: object, category: str, message: str) -> None:
        if not condition:
            raise AssertionError(message)
        counts[category]+=1

    for p,q in [(5,2),(7,3),(13,7),(2,1),(1,1)]:
        for r,s in [(2,3),(2,5),(3,4),(5,7)]:
            for g in [1,2,3,4,5,6]:
                row=parameters(p,q,r,s,g)
                check((row['A'],row['C'],row['common'])==(r*g,s*g,g),
                      'parameter_dictionary', str((p,q,r,s,g)))
                check(row['equal'], 'equal_ratio_branch', str(row))
                check(row['t26']==(g in (1,2)), 'gcd_filter_controls', str(row))
                ell=2
                while not sp.isprime(p+ell*q):
                    ell+=1
                    if ell>10000:
                        raise AssertionError('Bounded regression prime search failed')
                t=p+ell*q
                check(gcd(r*g*t,s*g*t)==g*t, 'shear_gcd', str(row))

    x,y=sp.symbols('x y')
    for m,n,ell in [(4,2,2),(6,4,3),(5,3,2)]:
        # Every monomial in the closed rectangle is present, including edges.
        f=sum((1+i+2*j)*x**i*y**j for i in range(m+1) for j in range(n+1))
        moved=sp.Poly(sp.expand(f.subs(y,y+x**ell)),x,y)
        check(moved.total_degree()==m+ell*n, 'polynomial_shear_degree', str((m,n,ell)))
        lc=sp.Poly(f,y).LC()
        check(sp.degree(lc,x)==m, 'closed_edge_degree', str(lc))
        check(sp.expand(f.subs(y,y+x**ell).subs(y,y-x**ell)-f)==0,
              'polynomial_shear_inverse', str((m,n,ell)))
        for i in range(m+1):
            for j in range(n+1):
                if (i,j)!=(m,n):
                    check(i+ell*j < m+ell*n, 'corner_dominance', str((i,j,m,n)))
    jac=lambda f,h: sp.expand(sp.diff(f,x)*sp.diff(h,y)-sp.diff(f,y)*sp.diff(h,x))
    P=x+y**2; Q=P**2+y
    ell=3
    Ps=sp.expand(P.subs(y,y+x**ell)); Qs=sp.expand(Q.subs(y,y+x**ell))
    check(jac(Ps,Qs)==1, 'actual_keller_control', 'Jacobian after source shear')
    back_y=sp.expand(Qs-Ps**2)
    back_x=sp.expand(Ps-back_y**2)
    check(back_x==x and sp.expand(back_y-back_x**ell)==y,
          'actual_keller_control', 'Explicit inverse transport')
    check(parameters(5,2,2,3,1)['t27'], 'second_theorem_control', '2:3 g=1')
    for g in [3,5,6]:
        check(not parameters(5,2,2,3,g)['t26'], 'rejected_overgeneralizations', f'g={g}')
    # Primitive Hamiltonian exponent N=1 is not the multiplicity gcd g=1.
    d,e,j=6,9,-5
    check(d+j==1 and gcd(d,e)==3, 'rejected_overgeneralizations', 'N versus g')
    for bad in [(4,2,2,3,1),(5,2,2,4,1),(0,1,2,3,1)]:
        try:
            parameters(*bad)
        except ValueError:
            counts['rejected_malformed_inputs']+=1
        else:
            raise AssertionError(f'Malformed primitive input accepted: {bad}')
    # A polynomial control violating the rectangle defeats corner-only extrapolation.
    f=x**4*y**2+x**30
    check(sp.Poly(f.subs(y,y+x**2),x,y).total_degree()!=4+2*2,
          'rejected_overgeneralizations', 'Missing support assumption')
    report=dict(status='PASS', categories=dict(sorted(counts.items())),
                total_checks=sum(counts.values()), python=platform.python_version(),
                sympy=sp.__version__,
                scope='Exact arithmetic, symbolic source maps and finite hostile controls; not a universal proof.',
                imported_theorems='Moskowicz 1810.08202v2 Theorem 2.6; source proof retains its imports.',
                fresh_independent_review='NOT RUN', repository_wide_gate='NOT RUN')
    args.output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    main()
