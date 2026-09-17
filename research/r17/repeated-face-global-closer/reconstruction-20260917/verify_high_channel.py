#!/usr/bin/env python3
"""Exact regressions for the preregistered E_(s-1) target-shear law."""
from __future__ import annotations
import hashlib
import json
import math
import platform
import time
from pathlib import Path
import sympy as S
from verify_reconstruction import approx_root, jac, jac_sparse, x, y


def blocks(q: S.Expr, d: S.Expr) -> list[S.Expr]:
    result=[]
    q=S.expand(q)
    while q != 0:
        quotient,remainder=S.div(q,d,y)
        result.append(S.expand(remainder))
        q=S.expand(quotient)
    return result


def main() -> None:
    start=time.monotonic()
    count=0
    cases=[]
    def check(ok: bool, label: str) -> None:
        nonlocal count
        if not bool(ok): raise AssertionError(label)
        count+=1
    def zero(value: S.Expr, label: str) -> None:
        check(S.expand(value)==0,label)
    for r,s,v in [(2,3,2),(2,5,3),(3,4,2),(3,7,2),(4,5,2)]:
        k=(s-1)//r
        check(r*k==s-1 and math.gcd(r,s)==1,'resonant coprime parameters')
        d=y**v+x*y**(v-1)+1
        rem=x*x*y**((r-1)*v-1)+1
        p=S.expand(d**r+rem)
        zero(approx_root(p,y,r)-d,'actual approximate root')
        q=S.expand(d**s+(x+y**(v-1))*d**(s-1)+x)
        e=blocks(q,d)
        zero(e[s-1]-(x+y**(v-1)),'literal highest lower block')
        for scalar in [S.Integer(0),S.Rational(2,3),S.Integer(-5)]:
            qnew=S.expand(q+scalar*p**k)
            enew=blocks(qnew,d)
            zero(enew[s-1]-e[s-1]-scalar,'exact gauge shift')
            zero(jac(p,qnew)-jac(p,q),'native Jacobian unchanged')
            zero(jac_sparse(p,scalar*p**k),'independent monomial shear oracle')
            check(S.degree(qnew,y)==s*v,'leading y degree preserved')
        check(S.degree(q-d**s,y)>(s-1)*v,'nonconstant top block fails requested gap')
        qconstant=S.expand(d**s+3*d**(s-1)+x)
        check(blocks(qconstant,d)[s-1]==3,'nonzero constant block retained')
        check(S.degree(qconstant-d**s,y)==(s-1)*v,'gap holds with nonzero block')
        if S.expand(p**k-d**(r*k)) == 0:
            check(True,'power discrepancy zero')
        else:
            check(S.degree(p**k-d**(r*k),y)<(r*k-1)*v,'strict power discrepancy bound')
        cases.append({'r':r,'s':s,'v':v,'k':k,'input':'monic polynomial control; not asserted Keller'})
    # Literal native rectangular support, including the axes.
    for u,v,r,s in [(3,7,2,3),(6,12,3,7),(4,9,4,5)]:
        k=(s-1)//r
        p=x**(r*u)*y**(r*v)+x+y
        correction=S.Poly(S.expand(p**k),x,y)
        check(all(i<=s*u and j<=s*v for (i,j),_ in correction.terms()),'RNS rectangle preserved')
        check(correction.degree(x)<s*u and correction.degree(y)<s*v,'northeast and both top caps not changed')
    result={'status':'EXACT-COMPUTATION','terminal_verdict':'OPEN','assertions':count,
      'scope':'exact target-shear and block regressions; no nondivisible Keller pair is asserted',
      'cases':cases,'python':platform.python_version(),'sympy':S.__version__,
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'dependency_sha256':hashlib.sha256(Path(__file__).with_name('verify_reconstruction.py').read_bytes()).hexdigest(),
      'seconds':round(time.monotonic()-start,6)}
    output=Path(__file__).with_name('results')/'high-channel.json'
    output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__': main()
