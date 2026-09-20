import sympy as sp
x,y,t,c,lam = sp.symbols('x y t c lam')
def J(P,Q): return sp.simplify(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))
print("sympy", sp.__version__)
# --- Control 1 (positive, Keller): shear
P1,Q1 = x, y+x**3
print("shear J =", J(P1,Q1), "| Q on fibre x=c:", sp.expand(Q1.subs(x,c)), "-> deg_y =", sp.degree(sp.Poly(Q1.subs(x,c),y)))
# --- Control 2 (mutation, non-Keller): F_2 = (x, x y^2 + y)
P2,Q2 = x, x*y**2+y
print("F_2 J =", J(P2,Q2), "| Q on fibre x=c:", Q2.subs(x,c), "-> deg_y =", sp.degree(sp.Poly(Q2.subs(x,c),y)))
# --- Control 3 (idea 3): critical-point-free P = x(1+xy)
P3 = x*(1+x*y)
Px,Py = sp.diff(P3,x), sp.diff(P3,y)
print("P3 =", sp.expand(P3), " Px =", Px, " Py =", Py)
print("common zeros of (Px,Py):", sp.solve([Px,Py],[x,y],dict=True))
print("polar {Py=0} reduced:", sp.factor(Py), "-> component x=0;  Px|_{x=0} =", sp.simplify(Px.subs(x,0)))
# fibres of P3
print("P3=0 factors:", sp.factor(P3))
# --- Control 4 (idea 4): G_2=(xy,y^2): fibre xy=c parametrised (t,c/t)
Pg,Qg = x*y, y**2
print("G_2 J =", J(Pg,Qg))
par = {x:t, y:c/t}
print("Q on fibre:", sp.simplify(Qg.subs(par)))   # c^2/t^2 -> 0 as t->oo (escape), oo as t->0
