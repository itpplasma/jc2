#!/usr/bin/env python3
"""Exact finite identities only; not a universal JC2 prover.

Requires SymPy. Run from any directory. All identities use rational
arithmetic; finite-field checks use coefficient reduction, not the ordinary
(nonfaithful) characteristic-p representation of a Weyl algebra.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sympy as sp

checks: list[str] = []
def zero(name: str, expression: sp.Expr) -> None:
    numerator = sp.cancel(expression).as_numer_denom()[0]
    if sp.expand(numerator) != 0:
        raise AssertionError(f"{name}: {sp.factor(numerator)}")
    checks.append(name)

x, y, z = sp.symbols('x y z')
a, b, c, t = sp.symbols('a b c t')
h = 1+x*y
T = sp.Matrix([h**3*z+y**2*h*(4+3*x*y),
               y+3*x*h**2*z+3*x*y**2*(4+3*x*y),
               2*x-3*x**2*y-x**3*z])
J = T.jacobian([x,y,z])
zero('original determinant -2', J.det()+2)
points = [(0,0,-sp.Rational(1,4)),
          (1,-sp.Rational(3,2),sp.Rational(13,2)),
          (-1,sp.Rational(3,2),sp.Rational(13,2))]
for i, point in enumerate(points):
    for j, expected in enumerate([-sp.Rational(1,4),0,0]):
        zero(f'collision {i} component {j}', T[j].subs(dict(zip([x,y,z],point)))-expected)

A,B,C = T
root = y+1/x
g = c*t**3-2*t**2+b*t-2*a
gp = sp.diff(g,t)
sub = {a:A,b:B,c:C,t:root}
zero('cubic field relation', g.subs(sub, simultaneous=True))
zero('cubic derivative 2/x', gp.subs(sub, simultaneous=True)-2/x)
zero('cubic discriminant', sp.discriminant(g,t) - (4*b*b-4*c*b**3-64*a+72*a*b*c-108*a*a*c*c))

w = h*(2-3*x*y-x*x*z)
v = -h*(y+3*x*y*y+x*z+x*x*y*z)
zero('integral generator w', w-C*root)
zero('integral generator v', v-(C*root**2-2*root))
zero('multiplication w^2', w*w-2*w-C*v)
zero('multiplication wv', w*v+B*w-2*A*C)
zero('multiplication v^2', v*v+B*v-2*A*w+4*A)
zero('source y already integral', y+(B+3*v)/2)
Mw = sp.Matrix([[0,0,2*a*c],[1,2,-b],[0,c,0]])
Mv = sp.Matrix([[0,2*a*c,-4*a],[0,-b,2*a],[1,0,-b]])
I = sp.eye(3)
for name, matrix in [('w2',Mw*Mw-2*Mw-c*Mv),
                     ('wv',Mw*Mv+b*Mw-2*a*c*I),
                     ('v2',Mv*Mv+b*Mv-2*a*Mw+4*a*I),
                     ('commuting multiplication',Mw*Mv-Mv*Mw)]:
    for i, entry in enumerate(matrix): zero(f'matrix {name} entry {i}',entry)
G = sp.Matrix([[3,2,-2*b],[2,4-2*b*c,6*a*c-2*b],[-2*b,6*a*c-2*b,2*b*b-8*a]])
matrices = [I,Mw,Mv]
for i in range(3):
    for j in range(3): zero(f'trace entry {i},{j}',G[i,j]-sp.trace(matrices[i]*matrices[j]))
Delta = 4*b*b-4*c*b**3-64*a+72*a*b*c-108*a*a*c*c
zero('normalization trace discriminant', G.det()-Delta)
zero('chart a reconstruction', (t/x+t*t-c*t**3)*2-(c*t**3-2*t*t+(2/x+4*t-3*c*t*t)*t))
chart = {y:t-1/x,z:(5*x-3*x*x*t-c)/x**3}
for i,expected in enumerate([t/x+t*t-c*t**3,2/x+4*t-3*c*t*t,c]):
    zero(f'Laurent chart {i}',T[i].subs(chart,simultaneous=True)-expected)
U = x*x*y*z+3*x*y*y+x*z+y
zero('unit identity on b=0', x*B+2*(h-1)-3*x*h*U)

# Triangular automorphism compositions: actual four inverse equations.
r,s = sp.symbols('r s')
for m,n in [(1,1),(2,3),(5,2)]:
    P=x+y**m
    Q=y+P**n
    g2=s-r**n
    g1=r-g2**m
    zero(f'positive {m},{n}: g1F',g1.subs({r:P,s:Q},simultaneous=True)-x)
    zero(f'positive {m},{n}: g2F',g2.subs({r:P,s:Q},simultaneous=True)-y)
    zero(f'positive {m},{n}: Pg',P.subs({x:g1,y:g2},simultaneous=True)-r)
    zero(f'positive {m},{n}: Qg',Q.subs({x:g1,y:g2},simultaneous=True)-s)
for p in [2,3,5,7]:
    f=x-x**p
    assert sp.Poly(sp.diff(f,x)-1,x,modulus=p).is_zero
    assert f.subs(x,0)==f.subs(x,1)==0
    checks.extend([f'Artin-Schreier Jacobian p={p}', f'Artin-Schreier collision p={p}'])

report = {
    'status':'PASS', 'assertions':len(checks),
    'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'sympy_version':sp.__version__,
    'scope':'Exact printed identities and finite controls only. Smoothness, normality, universal cylinder exclusion and general Keller theorems require the paper proofs.',
    'checks':checks,
}
print(json.dumps(report,indent=2,sort_keys=True))
