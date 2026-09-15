#!/usr/bin/env python3
"""Definition-based oracles for the contact normalization theorem.
Predictions fixed before execution:
N1. The primitive cyclic lift is polynomial, has Jacobian A*C*v**(e-1),
    and is invariant under the complete mu_A action, including g>1.
N2. Its weighted CI length is mn*D*E**2/(b*g); division by A=E/g
    gives contact degree N=mn*D*E/b. These are proof regressions only.
N3. The (2,3,E=2,W=1) normalization is the quadric cone r**2=s*t,
    and a quartic elimination has discriminant supported on Y**2-X**3.
N4. For unit normals the identity Keller pair has a genuine degree-six
    algebraic contact inverse. A radial primitive polynomial discriminant
    additionally has Y=0, an EXTRA factor not a normalization branch.
No Groebner basis, numeric roots, external files, or universal extrapolation.
"""
from __future__ import annotations
from math import gcd
from time import monotonic
import sympy as S
import check_r8_h9_contact_discriminant_gpt_6_astra_pro as D

u,v,X,Y,r,s,t=S.symbols('u v X Y r s t')
COUNT=0; START=monotonic()


def check(ok,label):
    global COUNT
    if not bool(ok): raise AssertionError('FAIL '+label)
    COUNT+=1
    if monotonic()-START>50: raise RuntimeError('50-second budget exceeded')


def eq(a,b,label):
    check(S.cancel(S.expand(a-b))==0,label)


