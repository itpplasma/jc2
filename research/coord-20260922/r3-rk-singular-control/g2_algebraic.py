# Method 1 (algebraic): G2 = tau_2 o S o tau_3, S = (x+y^2, y). Jac, normalization, S_G2, sing locus.
# Usage: timeout 120 python3 g2_algebraic.py
from sympy import symbols, simplify, factor, Matrix, groebner, discriminant, diff, solve, degree, Poly

x, y, s, t, w = symbols('x y s t w')
tau2 = lambda a, b: (a**2, b/(2*a))
tau3 = lambda a, b: (a**3, b/(3*a**2))
shear = lambda a, b: (a + b**2, b)

G = tau2(*shear(*tau3(x, y)))
G = tuple(simplify(g) for g in G)
print("G2 =", [factor(g) for g in G])
J = simplify(Matrix(G).jacobian([x, y]).det())
print("Jac G2 =", J)

# G2(x,y) = (s,t):
#   a = x^3, b = y/(3x^2)
#   S(a,b) = (x^3 + y^2/(9x^4), y/(3x^2))
#   tau2 of that: s = (x^3+y^2/(9x^4))^2, t = [y/(3x^2)] / (2*(x^3+y^2/(9x^4)))
# Clear denominators: let P = 9x^7 + y^2  (so a+b^2 = P/(9x^4))
# s = P^2/(81 x^8);  t = (y/(3x^2)) / (2P/(9x^4)) = 3 x^2 y / (2P)
eqs = [
    81 * x**8 * s - (9*x**7 + y**2)**2,
    2 * (9*x**7 + y**2) * t - 3 * x**2 * y,
    w * x * (9*x**7 + y**2) - 1,
]
Gb = groebner(eqs, w, y, x, s, t, order='lex')
elim = [g for g in Gb.exprs if not g.has(w) and not g.has(y)]
print("elimination ideal in (x,s,t), degrees:", [(factor(g)) for g in elim])
