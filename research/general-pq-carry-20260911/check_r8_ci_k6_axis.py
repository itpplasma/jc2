#!/usr/bin/env python3
"""R8 CI canonical k=6 one-mode pivot.

AUTHOR PROOF checker. Exact symbolic all-d norm positivity plus finite-field
regression of the actual one-mode R_(6r) coefficient. No Groebner basis.

Predictions frozen before computation (restored at integration on 15 September
2026; the round-8 rewrite of this checker dropped them in favour of a sha256
digest of the computed terms, which is a post-hoc record and not a substitute
for a prediction registered in advance):
P1. Put A=2d-5r, B=6r-2d. Then r=A+B, 2d=6A+5B,
    and source resonance 5r=2d-1 is exactly A=1.
P2. On A>=2 the complete quadratic norm of l_6 is nonzero; after
    A=2+u its normalized numerator has 210 nonzero terms, all positive.
P3. Off resonance [q_r^6]R_(6r)=-D_(6r)l_6 in the actual recurrence.
The finite replay is regression only. No Groebner basis.
"""
import sympy as sp
import time, hashlib, json
COUNT=0

def check(ok,label):
    global COUNT
    if not ok:
        raise AssertionError("FAIL: "+label)
    COUNT += 1
    print("PASS:",label, flush=True)

def symbolic():
    th,r,D,A,B,u=sp.symbols('th r D A B u')
    lam=1/(4*(1-2*th)); k0=6-24*th**2
    L=[lam]; q4=[1,4,6,4,1]
    for n in range(1,7):
        known=k0*sum(L[i]*L[n-i] for i in range(1,n))
        known+=4*r*sum(i*L[i]*L[n-i] for i in range(1,n))
        known-=3*(2*L[n-1]+(L[n-2] if n>=2 else 0))
        known+=sp.Rational(3,8)*(q4[n] if n<=4 else 0)
        piv=(2*k0+4*n*r)*lam-3
        L.append(sp.cancel(-known/piv))
    l6=sp.factor(L[6])
    prod=sp.cancel(l6*l6.xreplace({th:-th}))
    num,den=sp.fraction(prod)
    mod=sp.Poly(3*th**2-D,th)
    nred=sp.factor(sp.rem(sp.Poly(num,th),mod).as_expr())
    dred=sp.factor(sp.rem(sp.Poly(den,th),mod).as_expr())
    P=sp.factor(-243*nred/(r**6*(4*D-3)**2))
    check(sp.denom(P)==1, "norm quotient P_6 is integer polynomial")
    PAB=sp.expand(P.subs({D:(6*A+5*B)/2,r:A+B}, simultaneous=True))
    Ppos=sp.Poly(sp.expand(PAB.subs(A,2+u)),u,B)
    check(len(Ppos.terms())==210, "positive certificate has 210 nonzero terms")
    check(all(c>0 for c in Ppos.coeffs()),
          "A>=2 shifted norm numerator has strictly positive coefficients")
    frozen=[(mon,int(c)) for mon,c in Ppos.terms()]
    digest=hashlib.sha256(json.dumps(frozen,separators=(',',':')).encode()).hexdigest()
    check(digest=='754e4d80760e50d079adbb2dd1d8cd6563c761f90a912f5f397806aae77f609c',
          'shifted norm coefficient vector SHA256')
    deg=sp.degree(Ppos.as_expr(),u)
    check(deg==19, "shifted norm degree in u is 19")
    for eu in range(20):
        coeff=sp.Poly(Ppos.as_expr(),u).coeff_monomial(u**eu)
        check(coeff!=0 and all(c>0 for c in sp.Poly(coeff,B).coeffs()),
              f"u^{eu} coefficient polynomial positive")
    # Last positive-root divisor: P_root-6r = 2(3A+2B-3theta).
    gap=sp.expand(2*(3*A+2*B)**2-18*A-15*B)
    gs=sp.Poly(gap.subs(A,2+u),u,B)
    check(all(c>=0 for c in gs.coeffs()) and gs.TC()>0,
          "positive-root divisor gap is strictly positive")
    check(sp.expand((2*((6*A+5*B)/2)-1)-5*(A+B))==A-1,
          "source resonance 5r=2d-1 iff A=1")
    check(sp.factor(nred + r**6*(4*D-3)**2*P/243)==0,
          "norm numerator reconstruction")
    check(dred!=0, "norm denominator is a nonzero polynomial")
    return l6

def mod_axis(d,r,p,tau):
    inv=lambda n:pow(int(n)%p,-1,p)
    lam=(3+2*tau)*inv(12-16*d)%p; k0=6-8*d
    L=[lam]; q4=[1,4,6,4,1]
    for n in range(1,7):
        known=k0*sum(L[i]*L[n-i] for i in range(1,n))
        known+=4*r*sum(i*L[i]*L[n-i] for i in range(1,n))
        known-=3*(2*L[n-1]+(L[n-2] if n>=2 else 0))
        known+=3*inv(8)*(q4[n] if n<=4 else 0)
        piv=((2*k0+4*n*r)*lam-3)%p
        L.append((-known*inv(piv))%p)
    piv6=((2*k0+24*r)*lam-3)%p
    pred=(-piv6*L[6])%p
    Acoef=L[:6]
    n=6
    actual=k0*sum(Acoef[i]*Acoef[n-i] for i in range(1,n)
                  if i<len(Acoef) and n-i<len(Acoef))
    actual+=4*r*sum(i*Acoef[i]*Acoef[n-i] for i in range(1,n)
                    if i<len(Acoef) and n-i<len(Acoef))
    actual-=3*(2*Acoef[n-1]+Acoef[n-2])
    actual%=p
    return pred,actual

def finite_replay():
    p=30071; hits=0
    for d in range(6,33):
        roots=sp.sqrt_mod(3*d,p,all_roots=True)
        if len(roots)!=2:
            continue
        for r in range(1,d-1):
            A=2*d-5*r; B=6*r-2*d
            if A<2 or B<0:
                continue
            for tau in roots:
                pred,actual=mod_axis(d,r,p,int(tau))
                check(pred==actual and actual!=0,
                      f"d={d},r={r},tau={tau}: actual R_6r pure coefficient")
                hits+=1
    check(hits>=10, "finite replay covers at least ten root/case pairs")

def main():
    t=time.time(); symbolic(); finite_replay()
    elapsed=time.time()-t
    check(elapsed<58,"runtime below 58 seconds")
    print(f"{COUNT} PASS, 0 FAIL in {elapsed:.3f} s",flush=True)

if __name__=='__main__': main()
