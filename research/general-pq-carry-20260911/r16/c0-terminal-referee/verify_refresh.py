#!/usr/bin/env python3
"""Exact S4 review calibrations. No universal theorem is inferred from a range."""
from pathlib import Path
import hashlib
import json
import sympy as s
x,y,u,q,w,Z=s.symbols('x y u q w Z')
T=w*(w-1)
counts={}
def check(ok, group):
    if not ok:
        raise AssertionError(group)
    counts[group]=counts.get(group,0)+1
def eq(expr, group):
    check(s.cancel(s.expand(expr))==0,group)
def jac(f,g,a,b):
    return s.diff(f,a)*s.diff(g,b)-s.diff(f,b)*s.diff(g,a)
# U4: two surviving exact algebraic certificates, not bracket-one solutions.
for R,A in ((T**3,-2*T*(2*w-1)),(w**3*(w-1),2*T)):
    eq(2*R*s.diff(A,w)-s.diff(R,w)*A-2*R,'u4_ramified_certificate')
    F=q**-4*R**2;G=q**-6*R**3
    eq(q*q*jac(F,G,q,w),'u4_bottom_bracket_zero')
    check(s.rem(R**2,T**2,w)==0,'u4_bottom_regular')
    check(s.rem(R**3,T**3,w)==0,'u4_bottom_regular')
# The identity-plane divisorial chart has a DIFFERENT Poisson factor.
H=1+w/q**6
X=q*q*H;Y=q**3*H**2
J=jac(X,Y,q,w)
eq(X**2/Y-q,'u4_birational_chart')
eq(X**9/Y**4-X**12/Y**6-w,'u4_birational_chart')
eq(J-q**-2*H**2,'u4_actual_jacobian')
eq(q*q*J-H**2,'u4_wrong_bracket_control')
check(s.rem(w,T**2,w)!=0,'u4_failed_surface_membership')
# U3 TR: an independent derivative-gcd test for absence of simple roots.
exceptional=0
for D in range(2,13):
    for E in range(1,D):
        for A,B,C in ((1,2,1),(1,-2,1),(1,1,1),(1,3,2),(2,4,2),(1,2,-1)):
            f=s.Poly(A*Z**D+B*Z**E+C,Z,domain=s.QQ)
            g=s.gcd(f,f.diff())
            radical=f.exquo(g)
            no_simple=g.rem(radical).is_zero
            check(no_simple==(D==2*E and B*B==4*A*C),'u3_trinomial_gcd')
            exceptional+=int(no_simple)
# D1/G1: exact primitive gluing, native torsion, and derivative-pole growth.
for e in range(1,6):
    W=1+x**e*y;P=x*W;q0=x**(-e)/s.Integer(e);H=W**e/s.Integer(e)
    eq(jac(P,H,x,y)-P**e,'d1_g1_native_torsion')
    correction=q0-1/(s.Integer(e)*P**e)
    other=y/s.Integer(e)*sum(W**(j-e) for j in range(e))
    eq(correction-other,'g1_cover_gluing')
    for m in range(e+3):
        candidate=s.cancel(P**m*q0)
        check(candidate.is_polynomial(x,y)==(m>=e),'d1_g1_affine_pole')
    if e>=2:
        f=W
        for r in range(1,5):
            f=jac(P,f,x,y)
            coeff=s.prod(1-j*e for j in range(r))
            eq(f-P*coeff*x**(r*e-1),'d1_derivative_iterates')
# P3: check the exact model, never relabel it a polynomial-plane pair.
P=u+w**3-3*w;Q=u*w+s.Rational(3,4)*w**4-s.Rational(3,2)*w*w
eq(jac(P,Q,u,w)-u,'p3_chart_jacobian')
d=-27*P**4-216*P*P*Q+54*P*P+64*Q**3-288*Q*Q+324*Q
K=27*u*u+44*u*w**3-108*u*w+18*w**6-90*w**4+126*w*w-54
eq(d+u*u*K,'p3_reduced_curve_identity')
eq(-K.subs(u,0)+18*(w-1)**2*(w+1)**2*(w*w-3),'p3_attachment_coefficient')
for F,order in ((P,6),(Q,8)):
    native=s.cancel(F.subs({u:x,w:(x*y-1)/x**2},simultaneous=True))
    num,den=s.fraction(native)
    check(s.degree(den,x)==order and num.subs(x,0)!=0,'p3_native_poles')
result={'status':'PASS','terminal_verdict':'OPEN','counts':counts,
        'total_checks':sum(counts.values()),'trinomial_exceptions':exceptional,
        'sympy':s.__version__,
        'verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope':'Exact S4 calibration only; written proofs and explicit scope guards remain necessary.'}
print(json.dumps(result,indent=2))
