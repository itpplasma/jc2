# G3 = tau_3 o S o tau_2. Usage: timeout 120 python3 g3_algebraic.py
from sympy import symbols, simplify, factor, Matrix, groebner, discriminant, diff, solve, degree

x, y, s, t, w = symbols('x y s t w')
tau2 = lambda a, b: (a**2, b/(2*a))
tau3 = lambda a, b: (a**3, b/(3*a**2))
shear = lambda a, b: (a + b**2, b)

G = tau3(*shear(*tau2(x, y)))
G = tuple(simplify(g) for g in G)
print("G3 =", [factor(g) for g in G])
J = simplify(Matrix(G).jacobian([x, y]).det())
print("Jac G3 =", J)

# a = x^2, b=y/(2x); a+b^2 = (4x^4+y^2)/(4x^2) = P/(4x^2), P=4x^4+y^2
# s = ((P/(4x^2))^3 = P^3/(64 x^6)
# t = b / (3 (a+b^2)^2) = (y/(2x)) / (3 P^2/(16 x^4)) = (y/(2x)) * 16x^4/(3P^2) = 8 x^3 y/(3 P^2)
eqs = [
    64 * x**6 * s - (4*x**4 + y**2)**3,
    3 * (4*x**4 + y**2)**2 * t - 8 * x**3 * y,
    w * x * (4*x**4 + y**2) - 1,
]
Gb = groebner(eqs, w, y, x, s, t, order='lex')
elim = [g for g in Gb.exprs if not g.has(w) and not g.has(y)]
print("elimination ideal (x,s,t):", [factor(g) for g in elim])
