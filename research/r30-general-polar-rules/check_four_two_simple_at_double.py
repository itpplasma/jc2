#!/usr/bin/env python3
"""Exact scoped replay for R30 note 04. Not a JC2 proof."""
from __future__ import annotations
import sympy as sp

s,t,a,b,j,C0,C1,C2,D0=sp.symbols("s t a b j C0 C1 C2 D0")
q,u,x=sp.symbols("q u x")

Aface=t**2*(t+1)**4
B=b*t*(t-j)
C=(C0+C1*t+C2*t**2+(-2*a**2+4*a-6)*t**3
   +(2*a-6)*t**4-2*t**5)
D=D0-b*t
E=((-C1+C2*a+C2+a**4+4*a**3+2)
   +(-C2-2*a**3-2*a**2+2*a-2)*t
   +(3*a**2-2*a+1)*t**2+(-2*a+2)*t**3+t**4)
Psi=sp.expand(Aface+s*B+s**2*C+s**3*D+s**4*E)
F=sp.diff(Psi,t)
G=sp.expand(4*Psi-s*sp.diff(Psi,s))
assert sp.diff(F,t).subs({s:0,t:0})==2

# Exact smooth critical graph t=t(s).
def coeff_lists(expr):
    p=sp.Poly(sp.expand(expr),s)
    return [sp.Poly(p.coeff_monomial(s**i),t,domain="EX")
            for i in range(p.degree()+1)]
def conv(L,R,N):
    out=[sp.S.Zero]*(N+1)
    for i,Lv in enumerate(L):
        if Lv==0: continue
        for k,Rv in enumerate(R):
            if i+k>N: break
            if Rv!=0: out[i+k]+=Lv*Rv
    return out
def powers(series,n,N):
    out=[sp.S.One]+[sp.S.Zero]*N
    for _ in range(n): out=conv(out,series,N)
    return out
def compose(poly,series,N):
    out=[sp.S.Zero]*(N+1)
    for (n,),coef in poly.terms():
        pp=powers(series,n,N)
        for i in range(N+1): out[i]+=coef*pp[i]
    return out
def total(polys,series,N):
    return sp.expand(sum(compose(p,series,N-i)[N-i]
                         for i,p in enumerate(polys) if i<=N))

fs=coeff_lists(F)
branch=[sp.S.Zero]
for n in range(1,10):
    branch.append(sp.cancel(-total(fs,branch,n)/2))
gs=coeff_lists(G)
g={n:sp.factor(total(gs,branch,n)) for n in range(1,10)}

assert g[1]==0
assert sp.factor(g[2]-(4*C0-b**2*j**2)/2)==0
C0sol=b**2*j**2/4
assert sp.factor(g[3].subs(C0,C0sol)
    -(2*C1*b*j+4*D0+2*b**3*j**3+b**3*j**2)/4)==0
D0sol=-C1*b*j/2-b**3*j**2*(2*j+1)/4
assert sp.factor(g[4].subs({C0:C0sol,D0:D0sol}))==0

gh={n:sp.factor(g[n].subs({C0:C0sol,D0:D0sol})) for n in range(5,10)}

