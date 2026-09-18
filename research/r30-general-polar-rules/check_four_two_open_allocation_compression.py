#!/usr/bin/env python3
"""Exact scoped replay for R30 note 03. This is NOT a JC2 proof.

Checks:
  * branch-complete C0=0 reduction of the [4,2] allocation (2,0);
  * exact first Hensel-contact elimination in that chart;
  * exact resultant/subresultant compression of note-01's split-simple system.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# Part A: allocation (2,0), B double at the fourfold root, audited C0=0 chart.
s,v,w,z,a,b,r,C2 = sp.symbols("s v w z a b rho C2")

Aface = sp.expand(v**4*(v-1)**2)
C1 = 2*b*r
D0 = b*r**2
C = sp.expand(C1*v + C2*v**2
              +(-2*a**2-4*a-2)*v**3 +(2*a+4)*v**4 - 2*v**5)
D = D0-b*v
E = sp.expand((-C1+a*C2+a**4-a**2)
              +(-C2-2*a**3-2*a**2)*v
              +(3*a**2+4*a+1)*v**2+(-2*a-2)*v**3+v**4)
Psi = sp.expand(Aface+s*b*v**2+s**2*C+s**3*D+s**4*E)
F = sp.diff(Psi,v)
G = sp.expand(4*Psi-s*sp.diff(Psi,s))

# Ramified s=z v^2 chart: one branch, contribution exactly 3.
Fr = sp.cancel(F.subs(s,z*v**2)/v**3)
Gr = sp.cancel(G.subs(s,z*v**2)/v**4)
assert sp.factor(Fr.subs(v,0)-2*(b*z+2)) == 0
assert sp.factor(Gr.subs(v,0)-(3*b*z+4)) == 0
assert sp.factor(Fr.subs({v:0,z:-sp.Rational(4,3)/b})-sp.Rational(4,3)) == 0

# Linear v=s w chart on the exceptional discriminant C1^2=4bD0.
K = sp.cancel(F.subs(v,s*w)/s**2)
H = sp.cancel(G.subs(v,s*w)/s**3)
assert sp.factor(K.subs(s,0)-2*b*(w+r)) == 0
assert sp.factor(H.subs(s,0)-b*(w+r)*(3*w+r)) == 0
assert sp.factor(sp.diff(H,w).subs({s:0,w:-r})+2*b*r) == 0
assert sp.factor(K.subs({s:0,w:-r/3})-4*b*r/3) == 0

# rho=0: exact v=0 branch plus the v=s^2 z refinement.
Psi0 = sp.expand(Psi.subs(r,0))
F0 = sp.diff(Psi0,v)
G0 = sp.expand(4*Psi0-s*sp.diff(Psi0,s))
assert sp.factor(G0.subs(v,0)) == 0
assert sp.factor(sp.Poly(F0.subs(v,0),s).coeff_monomial(s**3)+b) == 0
F02 = sp.cancel(F0.subs(v,s**2*z)/s**3)
G02 = sp.cancel(G0.subs(v,s**2*z)/s**5)
assert sp.factor(F02.subs(s,0)-b*(2*z-1)) == 0
assert sp.factor(G02.subs(s,0)-b*z*(3*z-1)) == 0
assert sp.factor(F02.subs({s:0,z:sp.Rational(1,3)})+b/3) == 0

# Efficient formal composition for the unique Hensel branch H=0, w(0)=-rho.
def coeff_lists(expr, svar, xvar):
    p=sp.Poly(sp.expand(expr),svar)
    return [sp.Poly(p.coeff_monomial(svar**i),xvar,domain="EX")
            for i in range(p.degree()+1)]

def conv(left,right,N):
    out=[sp.S.Zero]*(N+1)
    for i,x in enumerate(left):
        if x==0: continue
        for j,y in enumerate(right):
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
        pp=powers(series,n,N)
        for i in range(N+1): out[i]+=coef*pp[i]
    return out

def total(polys,series,N):
    return sp.expand(sum(compose(p,series,N-i)[N-i]
                         for i,p in enumerate(polys) if i<=N))

def implicit_branch(poly,svar,xvar,x0,N,deriv0):
    ps=coeff_lists(poly,svar,xvar)
    branch=[x0]
    for n in range(1,N+1):
        branch.append(sp.cancel(-total(ps,branch,n)/deriv0))
    return branch

branch=implicit_branch(H,s,w,-r,6,-2*b*r)
ks=coeff_lists(K,s,w)
kcoef={n:sp.factor(total(ks,branch,n)) for n in range(7)}
assert kcoef[0] == 0 and kcoef[1] == 0

P2=(4*C2**2*r**2+16*C2*r**4-8*a**3*b*r-8*a**2*b*r**3
    -8*a**2*b*r-16*a*b*r**3+b**2-8*b*r**5+16*r**6)
assert sp.factor(kcoef[2]-P2/(4*b*r)) == 0

# Primitive coefficient numerators P2,...,P6.
P={}
for n in range(2,7):
    num,_=sp.fraction(sp.cancel(kcoef[n]))
    _,prim=sp.Poly(sp.expand(num),C2,a,b,r,domain=sp.QQ).primitive()
    P[n]=sp.factor(prim.as_expr())
assert sp.expand(P[2]-P2) == 0

# Eliminate C2 against P2. Only legal factors b,r are stripped.
expected={3:(4,16,64),4:(8,22,165),5:(10,28,306),6:(12,34,514)}
Fres={}
for n,(rpow,tdeg,nterms) in expected.items():
    rr=sp.factor(sp.resultant(P[2],P[n],C2))
    pp=sp.Poly(sp.expand(rr),a,b,r)
    vb=min(mon[1] for mon,_ in pp.terms())
    vr=min(mon[2] for mon,_ in pp.terms())
    assert vb==2 and vr==rpow
    core=sp.cancel(rr/(b**vb*r**vr))
    _,prim=sp.Poly(sp.expand(core),a,b,r,domain=sp.QQ).primitive()
    core=sp.factor(prim.as_expr())
    cp=sp.Poly(core,a,b,r,domain=sp.QQ)
    assert cp.total_degree()==tdeg and len(cp.terms())==nterms
    Fres[n]=core

for i,jj in ((3,4),(3,5),(3,6),(4,5),(4,6),(5,6)):
    gg=sp.gcd(sp.Poly(Fres[i],a,b,r,domain=sp.QQ),
              sp.Poly(Fres[jj],a,b,r,domain=sp.QQ))
    assert gg.total_degree()==0

# ---------------------------------------------------------------------------
# Part C: split-simple allocation from the already checked R30 note-01 system.
spec=importlib.util.spec_from_file_location(
    "r30_ledger", HERE/"check_four_two_allocation_ledger.py")
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load check_four_two_allocation_ledger.py")
ledger=importlib.util.module_from_spec(spec)
spec.loader.exec_module(ledger)

AA,TT,XX=ledger.A,ledger.T,ledger.X
R6,R7,R8=ledger.R[6],ledger.R[7],ledger.R[8]
Hlin=TT*XX+2*TT+1
Cc=(8*AA**3+2*AA**2*TT+8*AA**2-4*AA*TT-8*AA-TT**2-6*TT-6)


def associated(f,g,gens):
    pf=sp.Poly(sp.expand(f),*gens,domain=sp.QQ)
    pg=sp.Poly(sp.expand(g),*gens,domain=sp.QQ)
    return pf.monic()==pg.monic()


def split_resultant(f,g,tpow,cpow,fp):
    rr=sp.factor(sp.resultant(f,g,XX))
    coeff,factors=sp.factor_list(rr)
    gotT=gotC=0
    leftovers=[]
    for fac,ex in factors:
        if associated(fac,TT,(AA,TT)):
            gotT+=ex
        elif associated(fac,Cc,(AA,TT)):
            gotC+=ex
        else:
            leftovers.extend([fac]*ex)
    assert gotT==tpow and gotC==cpow
    G=sp.expand(sp.prod(leftovers))
    _,prim=sp.Poly(G,AA,TT,domain=sp.QQ).primitive()
    G=sp.factor(prim.as_expr())
    p=sp.Poly(G,AA,TT,domain=sp.QQ)
    assert (p.total_degree(),p.degree(AA),p.degree(TT),len(p.terms()))==fp
    return G

G67=split_resultant(R6,R7,22,4,(24,22,15,213))
G68=split_resultant(R6,R8,31,6,(31,31,20,376))
G78=split_resultant(R7,R8,37,6,(34,32,21,420))
for f,g in ((G67,G68),(G67,G78),(G68,G78)):
    assert sp.gcd(sp.Poly(f,AA,TT,domain=sp.QQ),
                  sp.Poly(g,AA,TT,domain=sp.QQ)).total_degree()==0

# Reduce a polynomial in X coefficientwise modulo C(A,T), over Q(T).
KT=sp.QQ.frac_field(TT)
Cp=sp.Poly(Cc,AA,domain=KT)
def redC(expr):
    num,den=sp.fraction(sp.cancel(expr))
    rem=sp.Poly(num,AA,domain=KT).rem(Cp).as_expr()
    return sp.cancel(rem/den)

def redX(poly):
    p=sp.Poly(sp.expand(poly),XX)
    return sp.cancel(sum(redC(coef)*XX**deg for (deg,),coef in p.terms()))

def degree_two_subres(f,g):
    for q in sp.subresultants(f,g,XX):
        if sp.Poly(q,XX).degree()==2:
            return q
    raise AssertionError("missing degree-two subresultant")

def strip_T(expr):
    expr=sp.cancel(expr)
    num,den=sp.fraction(expr)
    assert XX not in num.free_symbols and XX not in den.free_symbols
    pp=sp.Poly(sp.expand(num),AA,TT,domain=sp.QQ)
    vt=min(mon[1] for mon,_ in pp.terms())
    num=sp.cancel(num/TT**vt)
    _,prim=sp.Poly(sp.expand(num),AA,TT,domain=sp.QQ).primitive()
    return sp.factor(prim.as_expr()),vt

S67=redX(degree_two_subres(R6,R7))
S68=redX(degree_two_subres(R6,R8))
q67=sp.cancel(S67/Hlin**2)
q68=sp.cancel(S68/Hlin**2)
assert XX not in q67.free_symbols and XX not in q68.free_symbols
F67,v67=strip_T(q67)
F68,v68=strip_T(q68)
assert v67==17 and v68==26
assert sp.Poly(F67,AA,TT).degree(AA)==2
assert sp.Poly(F68,AA,TT).degree(AA)==2

RA=sp.factor(sp.resultant(Cc,F67,AA))
RB=sp.factor(sp.resultant(Cc,F68,AA))
pa=sp.Poly(RA,TT,domain=sp.QQ)
pb=sp.Poly(RB,TT,domain=sp.QQ)
assert sp.gcd(pa,pb).monic().degree()==0

print("PASS R30 open [4,2] allocation compression")
print("(2,0) C0=0: branch-complete I_a=7+nu, rho=0 gives I_a=9")
print("(2,0) rho!=0: P2..P6 eliminate C2 to four explicit coprime residuals")
print("(1,1): common cubic resultant component excluded; generic plane system is zero-dimensional")
