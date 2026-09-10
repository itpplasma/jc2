#!/usr/bin/env python3
"""Independent exact construction and fiber-control identities for Gao's G."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sympy as s
checks=[]
def zero(label, expr):
    z=s.cancel(expr)
    if z!=0:
        raise AssertionError((label,s.factor(z)))
    checks.append(label)
x,y,z,w,X,Y,a,b,c=s.symbols('x y z w X Y a b c')
p=w**3-6*w*w+6*w
q=s.Rational(3,8)*w**4-2*w**3+s.Rational(3,2)*w*w
gamma=2-4*x*y-x*x*z
ws=gamma*(1+x*y)
G=s.Matrix([gamma*x,s.cancel((p.subs(w,ws)+2*gamma)/(gamma*x)),
            s.cancel((q.subs(w,ws)+gamma*ws)/(gamma*x)**2)])
for i in range(3):
    s.Poly(G[i],x,y,z,domain=s.QQ)
    checks.append(f'polynomial component {i}')
zero('constant Jacobian',G.jacobian([x,y,z]).det()-2)
for i,vv in enumerate([0,2*y,z/2+s.Rational(9,2)*y*y]):
    zero(f'a=0 source plane component {i}',G[i].subs(x,0)-vv)
for k,point in enumerate([(s.Rational(1,2),0,0),(-s.Rational(1,18),24,8208)]):
    for j,value in enumerate([1,0,0]):
        zero(f'quartic collision {k},{j}',G[j].subs(dict(zip([x,y,z],point)))-value)
W=w**4/4-2*w**3+3*w*w-X*w+2*Y
zero('tangent identity',W-(w*p-2*q-X*w+2*Y))
zero('derivative and removed sheet',s.diff(W,w)-(p-X))
zero('node perfect square',W.subs({X:-4,Y:s.Rational(1,2)})-(w*w-4*w-2)**2/4)
N=w*w-4*w-2
zero('first node branch image',s.rem(p+4,N,w))
zero('second node branch image',s.rem(q-s.Rational(1,2),N,w))
zero('tangent slope identity',s.diff(q,w)-w*s.diff(p,w)/2)
assert s.gcd(N,s.diff(p,w))==1
checks.append('two node tangents nonsingular')
assert s.discriminant(N,w)==24
checks.append('node parameters distinct')
# No quartic with this fixed pair of top coefficients has a quadruple root.
zero('forced quadruple root coefficient mismatch',
     s.expand((w-2)**4/4-W).coeff(w,2)-3)
# Any no-simple-root quartic is a double/double or quadruple configuration.
r,tt=s.symbols('r tt')
coeffs=s.Poly(s.expand((w*w-r*w+tt)**2/4-W),w)
zero('double-double cubic coefficient',coeffs.coeff_monomial(w**3)-(-r/2+2))
zero('double-double quadratic coefficient',coeffs.coeff_monomial(w**2)-(r*r/4+tt/2-3))
zero('double-double node values',s.expand(((w*w-r*w+tt)**2/4-W).subs({r:4,tt:-2,X:-4,Y:s.Rational(1,2)})))
# Rational inverse, verified through low-degree defining intermediates modulo W.
ga=(X-p)/2
xx=a/ga; yy=(w-ga)/a; zz=ga*(6*ga-4*w-ga*ga)/a**2
zero('reconstructed gamma',2-4*xx*yy-xx*xx*zz-ga)
zero('reconstructed tangent parameter',ga*(1+xx*yy)-w)
zero('reconstructed first scaled target',p+2*ga-X)
zero('reconstructed second scaled target',q+ga*w-Y+W/2)
result={'status':'PASS','sympy':s.__version__,'assertion_count':len(checks),
 'checks':checks,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'map_degrees':[s.Poly(f,x,y,z).total_degree() for f in G],
 'scope':'Exact polynomial map, determinant, collision, node identity and inverse intermediates. Completeness of omitted-locus classification uses the root-partition proof in report.md; no independent review.'}
print(json.dumps(result,indent=2,sort_keys=True))
