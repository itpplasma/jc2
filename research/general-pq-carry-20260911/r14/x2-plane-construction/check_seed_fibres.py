#!/usr/bin/env python3
"""Exact finite identity checks for the seed and the affine-fibre proof.
The all-parameter geometric proof is in 01-seed-and-affine-fibres.md.
"""
import hashlib
import json
from pathlib import Path
import sys
import sympy as s

x, y, z, t, v, C, a, b, c, r = s.symbols('x y z t v C a b c r')
u = 1 + x*y
gamma = 2-3*x*y-x**2*z
F = s.Matrix([u**3*z+y**2*u*(4+3*x*y),
              y+3*x*u**2*z+3*x*y**2*(4+3*x*y),
              2*x-3*x**2*y-x**3*z])
checks = []
def zero(name, expr):
    assert s.cancel(s.expand(expr)) == 0, (name, expr)
    checks.append(name)

zero('native determinant -2', F.jacobian([x,y,z]).det()+2)
w = gamma*u
p = -3*w**2+4*w
q = -w**3+w**2
zero('factorization C', F[2]-gamma*x)
zero('factorization P', F[1]*gamma*x-p-2*gamma)
zero('factorization Q', F[0]*(gamma*x)**2-q-gamma*w)
points = [(0,0,-s.Rational(1,4)), (1,-s.Rational(3,2),s.Rational(13,2)),
          (-1,s.Rational(3,2),s.Rational(13,2))]
for i, pt in enumerate(points):
    hit = F.subs(dict(zip([x,y,z],pt)))
    for j, target in enumerate([-s.Rational(1,4),0,0]):
        zero(f'collision {i} component {j}', hit[j]-target)
assert len(set(points)) == 3
checks.append('three distinct points')

# Independent rational-chart identity and inverse, not numerical samples.
phi = s.Matrix([1/v,t-v,5*v**2-3*t*v-C*v**3])
psi = s.Matrix([y+1/x,1/x,F[2]])
for i, value in enumerate([t,v,C]):
    zero(f'chart right inverse {i}',psi[i].subs(dict(zip([x,y,z],phi)), simultaneous=True)-value)
for i, value in enumerate([x,y,z]):
    zero(f'chart left inverse {i}',phi[i].subs(dict(zip([t,v,C],psi)), simultaneous=True)-value)
Fc = s.Matrix([t**2+t*v-C*t**3,4*t+2*v-3*C*t**2,C])
for i in range(3):
    zero(f'chart seed component {i}',F[i].subs(dict(zip([x,y,z],phi)), simultaneous=True)-Fc[i])
zero('source chart volume -v',phi.jacobian([t,v,C]).det()+v)
zero('target chart volume 2v',Fc.jacobian([t,v,C]).det()-2*v)

h = a*F[0]+b*F[1]+c*F[2]
L = a*u**3+3*b*x*u**2-c*x**3
M = h.subs(z,0)
zero('linear fibre z coefficient',s.diff(h,z)-L)
zero('root hyperbola restriction',M.subs({y:r-1/x,c:a*r**3+3*b*r**2},simultaneous=True)
     -((a*r+2*b)/x+a*r**2+4*b*r))
zero('x=0 restriction',h.subs(x,0)-(a*(z+4*y**2)+b*y))
# The normalized sweep and chain are another symbolic determinant oracle.
xx, gg, ww, CC, PP, QQ = s.symbols('xx gg ww CC PP QQ')
Sp = s.Matrix([gg*xx,-3*ww**2+4*ww+2*gg,-ww**3+ww**2+gg*ww])
zero('padded sweep determinant',Sp.jacobian([xx,gg,ww]).det()-2*gg**2)
Tw = s.Matrix([QQ/CC**2,PP/CC,CC])
zero('target twist determinant',Tw.jacobian([CC,PP,QQ]).det()+1/CC**3)
zero('source stage determinant',s.Matrix([x,gamma,w]).jacobian([x,y,z]).det()-gamma*x**3)
print(json.dumps({'status':'PASS','checks':len(checks),'names':checks,
                  'python':sys.version.split()[0],'sympy':s.__version__,
                  'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},indent=2))
