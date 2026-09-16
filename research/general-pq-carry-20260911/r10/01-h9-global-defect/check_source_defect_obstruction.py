#!/usr/bin/env python3
"""Exact regression checker for 001-source-defect-obstruction.md.

Predictions P1--P7 are frozen in predictions.md BEFORE execution.
No floats, numerical root selection, or Groebner basis. Finite replay is
not a proof of a universal claim. This checker never asserts H9 closure.
Requires Python 3.10+ and SymPy. A POSIX alarm enforces a 55-second ceiling.
"""
from __future__ import annotations

import json
import signal
import time
from pathlib import Path
import sympy as sp

z, t, s, b, x, y, q = sp.symbols("z t s b x y q")
QUADRATIC = 54*b*b - 36*b + 5
START = time.perf_counter()
RESULTS: list[dict[str, object]] = []


def timeout_handler(_signum, _frame):
    raise TimeoutError("Checker exceeded its 55-second limit")


if hasattr(signal, "SIGALRM"):
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(55)


def red(expr):
    """Exact arithmetic in Q[b]/(54b^2-36b+5), hence both conjugates."""
    return sp.expand(sp.rem(sp.expand(expr), QUADRATIC, b))


def check(label: str, condition: bool) -> None:
    ok = bool(condition)
    RESULTS.append({"label": label, "pass": ok})
    print(("PASS " if ok else "FAIL ") + label, flush=True)
    if not ok:
        raise AssertionError(label)


def eq(label: str, lhs, rhs=0, algebraic: bool=False) -> None:
    value = red(lhs-rhs) if algebraic else sp.expand(lhs-rhs)
    check(label, value == 0)


def coeffs(expr, var):
    return sp.Poly(sp.expand(expr), var)


def source(h, k, m, n, D):
    return sp.expand(D*(n*sp.diff(h,z)*k-m*h*sp.diff(k,z)))


def nabla(B, gamma, U):
    return sp.expand(B*sp.diff(U,z)-gamma*sp.diff(B,z)*U)


def solve_nabla(B, gamma, rhs):
    """All coefficient rows, degree bound (14), no generic pivot."""
    rhs = sp.expand(rhs)
    if rhs == 0:
        return sp.Integer(0)
    d = sp.degree(B,z)
    exceptional = gamma*d
    bound = max(0, int(sp.degree(rhs,z))-int(d)+1)
    if exceptional.is_integer is True and exceptional >= 0:
        bound = max(bound, int(exceptional))
    u = sp.symbols(f"u0:{bound+1}")
    candidate = sum(u[i]*z**i for i in range(bound+1))
    equations = sp.Poly(nabla(B,gamma,candidate)-rhs,z).all_coeffs()
    sol = sp.linsolve(equations, u)
    if sol is sp.EmptySet or len(sol) == 0:
        return None
    row = next(iter(sol))
    # The theorem guarantees uniqueness; a free symbol is a failed regression.
    assert not any(item.free_symbols.intersection(set(u)) for item in row)
    result = sp.expand(candidate.subs(dict(zip(u,row))))
    assert nabla(B,gamma,result) == rhs
    return result


def resonance(B, qj, ej):
    """Return class representative in K[z]/B; it must be constant."""
    I = sp.integrate(qj,z)
    I = sp.expand(I-I.subs(z,0))
    Binv = sp.invert(sp.diff(B,z),B,z)
    rem = sp.rem(sp.expand(ej*Binv-I),B,z)
    return sp.expand(rem), I


