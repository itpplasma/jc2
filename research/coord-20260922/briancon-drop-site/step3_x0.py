import sympy as z
x,y = z.symbols('x y')
s0 = x*y+1
p0 = x*s0+1
u = z.expand(p0**2*(s0**2+y) - z.Rational(5,3)*p0*s0 - s0/3)
ux = z.expand(z.diff(u,x))
uy = z.expand(z.diff(u,y))
print("ux(0,y) =", z.expand(ux.subs(x,0)))
print("uy(0,y) =", z.expand(uy.subs(x,0)))
# common roots?
r1 = z.Poly(ux.subs(x,0), y)
r2 = z.Poly(uy.subs(x,0), y)
print("gcd:", z.gcd(r1,r2))
print("roots ux(0,y):", z.roots(r1))
print("roots uy(0,y):", z.roots(r2))
