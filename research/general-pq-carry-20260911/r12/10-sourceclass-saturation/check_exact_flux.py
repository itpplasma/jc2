#!/usr/bin/env python3
from __future__ import annotations
import json, time
from pathlib import Path
import sympy as sp

START=time.perf_counter()
x,y,z,t,s,eps,aH=sp.symbols("x y z t s eps aH")
checks=[]

def ok(label,cond):
    value=bool(cond)
    checks.append({"label":label,"pass":value})
    if not value:
        raise AssertionError(label)

def eq(label,lhs,rhs=0):
    ok(label,sp.expand(lhs-rhs)==0)

def jac(F,G,u=x,v=y):
    return sp.expand(sp.diff(F,u)*sp.diff(G,v)-sp.diff(F,v)*sp.diff(G,u))

def dual(expr):
    p=sp.Poly(sp.expand(expr),eps)
    return sp.expand(p.coeff_monomial(1)+eps*p.coeff_monomial(eps))

def radial_primitive(a,b):
    integrand=sp.expand(x*a.subs({x:s*x,y:s*y})+y*b.subs({x:s*x,y:s*y}))
    return sp.expand(sp.integrate(integrand,(s,0,1)))

# P1: exact polynomial primitive for several Keller pairs.
pairs=[]
P=x+y**2; Q=y+P**3
pairs.append(("triangular",P,Q,sp.Integer(1)))
pairs.append(("linear",2*x+3*y,5*x+7*y,sp.Integer(-1)))
P=x+y**3; Q=2*y+5*P**2
pairs.append(("scaled-triangular",P,Q,sp.Integer(2)))
for name,P,Q,kappa in pairs:
    eq(name+" Keller source",jac(P,Q),kappa)
    aa=sp.expand(P*sp.diff(Q,x))
    bb=sp.expand(P*sp.diff(Q,y)-kappa*x)
    eq(name+" closed one-form",sp.diff(bb,x)-sp.diff(aa,y),0)
    R=radial_primitive(aa,bb)
    eq(name+" primitive dx",sp.diff(R,x),aa)
    eq(name+" primitive dy",sp.diff(R,y),bb)

# P2: actual radial centre has no correction residue; illegal t^H centre does.
for H,R in [(1,3),(2,5),(4,9)]:
    A=3+2*t**(R+1)-5*t**(R+4)
    X=sp.expand(A+z*t**R); Y=t**(-H)
    corr=sp.expand(X*sp.diff(Y,t))
    eq(f"legal centre residue H={H} R={R}",corr.coeff(t,-1),0)
    A_bad=sp.expand(A+aH*t**H)
    corr_bad=sp.expand((A_bad+z*t**R)*sp.diff(Y,t))
    eq(f"illegal centre residue H={H} R={R}",corr_bad.coeff(t,-1),-H*aH)

# P3: pull back actual polynomial Keller pairs through legal radial charts.
for pidx,(name,P,Q,kappa) in enumerate(pairs):
    H=1+pidx; R=H+2+pidx
    A=1+2*t**(R+1)+t**(R+3)
    X=sp.expand(A+z*t**R); Y=t**(-H)
    F=sp.expand(P.subs({x:X,y:Y})); G=sp.expand(Q.subs({x:X,y:Y}))
    eq(name+" pulled source",jac(F,G,z,t),-H*kappa*t**(R-H-1))
    flux=sp.expand(F*sp.diff(G,t)).coeff(t,-1)
    eq(name+" pulled polynomial flux",flux,0)

# P4: arbitrary finite radial rows: M_S' is the complete source row sigma_S.
alpha,beta=2,3; S=alpha+beta
f=[z**2+1,z+2,2*z**2-1,z**3+z,3-z,z**2+z+1]
g=[z**3+sp.Rational(3,2)*z,1-z,z**2+2,2*z**3-z,z+4,z**2-3*z]
F=sum(f[i]*t**(alpha-i) for i in range(S+1))
G=sum(g[j]*t**(beta-j) for j in range(S+1))
J=jac(F,G,z,t)
M=sum((beta-j)*f[i]*g[j] for i in range(S+1) for j in range(S+1) if i+j==S)
eq("moment derivative equals source row",sp.diff(M,z),J.coeff(t,-1))
# independently build the same row from the full convolution
sigma=sum((beta-j)*sp.diff(f[i],z)*g[j]-(alpha-i)*f[i]*sp.diff(g[j],z)
          for i in range(S+1) for j in range(S+1) if i+j==S)
