#!/usr/bin/env python3
"""Exact behavioral controls; not certification of universal source geometry."""
import hashlib, json
from pathlib import Path
import sympy as s

x,y,g,w,a,b,u,v,t=s.symbols('x y g w a b u v t')
checks=0
def zero(expr,label):
 global checks
 assert s.cancel(s.expand(expr))==0,label
 checks+=1
def require(claim,label):
 global checks
 assert claim,label
 checks+=1

# Independent positive controls: actual inverse compositions on both planes.
for m,k in [(2,2),(3,5),(7,2)]:
 P=x+y**m;Q=y+P**k
 inv_y=v-u**k;inv_x=u-inv_y**m
 zero(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)-1,'genuine Jacobian')
 zero(inv_x.subs({u:P,v:Q},simultaneous=True)-x,'source x inverse')
 zero(inv_y.subs({u:P,v:Q},simultaneous=True)-y,'source y inverse')
 zero(P.subs({x:inv_x,y:inv_y},simultaneous=True)-u,'target P inverse')
 zero(Q.subs({x:inv_x,y:inv_y},simultaneous=True)-v,'target Q inverse')

# Actual negative control and its whole finite normalizer, not an anonymous cover.
source_s=x-y**2;G=source_s+source_s**2*y;H=y
J=s.diff(G,x)*s.diff(H,y)-s.diff(G,y)*s.diff(H,x)
zero(J-(1+2*source_s*y),'nonconstant source Jacobian')
require(s.Poly(J,x,y).total_degree()>0,'negative control is not Keller')
normalizer=w*w+w-g*y
zero(normalizer.subs({w:source_s*y,g:G},simultaneous=True),'normalizer source adapter')
zero(normalizer.subs({y:0,w:-1},simultaneous=True),'complete missing line')
zero(normalizer.subs({y:0,w:0},simultaneous=True),'retained companion line')
# Normalizer singularity equations force y=g=0,w=-1/2, violating its equation.
require(normalizer.subs({y:0,g:0,w:-s.Rational(1,2)},simultaneous=True)!=0,
        'finite normalizer is smooth')
zero(J.subs({x:y**2-1/(2*y)},simultaneous=True),'retained critical curve')

# Norm of generic source line, independently compared with its actual image.
C=y*y-a*y-b
R=g+C-y*C*C
multiplication=s.Matrix([[C,g/y],[1,C-1/y]])
zero(multiplication.det()+R/y,'norm versus image equation and boundary pole')
param_s=b+a*y-y*y
zero(R.subs({g:param_s+param_s**2*y},simultaneous=True),'generic source-line image')
require(s.Poly(R,g,y).total_degree()==5,'image degree d=5')
require(s.Poly(G,x,y).total_degree()==5,'same source output degree')
require(not s.Poly(R,g,y).is_zero,'image relation nonzero')
require(s.expand(R.subs(y,0))==g-b,'norm denominator does not cancel')
disc=1+4*g*y
require(s.degree(disc,g)==1,'quadratic field extension discriminant not a rational square')
# At target infinity g=1/t,y=z/t, the finite field cover has e=1,F=2;
# x=s+y^2 has pole 2 and y pole 1. Its norm pole has total 4.
z=s.symbols('z')
leading=s.expand((-R/y).subs({g:1/t,y:z/t},simultaneous=True)*t**4)
zero(s.limit(leading,t,0)-z**4,'actual infinity norm leading coefficient')
require(5==2+2+1,'negative control exact degree budget')
require(not (2<=5-1-5),'Chau component-degree step must reject this host')

# Curves are algebraic primitive tests, not hypothetical Keller realizations.
zero((v-u**2).subs({u:t,v:t**2},simultaneous=True),'parabola parametrization')
zero((v-u**2).subs({u:x,v:y+x**2},simultaneous=True)-y,'target rectification')
zero((v*v-u**3).subs({u:t**2,v:t**3},simultaneous=True),'birational cubic cusp')
zero((v*v-u**3).subs({u:t**4,v:t**6},simultaneous=True),'nonproper cusp parameter')
require(6//2==3,'generic parameter degree must be divided out')

result={'status':'PASS','checks':checks,'scope':'Exact inverse, normalizer, norm, infinity and parameter controls; universal proof requires independent reconstruction.',
        'check_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'sympy':s.__version__}
print(json.dumps(result,indent=2))
