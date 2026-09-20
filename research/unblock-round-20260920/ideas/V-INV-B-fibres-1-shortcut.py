import sympy as sp, random
x,y,t,c = sp.symbols('x y t c')
print("sympy", sp.__version__)
print("\n== T4: exact identity (d/dt)Q(f,g) = lambda * J(P,Q), where (f',g') = lambda*(-P_y,P_x) ==")
random.seed(7)
def rnd(deg):
    return sum(sp.Integer(random.randint(-3,3))*x**i*y**j for i in range(deg+1) for j in range(deg+1))
ok=True
for trial in range(6):
    f = sum(sp.Integer(random.randint(-3,3))*t**i for i in range(4))
    g = sum(sp.Integer(random.randint(-3,3))*t**i for i in range(4))
    P = rnd(2); Q = rnd(2)
    Px,Py,Qx,Qy = [sp.diff(Z,v) for Z in (P,Q) for v in (x,y)]
    sub = {x:f, y:g}
    fp, gp = sp.diff(f,t), sp.diff(g,t)
    # lambda defined by (f',g') = lam*(-P_y,P_x): only meaningful when (f',g') in ker dP.
    # Check the identity in the general (non-fibre) form: Qx*f'+Qy*g' where we PROJECT:
    # use lam = (f'*Px + g'*Py)=0 case. Instead verify algebraic identity:
    # J*( -Py*? ) ... verify: for ANY lam, with (f',g')=lam*(-Py,Px)|_sub, q' = lam*J|_sub
    lam = sp.Symbol('lam')
    fp2 = sp.expand(lam*(-Py).subs(sub)); gp2 = sp.expand(lam*(Px).subs(sub))
    qprime = sp.expand(Qx.subs(sub)*fp2 + Qy.subs(sub)*gp2)
    rhs = sp.expand(lam*sp.expand(Px*Qy-Py*Qx).subs(sub))
    same = sp.simplify(qprime-rhs)==0
    ok = ok and same
    print(f"   trial {trial}: q' == lam*J|_C  -> {same}")
print("  ALL PASS" if ok else "  FAIL")

print("\n== T5: regularity of lambda on a smooth closed A^1 component ==")
print("  lam = f'/(-P_y)|_C = g'/P_x|_C wherever defined; (P_x,P_y) never (0,0) (Keller),")
print("  (f',g') never (0,0) (t->C an isomorphism onto a closed smooth curve).")
for name,P,par in [("P=x+y^2",x+y**2,(c-t**2,t)),("P=x+y^3",x+y**3,(c-t**3,t)),
                   ("P=x+(y+x^2)^4", x+(y+x**2)**4, (c-t**4, t-(c-t**4)**2))]:
    f,g = par; Px=sp.diff(P,x); Py=sp.diff(P,y)
    fp,gp = sp.diff(f,t), sp.diff(g,t)
    lam1 = sp.simplify(fp/(-Py.subs({x:f,y:g}))) if sp.simplify(Py.subs({x:f,y:g}))!=0 else None
    lam2 = sp.simplify(gp/(Px.subs({x:f,y:g}))) if sp.simplify(Px.subs({x:f,y:g}))!=0 else None
    print(f"   {name}: lam from f' = {lam1} ; lam from g' = {lam2}")

print("\n== T6: F_2=(x, x*y^2+y) vertical-line control (non-Keller), independent recomputation ==")
P,Q = x, x*y**2+y
print("   J =", sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)))
for (a,b) in [(1,1),(2,-3),(sp.Rational(1,5),7),(0,0),(0,1),(0,sp.Rational(5,3))]:
    sol = sp.solve([sp.Eq(P,a), sp.Eq(Q,b)],[x,y],dict=True)
    print(f"   F^-1({a},{b}) has {len(sol)} point(s)")
eps,d = sp.symbols('eps d')
roots = sp.solve(sp.Eq(eps*y**2+y, d), y)
for r in roots:
    print("   branch:", sp.simplify(r), " limit eps->0:", sp.limit(r, eps, 0))
