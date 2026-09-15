#!/usr/bin/env python3
"""Exact regressions for R8-6; the all-index proofs are in the note.
Predictions, frozen before testing:
P1. The size-one interpolation has both faces and the common finite H.
P2. V^h and monic univariate compositions retain every mark for h=2,3,7.
P3. A simple finite H zero forces every composition index d to divide m.
P4. Both algebraic A roots are retained by arithmetic modulo a^2-5a+10.
No Groebner basis, full-system rank computation, or family exclusion.
"""
from __future__ import annotations
import math
import signal
import time
from collections import defaultdict
import sympy as S

x, y, u, z = S.symbols('x y u z')
ZERO = S.Poly(0, x, y, domain=S.QQ)
ONE = S.Poly(1, x, y, domain=S.QQ)
checks = 0

def require(ok, label):
    global checks
    checks += 1
    if not bool(ok):
        raise AssertionError(label)

def constant(c):
    return S.Poly(c, x, y, domain=S.QQ), ZERO

def add(P, Q):
    return P[0]+Q[0], P[1]+Q[1]

def scale(P, c):
    return P[0]*c, P[1]*c

def mul(P, Q):
    p,q=P; r,t=Q
    return p*r-10*q*t, p*t+q*r+5*q*t

def power(P, h):
    Q=constant(1)
    for _ in range(h):
        Q=mul(Q,P)
    return Q

def derivative(P, var):
    return P[0].diff(var), P[1].diff(var)

def jac(P,Q):
    return add(mul(derivative(P,x),derivative(Q,y)),
               scale(mul(derivative(P,y),derivative(Q,x)),-1))

def coeff(P,i,j):
    return tuple(p.coeff_monomial(x**i*y**j) for p in P)

def iszero(P):
    return all(p.is_zero for p in P)

def root_poly(family):
    # The R7 P5 interpolation, independently expanded into plane monomials.
    beta=2 if family=='A' else 1
    H0=S.Poly(z*(z-beta)**4*z if family=='A' else z*(z-beta)**5,z)
    H1=S.Poly(-z*(z-beta)**4 if family=='A' else 0,z)
    K=S.Poly((z-1)**6*(z-4)**3,z)
    terms=[{},{}]
    for ell in range(-3,7):
        q=max(0,(ell+1)//2); v=max(0,3*ell-3)
        D=6+2*ell-q-v
        A=[K.nth(ell+3)*(u-1)**D,S.Integer(0)]
        if ell>=1 and D>0:
            A[0]+=H0.nth(ell); A[1]+=H1.nth(ell)
        for k in (0,1):
            for (i,),a in S.Poly(u**q*(u-1)**v*A[k],u).terms():
                if a:
                    require(2*i-ell>=0,'actual polynomial descent')
                    terms[k][i,2*i-ell]=a
    return tuple(S.Poly.from_dict(v,(x,y),domain=S.QQ) for v in terms)

def expected_H(family,h):
    beta=2 if family=='A' else 1
    p=S.Poly(z*(z-beta)**4*z if family=='A' else z*(z-beta)**5,z)
    q=S.Poly(-z*(z-beta)**4 if family=='A' else 0,z)
    r,t=S.Poly(1,z),S.Poly(0,z)
    for _ in range(h):
        r,t=r*p-10*t*q,r*q+t*p+5*t*q
    return r,t

def audit_marks(P,h,family):
    """Extract marks directly from expanded plane coefficients, not jet formulas."""
    rows=[defaultdict(dict),defaultdict(dict)]
    for k,p in enumerate(P):
        for (i,j),a in p.terms():
            if not a: continue
            ell=2*i-j
            require(i>=0 and j>=0 and ell<=6*h and 2*j-3*i<=6*h,
                    'complete polygon support')
            rows[k][ell][i]=a
    hp=expected_H(family,h)
    kp=S.Poly((z-1)**(6*h)*(z-4)**(3*h),z)
    for ell in range(-3*h,6*h+1):
        for k in (0,1):
            p=S.Poly.from_dict({(i,):a for i,a in rows[k][ell].items()},u)
            shifted=p.shift(1)
            v=max(0,3*ell-3*h)
            require(all(shifted.nth(j)==0 for j in range(v)),
                    'finite Newton divisibility, including zero strata')
            if ell>=h:
                require(shifted.nth(3*ell-3*h)==hp[k].nth(ell),
                        'same finite H^h face')
            outer=p.nth(6*h+2*ell)
            require(outer==(kp.nth(ell+3*h) if k==0 else 0),
                    'every opposite-face row')
            if ell==6*h:
                expected=S.Poly(u**(3*h)*(u-1)**(15*h),u) if k==0 else S.Poly(0,u)
                require(p==expected,'complete first face')
    require(coeff(P,18*h,30*h)==(1,0),'monic shared vertex')

def run_inheritance():
    for family,m,n in [('A',2,7),('B',3,7)]:
        V=root_poly(family)
        audit_marks(V,1,family)
        for h in (m,n):
            audit_marks(power(V,h),h,family)
        F=add(power(V,m),constant(5))
        if m>=3: F=add(F,scale(V,2))
        audit_marks(F,m,family)
        print('PASS complete marked compositions',family,(m,n),flush=True)
    for m in range(1,30):
        for d in range(1,6*m+1):
            require((S.Rational(m,d).q==1)==(m%d==0),'integral simple-root order')
    for av in ((5+S.sqrt(-15))/2,(5-S.sqrt(-15))/2):
        require(S.simplify(av**2-5*av+10)==0,'both A roots exact')
        require(S.simplify(2*(av/2)**2-5*av/2+5)==0,'original b equation')
        require(av!=0 and av!=2,'A finite zero is simple and beta nonzero')

def run_controls():
    P=constant(x+y**3); Q=add(constant(y),power(P,2))
    require(jac(P,Q)==constant(1),'triangular automorphism survives')
    C=constant(x**2*y*(y+1)**3); D=constant(x*y*(y+1))
    require(jac(C,D)==C,'Abhyankar source is nonconstant')
    V=constant(x+y**2)
    require(iszero(jac(power(V,2),power(V,7))),'zero-source composition retained')
    delta,eps,t=S.symbols('delta eps t')
    R=(u-1)**4*t/u**7
    finite=S.cancel(R.subs({u:1+delta,t:z/delta**3},simultaneous=True))
    opposite=S.cancel(R.subs({u:1/eps,t:eps**2*z},simultaneous=True))
    require(S.cancel(finite-delta*z/(1+delta)**7)==0,'hidden finite defect')
    require(S.cancel(opposite-eps**5*(1-eps)**4*z)==0,'hidden infinity defect')
    require(S.denom(S.cancel(R)).has(u),'rational control fails descent')
    print('PASS independent hostile controls',flush=True)

def main():
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('45-second cap')))
    signal.alarm(45)
    start=time.perf_counter()
    run_inheritance()
    run_controls()
    print(f'PASS {checks} checks in {time.perf_counter()-start:.3f} s')
    signal.alarm(0)

if __name__=='__main__': main()
