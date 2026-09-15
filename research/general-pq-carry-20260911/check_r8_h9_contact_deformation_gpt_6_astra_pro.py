#!/usr/bin/env python3
"""R8-5 exact deformation and formal-inverse audits.
Predictions recorded before execution:
P1. F=r^m+T+lambda*r, G=r^(m+1)+(m+1)/m*r*T+(m+1)/(2m)*lambda*r^2
    have J_rT=-(m+1)/m*T. Substituting r=z*T^W gives the complete contact source.
P2. The branch parametrization has m-1 distinct singular images for m>=3,
    with derivative-zero polynomial m*r^(m-1)+lambda. All lambda!=0 are retained.
P3. The near-identity inverse R=r+sum a_k*eta^k has pole order 2k-1 in a_k,
    with leading coefficient (-1)^k Catalan(k-1)*m^(k-1)*r^((m+1)k-m+1)/2^(2k-1).
P4. Negative angular shears give constant bottom rows but FAIL the ORIGINAL
    toric descent. These are controls, not actual marked Keller solutions.
No Groebner basis, numeric root selection, or finite-to-uniform promotion.
"""
from __future__ import annotations
from time import monotonic
import sympy as S

r,T,z,u,X,Y,lam,eta=S.symbols('r T z u X Y lam eta')
COUNT=0; START=monotonic()


def check(ok,label):
    global COUNT
    if not bool(ok): raise AssertionError('FAIL: '+label)
    COUNT+=1
    if monotonic()-START>50: raise RuntimeError('50-second budget exceeded')


def eq(a,b,label): check(S.cancel(S.expand(a-b))==0,label)


def jac(f,g,x=r,y=T): return S.diff(f,x)*S.diff(g,y)-S.diff(f,y)*S.diff(g,x)


def family(m,parameter=lam):
    c=S.Rational(m+1,m)
    return r**m+T+parameter*r, r**(m+1)+c*r*T+c*parameter*r*r/2


def mul(f,g,cap):
    out=[S.Integer(0)]*(cap+1)
    for i,fi in enumerate(f):
        for j,gj in enumerate(g[:cap+1-i]):
            out[i+j]+=fi*gj
    return [S.expand(a) for a in out]


def power(f,n,cap):
    out=[S.Integer(1)]+[S.Integer(0)]*cap
    for _ in range(n): out=mul(out,f,cap)
    return out


def inverse(m,cap):
    # Build the polynomial equation by eliminating T from the DEFINING H,K.
    H,K=family(m,0); F,G=family(m,eta)
    v=S.symbols('v')
    direct=S.expand(-m*(K.subs({r:v,T:F-v**m},simultaneous=True)-G))
    eq(direct,v**(m+1)-(m+1)*F*v+m*G,'Inverse equation from contact definitions')
    ff=[r**m+T,r]+[S.Integer(0)]*(cap-1)
    gg=[r**(m+1)+S.Rational(m+1,m)*r*T,S.Rational(m+1,2*m)*r*r]+[S.Integer(0)]*(cap-1)
    rr=[r]+[S.Integer(0)]*cap
    for k in range(1,cap+1):
        # Unknown rr[k] has coefficient -(m+1)*T at eta=0.
        residual=power(rr,m+1,cap)[k]-(m+1)*mul(ff,rr,cap)[k]+m*gg[k]
        rr[k]=S.cancel(residual/((m+1)*T))
        regular=S.cancel(rr[k]*T**(2*k-1))
        check(not S.denom(regular).free_symbols,'All inverse coefficients have the asserted pole cap')
        leading=S.expand(regular).subs(T,0)
        predicted=(-1)**k*S.catalan(k-1)*m**(k-1)*r**((m+1)*k-m+1)/2**(2*k-1)
        eq(leading,predicted,'Exact Catalan leading pole coefficient')
        check(leading!=0,'Pole order is exact, not merely bounded')
    vv=[S.expand(a-b) for a,b in zip(ff,power(rr,m,cap))]
    reconstructed_H=[a+b for a,b in zip(power(rr,m,cap),vv)]
    reconstructed_K=[a+S.Rational(m+1,m)*b for a,b in zip(power(rr,m+1,cap),mul(rr,vv,cap))]
    for k in range(cap+1):
        eq(reconstructed_H[k],ff[k],'Formal inverse H from substitution')
        eq(reconstructed_K[k],gg[k],'Formal inverse K from substitution')
    # Independent direct derivatives of the coefficient lists test volume preservation.
    J1=mul([S.diff(a,r) for a in rr],[S.diff(b,T) for b in vv],cap)
    J2=mul([S.diff(a,T) for a in rr],[S.diff(b,r) for b in vv],cap)
    weighted=mul([a-b for a,b in zip(J1,J2)],vv,cap)
    for k in range(cap):
        eq(weighted[k],T if k==0 else 0,'Formal source two-form identity')
    print(f'PASS formal inversion m={m}, coefficients through eta^{cap}')


