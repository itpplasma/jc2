# G5 = tau_2 o S o tau_2 o S'', S''=(x+y^3, y). Usage: timeout 120 python3 g5_algebraic.py
from sympy import symbols, simplify, factor, Matrix, groebner, discriminant, diff, degree

x, y, s, t, w = symbols('x y s t w')
tau2 = lambda a, b: (a**2, b/(2*a))
shear = lambda a, b: (a + b**2, b)
Spp = lambda a, b: (a + b**3, b)

G = tau2(*shear(*tau2(*Spp(x, y))))
G = tuple(simplify(g) for g in G)
print("G5 =", [factor(g) for g in G])
J = simplify(Matrix(G).jacobian([x, y]).det())
print("Jac G5 =", J)

a1, b1 = Spp(x, y)          # a1=x+y^3, b1=y
a2, b2 = tau2(a1, b1)       # a2=(x+y^3)^2, b2=y/(2(x+y^3))
P = a2 + b2**2              # shear
Q = b2
# s = P^2/(4a2), t = Q/(2P)   [tau2 of (P,Q)]
num_s = simplify(P**2 - 4*a2*w)   # placeholder unused
eqs = [
    4 * a2 * s - P**2,
    2 * P * t - Q,
    w * a2 * P - 1,
]
eqs = [simplify(e) for e in eqs]
Gb = groebner(eqs, w, y, x, s, t, order='lex')
elim = [g for g in Gb.exprs if not g.has(w) and not g.has(y)]
print("elim:", [factor(g) for g in elim])
