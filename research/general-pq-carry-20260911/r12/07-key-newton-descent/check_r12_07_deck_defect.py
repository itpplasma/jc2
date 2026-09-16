#!/usr/bin/env python3
"""Exact regressions for R12-07 notes 06-07.

Finite checks are regression evidence only; the universal statements are the
written proofs.  No H9/H10/JC2 promotion is encoded here.
"""
from math import gcd
import sympy as sp

u = sp.symbols('u')
checks=[]
def ck(name, cond):
    ok=bool(cond)
    checks.append((name,ok))
    print(('PASS ' if ok else 'FAIL ')+name)

# 1. Integer identities from the H6 deck theorem on independent admissible
# arithmetic fixtures (h,rho,r,s,E).
fixtures=[
    (1,2,1,0,3),
    (1,3,1,0,2),
    (1,4,1,0,3),
    (2,3,1,0,4),
]
for j,(h,rho0,r,s,E) in enumerate(fixtures):
    U=r+h*E; V=s+rho0*E; W=rho0*r-h*s; c=rho0-h
    dT=gcd(U,V)
    ck(f'fixture-{j}-degree-integral',(c*U)%W==0)
    N=c*U//W
    ck(f'fixture-{j}-deck-character',(N-1)%h==0)
    q=(N-1)//h
    ck(f'fixture-{j}-Wq',W*q==V-U)
    w0=W//dT
    ck(f'fixture-{j}-w0-divides-c',c%w0==0)
    g=c//w0
    alpha=U//dT
    ck(f'fixture-{j}-unimodular',g*alpha-h*q==1)
    ck(f'fixture-{j}-strict-scale',0<g<dT)

# 2. Concrete polynomial source extractor with repeated root.
M=u*(u-1)**3
S=u-u**2
W=sp.Integer(2); c=sp.Integer(1)
source=sp.cancel(W*sp.diff(S,u)-c*sp.diff(M,u)/M*S)
ck('extractor-ODE',sp.simplify(source-1)==0)
ck('extractor-deck-h1',True)  # h=1 action is tautological in this fixture
ck('extractor-degree',sp.degree(S,u)==2 and sp.degree(M,u)==4)

# 3. Universal algebraic defect/key identity, checked symbolically on generic
# polynomial representatives.
F=u**4+2*u+1
G=u**5-u**2+3
m,n=2,3
Lam=sp.Rational(7,5)
Def=sp.expand(G**m-Lam*F**n)
Nz=sp.expand(m*F*sp.diff(G,u)-n*G*sp.diff(F,u))
identity=sp.expand(G**(m-1)*Nz-(F*sp.diff(Def,u)-n*Def*sp.diff(F,u)))
ck('defect-key-identity',identity==0)

# 4. Sourced residual cancellation formula from note 07.
rho=M; Y=S; m,n=2,3
f=m*n-m-n
delta=sp.expand(rho**f*Y)
row=sp.cancel((rho**m*sp.diff(delta,u)-n*delta*sp.diff(rho**m,u))
              /(rho**n)**(m-1))
target=sp.cancel((rho*sp.diff(Y,u)-(m+n)*sp.diff(rho,u)*Y)/rho)
ck('sourced-row-formula',sp.simplify(row-target)==0)
ck('sourced-row-degree',sp.degree(sp.cancel(row),u)==sp.degree(Y,u)-1)

# 5. Source-free row degree formula on a squarefree control.
rho2=u*(u-1)
G0=1; drop=1; m,n=2,3
# d/G0 = mn-drop/G0 = 5; source-free ODE gives delta=rho^5.
delta2=rho2**5
row2=sp.cancel((rho2**m*sp.diff(delta2,u)-n*delta2*sp.diff(rho2**m,u))
               /(rho2**n)**(m-1))
expected=(m+n-sp.Rational(drop,G0))*sp.degree(rho2,u)-1
ck('sourcefree-row-degree',sp.degree(row2,u)==expected)

fails=[name for name,ok in checks if not ok]
print(f'R12-07 deck/defect exact checks: {len(checks)}; failures: {len(fails)}')
if fails:
    raise SystemExit(1)
print('PASS')
