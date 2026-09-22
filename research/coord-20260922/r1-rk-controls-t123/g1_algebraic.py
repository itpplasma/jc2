# Method 1 (algebraic): explicit normalization model of G1 = tau_2 o S o tau_2.
# Usage: timeout 120 python3 g1_algebraic.py
from sympy import symbols, Rational, simplify, factor, Matrix, groebner, discriminant, diff, solve, S as SS
x, y, s, t, w = symbols('x y s t w')
tau2 = lambda a, b: (a**2, b/(2*a))
shear = lambda a, b: (a + b**2, b)
G = tau2(*shear(*tau2(x, y)))
G = tuple(simplify(g) for g in G)
print("G1 =", [factor(g) for g in G])
J = simplify(Matrix(G).jacobian([x, y]).det())
print("Jac G1 =", J)
# minimal polynomial of x over C(s,t): eliminate y and saturate by x*(4x^4+y^2)
eqs = [16*x**4*s - (4*x**4 + y**2)**2, (4*x**4 + y**2)*t - x*y, w*x*(4*x**4 + y**2) - 1]
Gb = groebner(eqs, w, y, x, s, t, order='lex')
elim = [g for g in Gb.exprs if not g.has(w) and not g.has(y)]
print("elimination ideal in (x,s,t):", [factor(g) for g in elim])
f = (x**2 + 4*s*t**2)**2 - s
print("f matches:", any(simplify(g - f) == 0 or simplify(g + f) == 0 for g in elim))
# y as a polynomial in (x,s,t) on the graph
ylin = [g for g in Gb.exprs if g.has(y) and not g.has(w)]
print("relation for y:", [factor(g) for g in ylin][:2])
print("disc_x f =", factor(discriminant(f, x)))
# singular points of V(f) in C^3
sing = solve([f, diff(f, x), diff(f, s), diff(f, t)], [x, s, t], dict=True)
print("Sing V(f):", sing)
# Z = V(f) minus image of Omega = V(f) cap {x*(x^2+4 s t^2) = 0}
print("f at x=0:", factor(f.subs(x, 0)))
p = x**2 + 4*s*t**2
print("f on p=0 (s=-x^2/(4t^2)):", factor(f.subs(s, -x**2/(4*t**2))))
# local ramification: s as a power series in x along Z_1 and Z_2 (f_s != 0 there)
print("f_s on Z1 (x=0,s=0):", diff(f, s).subs({x: 0, s: 0}))
print("f_s on Z2 (x=0,s=1/(16t^4)):", simplify(diff(f, s).subs({x: 0, s: 1/(16*t**4)})))
# ord_x of (s - s_j) along Z_j: implicit function s = sigma(x,t)
for name, s0 in [("Z1", 0), ("Z2", 1/(16*t**4))]:
    e = symbols('e')
    g = f.subs(s, s0 + e)
    # lowest-order terms: coefficient of e and lowest power of x in g(x, e=0)
    g0 = factor(g.subs(e, 0))
    print(name, ": f(x, s_j) =", g0, "; d f/de at x=0 =", simplify(diff(g, e).subs({e: 0, x: 0})))
