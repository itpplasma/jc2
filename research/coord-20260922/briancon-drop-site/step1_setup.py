import sympy as z
from pathlib import Path
import json

x,y = z.symbols('x y')
s0 = x*y+1
p0 = x*s0+1
u = z.expand(p0**2*(s0**2+y) - z.Rational(5,3)*p0*s0 - s0/3)

poly = z.Poly(u, x, y)
print("total degree:", poly.total_degree())
print("num terms:", len(poly.terms()))

# homogeneous top-degree part (degree 10)
terms = poly.terms()
top = [ (m,c) for m,c in terms if sum(m)==10 ]
u10 = sum(c*x**m[0]*y**m[1] for m,c in top)
u10 = z.expand(u10)
print("u10 =", u10)

Path("u10.txt").write_text(str(u10)+"\n")
Path("u_expanded.txt").write_text(str(u)+"\n")