# Fixtures are rebuilt from polynomials, not the predicted source/defect.
h1, k1 = z*z+1, z**3+sp.Rational(3,2)*z
h2, k2 = z**4+z, z**6+sp.Rational(3,2)*z**3+sp.Rational(3,8)
fixtures = [
    ("E1D1",2,3,1,1,h1,k1),
    ("E2D1",2,3,2,1,h2,k2),
    ("E1D2",2,3,1,2,h1,k1),
    ("scaled",2,3,1,1,2*h1,3*k1),
]
for name,m,n,E,D,h,k in fixtures:
    alpha,beta,S,M=m*D,n*D,(m+n)*D,m*n*D
    C=source(h,k,m,n,D)
    check(name+" nonzero constant source", C!=0 and not C.has(z))
    lam=sp.LC(sp.Poly(k,z))**m/sp.LC(sp.Poly(h,z))**n
    B=sp.expand(k**m-lam*h**n)
    check(name+" exact defect degree", sp.degree(B,z)==(m*n-m-n)*E+1)
    check(name+" squarefree defect", sp.degree(sp.gcd(B,sp.diff(B,z)),z)==0)
    eq(name+" defect source identity", n*sp.diff(h,z)*B-h*sp.diff(B,z),
       (C/D)*k**(m-1))

    # Genuine finite Laurent pairs, with arbitrary lower rows in BOTH entries.
    f={0:h,1:z+1,2:z*z-2, S:z**3+2}
    g={0:k,1:2-z,3:z*z+3, S:1-z}
    F=sum(value*t**(alpha-i) for i,value in f.items())
    G=sum(value*t**(beta-i) for i,value in g.items())
    J=sp.expand(sp.diff(F,z)*sp.diff(G,t)-sp.diff(F,t)*sp.diff(G,z))
    defect=sp.expand(G**m-lam*F**n)
    for j in range(1,S+3):
        fj,gj=f.get(j,0),g.get(j,0)
        U=sp.expand((beta*k*fj-alpha*h*gj)/C)
        V=sp.expand((sp.diff(h,z)*gj-sp.diff(k,z)*fj)/C)
        eq(f"{name} row {j} inverse F",sp.diff(h,z)*U+alpha*h*V,fj)
        eq(f"{name} row {j} inverse G",sp.diff(k,z)*U+beta*k*V,gj)
        R=sum((beta-j+i)*sp.diff(f.get(i,0),z)*g.get(j-i,0)
              -(alpha-i)*f.get(i,0)*sp.diff(g.get(j-i,0),z)
              for i in range(1,j))
        fp=sum(f.get(i,0)*s**i for i in range(j))
        gp=sum(g.get(i,0)*s**i for i in range(j))
        T=sp.expand(gp**m-lam*fp**n).coeff(s,j)
        actual_source=J.coeff(t,S-1-j)
        actual_defect=defect.coeff(t,M-j)
        eq(f"{name} row {j} complete source",actual_source,
           C*(sp.diff(U,z)+(S-j)*V)+R)
        eq(f"{name} row {j} complete defect",actual_defect,
           sp.diff(B,z)*U+M*B*V+T)

    # Uniform cokernel theorem, verified only at the listed finite cases.
    d=int(sp.degree(B,z))
    for j in (1,2,S-1,S+1,S+M):
        gamma=sp.Rational(S-j,M)
        N=max(4,int(sp.floor(gamma*d))+1)
        cols=[nabla(B,gamma,z**i) for i in range(N+1)]
        mat=sp.Matrix([[p.coeff(z,r) for p in cols]
                       for r in range(N+d)])
        check(f"{name} j={j} exact injective finite matrix",mat.rank()==N+1)
        check(f"{name} j={j} cokernel dimension",mat.rows-mat.rank()==d-1)
        U=z**3+2*z+7
        rhs=nabla(B,gamma,U)
        eq(f"{name} j={j} degree-adapted recovery",solve_nabla(B,gamma,rhs),U)

# The canceled leading column MUST survive the membership cutoff.
B=sp.expand(k1**2-h1**3)
gamma=sp.Rational(1,2)
eq("exceptional-column exact image",nabla(B,gamma,z),-1)
check("naive degree-zero cutoff really fails",
      sp.linsolve(sp.Poly(nabla(B,gamma,sp.Symbol('u'))+1,z).all_coeffs(),
                  [sp.Symbol('u')]) is sp.EmptySet)
eq("degree-adapted exceptional column recovered",solve_nabla(B,gamma,-1),z)

# Resonance at S=5; one attainable and one unattainable defect row.
rem,I=resonance(B,0,sp.diff(B,z))
eq("resonant kernel constant retained",rem,1)
rem,I=resonance(B,0,1)
check("resonant constant defect is obstructed",sp.degree(rem,z)>0)
U,V=z**3+7,z*z-1
qj=sp.diff(U,z)
ej=sp.diff(B,z)*U+6*B*V
rem,I=resonance(B,qj,ej)
eq("general resonance constant",rem,7)
eq("general resonance U recovered",I+rem,U)
eq("general resonance V recovered",sp.cancel((ej-sp.diff(B,z)*(I+rem))/(6*B)),V)

# Both conjugates of the R9-02 contact and its full source polynomial lift.
c=sp.Rational(4,3)
d0=sp.Rational(2,9)+sp.Rational(4,3)*b
e=sp.Rational(4,9)*b-sp.Rational(4,81)
h=z**9+z**5+b*z
k=z**12+c*z**8+d0*z**4+e
C=4*b*e
eq("R9 both roots full contact",4*sp.diff(h,z)*k-3*h*sp.diff(k,z),C,True)
check("R9 both roots source nonzero",
      sp.degree(sp.gcd(QUADRATIC,sp.together(b*e)),b)==0)
