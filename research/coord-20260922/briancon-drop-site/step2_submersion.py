import sympy as z
from pathlib import Path

x,y = z.symbols('x y')
s0 = x*y+1
p0 = x*s0+1
u = z.expand(p0**2*(s0**2+y) - z.Rational(5,3)*p0*s0 - s0/3)

ux = z.expand(z.diff(u,x))
uy = z.expand(z.diff(u,y))
print("deg ux:", z.Poly(ux,x,y).total_degree(), " deg uy:", z.Poly(uy,x,y).total_degree())

# Resultant of ux,uy eliminating y -> polynomial in x; common finite zero <=> critical point
Rx = z.resultant(z.Poly(ux,y), z.Poly(uy,y))
Rx = z.expand(Rx)
print("resultant deg in x:", z.Poly(Rx,x).degree() if Rx!=0 else "IDENTICALLY ZERO")
Path("resultant_ux_uy.txt").write_text(str(Rx)+"\n")

if Rx == 0:
    print("Resultant identically zero: ux,uy share a common factor -> need gcd")
    g = z.gcd(z.Poly(ux,x,y), z.Poly(uy,x,y))
    print("gcd:", g)
else:
    facs = z.factor_list(Rx)
    print("factorization of resultant (content, factors):")
    print(facs)
    # check for real/rational roots
    roots = z.roots(z.Poly(Rx,x))
    print("rational roots in x:", roots)
