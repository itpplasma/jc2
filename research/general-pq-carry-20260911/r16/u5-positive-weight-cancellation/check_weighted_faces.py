#!/usr/bin/env python3
"""Exact regressions for preregistered note 09; no universal proof claim."""
import hashlib
import json
import platform
from pathlib import Path
import sympy as S

x,y,q,w=S.symbols('x y q w')
counts={}

def check(label,condition):
    if not bool(condition):
        raise AssertionError(label)
    counts[label]=counts.get(label,0)+1

def zero(f):
    return S.cancel(S.expand(f))==0

def jac(f,g,X=x,Y=y):
    return S.diff(f,X)*S.diff(g,Y)-S.diff(f,Y)*S.diff(g,X)

def deg(f):
    return int(S.Poly(f,x,y).total_degree())

for a in range(1,5):
    for b in range(1,5):
        check('toric_jacobian',zero(jac(q**(-a),w*q**(-b),q,w)+a*q**(-a-b-1)))
for b in range(2,6):
    for u in range(5):
        for n in range(1,5):
            if u==n:
                continue
            D=u+b*n
            h=(w-2)**n
            A=S.Rational(D,u-n)*(w-2)
            check('weighted_certificate',zero(D*h*S.diff(A,w)-(1+b)*S.diff(h,w)*A-D*h))
a0,a1=S.symbols('a0 a1')
A=a0+a1*w
for a,b,D,h in [(2,3,6,1+w**2),(2,5,10,1+w**2),(3,4,12,1+w**3),
                 (1,3,8,(w-2)**2),(1,2,9,w**3)]:
    eq=S.Poly(D*h*S.diff(A,w)-(a+b)*S.diff(h,w)*A-D*h,w)
    check('excluded_face_certificate',S.linsolve(eq.all_coeffs(),(a0,a1))==S.EmptySet)
controls=[]
for b,n,m,c in [(2,2,2,1),(2,3,2,-1),(3,2,2,2),(3,3,2,1),(4,2,2,-1),(4,3,2,2)]:
    R=y-c*x**b
    P=S.expand(x+R**n)
    Q=S.expand(R+P**m)
    check('source_control_Keller',zero(jac(P,Q)-1))
    afterP=S.expand(P.subs(y,y+c*x**b))
    afterQ=S.expand(Q.subs(y,y+c*x**b))
    check('source_shear_preserves_J',zero(jac(afterP,afterQ)-1))
    check('source_degrees_decrease',deg(afterP)<deg(P) and deg(afterQ)<deg(Q))
    check('source_inverse_P',zero(afterP.subs(y,y-c*x**b)-P))
    check('source_inverse_Q',zero(afterQ.subs(y,y-c*x**b)-Q))
    controls.append({'b':b,'n':n,'m':m,'c':c,'before':[deg(P),deg(Q)],'after':[deg(afterP),deg(afterQ)]})
# Check the degree bound beyond coordinate-leading forms, without calling these Keller.
for b,u,n in [(2,1,3),(3,2,1),(4,3,2)]:
    R=y-2*x**b
    P=S.expand(x**u*R**n+x+y)
    after=S.expand(P.subs(y,y+2*x**b))
    check('nonKeller_support_degree_bound',deg(P)==u+b*n and deg(after)<deg(P))
report={'status':'PASS','terminal_verdict':'OPEN','python':platform.python_version(),'sympy':S.__version__,
        'scope':'Finite toric/certificate/source-shear regressions, not universal target existence.',
        'assertions_by_category':counts,'assertions_total':sum(counts.values()),'source_controls':controls,
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
path=Path(__file__).with_name('weighted-face-verification.json')
path.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