B34=red(k**3-h**4)
check("R9 actual defect degree 16",sp.degree(B34,z)==16)
eq("R9 actual leading defect scalar",B34.coeff(z,16),b*e/5,True)
# Source calculation in q,y, rebuilt by substituting x=(q+1)/y^4.
xx=(q+1)/y**4
P=xx**3*q**9+xx**2*y*q**5+b*xx*y*y*q
Q=xx**4*q**12+c*xx**3*y*q**8+d0*xx**2*y*y*q**4+e*xx*y**3
Jfull=red(y**4*(sp.diff(P,q)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,q)))
eq("R9 complete non-Keller source",Jfull,-b*e*(q+1),True)
# Exact chart source from the complete source identity and map determinant.
xt=1+t**16+z*t**11
yt=t**(-4)
jac_map=sp.expand(sp.diff(xt,z)*sp.diff(yt,t)-sp.diff(xt,t)*sp.diff(yt,z))
eq("R9 exact source map determinant",jac_map,-4*t**6)
chart_source=sp.expand((-b*e*xt*yt**4)*jac_map)
eq("R9 all source rows retained",chart_source,C*(t**6+z*t+t**(-10)),True)
# Exact normalized pair near t=infinity, used ONLY through j=7 here.
X=1+z*s**5+s**16
Z=z+s**11
fn=sp.expand(X**3*Z**9+X**2*Z**5+b*X*Z)
gn=sp.expand(X**4*Z**12+c*X**3*Z**8+d0*X**2*Z**4+e*X)
frows=[sp.expand(fn.coeff(s,j)) for j in range(8)]
grows=[sp.expand(gn.coeff(s,j)) for j in range(8)]
R7=red(sum((4-7+i)*sp.diff(frows[i],z)*grows[7-i]
           -(3-i)*frows[i]*sp.diff(grows[7-i],z) for i in range(1,7)))
eq("R9 resonance nonlinear source contribution",R7,0,True)
eq("R9 resonance F row",frows[7],0,True)
eq("R9 resonance G row",grows[7],0,True)
# Only row 5 is nonzero before row 7, so no power product has total index 7.
check("R9 resonance defect contribution vanishes",
      all(frows[j]==0 and grows[j]==0 for j in (1,2,3,4,6,7)))
check("R9 resonance passes but full source fails",
      chart_source.coeff(t,1)!=0 and chart_source.coeff(t,-10)!=0)

# Hostile premise guards, not fake entries in a contact test domain.
hc=z*z+1; kc=hc**2
eq("zero-source composition guard",4*sp.diff(hc,z)*kc-2*hc*sp.diff(kc,z),0)
AA=x*x*y*(y+1)**3; BB=x*y*(y+1)
JA=sp.expand(sp.diff(AA,x)*sp.diff(BB,y)-sp.diff(AA,y)*sp.diff(BB,x))
eq("Abhyankar actual nonconstant source",JA,AA)
check("Abhyankar is not assigned a unit constant source",JA.has(x,y))

# P8--P9: fixed-defect low-degree source rigidity, predictions appended first.
for j in (1,2,5,6,11):
    gamma=sp.Rational(5-j,6)
    for ell in (0,1,3):
        W=z**ell+2 if ell else sp.Integer(3)
        U=B*W
        V=-sp.diff(B,z)*W/6
        actual_q=sp.expand(sp.diff(U,z)+(5-j)*V)
        expected_q=sp.expand(B*sp.diff(W,z)+(1-gamma)*sp.diff(B,z)*W)
        eq(f"fixed defect j={j} ell={ell} exact source",actual_q,expected_q)
        eq(f"fixed defect j={j} ell={ell} zero defect",sp.diff(B,z)*U+6*B*V,0)
        check(f"fixed defect j={j} ell={ell} sharp degree",
              sp.degree(actual_q,z)==sp.degree(W,z)+sp.degree(B,z)-1)

# Represent arbitrary coefficients in Q[b]/QUADRATIC; inconsistency remains
# inconsistency over any extension field. Retain both conjugates together.
u=sp.symbols("a0:6")
Utrial=sum((u[2*i]+b*u[2*i+1])*z**i for i in range(3))
residual=red(nabla(B34,sp.Rational(1,6),Utrial)+B34*z)
equations=sp.Poly(residual,z,b).coeffs()
solution=sp.linsolve(equations,u)
check("R9 full fixed-Delta first-source repair is impossible",solution is sp.EmptySet)
check("R9 source degree below uniform gap",1 < int(sp.degree(B34,z))-1)

# P10--P12: canonical source of the complete input defect jet.
def divide_source_image(B0, gamma0, r0):
    dB=int(sp.degree(B0,z))
    W=sp.Integer(0)
    remainder=sp.expand(r0)
    while remainder!=0 and sp.degree(remainder,z)>=dB-1:
        ell=int(sp.degree(remainder,z))-dB+1
        coefficient=sp.LC(sp.Poly(remainder,z))/(sp.LC(sp.Poly(B0,z))*(ell+(1-gamma0)*dB))
        term=coefficient*z**ell
        W+=term
        remainder=sp.expand(remainder-(B0*sp.diff(term,z)+(1-gamma0)*sp.diff(B0,z)*term))
    return sp.expand(W),remainder


