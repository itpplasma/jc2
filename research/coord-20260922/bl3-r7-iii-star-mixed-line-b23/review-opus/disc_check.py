# reviewer: exceptional set of the x-projection on the line b=-2/3 (sympy, not Sage/Singular)
import sympy as sp
x, y, e = sp.symbols('x y e')
f1 = y**2 - x*(x+1)**2; f2 = (y-e)**2 - (x+sp.Rational(2, 3))**3
M = sp.resultant(f1, f2, y)
print('M =', sp.factor(M)); print('lc_x M =', sp.factor(sp.Poly(M, x).LC()))
D = sp.expand(sp.discriminant(f1*f2, y))
print('disc_y(f1 f2) =', sp.factor(D))
B = sp.Poly(x*(x+1)*(3*x+2)*M, x)
print('lc_x B =', sp.factor(B.LC()), ' deg', B.degree())
print('disc_x B =', sp.factor(sp.discriminant(B, x)))
# meaning of the factors
print('C2 through n1=(-1,0):', sp.factor(f2.subs({x: -1, y: 0})), '; through v1=(0,0):', sp.factor(f2.subs({x: 0, y: 0})),
      '; cusp (-2/3,e) on C1:', sp.factor(f1.subs({x: sp.Rational(-2, 3), y: e})))
