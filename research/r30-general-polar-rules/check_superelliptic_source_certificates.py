#!/usr/bin/env python3
"""Exact checks for the arbitrary-rank source-family proof, not a JC2 claim."""
from __future__ import annotations
import hashlib
import json
import platform
import time
from pathlib import Path
import sympy as s
from superelliptic_source_certificates import Source,x,y,p,T


def main():
    start=time.monotonic()
    counts={"field_identities":0,"rational_times":0,"pole_coefficients":0,
            "dual_annihilation":0,"rational_ODEs":0,"invalid_sources":0,
            "prefix_shears":0}
    records=[]
    # The recurrence is checked independently as finite exact linear algebra.
    for r in range(2,6):
        for n in range(1,4):
            for b in range(1,10):
                src=Source(r,n,b,s.Rational(2),1+y)
                bound=b+1
                images=[s.Poly(src.L(T**j),T) for j in range(bound+1)]
                A=s.Matrix(bound+2,bound+1,lambda i,j:images[j].coeff_monomial(T**i))
                rhs=s.Matrix([s.Rational(1,r*n) if i==0 else 0 for i in range(bound+2)])
                assert (A.rank()==A.row_join(rhs).rank())==src.rationally_exact
                counts["rational_ODEs"]+=1
    # Full source identities with nonconstant prefixes and varying center values.
    for r,n,b,q in [(2,1,1,y),(2,1,3,2+3*y+y**2),(3,1,1,1+y),
                    (3,1,2,-2+2*y+y**3),(3,2,2,3+y+y**2),
                    (4,1,3,1-2*y+y**2),(5,1,2,y+y**4),
                    (2,2,1,1+2*y),(2,1,2,2-y),(3,1,3,1+y),
                    (3,8,8,1+y)]:
        src=Source(r,n,b,s.Rational(1),q)
        P,W,Z=src.P,src.W,src.native_T
        assert s.expand(P-W*(Z+r))==0
        assert s.cancel(src.jac(Z)-r*n*y**b*Z*(Z+r))==0
        assert s.cancel(src.jac(y)-r*y**(b+1)*(Z+1))==0
        assert s.expand(P.subs(y,0)-src.fiber_value)==0
        assert s.expand(s.diff(P,y).subs(y,0)-r*s.diff(q,y).subs(y,0))==0
        counts["field_identities"]+=5
        quotient,remainder=s.div(q,y**(b+1),y)
        Wnew=x*y**(b+1)+remainder
        assert s.expand(W.subs(x,x-quotient)-Wnew)==0
        assert s.diff(remainder,y).subs(y,0)==s.diff(q,y).subs(y,0)
        counts["prefix_shears"]+=1
        if src.rationally_exact:
            cert=src.rational_time()
            assert src.jac(cert["time"])==1
            assert s.cancel((cert["time"]*y**b).subs(y,0)+s.Rational(1,b*r))==0
            w_over_y=s.cancel((P-src.fiber_value)/y)
            leading=s.cancel(cert["time"]*y**b*w_over_y**b).subs(y,0)
            assert s.cancel(leading-cert["leading_fiber_pole"])==0
            assert leading!=0
            counts["rational_times"]+=1
            counts["pole_coefficients"]+=1
            records.append({"r":r,"n":n,"b":b,"q":str(q),
                            "annihilator":str(cert["annihilator"]),"leading_pole":str(leading)})
    # Dual checks use direct differentiation in ORIGINAL x,y, then exact cyclic trace.
    for src in [Source(2,1,2,1,1+y), Source(2,2,1,1,2+y), Source(3,1,3,1,1+2*y)]:
        assert src.dual(1)==1
        for i,j in [(0,0),(1,0),(0,1),(1,1),(2,0),(0,2),(2,1),(1,2)]:
            F=x**i*y**j
            G=src.jac(F)
            assert s.cancel(src.project(G)-src.r*src.n*src.L(src.project(F,-src.b)))==0
            assert src.dual(G)==0,(src,i,j)
            counts["dual_annihilation"]+=1
    for args in [(1,1,1,1,y),(2,0,1,1,y),(2,1,0,1,y),(2,1,1,0,y),(2,1,1,1,1+y**2)]:
        try:
            Source(*args)
        except ValueError:
            counts["invalid_sources"]+=1
        else:
            raise AssertionError("Invalid source was accepted")
    names=["superelliptic_source_certificates.py","check_superelliptic_source_certificates.py"]
    print(json.dumps({"status":"PASS_EXACT_CONTROLS","python":platform.python_version(),"sympy":s.__version__,
        "counts":counts,"torsion_sources":records,"seconds":round(time.monotonic()-start,3),
        "sha256":{name:hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest() for name in names},
        "scope":"Displayed superelliptic source family only; all-parameter AUTHOR proof pending review",
        "full_repository_gate":"NOT_RUN_PARTIAL_CONNECTOR_CHECKOUT","independent_review":"PENDING"},indent=2))

if __name__=="__main__":
    main()
