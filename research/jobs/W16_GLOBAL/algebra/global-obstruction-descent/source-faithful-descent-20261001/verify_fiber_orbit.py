#!/usr/bin/env python3
"""Independent exact line/global-orbit controls, deliberately non-Keller."""
import sympy as S
x,y,z,w,v=S.symbols('x y z w v')
def zero(f):
 assert S.expand(f)==0
# An immersed polynomial normalization can have two points in one fiber.
p=v**2-1; q=v*(v**2-1)
assert S.gcd(S.diff(p,v),S.diff(q,v))==1
for root in (-1,1):
 assert p.subs(v,root)==q.subs(v,root)==0
zero(q-v*p)
# Actual glued-surface algebra, not an assertion about a Keller normalizer.
relation=x**2*w-z*(z-1)
zero(relation.subs({x:-x,z:1-z},simultaneous=True)-relation)
zz=x**2*y; ww=y*(x**2*y-1)
zero(relation.subs({z:zz,w:ww},simultaneous=True))
assert relation.subs({x:0,z:0})==relation.subs({x:0,z:1})==0
assert S.groebner([x,z,z-1],x,z).polys[0].as_expr()==1
# Invariant outputs with a noninjective line fiber, etale at its two points.
P=y-x**2*y**2; Q=x-2*x**3*y
A=P**2-1+Q; B=P*(P**2-1)
J=S.diff(A,x)*S.diff(B,y)-S.diff(A,y)*S.diff(B,x)
for root in (-1,1):
 assert A.subs({x:0,y:root})==B.subs({x:0,y:root})==0
 assert J.subs({x:0,y:root})==2
assert S.Poly(J,x,y).total_degree()>0
print('PASS: immersed nodal line, disjoint transported affine lines, and non-Keller etale-fiber mutation.')