eq("explicit sigmaS convolution",sp.diff(M,z),sigma)

# P5: contact coordinates give M_S=C U_S+E_S and E_S'=R_S.
h=z**2+1; k=z**3+sp.Rational(3,2)*z
C=sp.expand(beta*sp.diff(h,z)*k-alpha*h*sp.diff(k,z))
eq("contact C",C,-3)
# reuse arbitrary earlier rows but restore contact at zero
ff=[h,z+1,z**2-2,z**3+2,z-3]
gg=[k,2-z,z**2+3,1-z,z**3-z]
u0,u1,u2=sp.symbols("u0 u1 u2")
U=u0+u1*z+u2*z**2
V=z**2-2*z+1
fS=sp.expand(sp.diff(h,z)*U+alpha*h*V)
gS=sp.expand(sp.diff(k,z)*U+beta*k*V)
E=sum((i-alpha)*ff[i]*gg[S-i] for i in range(1,S))
M2=sp.expand(beta*fS*k-alpha*h*gS+E)
eq("current moment is C U plus earlier",M2,C*U+E)
Rsrc=sum((beta-S+i)*sp.diff(ff[i],z)*gg[S-i]-(alpha-i)*ff[i]*sp.diff(gg[S-i],z)
         for i in range(1,S))
eq("earlier moment derivative is nonlinear source",sp.diff(E,z),Rsrc)
eq("row-S source is derivative of flux",C*sp.diff(U,z)+Rsrc,sp.diff(C*U+E,z))
# After nonconstant U is regarded as fixed, the flux equation has unit coefficient C on u0.
eq("flux constant coefficient is C",sp.diff(C*U+E,u0),C)

# P6: local Laurent constant-source recurrence admits nonzero row-S flux over
# dual numbers: a first-order z shear at precisely drop S.
Fdual=sp.expand(t**alpha*(h.subs(z,z+eps*t**(-S))))
Gdual=sp.expand(t**beta*(k.subs(z,z+eps*t**(-S))))
Fdual=dual(Fdual); Gdual=dual(Gdual)
Jdual=dual(jac(Fdual,Gdual,z,t))
eq("dual shear complete source",Jdual,C*t**(S-1))
fluxdual=dual(sp.expand(Fdual*sp.diff(Gdual,t))).coeff(t,-1)
eq("dual shear nonzero local flux",fluxdual,C*eps)
ok("dual local flux really nonzero",fluxdual!=0)

# P5/P6 conceptual weighted-vector-field formulas.
r=sp.symbols("r", integer=True)
aa=z**3+2*z+1
# Test several concrete r!=S Hamiltonian rows.
for rr in [1,2,3,4,6,7]:
    bb=-sp.diff(aa,z)/sp.Integer(S-rr)
    # contraction coefficients: dz coefficient and dt coefficient
    dzcoef=sp.expand(-C*bb*t**(S-rr))
    dtcoef=sp.expand(C*aa*t**(S-rr-1))
    Ham=sp.expand(C*aa*t**(S-rr)/sp.Integer(S-rr))
    eq(f"Hamiltonian dz r={rr}",sp.diff(Ham,z),dzcoef)
    eq(f"Hamiltonian dt r={rr}",sp.diff(Ham,t),dtcoef)
# At r=S, a constant produces residue C*a.
cc=sp.symbols("cc")
dtcoefS=C*cc*t**(-1)
eq("row-S logarithmic flux residue",dtcoefS.coeff(t,-1),C*cc)

summary={"status":"PASS","passed":len(checks),"failed":0,
         "seconds":round(time.perf_counter()-START,3),
         "scope":"exact polynomial/Laurent regressions for flux theorem; not universal H9/H10",
         "checks":checks}
Path(__file__).with_name("exact-flux-results-full.json").write_text(json.dumps(summary,indent=2)+"\n")
print(f"TOTAL {len(checks)} PASS, 0 FAIL; {summary['seconds']} seconds")
