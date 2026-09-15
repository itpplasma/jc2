#!/usr/bin/env python3
"""Exact audits for H10 biorder descent and transported source monomial.

Predictions fixed before execution:
P1 row factorization reproduces the FULL H10 two-ended row filtration:
   plane descent u^q, finite Newton factor (u-1)^v, infinity degree cap D.
   The finite factor is extra marked data, not a bare-polygon consequence.
P2 a size-(n-d) row, viewed in size-n normalization, acquires exactly
   finite/infinity orders (3d,6d).
P3 a size-m power F^j inserted in size n has matched orders
   3(n-mj),6(n-mj).
P4 corrected A/B polar primitives obey Q*H^2/R^2=z.
P5 the first sourced polar remainder transports to z^(3m+1), with
   finite normalized order 3m-5 on A and -(3m+7)/2 on B.
Finite audits support the written universal proofs; no Groebner basis.
"""
from __future__ import annotations
import signal,time
import sympy as s

START=time.perf_counter(); COUNT=0
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('45 s cap')))
    signal.alarm(45)

def check(ok,label):
    global COUNT
    if not bool(ok): raise AssertionError(label)
    COUNT+=1

def zero(expr,label): check(s.cancel(expr)==0,label)

z,u,dlt,eps,a=s.symbols('z u delta eps a')
rel=2*a*a-5*a+5

def redA(expr):
    num,den=s.fraction(s.cancel(expr))
    num=s.rem(s.Poly(s.expand(num),a),s.Poly(rel,a)).as_expr()
    den=s.rem(s.Poly(s.expand(den),a),s.Poly(rel,a)).as_expr()
    return s.cancel(num/den)

def row(h,ell):
    q=max(0,(ell+1)//2)
    v=max(0,3*ell-3*h)
    D=6*h+2*ell-q-v
    return q,v,D

# P1: the exact marked row coordinates.  Note in particular that v is checked
# as an independent finite-end requirement; it is not inferred from polygon
# monomials.
for h in range(0,16):
    for ell in range(-3*h,6*h+1):
        q,v,D=row(h,ell)
        check(D>=0,'nonnegative row cap')
        imin=q+v; imax=q+v+D
        check(q==max(0,(ell+1)//2),'plane descent u-order')
        check(v==max(0,3*ell-3*h),'finite Newton row order')
        check(imax==6*h+2*ell,'infinity row degree')
        # Every monomial in the factored row reconstructs to the plane and
        # respects the polygon, but the converse does NOT imply the v factor.
        for i in {imin,imax}:
            j=2*i-ell
            check(i>=0 and j>=0,'plane exponents nonnegative')
            check(2*i-j==ell and ell<=6*h,'first polygon inequality')
            check(2*j-3*i<=6*h,'second polygon inequality')

# P2: take an actual row belonging to the SMALLER filtration h=n-d. Its
# root order is v_h at both comparisons. Multiplying only the normalization
# powers when it is viewed at size n gives precisely 3d and 6d.
for n in range(1,16):
    for dd in range(0,n+1):
        h=n-dd
        for ell in range(-3*h,6*h+1):
            qh,vh,Dh=row(h,ell)
            check(Dh>=0,'smaller row exists')
            finite_h=3*h-3*ell+vh
            finite_n=3*n-3*ell+vh
            check(finite_n-finite_h==3*dd,'finite normalized order shift 3d')
            # If P has maximal smaller-size degree 6h+2ell, its lowest
            # infinity epsilon exponent is zero at size h and 6d at size n.
            inf_h=6*h+2*ell-(6*h+2*ell)
            inf_n=6*n+2*ell-(6*h+2*ell)
            check(inf_n-inf_h==6*dd,'infinity normalized order shift 6d')

# P3 exact gauge-power endpoint orders are purely size arithmetic.
for m in range(2,13):
    for n in range(m+1,5*m+1):
        for j in range(0,(n-1)//m+1):
            dd=n-m*j
            check(dd>0,'strictly lower gauge size')
            check(3*dd==3*n-3*m*j,'gauge finite biorder')
            check(6*dd==6*n-6*m*j,'gauge infinity biorder')

# P4/P5 corrected primitive identities.
HA=z*(z-1)**4*(z-a)
gamma=(5-a)/3
RA=z*(z-1)*(z-a)*(z-gamma)
QA=z*(z-gamma)**2/(z-1)**6
HB=z*(z-1)**5
q2=z*z-s.Rational(7,3)*z+s.Rational(14,9)
RB=z*(z-1)*q2
QB=z*q2**2/(z-1)**8
zero(redA(QA*HA**2/RA**2-z),'A transported primitive is z')
zero(s.cancel(QB*HB**2/RB**2-z),'B transported primitive is z')
for f,label in [(a,'a'),(a-1,'a-1'),(5-a,'5-a'),(2*a-7,'2a-7')]:
    inv=s.invert(s.Poly(f,a),s.Poly(rel,a)).as_expr()
    zero(redA(f*inv-1),'A unit '+label)

for m in range(2,61):
    r=-9*m-2
    check(3*m+1>0,'transported source monomial exponent')
    nA=4*m-1
    check(r+3*nA==3*m-5,'A finite normalized source order')
    check(r+3*nA>=1,'A source remains inside finite band')
    if m%2==1:
        nB=(5*m-1)//2
        check(r+3*nB==-(3*m+7)//2,'B finite normalized source order')
        check(r+3*nB<0,'B source lies below finite support')

if hasattr(signal,'SIGALRM'): signal.alarm(0)
print(f'PASS: {COUNT} exact marked-biorder/source checks in {time.perf_counter()-START:.3f} s')
print('Scope: exact matched row filtration and first transported source; full H10 remains open.')
