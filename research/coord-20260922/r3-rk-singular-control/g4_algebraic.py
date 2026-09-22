# G4 = tau_2 o S o tau_2 o S', S'=(x, y+x^2). Usage: timeout 120 python3 g4_algebraic.py
from sympy import symbols, simplify, factor, Matrix, groebner, discriminant, diff, solve

x, y, s, t, w = symbols('x y s t w')
tau2 = lambda a, b: (a**2, b/(2*a))
shear = lambda a, b: (a + b**2, b)
Sp = lambda a, b: (a, b + a**2)

G = tau2(*shear(*tau2(*Sp(x, y))))
G = tuple(simplify(g) for g in G)
print("G4 =", [factor(g) for g in G])
J = simplify(Matrix(G).jacobian([x, y]).det())
print("Jac G4 =", J)
