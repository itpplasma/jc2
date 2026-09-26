# G4 branch curve via elimination. Usage: timeout 120 python3 g4_branch.py
from sympy import symbols, factor, groebner, discriminant, diff, solve, degree

x, y, s, t, w = symbols('x y s t w')
P = 5*x**4 + 2*x**2*y + y**2
Q = x**2 + y
eqs = [
    16 * x**4 * s - P**2,
    t * P - x * Q,
    w * x * P - 1,
]
Gb = groebner(eqs, w, y, x, s, t, order='lex')
elim = [g for g in Gb.exprs if not g.has(w) and not g.has(y)]
print("elimination ideal (x,s,t):", [factor(g) for g in elim])
if elim:
    f = elim[0]
    print("deg_x f =", degree(f, x))
    D = factor(discriminant(f, x))
    print("disc_x f =", D)
