#!/usr/bin/env python3
"""Exact scoped replay for the R30 [4,2] allocation ledger.

This is NOT a JC2 proof.  It verifies two load-bearing reductions:
(1) the B==0 allocation gives at most 3 units at the separate double root;
(2) the split-simple B allocation reduces high contact at the double root
    to an explicit four-variable polynomial system Q5=Q6=Q7=Q8=0, excludes
    its first exceptional leading-coefficient stratum exactly, and compresses
    the generic stratum to three equations in three variables.
"""
from __future__ import annotations
import sympy as sp

s,t,a,h,b = sp.symbols('s t a h b')
C0,C1,C2,D0 = sp.symbols('C0 C1 C2 D0')
A,T,X,Y = sp.symbols('A T X Y')

# [4,2] face localized at the double root c=a+h: A=t^2(t+h)^4.
Aface = sp.expand(t**2*(t+h)**4)
# Packet-13 local C,E bands derived position-honestly at c=a+h.
C = (C0 + C1*t + C2*t**2
     +(-2*a**2+4*a*h-6*h**2)*t**3
     +(2*a-6*h)*t**4 - 2*t**5)
E = ((-C1+C2*a+C2*h+a**4+4*a**3*h+2*h**4)
     +(-C2-2*a**3-2*a**2*h+2*a*h**2-2*h**3)*t
     +(3*a**2-2*a*h+h**2)*t**2
     +(-2*a+2*h)*t**3+t**4)


def coeff_lists(expr):
    p=sp.Poly(sp.expand(expr),s)
    return [sp.Poly(p.coeff_monomial(s**i),t,domain='EX') for i in range(p.degree()+1)]

def conv(l,r,N):
    out=[sp.S.Zero]*(N+1)
    for i,x in enumerate(l):
        if x==0: continue
        for j,y in enumerate(r):
            if i+j>N: break
            if y!=0: out[i+j]+=x*y
    return out

def powers(series,n,N):
    out=[sp.S.One]+[sp.S.Zero]*N
    for _ in range(n): out=conv(out,series,N)
    return out

def compose(poly,series,N):
    out=[sp.S.Zero]*(N+1)
    for (n,),coef in poly.terms():
        p=powers(series,n,N)
        for i in range(N+1): out[i]+=coef*p[i]
    return out

def total(polys,series,N):
    return sp.expand(sum(compose(p,series,N-i)[N-i]
                         for i,p in enumerate(polys) if i<=N))

def critical_branch(F, order):
    fs=coeff_lists(F)
    # F_t(0,0)=2h^4.
    assert sp.factor(sp.diff(F,t).subs({s:0,t:0})-2*h**4)==0
    branch=[sp.S.Zero]
    for n in range(1,order+1):
        res=total(fs,branch,n)
        branch.append(sp.factor(-res/(2*h**4)))
    return branch

def gcoeffs(Psi, order):
    F=sp.expand(sp.diff(Psi,t))
    G=sp.expand(4*Psi-s*sp.diff(Psi,s))
    br=critical_branch(F,order)
    gs=coeff_lists(G)
    return {n:sp.factor(total(gs,br,n)) for n in range(1,order+1)}

# ------------------------------------------------------------------
# 1. B == 0 allocation.
# Local D is D0 and packet-13 leakage is lambda=D0, hence D0 != 0.
Psi0=sp.expand(Aface+s**2*C+s**3*D0+s**4*E)
g0=gcoeffs(Psi0,3)
assert sp.factor(g0[2]-2*C0)==0
assert sp.factor(g0[3].subs(C0,0)-D0)==0
# Therefore I_c=2 if C0!=0 and I_c=3 if C0=0; in either case <=3.

# ------------------------------------------------------------------
# 2. Split-simple allocation: B has simple zero at both repeated roots.
# Globally B=b(u-a)(u-c); locally at c=a+h, B=b*t*(t+h).
Bsplit=sp.expand(b*t*(t+h))
Dsplit=D0-b*t
Psi=sp.expand(Aface+s*Bsplit+s**2*C+s**3*Dsplit+s**4*E)
g=gcoeffs(Psi,8)

# Exact first conditions at the double root.
assert sp.factor(g[2] - (4*C0*h**2-b**2)/(2*h**2))==0
C0sol=b**2/(4*h**2)
g3=sp.factor(g[3].subs(C0,C0sol))
assert sp.factor(g3 - (4*D0*h**6-2*C1*b*h**3-b**3)/(4*h**6))==0
D0sol=C1*b/(2*h**3)+b**3/(4*h**6)
assert sp.factor(g[4].subs({C0:C0sol,D0:D0sol}))==0  # Euler resonance M=4

gh={n:sp.factor(g[n].subs({C0:C0sol,D0:D0sol})) for n in range(5,9)}
N5=(-10*C1**2*h**6 +4*C1*C2*h**7 -28*C1*b**2*h**3 +4*C1*h**10
    +8*C2*b**2*h**4 +4*C2*h**11 +8*a**3*h**11 +2*a**2*b**2*h**5
    +8*a**2*h**12 -4*a*b**2*h**6 -8*a*h**13 -17*b**4
    +14*b**2*h**7 +8*h**14)
