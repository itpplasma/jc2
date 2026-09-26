import json
import sympy as s
x,y,U=s.symbols('x y U')
J=lambda a,b:s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x)
rows=[]
for g in (1,2,3):
 j=2*g+1; z=x**(g+1)*y-1; u=x*z*z+x**j; v=z/(j*u*x**g)
 assert s.cancel(J(u,v)-1)==0
 for n in range(g+1,2*g+1):
  a=x**n; lam=s.Rational(n-j,j)
  assert s.cancel(J(-v,a)-lam*a/u-J(u,a*v/u))==0
  assert s.cancel(J(-v,a)-lam*a/u+J(u,a*v/u))!=0
 rows.append({'g':g,'quotient_identity':'PASS','sign_mutation':'REJECTED'})
r=3/(2*s.sqrt(64+36*U))
for k in range(5):
 expected=r*s.prod(-s.Rational(1,2)-i for i in range(k))/(U+s.Rational(16,9))**k
 assert s.simplify(s.diff(r,U,k)-expected)==0
print(json.dumps({'coefficient_field':'Q','quotient_checks':rows,'residue_derivative_orders':[0,1,2,3,4]},indent=2))