def run():
    for m in (3,4,5,7):
        F,G=family(m); c=S.Rational(m+1,m)
        eq(jac(F,G),-c*T,'Complete normalized source')
        for W in (1,3):
            f=F.subs(r,z*T**W); g=G.subs(r,z*T**W)
            eq(jac(f,g,z,T),-c*T**(W+1),'Original contact source')
            aa=m*W-1; bb=m
            for obj,top,degree in ((f,f.subs(lam,0),m),(g,g.subs(lam,0),m+1)):
                terms=S.Poly(S.expand(obj),z,T).terms()
                form=sum(co*z**i*T**j for (i,j),co in terms if -aa*i+bb*j==degree)
                eq(form,top,'Actual weighted initial form unchanged')
                check(all(-aa*i+bb*j<=degree for (i,j),co in terms),'No untracked upper row')
        A=r**m+lam*r; B=r**(m+1)+c*lam*r*r/2
        crit=S.diff(A,r)
        eq(S.diff(B,r),c*r*crit,'Branch derivative from definitions')
        eq(S.rem(A-lam*S.Rational(m-1,m)*r,crit,r),0,'Distinct critical X-images')
        eq(S.rem(B-lam*S.Rational(m-1,2*m)*r*r,crit,r),0,'Critical Y-images')
        check(S.gcd(crit,S.diff(crit,r))==1,'All critical parameters simple over k(lambda)')
        wedge=S.diff(A,r,2)*S.diff(B,r,3)-S.diff(A,r,3)*S.diff(B,r,2)
        eq(S.rem(wedge-2*c*S.diff(A,r,2)**2,crit,r),0,'Cuspidal branch determinant')
        check(S.gcd(crit,S.diff(A,r,2))==1,'Nonzero second derivative at every critical parameter')
        origin_relation=r**(m-1)+S.Rational(m+1,2)*lam
        origin_T=S.Rational(m-1,2)*lam*r
        for value in (F,G):
            eq(S.rem(S.expand(value.subs(T,origin_T)),origin_relation,r),0,'Etale preimages of origin')
        check(S.gcd(origin_relation,r)==1,'Origin preimages stay on the cylinder')
        poly=r**(m+1)+S.Rational(m+1,2)*lam*r*r-(m+1)*X*r+m*Y
        eq(poly.subs({X:F,Y:G}),0,'Whole deformed normalization equation')
        if m in (3,4):
            disc=S.discriminant(poly,r)
            eq(disc.subs({X:A,Y:B}),0,'Branch equation via definition discriminant')
            for deriv in (S.diff(disc,X),S.diff(disc,Y)):
                eq(S.rem(S.expand(deriv.subs({X:A,Y:B})),crit,r),0,'Singular images on branch equation')
        print(f'PASS deformed contact m={m}: at least {m-1} distinct branch singularities')
    for m,W,q in ((3,1,2),(4,1,3),(3,2,4)):
        F,G=family(m); rr=u*T**W+T**(W-q)
        f=S.expand(F.subs(r,rr)); g=S.expand(G.subs(r,rr))
        eq(jac(f,g,u,T),-S.Rational(m+1,m)*T**(W+1),'Sheared full source')
        eq(f.coeff(T,-m*(q-W)),1,'Constant actual negative F endpoint')
        eq(g.coeff(T,-(m+1)*(q-W)),1,'Constant actual negative G endpoint')
        eq(f.subs(u,0).coeff(T,1),1,'Original toric descent fails visibly')
    inverse(3,6); inverse(4,5)
    check(monotonic()-START<50,'Runtime cap')
    print(f'PASS DEFORMATION: {COUNT} exact audits; {monotonic()-START:.3f} s')
    print('SCOPE: local deformation obstruction; not a counterexample to marked H9 or JC2.')


if __name__=='__main__': run()
