#!/usr/bin/env python3
"""R8-5 selected-defect transport regression checker.

Predictions fixed before execution:
P1. With lambda=k^m/h^n, arbitrary higher-contact-weight perturbations of
    BOTH components leave the first defect face exactly K^m-lambda H^n.
P2. Its rank-two value is (mnD,Z/gcd(E,W)).
P3. The leading coefficient is C*k^(m-1)/(h*Z).
P4. Omitting lambda can give escape order zero: this is a required negative
    control, not an admissible shortcut.
No Groebner basis or numeric root selection.
"""
from __future__ import annotations
from math import gcd
from time import monotonic
import sympy as S

z,T=S.symbols("z T")
START=monotonic(); COUNT=0

def check(v,label):
    global COUNT
    if not bool(v):
        raise AssertionError("FAIL "+label)
    COUNT += 1
    if monotonic()-START>50:
        raise RuntimeError("50-second checker cap")

def eq(a,b,label):
    check(S.cancel(S.expand(a-b))==0,label)

def jac(f,g):
    return S.expand(S.diff(f,z)*S.diff(g,T)-S.diff(f,T)*S.diff(g,z))

def terms(f):
    return [(ij,S.simplify(c)) for ij,c in S.Poly(S.expand(f),z,T).terms()
            if S.simplify(c)!=0]

def topcoef(f,i,j):
    return S.Poly(S.expand(f),z,T).coeff_monomial(z**i*T**j)

def bezout(E,W):
    g=gcd(E,W); A=E//g; B=W//g
    r=0 if A==1 else (-pow(B,-1,A))%A
    s=(1+B*r)//A
    check(A*s-B*r==1,"Bezout")
    return g,A,B,r,s

def rank2(f,a,b,E,W):
    g,A,B,_,_=bezout(E,W)
    rows=[]
    for (i,j),c in terms(f):
        rows.append((-a*i+b*j,-B*i+A*j,i,j,c))
    w=min(x[0] for x in rows)
    e=min(x[1] for x in rows if x[0]==w)
    return w,e,[x for x in rows if x[0]==w and x[1]==e]

def left(p=1,m=2,E=2):
    check(gcd(p,m)==1,"left coprime")
    b=m*E-1; a=b-m; n=p*b; W=E-1; D=1
    X=z**b*T**a
    cs=[S.Integer(1)]
    for j in range(1,p*E+1):
        cs.append(S.cancel(cs[-1]*S.Rational(m*(p*E-j+1),m*j-p)))
    H=z*T*(1+X)
    K=T**p*sum(c*X**j for j,c in enumerate(cs))
    C=S.cancel(jac(H,K)/T**p)
    return H,K,m,n,E,W,a,b,D,p,C

def unit(a=1,shift=0):
    X=z*T**a+shift
    H=T**2*(X**2+1)
    K=T**3*(X**3+S.Rational(3,2)*X)
    return H,K,2,3,1,a+1,a,1,1,a+4,S.Integer(-3)

def run_fixture(data,index):
    H,K,m,n,E,W,a,b,D,p,C=data
    eq(jac(H,K),C*T**p,f"{index} contact source")
    hc=topcoef(H,m*E,m*W)
    kc=topcoef(K,n*E,n*W)
    check(hc!=0 and kc!=0,f"{index} top coefficients")
    lam=S.cancel(kc**m/hc**n)

    F=S.expand(H+(index+2)*T**(m*D+7)+(index+3)*z*T**(m*D+a+9))
    G=S.expand(K+(2*index+5)*T**(n*D+8)+(index+7)*z**2*T**(n*D+2*a+11))
    for R,cut,label in ((F-H,m*D,"F"),(G-K,n*D,"G")):
        check(min(-a*i+b*j for (i,j),c in terms(R))>cut,
              f"{index} higher {label} rows")

    Delta=S.expand(G**m-lam*F**n)
    face=S.expand(K**m-lam*H**n)
    w,e,lead=rank2(Delta,a,b,E,W)
    wf,ef,leadf=rank2(face,a,b,E,W)
    Z=(p+1)*E-W; g=gcd(E,W)
    check(w==wf==m*n*D,f"{index} first contact weight")
    check(e==ef==Z//g and Z%g==0,f"{index} escape order")
    check(len(lead)==len(leadf)==1,f"{index} unique rank-two leading term")
    expected_i=(m*n-m-n)*E+1
    expected_j=(m*n-m-n)*W+p+1
    check((lead[0][2],lead[0][3])==(expected_i,expected_j),
          f"{index} exact leading exponents")
    expected_c=S.cancel(C*kc**(m-1)/(hc*Z))
    eq(lead[0][4],expected_c,f"{index} exact leading coefficient")

    actual_face=sum(c*z**i*T**j for (i,j),c in terms(Delta)
                    if -a*i+b*j==w)
    eq(actual_face,face,f"{index} complete-face transport")

    gg,A,B,r,s=bezout(E,W)
    q,tau=S.symbols("q tau")
    toric=S.expand(face.subs({z:q**s*tau**(-B),T:q**(-r)*tau**A},
                             simultaneous=True))
    coeff=S.expand(toric).coeff(tau,Z//g)
    predicted_q=gg*(m*n-m-n)+s-(p+1)*r
    eq(coeff,expected_c*q**predicted_q,f"{index} toric residue")

    if S.cancel(lam-1)!=0:
        raw=S.expand(K**m-H**n)
        _,raw_e,_=rank2(raw,a,b,E,W)
        check(raw_e==0,f"{index} raw unscaled negative control")
    print("PASS",index,(m,n,E,W,p),"lambda=",lam,"value=",(w,e))

def run():
    fixtures=[left(),left(2,3,2),left(1,2,3),
              unit(1),unit(10),unit(2,1)]
    for i,d in enumerate(fixtures):
        run_fixture(d,i)
    check(monotonic()-START<50,"runtime")
    print(f"PASS SELECTED DEFECT: {COUNT} exact audits; {monotonic()-START:.3f} s")
    print("SCOPE: AUTHOR-PROOF regression; not universal H9 emptiness.")

if __name__=="__main__":
    run()
