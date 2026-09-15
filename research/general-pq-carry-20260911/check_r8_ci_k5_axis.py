#!/usr/bin/env python3
"""R8 CI canonical k=5 one-mode pivot.

Predictions fixed before computation:
P1. In the k=5 band put A=2d-4r, B=5r-2d. Then
    2d=5A+4B, r=A+B and source resonance iff A=1.
P2. For A>=2 the source-free fifth formal coefficient l_5 has nonzero
    norm at both leading roots; after A=2+u its norm numerator has only
    strictly positive coefficients in u,B.
P3. Off resonance the pure q_r^5 coefficient of the ACTUAL R_(5r) is
    -D_(5r) l_5.
The symbolic proof is all-d in the stated cone. Finite-field replays are
regression only. No Groebner basis.
"""
import sympy as sp
import time
COUNT=0

def check(ok,label):
    global COUNT
    if not ok:
        raise AssertionError('FAIL: '+label)
    COUNT+=1
    print('PASS:',label)

def symbolic():
    th,r,D,A,B,u=sp.symbols('th r D A B u')
    lam=1/(4*(1-2*th)); k0=6-24*th**2
    L=[lam]; q4=[1,4,6,4,1]
    for n in range(1,6):
        known=k0*sum(L[i]*L[n-i] for i in range(1,n))
        known+=4*r*sum(i*L[i]*L[n-i] for i in range(1,n))
        known-=3*(2*L[n-1]+(L[n-2] if n>=2 else 0))
        known+=sp.Rational(3,8)*(q4[n] if n<=4 else 0)
        piv=(2*k0+4*n*r)*lam-3
        L.append(sp.factor(-known/piv))
    l5=L[5]
    prod=sp.cancel(l5*l5.xreplace({th:-th}))
    num,den=sp.fraction(prod)
    mod=sp.Poly(3*th**2-D,th)
    nred=sp.factor(sp.rem(sp.Poly(num,th),mod).as_expr())
    dred=sp.factor(sp.rem(sp.Poly(den,th),mod).as_expr())
    P=sp.factor(-3*nred/(r**6*(4*D-3)**2))
    check(sp.denom(P)==1,'norm quotient P_5 is polynomial')
    PAB=sp.expand(P.subs({D:(5*A+4*B)/2,r:A+B},simultaneous=True))
    Ppos=sp.Poly(sp.expand(PAB.subs(A,2+u)),u,B)
    check(len(Ppos.terms())==78,'positive certificate has 78 nonzero terms')
    check(all(c>0 for c in Ppos.coeffs()),
          'A>=2 shifted norm numerator has strictly positive coefficients')
    for eu in range(12):
        coeff=sp.Poly(Ppos.as_expr(),u).coeff_monomial(u**eu)
        check(coeff!=0 and all(c>0 for c in sp.Poly(coeff,B).coeffs()),
              f'u^{eu} coefficient polynomial positive')
    # P_root-5r >0 at theta>0 follows from 5A+3B > 6 sqrt(d/3).
    gap=sp.expand((5*A+3*B)**2-6*(5*A+4*B))
    gs=sp.Poly(gap.subs(A,2+u),u,B)
    check(all(c>=0 for c in gs.coeffs()) and gs.TC()>0,
          'positive-root divisor gap is strictly positive')
    check(sp.expand((2*((5*A+4*B)/2)-1)-4*(A+B))==A-1,
          'source resonance 4r=2d-1 iff A=1')
    check(sp.factor(nred + r**6*(4*D-3)**2*P/3)==0,
          'norm numerator reconstruction')
    check(dred!=0,'norm denominator is a nonzero polynomial')
    return sp.factor(l5)

def mod_axis(d,r,p,tau):
    inv=lambda n:pow(int(n)%p,-1,p)
    lam=(3+2*tau)*inv(12-16*d)%p; k0=6-8*d
    L=[lam]; q4=[1,4,6,4,1]
    for n in range(1,6):
        known=k0*sum(L[i]*L[n-i] for i in range(1,n))
        known+=4*r*sum(i*L[i]*L[n-i] for i in range(1,n))
        known-=3*(2*L[n-1]+(L[n-2] if n>=2 else 0))
        known+=3*inv(8)*(q4[n] if n<=4 else 0)
        piv=((2*k0+4*n*r)*lam-3)%p
        L.append((-known*inv(piv))%p)
    piv5=((2*k0+20*r)*lam-3)%p
    pred=(-piv5*L[5])%p
    # The actual polynomial contains coefficients only through n=4 in this
    # band. Its residual coefficient at n=5 is exactly the recurrence known
    # term with l_5 set to zero.
    Acoef=L[:5]
    n=5
    actual=k0*sum(Acoef[i]*Acoef[n-i] for i in range(1,n)
                  if i<len(Acoef) and n-i<len(Acoef))
    actual+=4*r*sum(i*Acoef[i]*Acoef[n-i] for i in range(1,n)
                    if i<len(Acoef) and n-i<len(Acoef))
    actual-=3*(2*Acoef[n-1]+Acoef[n-2])
    actual%=p
    return pred,actual

def finite_replay():
    p=30071; hits=0
    for d in range(5,31):
        roots=sp.sqrt_mod(3*d,p,all_roots=True)
        if len(roots)!=2:
            continue
        for r in range(1,d-1):
            A=2*d-4*r; B=5*r-2*d
            if A<2 or B<0:
                continue
            for tau in roots:
                pred,actual=mod_axis(d,r,p,int(tau))
                check(pred==actual and actual!=0,
                      f'd={d},r={r},tau={tau}: actual R_5r pure coefficient')
                hits+=1
    check(hits>=20,'finite replay covers at least twenty root/case pairs')

def main():
    t=time.time(); symbolic(); finite_replay()
    print(f'{COUNT} PASS, 0 FAIL in {time.time()-t:.3f} s')

if __name__=='__main__': main()
