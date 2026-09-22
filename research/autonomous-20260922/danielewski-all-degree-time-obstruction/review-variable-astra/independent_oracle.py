"""Discriminant-model oracle with an escaping constant polar prefix."""
import sympy as s

x, z, T, u = s.symbols('x z T u')
H = (x-1)*z**2 + z + x**2
Y = 2*(x-1)*z+1
Delta = 1+4*(x-1)*(T-1)*x**2
assert s.expand(Y**2-Delta-4*(x-1)*(H-T*x**2)) == 0
assert s.expand(s.diff(H,z)-Y) == 0
assert s.Poly(Delta,x,domain=s.QQ.frac_field(T)).gcd(
    s.Poly(s.diff(Delta,x),x,domain=s.QQ.frac_field(T))).degree() == 0
# Generic smooth cubic Y^2=Delta has genus one. dx/Y is its nonzero
# regular differential: at finite branch points x-b=t^2, Y~t; at
# infinity x~t^-2, Y~t^-3. Neither assertion uses onset bounds.
assert s.degree(Delta,x) == 3
assert Delta.subs(x,1) == 1
escaping = (-1-s.sqrt(Delta.subs(x,1+u)))/(2*u)
jet = s.series(escaping,u,0,2).removeO().expand()
assert jet.coeff(u,-1) == -1
assert jet.coeff(u,0) == 1-T
assert s.limit((2*u*escaping+1),u,0) == -1
# Thus z has a pole over x=1 while dx/H_z is regular and nonzero there.
# Mutation of the discriminant identity must fail.
assert s.expand(Y**2-(Delta+1)-4*(x-1)*(H-T*x**2)) != 0
print('PASS: exact discriminant model, generic squarefreeness, escaping prefix, regular time form, mutation')
