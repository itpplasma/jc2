#!/usr/bin/env python3
"""Exact source oracle; geometric completeness is proved in proof.md."""
import json
import sympy as sp
x, y, X, P, U = sp.symbols('x y X P U')
s = x**2*y+1
p = x**2*s+1
u = sp.expand(p**2*(s**2+y)-sp.Rational(5,3)*p*s-s/3)
w = sp.expand(6*p**3*s-(8*p**2-4*p-1))
jac = sp.expand(sp.diff(u,x)*sp.diff(p,y)-sp.diff(u,y)*sp.diff(p,x))
assert sp.expand(-3*jac-2*x*w)==0
assert sp.expand(-3*jac-w)!=0  # wrong pullback-volume factor
assert sp.diff(u,y).subs(x,0)==1
G=sp.groebner([sp.diff(u,x),sp.diff(u,y)],x,y,domain=sp.QQ,order='lex')
assert list(G)==[1]
critical=x*x+y*y
assert list(sp.groebner([sp.diff(critical,x),sp.diff(critical,y)],x,y))!=[1]
# Independent elimination, starting directly from source polynomial.
b=u.subs(x**2,X)
assert not b.has(x)
eliminated=sp.factor(3*X**2*(U-b.subs(y,(P-X-1)/X**2)))
expected=3*U*X**2+(8*P**2-4*P-1)*X-3*P**3*(P-1)
assert sp.expand(eliminated-expected)==0
D=sp.discriminant(expected,X)
assert sp.expand(D-((8*P**2-4*P-1)**2+36*U*P**3*(P-1)))==0
assert sp.factor(sp.discriminant(D,P))==-559872*U**2*(9*U+16)**2
h=sp.expand(6*p*p*s-8*p+4)
assert sp.expand(p*h-w+1)==0
assert sp.expand(p-x*x*(x*x*y+1))==1
assert sp.expand(p-x*(x**3*y+x))==1
basis=[p,p*p,x*x,x,x*p,x*h]
degrees=[sp.Poly(f,x,y).total_degree() for f in basis]
assert degrees==[5,10,2,1,6,14]
assert sp.Poly(u,x,y).total_degree()==16
assert len(set(degrees))==6 and max(degrees)<16
print(json.dumps({'status':'PASS','gradient_basis':[str(v) for v in G],
 'source_degree':16,'full_basis_degrees':degrees,
 'independent_elimination':str(expected),
 'quartic_discriminant':str(sp.factor(sp.discriminant(D,P))),
 'mutations_rejected':['wrong_volume_factor','critical_gradient_control'],
 'sympy_version':sp.__version__},indent=2))
