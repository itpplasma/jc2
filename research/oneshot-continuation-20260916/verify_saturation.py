#!/usr/bin/env python3
"""Exact checks of the saturation formulas; general proofs are in the packet."""
from __future__ import annotations
import json
from pathlib import Path
import sympy as S

x,y,zeta=S.symbols('x y zeta')
q,r,t=S.symbols('q r t')
def J(f,g):
    return S.expand(S.diff(f,x)*S.diff(g,y)-S.diff(f,y)*S.diff(g,x))
def bracket(f,g,n):
    return S.expand((2*r*t-1)*(S.diff(f,q)*S.diff(g,r)-S.diff(f,r)*S.diff(g,q))
        -t**2*(S.diff(f,q)*S.diff(g,t)-S.diff(f,t)*S.diff(g,q))
        -n*q**(n-1)*(S.diff(f,r)*S.diff(g,t)-S.diff(f,t)*S.diff(g,r)))
counts={'parameter_values':0,'literal_identities':0,'collision_remainders':0,
        'casimir_identities':0,'euler_identities':0}
for n in range(2,9):
    counts['parameter_values']+=1
    s=1+x*y**n
    qp=y*s
    wp=1-s**n
    rp=S.expand(sum(S.binomial(n,j)*x**j*y**(n*(j-1)) for j in range(1,n+1)))
    tp=-y**n
    identities=[qp**n*rp-wp*(wp-1),qp**n-rp*tp**2+tp,
        wp-rp*tp,J(qp,wp)-n*qp**n,J(qp,rp)-n*(2*wp-1),
        J(wp,rp)-n**2*qp**(n-1)*rp,
        J(qp,tp)+n*tp**2,J(tp,rp)-n**2*qp**(n-1)]
    for f in identities:
        assert S.expand(f)==0
        counts['literal_identities']+=1
    for f in (qp,rp+1,tp+1):
        p=S.Poly(f.subs({x:-1,y:zeta}),zeta,domain=S.QQ)
        assert S.rem(p,S.Poly(zeta**n-1,zeta,domain=S.QQ)).is_zero
        counts['collision_remainders']+=1
    relation=q**n-r*t*t+t
    for f in (q,r,t):
        assert bracket(f,relation,n)==0
        counts['casimir_identities']+=1
    GB=S.groebner([relation],q,r,t,domain=S.QQ)
    w=r*t
    for a in range(3):
        for b in range(1,4):
            f=q**a*t**b
            weight=a+n*b
            # d(f alpha)/omega, with alpha=n(2w-1)r dq
            # +q(2w-1)dr-4qr dw. All coordinates are polynomial in C_n.
            rhs=bracket(n*f*(2*w-1)*r,q,n)+bracket(f*q*(2*w-1),r,n)-bracket(4*f*q*r,w,n)
            assert GB.reduce(S.expand(rhs-(weight+1-n)*f))[1]==0
            counts['euler_identities']+=1
report={'field':'Q','all_exact_checks_passed':True,**counts,
        'scope':'Sanity checks only; arbitrary-n and all-rational-output statements use the written proof.'}
print(json.dumps(report,indent=2))
Path(__file__).with_name('saturation_verification.json').write_text(json.dumps(report,indent=2)+'\n')
