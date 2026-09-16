#!/usr/bin/env python3
"""Exact checks of the polynomial Poisson lift; no terminal JC2 claim."""
import json
from pathlib import Path
import sympy as s
x,y,z,t,W=s.symbols('x y z t W')
def jac(F,G):return s.expand(s.diff(F,x)*s.diff(G,y)-s.diff(F,y)*s.diff(G,x))
checks=[]
for k in range(2,6):
    for d in range(2,6):
        f=1+z**d
        H=s.integrate(f**(k-1),z)
        c=s.prod(s.Rational(d*j,d*j+1) for j in range(1,k))
        p=W*(W**d+c**d)
        numerator=s.Poly(p.subs(W,H),z)
        denominator=s.Poly(z*f**k,z)
        C,rem=s.div(numerator,denominator)
        assert rem.is_zero
        C=C.as_expr()
        assert s.rem(s.Poly(H-c*z,z),s.Poly(f,z)).is_zero
        assert s.rem(s.Poly(C-c**d/k,z),s.Poly(f,z)).is_zero
        assert s.gcd(s.Poly(H,z),s.Poly(f,z)).degree()==0
        assert s.degree(C,z)==d*d*(k-1)
        zz=x**k*y
        q=x*(1+zz**d)
        w=H.subs(z,zz)
        r=y*C.subs(z,zz)
        assert s.expand(q**k*r-p.subs(W,w))==0
        assert jac(q,w)==s.expand(q**k)
        assert jac(q,r)==s.expand(s.diff(p,W).subs(W,w))
        assert jac(w,r)==s.expand(k*q**(k-1)*r)
        checks.append({'k':k,'d':d,'field_degree':d*(k-1)+1,'C_degree':s.degree(C,z)})
q=x+x**5*y**2
w=x**2*y+x**6*y**3/3
r=y*(x**4*y**2+3)*(x**4*y**2+4)/27
colliding=[{x:1,y:0},{x:s.Rational(-1,2),y:4*s.I*s.sqrt(3)},
           {x:s.Rational(-1,2),y:-4*s.I*s.sqrt(3)}]
for a in colliding:
    assert tuple(s.simplify(f.subs(a)) for f in (q,w,r))==(1,0,0)
result={'status':'PASS','parameter_cases':len(checks),'explicit_collision_points':3,
        'cases':checks}
print(json.dumps(result,default=int,indent=2))
Path(__file__).with_name('polynomial_lift_results.json').write_text(json.dumps(result,default=int,indent=2)+'\n')