assert sp.factor(gh[5] + b*N5/(8*h**14))==0

# Dimensionless invariants on the legal split-simple locus h*b != 0:
#   A=a/h, T=b^2/h^7, X=C1*h^3/b^2, Y=C2/h^3.
# Reduce b^2 to T h^7 and strip the remaining legal monomial factor.
def normalize(expr):
    num,den=sp.fraction(sp.cancel(expr))
    num=sp.Poly(sp.expand(num),b,domain='EX').rem(
        sp.Poly(b**2-T*h**7,b,domain='EX')).as_expr()
    num=sp.expand(num.subs({a:A*h,C1:X*b**2/h**3,C2:Y*h**3}))
    num=sp.Poly(sp.expand(num),b,domain='EX').rem(
        sp.Poly(b**2-T*h**7,b,domain='EX')).as_expr()
    num=sp.factor(num)
    p=sp.Poly(sp.expand(num),b,domain='EX')
    min_b=min(k[0] for k,c in p.terms()) if p.terms() else 0
    if min_b:
        num=sp.cancel(num/b**min_b)
    ph=sp.Poly(sp.expand(num),h,domain='EX')
    min_h=min(k[0] for k,c in ph.terms()) if ph.terms() else 0
    if min_h:
        num=sp.cancel(num/h**min_h)
    num=sp.factor(num)
    assert b not in num.free_symbols and h not in num.free_symbols
    poly=sp.Poly(sp.expand(num),A,T,X,Y,domain=sp.QQ)
    _,prim=sp.Poly(poly,domain=sp.QQ).primitive()
    return sp.factor(prim.as_expr())

Q={n:normalize(gh[n]) for n in range(5,9)}
Q5=(-8*A**3 -2*A**2*T -8*A**2 +4*A*T +8*A
    +10*T**2*X**2+28*T**2*X+17*T**2
    -4*T*X*Y-4*T*X-8*T*Y-14*T-4*Y-8)
assert sp.expand(Q[5]-Q5)==0 or sp.expand(Q[5]+Q5)==0
fingerprints={n:(sp.Poly(Q[n],A,T,X,Y).total_degree(),
                 len(sp.Poly(Q[n],A,T,X,Y).terms())) for n in Q}
assert fingerprints == {5:(4,14),6:(6,24),7:(6,39),8:(8,72)}
print('Q fingerprints:', fingerprints)

# Split Q5 by its Y coefficient H=T*X+2*T+1.  On H=0, exact Groebner
# elimination of Q5..Q8 is the unit ideal, so every high-contact survivor
# lies on H!=0 and Q5 uniquely determines Y.
Hlin=T*X+2*T+1
assert sp.factor(sp.diff(Q[5],Y)+4*Hlin)==0
xexc=-2-1/T
Eqs=[]
for n in (5,6,7,8):
    q=Q[n]/T if n==6 else Q[n]
    rr=sp.cancel(q.subs(X,xexc)); Eqs.append(sp.factor(sp.fraction(rr)[0]))
GB=sp.groebner(Eqs,Y,A,T,order='grevlex',method='f5b')
assert len(GB.polys)==1 and GB.polys[0].as_expr()==1

Ysol=sp.factor(-Q[5].subs(Y,0)/sp.diff(Q[5],Y))
R={}
for n in (6,7,8):
    q=Q[n]/T if n==6 else Q[n]
    rr=sp.cancel(q.subs(Y,Ysol)); num,den=sp.fraction(rr)
    assert sp.factor(den/Hlin**(2 if n in (6,7) else 3)) in (
        1,2,4,sp.Rational(1,1),sp.Rational(2,1),sp.Rational(4,1))
    R[n]=sp.factor(num)
rfp={n:(sp.Poly(R[n],A,T,X).total_degree(),
        len(sp.Poly(R[n],A,T,X).terms())) for n in R}
assert rfp=={6:(9,55),7:(10,62),8:(14,134)}
print('generic R fingerprints:',rfp)

# Leakage condition on split-simple allocation.
lam=sp.factor(D0sol-a*b)
lamdim=sp.factor((lam/b).subs({a:A*h,C1:X*b**2/h**3}))
lamdim=sp.Poly(sp.together(lamdim).as_numer_denom()[0],b,domain='EX').rem(
    sp.Poly(b**2-T*h**7,b,domain='EX')).as_expr()/sp.together(lamdim).as_numer_denom()[1]
lamdim=sp.factor(lamdim)
assert sp.factor(lamdim-h*(T*(2*X+1)/4-A))==0

# At the fourfold root, B has a simple zero, so the R30 elementary first-band
# rule gives I_a=4. A critical-free [4,2] source would therefore need I_c=20;
# in particular Q5=Q6=Q7=Q8=0 is necessary.  We deliberately do not claim the
# generic three-variable system is empty.
print('PASS R30 [4,2] allocation ledger')
print('B=0: separate double-root contribution <=3')
print('split-simple: exceptional H=0 branch excluded exactly')
print('generic split-simple: R6=R7=R8=0 in (A,T,X) after solving Q5 for Y')
print('legal split locus: T != 0 and T*(2X+1)/4 - A != 0')
