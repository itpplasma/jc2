#!/usr/bin/env python3
"""Exact regression for the pre-parameter face and (2,3) prefix theorems.
The unbounded proofs are in notes 02 and 03; finite tests are not substitutes.
"""
import sympy as S
import json
q,w,u,t,Z,p,x,y,s,n=S.symbols('q w u t Z p x y s n')
checks=0

def check(v):
    global checks
    assert v
    checks+=1

def br(f,g,n=2):
    return S.cancel(q**n*(S.diff(f,q)*S.diff(g,w)-S.diff(f,w)*S.diff(g,q)))

# Independent literal decoder and all three Poisson generators.
for nn in range(2,7):
    ss=1+x*y**nn
    qq=y*ss; ww=1-ss**nn
    rr=sum(S.binomial(nn,j)*x**j*y**(nn*(j-1)) for j in range(1,nn+1))
    jac=lambda a,b:S.expand(S.diff(a,x)*S.diff(b,y)-S.diff(a,y)*S.diff(b,x))
    check(S.expand(qq**nn*rr-ww*(ww-1))==0)
    check(S.expand(jac(qq,ww)-nn*qq**nn)==0)
    check(S.expand(jac(qq,rr)-nn*(2*ww-1))==0)
    check(S.expand(jac(ww,rr)-nn**2*qq**(nn-1)*rr)==0)

# All-order identities are indexed symbolically in the note.
# Test complete polynomial blowups with an arbitrary p-dependent later row.
for ell in range(1,6):
    for h in range(ell):
        e=2*ell-h
        A=(w-2)**ell*(w+1)
        B=(w-2)**h*(2*w+1)
        C=w**2+3*w+1
        literal=A**2+u*B+u**2*(C-p)+u**3*w*(w-1)
        blown=S.expand(literal.subs({u:t**e,w:2+t*Z})/t**(2*ell))
        check(S.denom(S.cancel(blown))==1)
        face=S.expand(blown.subs(t,0))
        check(S.expand(face-Z**h*(9*Z**e+5))==0)
        # Derivative is nonzero at every nonzero root, without algebraic root sampling.
        check(S.rem(S.diff(face,Z),9*Z**e+5,Z)!=0)
        check(S.gcd(S.diff(face,Z),9*Z**e+5,Z)==1)
        for nn in range(2,7):
            order=(nn+1)*e-2*ell
            check(order>0)
            check(order==2*nn*ell-(nn+1)*h)

# Universal top-row identity, with completely arbitrary angular functions.
R=S.Function('R')(w); A=S.Function('A')(w)
C=S.Function('C')(w); D=S.Function('D')(w)
lam,mu=S.symbols('lam mu')
SS=q*R+A
F=SS**2+C+D/q
G=SS**3+(S.Rational(3,2)*C+lam)*SS+mu+S.Rational(3,2)*R*D
BB=S.expand(br(F,G))
for k in range(3,7):
    check(S.simplify(BB.coeff(q,k))==0)

# Exact Laurent falsifier, including ALL bracket rows and generic-degree cubic.
f=q**2*w**2+1/q
ge=-S.Rational(2,3)*q**3*w**3-w
check(br(f,ge)==1)
fu=(w/u)**2+u; gu=-S.Rational(2,3)*(w/u)**3-w
check(S.cancel(S.diff(fu,u)*S.diff(gu,w)-S.diff(fu,w)*S.diff(gu,u))==-1)
ff=s**2+u; gg=s**3/3-ff*s
check(S.expand(s**3-3*ff*s-3*gg)==0)
check(S.simplify(ff.subs({s:0,u:1}))==1)
check(S.simplify(gg.subs({s:0,u:1}))==0)
check(S.simplify(ff.subs({s:S.sqrt(3),u:-2}))==1)
check(S.simplify(gg.subs({s:S.sqrt(3),u:-2}))==0)
# The offending negative row is 1/q; it is not T-divisible.
check(S.rem(S.Integer(1),w*(w-1),w)==1)
# First parameter-dependent face, not a constant-unit root.
check(S.expand((w*w+u**3-p*u*u).subs({u:t,w:t*Z})/t**2)==Z**2-p+t)

# Exact boundary cubic elimination and finite-line nodality guard.
c=S.symbols('c')
pp=s*s+c; gp=s**3+(S.Rational(3,2)*c+lam)*s+mu
check(S.expand((gp-mu)**2-(pp-c)*(pp+c/2+lam)**2)==0)
check(S.diff(gp,s).subs(s,0)==S.Rational(3,2)*c+lam)
print(json.dumps({'status':'PASS','assertions':checks,
    'scope':'exact formulas and finite regressions; universal proofs in notes 02 and 03'},indent=2))
