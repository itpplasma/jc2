#!/usr/bin/env python3
"""Exact checks of ordered composition, not a universal inverse certificate."""
from __future__ import annotations
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path
import sympy as s

x,y,t,u,v,tau,c=s.symbols('x y t u v tau c')
counts=Counter()

def check(name, expression):
    assert s.cancel(s.expand(expression)) == 0, (name, expression)
    counts[name] += 1

def vector_apply(vector, f):
    return s.expand(vector[0]*s.diff(f,x)+vector[1]*s.diff(f,y))

def compose(pair, values, variables=(x,y)):
    return s.Matrix([s.expand(f.subs(dict(zip(variables,values)),simultaneous=True)) for f in pair])

# Arbitrary-degree formulas are proved in result.md. These are samples.
for m,k in [(2,2),(2,3),(3,2),(3,3)]:
    a,b=t**(m-1),t**(k-1)
    P=x+a*y**m
    Q=y+b*P**k
    F=s.Matrix([P,Q])
    J=F.jacobian([x,y])
    adj=J.adjugate()
    V=-adj*F.diff(t)
    H=s.diff(b,t)*P**(k+1)/s.Integer(k+1)-s.diff(a,t)*y**(m+1)/s.Integer(m+1)
    Y=v-b*u**k
    X=u-a*Y**m
    G=s.Matrix([X,Y])
    check('unit_jacobian',J.det()-1)
    check('normalization_x',P.subs(t,0)-x)
    check('normalization_y',Q.subs(t,0)-y)
    check('zero_divergence',s.diff(V[0],x)+s.diff(V[1],y))
    check('hamiltonian_x',V[0]-s.diff(H,y))
    check('hamiltonian_y',V[1]+s.diff(H,x))
    for f in compose(G,F,(u,v))-s.Matrix([x,y]):
        check('source_inverse',f)
    for f in compose(F,G)-s.Matrix([u,v]):
        check('target_inverse',f)
    for f in G.diff(t)-compose(V,G):
        check('inverse_transport',f)
    # Check the homothety is the one for the fixed polynomial F at t=1.
    for component in F:
        ft=s.expand(component.subs(t,1).subs({x:t*x,y:t*y},simultaneous=True)/t)
        check('homothety',ft-component)

# Independent coefficient oracle for U'=U V_t: no known inverse is used here.
P=x+t*y**2
F=s.Matrix([P,y+t*P**2])
V=s.simplify(-F.jacobian([x,y]).adjugate()*F.diff(t))
Vk=[tuple(s.expand(vi).coeff(t,k) for vi in V) for k in range(4)]
@lru_cache(None)
def U(n,f):
    f=s.expand(f)
    if n == 0: return f
    return s.expand(sum(U(n-1-k,vector_apply(Vk[k],f)) for k in range(min(n-1,3)+1))/n)
expected=(x-t*(y-t*x*x)**2,y-t*x*x)
for n in range(8):
    for f,g in zip((x,y),expected):
        check('ordered_coefficient',U(n,f)-s.expand(g).coeff(t,n))

A=(y*y,s.Integer(0)); B=(s.Integer(0),x*x)
adB=B
terms=s.Matrix([0,0])
for j in range(5):
    if j <= 3: terms += t**j/s.factorial(j)*s.Matrix(adB)
    if j == 4:
        for f in adB: check('adjoint_conjugation_terminates',f)
    adB=tuple(vector_apply(A,z)-vector_apply(adB,aa) for z,aa in zip(adB,A))
for f in V+s.Matrix(A)+terms: check('right_logarithmic_derivative',f)
# The two factors do not commute.
assert vector_apply(A,vector_apply(B,y))-vector_apply(B,vector_apply(A,y)) != 0
counts['noncommuting_factors'] += 1
# Frozen t=0 generator restricts to -x^2 d/dx on x=y.
V0=Vk[0]
check('invariant_diagonal',vector_apply(V0,y-x).subs(y,x))
q=x
for n in range(1,8):
    q=vector_apply(V0,q)
    check('frozen_non_nilpotence',q.subs(y,x)-(-1)**n*s.factorial(n)*x**(n+1))
phi=c/(1+tau*c)
check('frozen_rational_flow',s.diff(phi,tau)+phi**2)
assert s.denom(s.cancel(phi)).has(tau)
counts['finite_time_pole'] += 1

report={
    'status':'PASS','checks':dict(sorted(counts.items())),
    'total_checks':sum(counts.values()),'sympy_version':s.__version__,
    'scope':'Four polynomial-family samples; ordered recursion through order seven; exact controls. General formulas are proved in result.md.',
    'independent_review':'NOT RUN','repository_ci':'NOT RUN',
    'ordered_x_coefficients':[str(U(n,x)) for n in range(8)],
    'ordered_y_coefficients':[str(U(n,y)) for n in range(8)],
}
Path(__file__).with_name('verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