# Change variables q=b^2 j^2, u=1/j, x=C1. Odd coefficients carry one legal b.
def transform(expr,odd=False):
    expr=sp.cancel(expr/(b if odd else 1))
    num,den=sp.fraction(expr)
    num=sp.expand(num.subs({j:1/u,C1:x}))
    den=sp.expand(den.subs({j:1/u,C1:x}))
    def map_even_b(poly):
        p=sp.Poly(poly,b)
        out=0
        for (eb,),coef in p.terms():
            assert eb%2==0
            out+=coef*(q*u**2)**(eb//2)
        return sp.cancel(out)
    return sp.factor(sp.cancel(map_even_b(num)/map_even_b(den)))

T={n:transform(gh[n],odd=(n%2==1)) for n in range(5,10)}
H=q*u+3*q+x+1
assert sp.factor(sp.diff(T[5],C2)-H/(2*u))==0

# Exceptional H=0 branch.
xexc=-1-3*q-q*u
E5=sp.factor(T[5].subs(x,xexc))
usol=(-8*a**3-2*a**2*q-8*a**2+4*a*q+8*a+q**2+6*q+4)/2
# E5=0 is exactly u=usol, up to a legal unit.
assert sp.factor(E5.subs(u,usol))==0

E={}
for n in (6,7,8,9):
    # Ordered substitution is essential because xexc itself contains u.
    expr=sp.cancel(T[n].subs(x,xexc).subs(u,usol))
    num,_=sp.fraction(expr)
    _,prim=sp.Poly(sp.expand(num),a,q,C2,domain=sp.QQ).primitive()
    E[n]=sp.factor(prim.as_expr())

expected={(6,7):(13,12,11,94),(6,8):(22,18,18,215),(6,9):(28,24,22,353)}
J={}
for pair,fp in expected.items():
    rr=sp.factor(sp.resultant(E[pair[0]],E[pair[1]],C2))
    coeff,fac=sp.factor_list(rr)
    qexp=0; rest=sp.S.One
    for f,ex in fac:
        if sp.Poly(f,a,q).monic()==sp.Poly(q,a,q).monic(): qexp+=ex
        else: rest*=f**ex
    assert qexp==1
    _,prim=sp.Poly(sp.expand(rest),a,q,domain=sp.QQ).primitive()
    core=sp.factor(prim.as_expr())
    p=sp.Poly(core,a,q,domain=sp.QQ)
    assert (p.total_degree(),p.degree(a),p.degree(q),len(p.terms()))==fp
    J[pair]=core

R78=sp.Poly(sp.resultant(J[(6,7)],J[(6,8)],a),q,domain=sp.QQ)
R79=sp.Poly(sp.resultant(J[(6,7)],J[(6,9)],a),q,domain=sp.QQ)
gg=sp.gcd(R78,R79).monic()
assert sp.factor(gg.as_expr()-q**15)==0

# Generic H!=0: solve g5 for C2 and record the exact finite polynomial system.
C2sol=sp.factor(sp.solve(sp.fraction(sp.cancel(T[5]))[0],C2)[0])
R0=(-8*a**3-2*a**2*q-8*a**2+4*a*q+8*a
    +2*q**2*u**3+24*q**2*u**2+78*q**2*u+73*q**2
    +4*q*u**2*x+4*q*u**2+36*q*u*x+12*q*u+60*q*x-6*q
    +2*u*x**2+4*u*x+12*x**2-8)
assert sp.factor(C2sol-R0/(4*H))==0

R={}
fp={6:(11,142),7:(12,212),8:(16,515),9:(16,699)}
for n in (6,7,8,9):
    expr=sp.cancel(T[n].subs(C2,C2sol))
    num,_=sp.fraction(expr)
    _,prim=sp.Poly(sp.expand(num),a,q,u,x,domain=sp.QQ).primitive()
    R[n]=sp.factor(prim.as_expr())
    p=sp.Poly(R[n],a,q,u,x,domain=sp.QQ)
    assert (p.total_degree(),len(p.terms()))==fp[n]

for i,k in ((6,7),(6,8),(6,9),(7,8),(7,9),(8,9)):
    assert sp.gcd(sp.Poly(R[i],a,q,u,x,domain=sp.QQ),
                  sp.Poly(R[k],a,q,u,x,domain=sp.QQ)).total_degree()==0

# Leakage identity: c=a+1 and the other B-zero is t=j.
lam_over_b=sp.factor(D0sol/b-(a+1+j))
lamdim=sp.factor(lam_over_b.subs({j:1/u,C1:x,b**2:q*u**2}))
assert sp.factor(4*u*lamdim + (2*x+2*q+q*u+4*a*u+4*u+4))==0

print("PASS R30 [4,2] allocation (0,1) reduction")
print("exceptional H=0 branch excluded by gcd q^15 with q!=0")
print("generic H!=0 branch compressed to R6=R7=R8=R9 in (a,q,u,x)")
