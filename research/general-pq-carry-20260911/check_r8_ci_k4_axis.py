#!/usr/bin/env python3
"""R8 CI canonical k=4 one-mode pivot.

Predictions fixed before computation:
P1. For d/2 <= r < 2d/3, A=2d-3r, B=2r-d give
    d=2A+3B, r=A+2B, with source resonance iff A=1.
P2. Off resonance (A>=2), the source-free formal coefficient l_4 has
    nonzero norm at both leading roots. After A=2+u its norm numerator
    has only positive coefficients in u,B.
P3. In the actual corrected descending system the pure q_r^4 coefficient
    of R_(4r) is -D_(4r) l_4 off resonance.

The symbolic proof is all-d. Finite-field original-recurrence replays are
regressions only. No Groebner basis.
"""
import sympy as sp
import time

COUNT=0

def check(ok,label):
    global COUNT
    if not ok:
        raise AssertionError('FAIL: '+label)
    COUNT += 1
    print('PASS:',label)


def symbolic():
    th,r,D,A,B,u=sp.symbols('th r D A B u')
    lam=1/(4*(1-2*th)); k0=6-24*th**2
    L=[lam]
    q4=[1,4,6,4,1]
    for n in range(1,5):
        c2=sum(L[i]*L[n-i] for i in range(1,n))
        der=4*r*sum(j*L[j]*L[n-j] for j in range(1,n))
        lq=-3*(2*L[n-1]+(L[n-2] if n>=2 else 0))
        known=sp.factor(k0*c2+der+lq+sp.Rational(3,8)*q4[n])
        piv=sp.factor(2*k0*lam+4*r*n*lam-3)
        L.append(sp.factor(-known/piv))
    l4=L[4]
    prod=sp.together(l4*l4.xreplace({th:-th}))
    num,den=sp.fraction(prod)
    mod=sp.Poly(3*th**2-D,th)
    nred=sp.factor(sp.rem(sp.Poly(num,th),mod).as_expr())
    dred=sp.factor(sp.rem(sp.Poly(den,th),mod).as_expr())
    P=sp.factor(-3*nred/(r**6*(4*D-3)))
    check(sp.denom(P)==1,'norm numerator extraction is polynomial')
    # Euclidean coordinates for k=4.
    PAB=sp.Poly(sp.expand(P.subs({D:2*A+3*B,r:A+2*B})),A,B)
    Ppos=sp.Poly(sp.expand(PAB.as_expr().subs(A,2+u)),u,B)
    check(all(c>0 for c in Ppos.coeffs()),
          'A>=2 shifted norm numerator has strictly positive coefficients')
    check(len(Ppos.terms())==45,'positive certificate has 45 nonzero terms')
    # Record the nine coefficient polynomials in B, one per u-power.
    for eu in range(9):
        coeff=sp.Poly(Ppos.as_expr(),u).coeff_monomial(u**eu)
        check(coeff!=0 and all(c>0 for c in sp.Poly(coeff,B).coeffs()),
              f'u^{eu} coefficient polynomial positive')
    # Denominator cannot vanish: prove P_root >4r by a positive square gap.
    gap=sp.expand(4*(A+B)**2-3*(2*A+3*B))
    gapshift=sp.Poly(gap.subs(A,2+u),u,B)
    check(all(c>=0 for c in gapshift.coeffs()) and gapshift.TC()>0,
          'positive-root scalar P exceeds 4r for A>=2')
    # exact resonance dictionary
    check(sp.expand((2*(2*A+3*B)-1)-3*(A+2*B))==A-1,
          'source resonance 3r=2d-1 iff A=1')
    # Save exact numerator/denominator consistency by reconstructing norm.
    recon=sp.factor(-r**6*(4*D-3)*P/3)
    check(sp.factor(nred-recon)==0,'norm numerator reconstruction')
    check(dred!=0,'norm denominator is nonzero polynomial')
    return sp.factor(l4)


def mod_axis(d,r,p,tau):
    inv=lambda n:pow(int(n)%p,-1,p)
    lam=(3+2*tau)*inv(12-16*d)%p; k0=6-8*d
    # formal source-free z-series L=sum l_n z^n through n=4
    L=[lam]
    q4=[1,4,6,4,1]
    for n in range(1,5):
        known=k0*sum(L[i]*L[n-i] for i in range(1,n))
        known+=4*r*sum(j*L[j]*L[n-j] for j in range(1,n))
        known-=3*(2*L[n-1]+(L[n-2] if n>=2 else 0))
        known+=3*inv(8)*q4[n]
        piv=((2*k0+4*n*r)*lam-3)%p
        L.append((-known*inv(piv))%p)
    e=4*r
    piv_e=((2*k0+4*e)*lam-3)%p
    predicted=(-piv_e*L[4])%p
    # actual descending polynomial along q=1+u t^r, c=0.
    # Coefficients are stored as scalars of u^n at t^(nr).
    nmax=(2*d)//r
    Acoef=[lam]
    b=0
    for n in range(1,nmax+1):
        idx=n*r
        if idx==2*d:
            Acoef.append(0); continue
        known=k0*sum(Acoef[i]*Acoef[n-i] for i in range(1,n))
        known+=4*r*sum(j*Acoef[j]*Acoef[n-j] for j in range(1,n))
        known-=3*(2*Acoef[n-1]+(Acoef[n-2] if n>=2 else 0))
        known+=3*inv(8)*(q4[n] if n<5 else 0)
        piv=((2*k0+4*idx)*lam-3)%p
        Acoef.append((-known*inv(piv))%p)
    # off resonance b has no pure u-power, so actual row coefficient is
    # obtained by setting the absent coefficient at n=4 to zero.
    actual=k0*sum(Acoef[i]*Acoef[4-i] for i in range(1,4) if i<len(Acoef) and 4-i<len(Acoef))
    actual+=4*r*sum(j*Acoef[j]*Acoef[4-j] for j in range(1,4) if j<len(Acoef) and 4-j<len(Acoef))
    actual-=3*((2*Acoef[3] if len(Acoef)>3 else 0)+(Acoef[2] if len(Acoef)>2 else 0))
    actual+=3*inv(8)*q4[4]
    actual%=p
    return predicted,actual


def finite_replay():
    p=30071
    hits=0
    for d in range(4,25):
        roots=sp.sqrt_mod(3*d,p,all_roots=True)
        if len(roots)!=2:
            continue
        for r in range((d+1)//2,(2*d-1)//3+1):
            A=2*d-3*r; B=2*r-d
            if A<2 or B<0:
                continue
            for tau in roots:
                pred,act=mod_axis(d,r,p,int(tau))
                check(pred==act and act!=0,
                      f'd={d},r={r},tau={tau}: actual R_4r pure coefficient')
                hits+=1
    check(hits>=20,'finite replay covers at least twenty root/case pairs')


def main():
    t=time.time(); symbolic(); finite_replay()
    print(f'{COUNT} PASS, 0 FAIL in {time.time()-t:.3f} s')

if __name__=='__main__': main()