def hilbert_ci(w1,w2,d1,d2):
    top=d1+d2-w1-w2
    cap=d1+d2+w1+w2
    base=[sum((k-w1*i)%w2==0 for i in range(k//w1+1)) for k in range(cap+1)]
    def at(k): return base[k] if k>=0 else 0
    hs=[at(k)-at(k-d1)-at(k-d2)+at(k-d1-d2) for k in range(cap+1)]
    check(all(h>=0 for h in hs),'CI fingerprint nonnegative')
    check(all(h==0 for h in hs[top+1:]),'CI exact terminal weight')
    return sum(hs)


def cyclic_checks():
    for index,c in enumerate(D.fixtures()):
        H,K,C=D.monic(c); g=gcd(c.E,c.W); A=c.E//g; B=c.W//g
        U=u/v**B; V=v**A
        HH=S.expand(H.subs({D.z:U,D.T:V},simultaneous=True))
        KK=S.expand(K.subs({D.z:U,D.T:V},simultaneous=True))
        hp=S.Poly(HH,u,v); kp=S.Poly(KK,u,v)
        Z=(c.p+1)*c.E-c.W; e=Z//g
        eq(D.jac(HH,KK,u,v),A*C*v**(e-1),'Cyclic lift full Jacobian')
        eq(HH.subs(v,0),u**(c.m*c.E),'Lift on branch divisor: H')
        eq(KK.subs(v,0),u**(c.n*c.E),'Lift on branch divisor: K')
        for poly,degree in [(hp,c.m*c.D*c.E),(kp,c.n*c.D*c.E)]:
            check(all((B*i+j)%A==0 for (i,j),co in poly.terms()),'Full cyclic invariance')
            check(all(c.D*i+c.b*g*j==degree for (i,j),co in poly.terms()),
                  'Positive grading from original definitions')
        length=hilbert_ci(c.D,c.b*g,c.m*c.D*c.E,c.n*c.D*c.E)
        check(length*c.b*g==c.m*c.n*c.D*c.E**2,'CI length exact')
        check(length%A==0 and length//A==c.D*c.m*c.n*c.E//c.b,'Contact extension degree')
        # The complete semigroup dictionary includes axes and boundary.
        inv={(i,j) for i in range(13) for j in range(31) if (B*i+j)%A==0}
        source={(i,(B*i+j)//A) for i,j in inv}
        check(all(c.E*ell>=c.W*i for i,ell in source),'Invariant-to-source cone')
        check({(i,A*ell-B*i) for i,ell in source}==inv,'Cone dictionary is bijective')
        print(f'PASS normalization {index}: cyclic index={A}, degree={length//A}, e={e}, g={g}')


def explicit_normalizations():
    c=D.left(); H,K,C=D.monic(c)
    # All expressions are substituted into the original contact, not a stored resultant.
    HH=S.expand(H.subs({D.z:u/v,D.T:v**2},simultaneous=True))
    KK=S.expand(K.subs({D.z:u/v,D.T:v**2},simultaneous=True))
    h=s**2+r; k=s**3+S.Rational(3,2)*s*r+S.Rational(3,8)*t
    eq(HH,h.subs({s:u**2,r:u*v,t:v**2},simultaneous=True),'Quadric normalization H')
    eq(KK,k.subs({s:u**2,r:u*v,t:v**2},simultaneous=True),'Quadric normalization K')
    rsol=X-s**2
    tsol=S.solve(k.subs(r,rsol)-Y,t)[0]
    quartic=S.expand(-3*(rsol**2-s*tsol))
    eq(quartic,s**4-6*X*s**2+8*Y*s-3*X**2,'Quartic derived by cone elimination')
    disc=S.factor(S.discriminant(quartic,s))
    check(S.cancel(disc/(Y**2-X**3)**2).is_nonzero,'Quartic cusp discriminant nonzero')
    check(not (S.cancel(disc/(Y**2-X**3)**2)).free_symbols,'No other quartic branch factor')
    eq(quartic.subs({X:h,Y:k}),-3*(r**2-s*t),'Quartic relation exactly the cone relation')
    # Unit-normal normalization is k[u,v].
    c=D.unit(); HH,KK,_=D.monic(c)
    H0=S.expand(HH.subs({D.z:u/v**(c.a+1),D.T:v},simultaneous=True))
    K0=S.expand(KK.subs({D.z:u/v**(c.a+1),D.T:v},simultaneous=True))
    eq(H0,u**2+v**2,'Unit contact normalized H')
    eq(K0,u**3+S.Rational(3,2)*u*v**2,'Unit contact normalized K')
    cubic=u**3-3*X*u+2*Y
    eq(cubic.subs({X:H0,Y:K0}),0,'Identity-pair inverse cubic')
    eq(S.rem((u**2+v**2-X),v**2-(X-u**2),v),0,'Identity-pair inverse H')
    eq(S.rem(S.rem((u**3+S.Rational(3,2)*u*v**2-Y),v**2-(X-u**2),v),cubic,u),
       0,'Identity-pair inverse K')
    eq(S.discriminant(cubic,u),108*(X**3-Y**2),'Cubic discriminant from definition')
    radial=S.resultant(cubic,v**2-(X-u**2),u)
    radial=S.Poly(radial,v).monic().as_expr()
    eq(radial,v**6+3*X*v**4+4*(Y**2-X**3),'Radial equation from resultant')
    disc_rad=S.factor(S.discriminant(radial,v))
    ratio=S.cancel(disc_rad/(Y**4*(Y**2-X**3)**3))
    check(not ratio.free_symbols and ratio!=0,'Raw radial discriminant has an extraneous Y factor')
    # An ordinary point over Y=0 is etale: this explicitly prevents treating
    # the primitive-polynomial discriminant as the normalization branch locus.
    eq(D.jac(H0,K0,u,v).subs({u:0,v:1}),-3,'Y=0 primitive collision is not ramification')
    print('PASS exact cone, cubic/quadratic inverse, and primitive-discriminant control')


def run():
    cyclic_checks(); explicit_normalizations()
    check(monotonic()-START<50,'Runtime bound')
    print(f'PASS NORMALIZATION: {COUNT} exact audits; {monotonic()-START:.3f} s')
    print('SCOPE: contact normalization and algebraic-inverse controls; no universal H9 claim.')


if __name__=='__main__': run()
