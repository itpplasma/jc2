import sympy as sp
x,y,c,d = sp.symbols('x y c d')
print("sympy", sp.__version__)
pairs = {
 "(x, y^2)":        (x, y**2),
 "(x, y+x^3)":      (x, y+x**3),
 "(x, y^3+x*y)":    (x, y**3+x*y),
 "F_3=(x, x*y^3+y)":(x, x*y**3+y),
}
print(" pair | mu=deg_y(Q-d) over C(x,d) | deg_y(Q(c,y)) generic c | deg at c=0")
for name,(P,Q) in pairs.items():
    # mu = [C(x,y):C(P,Q)] for P=x : degree in y of Q(x,y)-d over C(x,d)
    f = sp.Poly(sp.expand(Q-d), y)
    mu = f.degree()
    irr = sp.Poly(sp.expand(Q-d), y).as_expr()
    gc = sp.Poly(sp.expand(Q.subs(x,c)), y).degree()
    g0 = sp.Poly(sp.expand(Q.subs(x,0)), y).degree() if sp.Poly(sp.expand(Q.subs(x,0)),y).degree()>0 else 0
    print(f" {name:18s} | mu = {mu} | deg Q|_(x=c) = {gc} | at c=0: {g0}")
