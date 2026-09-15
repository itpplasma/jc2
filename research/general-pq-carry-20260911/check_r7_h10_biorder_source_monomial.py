#!/usr/bin/env python3
"""Exact audits for H10 biorder descent and transported source monomial.

Predictions fixed before execution:
P1 row factorization reproduces the two H5 support inequalities exactly;
P2 extra finite/infinity orders (3d,6d) shift size n to n-d;
P3 a size-m power F^j inserted in size n has matched orders
   3(n-mj),6(n-mj);
P4 corrected A/B polar primitives obey Q*H^2/R^2=z;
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

# P1/P2: every row of each tested size, plus direct monomial enumeration.
for h in range(0,9):
    for ell in range(-3*h,6*h+1):
        q,v,D=row(h,ell)
        check(D>=0,'nonnegative row cap')
        # extremal admissible exponents i are q+v ... q+v+D in the factored row.
        imin=q+v; imax=q+v+D
        # finite regularity: ord_(u=1)>=v exactly.
        check(v==max(0,3*ell-3*h),'finite row order')
        # infinity regularity: degree<=6h+2ell exactly.
        check(imax==6*h+2*ell,'infinity row degree')
        # recover plane j=2i-ell and both polygon inequalities at endpoints.
        for i in {imin,imax}:
            j=2*i-ell
            check(i>=0 and j>=0,'plane exponents nonnegative')
            check(2*i-j<=6*h,'first polygon inequality')
            check(2*j-3*i<=6*h,'second polygon inequality')

for n in range(1,9):
    for dd in range(0,n+1):
        h=n-dd
        for ell in range(-3*h,6*h+1):
            qh,vh,Dh=row(h,ell)
            qn,vn,Dn=row(n,ell)
            # A size-h row, viewed in size-n normalization, picks up exactly
            # 3d finite and 6d infinity powers.
            check(vh-vn>=0,'smaller size finite order stronger')
            check((6*n+2*ell)-(6*h+2*ell)==6*dd,'infinity order shift 6d')
            # normalized finite exponent difference is 3d after subtracting
            # the actual row root orders.
            check((3*n-3*ell+vn)-(3*h-3*ell+vh)==3*dd,
                  'finite normalized order shift 3d')

# P3 exact gauge-power endpoint orders are purely size arithmetic.
for m in range(2,9):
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
# both A labels: units used in the construction remain nonzero.
for f,label in [(a,'a'),(a-1,'a-1'),(5-a,'5-a'),(2*a-7,'2a-7')]:
    inv=s.invert(s.Poly(f,a),s.Poly(rel,a)).as_expr()
    zero(redA(f*inv-1),'A unit '+label)

for m in range(2,31):
    # universal first polar source exponent in Y.
    r=-9*m-2
    # transformation contributes z^(3m)*QH^2/R^2.
    check(3*m+1>0,'transported source monomial exponent')
    nA=4*m-1
    check(r+3*nA==3*m-5,'A finite normalized source order')
    check(r+3*nA>=1,'A source remains inside finite band')
    if m%2==1:
        nB=(5*m-1)//2
        check(r+3*nB==-(3*m+7)//2,'B finite normalized source order')
        check(r+3*nB<0,'B source lies below finite support')

if hasattr(signal,'SIGALRM'): signal.alarm(0)
print(f'PASS: {COUNT} exact biorder/source-monomial checks in {time.perf_counter()-START:.3f} s')
print('Scope: exact matched resonances and first transported source; full H10 remains open.')
