"""Exact identity replay; geometric irreducibility and scope are in proof.md."""
import json
import sympy as s
t, u = s.symbols('t u')
R = t**4-u
S = 9*t**4-10*t**3+2*u*t-u
D = t*(t-1)
N = -(3*t**11+u*t**8-10*u*t**7-6*u**2*t**4+15*u**2*t**3-3*u**3)/(8*u)
v = N/D
assert s.cancel(s.diff(v,t)+3*R**2*S/(8*u*D**2)) == 0
assert s.rem(N**2-u**3*D**2,R**3,t) == 0
assert s.rem(N-u*t**2*D,R,t) == 0
assert s.gcd(2*t-1,t**3*(9*t-10)) == 1
assert s.cancel(N.subs(t,1)-3*(u-1)**3/(8*u)) == 0
U = t**3*(10-9*t)/(2*t-1)
V = -t**5*(3*t**4+146*t**3-1472*t**2+2450*t-1125)/(2*(2*t-1)**2*(9*t-10))
assert s.cancel(v.subs(u,U)-V) == 0
assert s.limit((t-s.Rational(10,9))*V,t,s.Rational(10,9)) != 0
assert s.limit(V,t,0) == 0
print(json.dumps({'identities':'PASS','generic_degree':11,'pole_orders':[1,1,9],
 'critical_quartics':['t^4-u','9t^4-10t^3+2ut-u'],
 'partner_normalization_punctures':['1/2','10/9','infinity'],
 'scope':'generic rational family only; original R4 carrier remains open'}))
