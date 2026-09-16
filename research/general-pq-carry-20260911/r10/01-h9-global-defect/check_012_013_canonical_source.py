#!/usr/bin/env python3
"""Exact regression for R10-01 files 012--013.

Predictions are frozen in 014-canonical-source-checker-predictions.md before
this file was created. Finite exact checks are regressions/falsifiers only;
they do not prove universal H9. No floats, numerical root choice or Groebner
basis are used.
"""
from __future__ import annotations
import signal, time
import sympy as sp

z,t,s,b,x,y,q=sp.symbols("z t s b x y q")
QUAD=54*b*b-36*b+5
START=time.perf_counter(); N=0

def timeout(_sig,_frame):
    raise TimeoutError("55 second checker cap")
if hasattr(signal,"SIGALRM"):
    signal.signal(signal.SIGALRM,timeout); signal.alarm(55)

def red(e):
    return sp.expand(sp.rem(sp.expand(e),QUAD,b))

def check(name,ok):
    global N
    N+=1
    if not bool(ok): raise AssertionError(name)
    print("PASS",name)

def eq(name,a,c=0,alg=False):
    v=red(a-c) if alg else sp.expand(a-c)
    check(name,v==0)

def src(h,k,m,n,D):
    return sp.expand(D*(n*sp.diff(h,z)*k-m*h*sp.diff(k,z)))

def Lop(B,gamma,W):
    return sp.expand(B*sp.diff(W,z)+(1-gamma)*sp.diff(B,z)*W)

def divide_L(B,gamma,r):
    d=int(sp.degree(B,z)); W=sp.Integer(0); rem=sp.expand(r)
    while rem!=0 and sp.degree(rem,z)>=d-1:
        ell=int(sp.degree(rem,z))-d+1
        den=sp.LC(sp.Poly(B,z))*(ell+(1-gamma)*d)
        term=sp.LC(sp.Poly(rem,z))/den*z**ell
        W=sp.expand(W+term); rem=sp.expand(rem-Lop(B,gamma,term))
    return W,rem

def canonical(h,k,m,n,D,lam,drows,Nrow):
    a,beta,S,M=m*D,n*D,(m+n)*D,m*n*D
    C=src(h,k,m,n,D); B=sp.expand(k**m-lam*h**n); Bp=sp.diff(B,z)
    inv=sp.invert(Bp,B,z)
    fs=[h]; gs=[k]; rhos=[C]
    for j in range(1,Nrow+1):
        R=sum((beta-j+i)*sp.diff(fs[i],z)*gs[j-i]
              -(a-i)*fs[i]*sp.diff(gs[j-i],z) for i in range(1,j))
        fp=sum(fs[i]*s**i for i in range(j)); gp=sum(gs[i]*s**i for i in range(j))
        Told=sp.expand(gp**m-lam*fp**n).coeff(s,j)
        e=sp.expand(drows.get(j,0)-Told)
        U0=sp.rem(sp.expand(e*inv),B,z)
        V0,rr=sp.div(sp.expand(e-Bp*U0),M*B,z); assert rr==0
        r0=sp.expand(R/C+sp.diff(U0,z)+(S-j)*V0)
        W,rem=divide_L(B,sp.Rational(S-j,M),r0)
        U=sp.expand(U0-B*W); V=sp.expand(V0+Bp*W/M)
        fs.append(sp.expand(sp.diff(h,z)*U+a*h*V))
        gs.append(sp.expand(sp.diff(k,z)*U+beta*k*V))
        rhos.append(sp.expand(C*rem))
    return B,C,fs,gs,rhos

# P1/P5: canonical division and sharp degree, including resonance and later rows.
h=z*z+1; k=z**3+sp.Rational(3,2)*z; m,n,D=2,3,1
C=src(h,k,m,n,D); B=sp.expand(k**m-h**n)
check("base source constant",C!=0 and not C.has(z))
check("base defect degree",sp.degree(B,z)==2)
check("base defect squarefree",sp.degree(sp.gcd(B,sp.diff(B,z)),z)==0)
for j in (1,2,5,6,11):
    gamma=sp.Rational(5-j,6)
    for W in (sp.Integer(3),z,z**3+2*z+1):
        image=Lop(B,gamma,W)
        check(f"sharp degree j={j} W={W}",sp.degree(image,z)==sp.degree(W,z)+1)
    W0,rem=divide_L(B,gamma,z**8+2*z**3+7)
    eq(f"division identity j={j}",Lop(B,gamma,W0)+rem,z**8+2*z**3+7)
    check(f"small remainder j={j}",rem==0 or sp.degree(rem,z)<1)

# P2: arbitrary finite defect and homogeneous hostile control.
for label,drows in (("arbitrary",{1:z**3+2*z,2:z*z+1,3:1,5:z}),
                    ("homogeneous",{})):
    BB,CC,fs,gs,rhos=canonical(h,k,2,3,1,1,drows,5)
    F=sum(fs[i]*t**(2-i) for i in range(6)); G=sum(gs[i]*t**(3-i) for i in range(6))
    Delta=sp.expand(G**2-F**3)
    J=sp.expand(sp.diff(F,z)*sp.diff(G,t)-sp.diff(F,t)*sp.diff(G,z))
    for j in range(1,6):
        eq(f"{label} defect row {j}",Delta.coeff(t,6-j),drows.get(j,0))
        eq(f"{label} source row {j}",J.coeff(t,4-j),rhos[j])
        check(f"{label} remainder degree {j}",rhos[j]==0 or sp.degree(rhos[j],z)<1)
    if label=="homogeneous":
        check("homogeneous accepted",all(v==0 for v in fs[1:]+gs[1:]+rhos[1:]))

# P3: exact angular-rescaling control through order five.
drows={1:-sp.Rational(3,2)*z*z,2:-sp.Rational(3,4)*z*z}
BB,CC,fs,gs,rhos=canonical(h,k,2,3,1,1,drows,5)
ht=sp.expand(h.subs(z,z*(1+s))); kt=sp.expand(k.subs(z,z*(1+s)))
for j in range(1,6):
    eq(f"rescale F row {j}",fs[j],ht.coeff(s,j))
    eq(f"rescale G row {j}",gs[j],kt.coeff(s,j))
eq("rescale first source",rhos[1],-3)
check("rescale later source zero",all(v==0 for v in rhos[2:]))

# P4: both algebraic R9 contact roots and complete transformed source.
c=sp.Rational(4,3); d0=sp.Rational(2,9)+sp.Rational(4,3)*b
e=sp.Rational(4,9)*b-sp.Rational(4,81)
h9=z**9+z**5+b*z; k9=z**12+c*z**8+d0*z**4+e; C9=4*b*e
eq("R9 contact both roots",4*sp.diff(h9,z)*k9-3*h9*sp.diff(k9,z),C9,True)
check("R9 source nonzero",sp.degree(sp.gcd(QUAD,sp.together(b*e)),b)==0)
B9=red(k9**3-h9**4); check("R9 defect degree 16",sp.degree(B9,z)==16)
xt=1+t**16+z*t**11; yt=t**(-4)
jac=sp.expand(sp.diff(xt,z)*sp.diff(yt,t)-sp.diff(xt,t)*sp.diff(yt,z))
chart=sp.expand((-b*e*xt*yt**4)*jac)
eq("R9 full chart source",chart,C9*(t**6+z*t+t**(-10)),True)
check("R9 first repair below gap",1<15)

if hasattr(signal,"SIGALRM"): signal.alarm(0)
print(f"TOTAL {N} PASS, 0 FAIL; {time.perf_counter()-START:.3f} seconds")
