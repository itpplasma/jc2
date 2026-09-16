#!/usr/bin/env python3
"""Exact controls for the global extractor/Belyi quotient theorem."""
import math
import random
import sympy as sp

v,X,Y=sp.symbols('v X Y')
rng=random.Random(120315)
PASS=0

def ok(c,msg=''):
    global PASS
    if not c:
        raise AssertionError(msg)
    PASS+=1

# Algebraic quotient/log-derivative identities for arbitrary F,f.
for _ in range(500):
    rho=rng.randint(2,8)
    h=rng.randint(1,rho-1)
    if math.gcd(rho,h)!=1:
        continue
    r=rng.randint(1,7)
    s=rng.randint(0,r-1)
    W=rho*r-h*s; d0=rho-h
    dF=rng.randint(1,5); q=rng.randint(1,5)
    F=sum(sp.Integer(rng.randint(-3,3))*v**j for j in range(dF))+sp.Integer(rng.choice([1,2,3]))*v**dF
    f=sum(sp.Integer(rng.randint(-3,3))*v**j for j in range(q))+sp.Integer(rng.choice([1,2,3]))*v**q
    if F.subs(v,0)==0: F=sp.expand(F+1)
    if f.subs(v,0)==0: f=sp.expand(f+1)
    theta=sp.cancel(v**(r-s)*f**W/F**d0)
    lhs=sp.cancel(v*sp.diff(theta,v)/theta)
    rhs=sp.cancel((r-s)+W*v*sp.diff(f,v)/f-d0*v*sp.diff(F,v)/F)
    ok(sp.cancel(lhs-rhs)==0,'P2 algebra')

    vv=X**h*Y**rho
    A=X**r*Y**s*F.subs(v,vv)
    B=X*Y*f.subs(v,vv)
    quotient=sp.cancel(B**W/A**d0)
    ok(sp.cancel(quotient-theta.subs(v,vv))==0,'P1')

# Exact sourced one-root families, including direct Jacobian and infinity order.
valid=0
w=sp.symbols('w')
for rho in range(2,9):
  for h in range(1,rho):
    if math.gcd(rho,h)!=1: continue
    d0=rho-h
    for r in range(1,8):
      for s in range(r):
        W=rho*r-h*s
        num=(r-s)+W
        if num%d0: continue
        e=num//d0
        if e<=0: continue
        for aval in [1,2,-1,3]:
          a=sp.Integer(aval); c=sp.Integer(2)
          F=(v-a)**e; f=c*(v-a)
          lam=sp.expand((r-s)*f+W*v*sp.diff(f,v)-d0*v*(sp.diff(F,v)/F)*f)
          ok(sp.diff(lam,v)==0,'source constant')
          ok(sp.expand(lam + c*(r-s)*a)==0,'lambda value')
          vv=X**h*Y**rho
          A=X**r*Y**s*F.subs(v,vv)
          B=X*Y*f.subs(v,vv)
          jac=sp.expand(sp.diff(A,X)*sp.diff(B,Y)-sp.diff(A,Y)*sp.diff(B,X))
          ok(sp.expand(jac-lam*A)==0,'direct Darboux')
          theta=sp.cancel(v**(r-s)*f**W/F**d0)
          ok(sp.cancel(v*sp.diff(theta,v)/theta-lam/f)==0,'sourced log theta')
          # q=1, infinity should be a simple (unramified) point over third value.
          thw=sp.cancel(theta.subs(v,1/w))
          tinf=sp.limit(thw,w,0)
          ok(tinf not in (sp.oo,-sp.oo,sp.zoo),'finite nonzero infinity')
          valid+=1
ok(valid>20,('valid families',valid))

print(f'PASS {PASS}')
