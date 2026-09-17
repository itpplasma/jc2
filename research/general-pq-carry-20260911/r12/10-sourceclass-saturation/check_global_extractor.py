#!/usr/bin/env python3
from __future__ import annotations
import json,time,math
from pathlib import Path
import sympy as sp

START=time.perf_counter(); checks=[]

def ok(label,c):
    c=bool(c); checks.append({"label":label,"pass":c})
    if not c: raise AssertionError(label)

def eq(label,a,b=0): ok(label,sp.expand(a-b)==0)

X,Y,u=sp.symbols("X Y u")

def run_fixture(name,rho,h,r,s,lams_mults,f):
    v=X**h*Y**rho
    Fu=sp.Integer(1)
    Fv=sp.Integer(1)
    E=0
    for lam,e in lams_mults:
        Fu *= (u**h-sp.Rational(lam))**e
        Fv *= (v-sp.Rational(lam))**e
        E += e
    M=sp.expand(u**r*Fu)
    S=sp.expand(u*f.subs({vv:u**h}))
    W=rho*r-h*s
    ode=sp.cancel(W*sp.diff(S,u)-(rho-h)*sp.diff(M,u)/M*S)
    ok(name+" sourced ODE constant",not ode.has(u) and ode!=0)
    C=sp.factor(ode)
    A=sp.expand(X**r*Y**s*Fv)
    B=sp.expand(X*Y*f.subs({vv:v}))
    J=sp.expand(sp.diff(A,X)*sp.diff(B,Y)-sp.diff(A,Y)*sp.diff(B,X))
    eq(name+" Darboux Jacobian",J,sp.Rational(1,h)*C*A)
    # literal chart descent X=u t^rho, Y=t^-h checked exponentwise via weights
    for term in sp.Poly(A,X,Y).terms():
        (i,j),coef=term
        eq(name+f" A weight {i},{j}",rho*i-h*j,W)
    for term in sp.Poly(B,X,Y).terms():
        (i,j),coef=term
        eq(name+f" B weight {i},{j}",rho*i-h*j,rho-h)
    # ord_0 S=1 and lowest B monomial XY
    ok(name+" extractor order one",sp.Poly(S,u).as_dict().get((1,),0)!=0 and min(k[0] for k in sp.Poly(S,u).as_dict())==1)
    ok(name+" B has XY",sp.Poly(B,X,Y).coeff_monomial(X*Y)!=0)
    # radical factors: X and all nonzero binomial factors divide B; Y if s>0
    ok(name+" X divides B",sp.rem(B,X,X)==0)
    if s>0:
        ok(name+" Y divides B",sp.rem(B,Y,Y)==0)
    for lam,e in lams_mults:
        qrem=sp.rem(B,v-sp.Rational(lam),X) if False else None
        ok(name+f" factor v-{lam} divides B",sp.cancel(B/(v-sp.Rational(lam))).is_polynomial(X,Y))
    # arithmetic endpoint
    U=r+h*E; V=s+rho*E; dT=math.gcd(U,V); alpha=U//dT; beta=V//dT
    w0=W//dT
    q=sp.degree(f,vv)
    ok(name+" integral w0",W==dT*w0)
    g=(rho-h)//w0
    ok(name+" g positive strict",0<g<dT)
    eq(name+" alpha g",1+h*q,alpha*g)
    eq(name+" beta g",1+rho*q,beta*g)
    P=sp.Poly(B,X,Y)
    exps=[ij for ij,c in P.terms()]
    top=max(exps,key=lambda ij:ij[0]+ij[1])
    ok(name+" top endpoint",top==(alpha*g,beta*g))
    return C,dT,g

vv=sp.symbols("vv")
# repeated single nonzero root, s=0, h=1
run_fixture("f1",3,1,2,0,[(1,4)],vv-1)
# h>1, repeated root pair u^2=1, s>0
run_fixture("f2",3,2,2,1,[(1,5)],vv-1)
# two distinct nonzero factors with unequal multiplicities
run_fixture("f3",3,1,2,0,[(1,5),(2,2)],(vv-1)*(vv-2))

# Generic symbolic determinant identity, without using the sourced ODE.
rho,h,r,s,W=sp.symbols("rho h r s W")
v=sp.symbols("v")
Ffun=sp.Function("F")(v); ffun=sp.Function("f")(v)
# The polynomial/logarithmic hand derivation is separately represented by
# checking the coefficient relation after substituting W=rho*r-h*s.
expr=(r-s)*ffun+(rho*r-h*s)*v*sp.diff(ffun,v)-(rho-h)*v*sp.diff(Ffun,v)/Ffun*ffun
ode=sp.expand((rho*r-h*s)*(ffun+h*v*sp.diff(ffun,v))-(rho-h)*(r+h*v*sp.diff(Ffun,v)/Ffun)*ffun)
eq("generic ODE to Jacobian bracket",ode,h*expr)

summary={"status":"PASS","passed":len(checks),"failed":0,
         "seconds":round(time.perf_counter()-START,3),
         "scope":"exact H6-extractor descent/Darboux regressions; not next-state realization",
         "checks":checks}
Path(__file__).with_name("global-extractor-results-full.json").write_text(json.dumps(summary,indent=2)+"\n")
print(f"TOTAL {len(checks)} PASS, 0 FAIL; {summary['seconds']} seconds")
