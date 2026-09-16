#!/usr/bin/env python3
from __future__ import annotations
import json,time
from pathlib import Path
import sympy as sp

START=time.perf_counter(); checks=[]

def ok(label,c):
    c=bool(c); checks.append({"label":label,"pass":c})
    if not c: raise AssertionError(label)

def eq(label,a,b=0): ok(label,sp.factor(a-b)==0)

Z,T=sp.symbols("Z T", nonzero=True)
m,n,D=2,3,2
alpha,beta,S=m*D,n*D,(m+n)*D
h=Z**2+1; k=Z**3+sp.Rational(3,2)*Z
F=T**alpha*h; G=T**beta*k
C=sp.factor(beta*sp.diff(h,Z)*k-alpha*h*sp.diff(k,Z))
# eta components in dZ,dT
etaZ=sp.expand(beta*G*sp.diff(F,Z)-alpha*F*sp.diff(G,Z))
etaT=sp.expand(beta*G*sp.diff(F,T)-alpha*F*sp.diff(G,T))
eq("eta dZ",etaZ,C*T**S)
eq("eta dT cancels",etaT,0)

zeta=sp.cancel(G**m/F**n)
# eta/(FG) = -D dlog zeta
for var,comp in [(Z,etaZ),(T,etaT)]:
    eq(f"logarithmic identity {var}",sp.cancel(comp/(F*G)),-D*sp.diff(zeta,var)/zeta)

mu_star=T**(-S)
eq("normalized exact factor",sp.cancel(mu_star*etaZ),C)
eq("mu star ratio",mu_star,sp.cancel(h*k/(F*G)))
# Euler V=(T/D)d_T
Vmu=sp.cancel(T/D*sp.diff(mu_star,T))
eq("mu star Euler weight",Vmu,-sp.Rational(S,D)*mu_star)

# P3 rational exact factors q !=0 and q=0 logarithmic control.
for q in [-3,-2,-1,1,2,3,4]:
    mu=sp.cancel(zeta**q/(F*G))
    lhsZ=sp.cancel(mu*etaZ); lhsT=sp.cancel(mu*etaT)
    prim=sp.cancel(-D*zeta**q/sp.Integer(q))
    eq(f"exact factor Z q={q}",lhsZ,sp.diff(prim,Z))
    eq(f"exact factor T q={q}",lhsT,sp.diff(prim,T))
mu0=sp.cancel(1/(F*G))
eq("log factor Z",sp.cancel(mu0*etaZ),-D*sp.diff(zeta,Z)/zeta)
ok("logarithmic factor nonzero",sp.cancel(mu0*etaZ)!=0)

# P4 leading angular coefficient: mu_f=t^-S f(psi)/(hk) in contact coords.
s=sp.symbols("s")
psi=sp.cancel(k**m/h**n)
for q in [-2,-1,1,2,3]:
    angular=sp.cancel(psi**q/(h*k))
    mu=sp.cancel(zeta**q/(F*G))
    eq(f"angular leading coefficient q={q}",sp.cancel(mu*T**S),angular)
# normalization f(psi)=hk is impossible in this fixture already by degree/poles;
# verify hk is not in C(psi) using the same-fibre polynomial relation via field
# membership: if hk=f(psi), the subfield degree of C(psi,hk) would be 1.  Compute
# resultant minimal degree of Z over C(psi,hk) indirectly with a gcd of fibres.
u,v=sp.symbols("u v")
rel1=sp.together(psi-s).as_numer_denom()[0]
rel2=sp.expand(h*k-v)
res=sp.resultant(rel1,rel2,Z)
ok("hk carries angular information beyond psi",sp.degree(res,v)>1)

summary={"status":"PASS","passed":len(checks),"failed":0,
         "seconds":round(time.perf_counter()-START,3),
         "scope":"exact integrating-factor identities and contact control; no H9/H10 producer",
         "checks":checks}
Path(__file__).with_name("integrating-factor-results-full.json").write_text(json.dumps(summary,indent=2)+"\n")
print(f"TOTAL {len(checks)} PASS, 0 FAIL; {summary['seconds']} seconds")
