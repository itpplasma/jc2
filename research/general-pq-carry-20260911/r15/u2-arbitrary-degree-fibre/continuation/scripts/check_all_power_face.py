#!/usr/bin/env python3
"""Prediction registered before execution: an all-power binomial face.

For m>j>=1 and a T-root of order ell, an unsaturated coefficient of
order h<j*ell gives x=t^(m*ell-h), z=alpha+t^(m-j)*Z. The initial face
is Z^h*(Z^(m*ell-h)-1) and is simple at Z=1. The source differential
order is m*(j*ell-h)+(m-j)-1, always nonnegative. The full native
substitution must agree independently, including arbitrary x,z rows.
This does not predict that a general multi-row face is simple.
"""
from __future__ import annotations
import hashlib,json,platform
from pathlib import Path
import sympy as s
x,y,z,t,Z,p=s.symbols('x y z t Z p')
counts={}
def zero(q,c):
    r=s.cancel(s.expand(q))
    if r!=0: raise AssertionError((c,r))
    counts[c]=counts.get(c,0)+1
def yes(b,c):
    if not b: raise AssertionError(c)
    counts[c]=counts.get(c,0)+1
for m in range(2,10):
    for j in range(1,m):
        for ell in range(1,5):
            for h in range(j*ell):
                e=m*ell-h; delta=m-j; n=m*ell*delta
                zero((m-j)*e+delta*h-n,'balanced_rows')
                zero(m*e-n-m*(j*ell-h),'parameter_gap')
                order=m*e+delta-n-1
                zero(order-(m*(j*ell-h)+delta-1),'differential_order')
                yes(order>=2,'strict_primitive_regular')
                # Derivative of the actual initial polynomial at root 1.
                leading=Z**h*(Z**e-1)
                zero(leading.subs(Z,1),'initial_root')
                zero(leading.diff(Z).subs(Z,1)-e,'initial_root_simple')
                if m<=4 and ell<=2 and h in {0,j*ell-1}:
                    T=z*(z-1)**ell; B=-z**j*(z-1)**h
                    R=x*x+x*z+z*z+1
                    f=T**m+x**(m-j)*B+x**m*(R-p)
                    g=s.cancel(f.subs({x:t**e,z:1+t**delta*Z},simultaneous=True)/t**n)
                    yes(g.is_polynomial(t,Z,p),'literal_blowup_polynomial')
                    zero(g.subs(t,0)-leading,'literal_initial_face')
                    P=y**m*(x*y-1)**(m*ell)-y**j*(x*y-1)**h+R.subs(z,x*y)
                    zero(x**m*(P-p)-f.subs(z,x*y),'native_original_identity')
                    zero(P.diff(y)-s.cancel(x**(1-m)*f.diff(z).subs(z,x*y)),'native_different')
# Every remaining saturated negative row is above the unsaturated binomial.
for m in range(2,9):
    for j in range(1,m):
        ell=2; h=j*ell-1; e=m*ell-h; delta=m-j; n=m*ell*delta
        for i in range(1,m):
            gap=(m-i)*e+delta*i*ell-n
            zero(gap-(m-i)*(j*ell-h),'other_saturated_row_gap')
            yes(gap>0,'other_saturated_rows_strict')
out={'status':'PASS','assertions':sum(counts.values()),'categories':counts,
     'python':platform.python_version(),'sympy':s.__version__,
     'scope':'finite exact regressions; the written all-index proof is separately reviewable',
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
base=Path(__file__).resolve().parent.parent
(base/'all-power-face-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
