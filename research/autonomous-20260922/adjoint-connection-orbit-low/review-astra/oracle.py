"""Independent coordinate-volume and connection checks, exact characteristic zero."""
import sympy as s
x,z,y,t,U=s.symbols('x z y t U')
for g in (1,2,4):
 j=2*g+1; u=x*z*z+x**j; v=z/(j*u*x**g)
 # dx wedge dy=x^(-g-1) dx wedge dz; hence this is the transported bracket.
 J=lambda a,b:s.cancel(x**(g+1)*(s.diff(a,x)*s.diff(b,z)-s.diff(a,z)*s.diff(b,x)))
 E=lambda a:s.cancel((x*s.diff(a,x)+g*z*s.diff(a,z))/(j*u))
 rho=x**(-g-1)
 div=s.cancel((s.diff(rho*x/(j*u),x)+s.diff(rho*g*z/(j*u),z))/rho)
 assert s.cancel(div+1/u)==0 and E(u)==1 and s.cancel(E(v)+v/u)==0
 assert J(u,v)==1
 for n in range(g+1,2*g+1):
  a=x**n; lam=s.Rational(n-j,j)
  assert s.cancel(J(-v,a)-(E(a)+div*a)-J(u,a*v/u))==0
  assert s.cancel(E(a)+div*a-lam*a/u)==0
  assert s.cancel(J(-v,a)-lam*a/u+J(u,a*v/u))!=0
  coeff=s.Integer(1)
  for k in range(1,6):
   coeff=s.diff(coeff,U)+lam*coeff/U
   expected=s.prod(lam-i for i in range(k))/U**k
   assert s.cancel(coeff-expected)==0 and expected!=0
# Generic lift formula with nonzero divergence; not a Hamiltonian-only test.
f=x+x*x*y; P=1-2*x*y; Q=4*y*y
D=lambda a:s.expand(s.diff(f,x)*s.diff(a,y)-s.diff(f,y)*s.diff(a,x))
E=lambda a:s.expand(P*s.diff(a,x)+Q*s.diff(a,y))
c=s.diff(P,x)+s.diff(Q,y); h=x*x*y**3+x
assert E(f)==1
assert s.expand(E(D(h))+c*D(h)-D(E(h)))==0
assert s.expand(E(D(h))-D(E(h)))!=0
# Infinity residue directly from parameter t=1/p, w=t^-2 sqrt(A+O(t)).
A=64+36*U
local=s.Rational(3,2)/(t*s.sqrt(A+7*t+2*t*t))
res=s.limit(t*local,t,0)
assert res==3/(2*s.sqrt(A))
for k in range(1,6):
 ratio=s.simplify(s.diff(res,U,k)/res)
 assert s.simplify(ratio-s.prod(-s.Rational(1,2)-i for i in range(k))/(U+s.Rational(16,9))**k)==0
assert s.diff(s.Integer(3),U)==0
print('PASS: transported bracket and volume divergence, exact correction/sign mutation, iterates, non-Hamiltonian lift correction, infinity residue/derivatives')