def canonical_jet(h0,k0,m0,n0,D0,lam0,drows,N):
    aa,bb,SS,MM=m0*D0,n0*D0,(m0+n0)*D0,m0*n0*D0
    CC=source(h0,k0,m0,n0,D0)
    BB=sp.expand(k0**m0-lam0*h0**n0)
    Bp=sp.diff(BB,z)
    inv=sp.invert(Bp,BB,z)
    fs,gs,rhos=[h0],[k0],[CC]
    for j0 in range(1,N+1):
        RR=sum((bb-j0+i)*sp.diff(fs[i],z)*gs[j0-i]
               -(aa-i)*fs[i]*sp.diff(gs[j0-i],z) for i in range(1,j0))
        fp=sum(fs[i]*s**i for i in range(j0))
        gp=sum(gs[i]*s**i for i in range(j0))
        TT=sp.expand(gp**m0-lam0*fp**n0).coeff(s,j0)
        ee=sp.expand(drows.get(j0,0)-TT)
        U0=sp.rem(sp.expand(ee*inv),BB,z)
        V0,divrem=sp.div(sp.expand(ee-Bp*U0),MM*BB,z)
        assert divrem==0
        r0=sp.expand(RR/CC+sp.diff(U0,z)+(SS-j0)*V0)
        W,remainder=divide_source_image(BB,sp.Rational(SS-j0,MM),r0)
        U=sp.expand(U0-BB*W)
        V=sp.expand(V0+Bp*W/MM)
        fs.append(sp.expand(sp.diff(h0,z)*U+aa*h0*V))
        gs.append(sp.expand(sp.diff(k0,z)*U+bb*k0*V))
        rhos.append(sp.expand(CC*remainder))
    return fs,gs,rhos

for j0 in (1,2,5,6,11):
    gamma0=sp.Rational(5-j0,6)
    r0=z**8+2*z**3+7
    W,r=divide_source_image(B,gamma0,r0)
    eq(f"canonical source division j={j0}",
       B*sp.diff(W,z)+(1-gamma0)*sp.diff(B,z)*W+r,r0)
    check(f"canonical division remainder j={j0}",r==0 or sp.degree(r,z)<sp.degree(B,z)-1)

for case,drows in [("arbitrary",{1:z**3+2*z,2:z*z+1,3:1,5:z}),
                   ("homogeneous",{}),
                   ("angular-rescaling",{1:-sp.Rational(3,2)*z*z,2:-sp.Rational(3,4)*z*z})]:
    fs,gs,rhos=canonical_jet(h1,k1,2,3,1,1,drows,5)
    FF=sum(fs[i]*t**(2-i) for i in range(6))
    GG=sum(gs[i]*t**(3-i) for i in range(6))
    JJ=sp.expand(sp.diff(FF,z)*sp.diff(GG,t)-sp.diff(FF,t)*sp.diff(GG,z))
    DD=sp.expand(GG**2-FF**3)
    for j0 in range(1,6):
        eq(f"canonical {case} defect row {j0}",DD.coeff(t,6-j0),drows.get(j0,0))
        eq(f"canonical {case} source row {j0}",JJ.coeff(t,4-j0),rhos[j0])
        check(f"canonical {case} source bound {j0}",rhos[j0]==0 or sp.degree(rhos[j0],z)<1)
    if case=="homogeneous":
        check("homogeneous defect is NOT excluded",all(v==0 for v in fs[1:]+gs[1:]+rhos[1:]))
    if case=="angular-rescaling":
        fp=sp.expand(h1.subs(z,z*(1+s)))
        gp=sp.expand(k1.subs(z,z*(1+s)))
        for j0 in range(1,6):
            eq(f"canonical finite source control F {j0}",fs[j0],fp.coeff(s,j0))
            eq(f"canonical finite source control G {j0}",gs[j0],gp.coeff(s,j0))
        eq("canonical control cannot repair its first constant source",rhos[1],-3)
        check("canonical finite control has no other source rows",all(v==0 for v in rhos[2:]))

if hasattr(signal,"SIGALRM"):
    signal.alarm(0)
summary={"status":"PASS", "passed":len(RESULTS),"failed":0,
         "seconds":round(time.perf_counter()-START,3),
         "scope":"finite exact regressions, not H9 or a universal proof",
         "checks":RESULTS}
Path(__file__).with_name("checker-results.json").write_text(json.dumps(summary,indent=2)+"\n")
print(f"TOTAL {len(RESULTS)} PASS, 0 FAIL; {summary['seconds']} seconds")
