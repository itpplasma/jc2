import sympy as sp
x,y,t,c = sp.symbols('x y t c')
print("sympy", sp.__version__)
def J(P,Q): return sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))

print("\n== T1: curved A^1 fibre components of genuine Keller pairs ==")
# Keller pairs built as automorphisms; fibres of P are CURVED (not coordinate lines)
cases = [
  ("P=x+y^2, Q=y",            x+y**2,            y,            (c-t**2, t)),
  ("P=x+y^2, Q=y+(x+y^2)^3",  x+y**2,            y+(x+y**2)**3,(c-t**2, t)),
  ("P=x+y^3, Q=y",            x+y**3,            y,            (c-t**3, t)),
  ("P=y, Q=x+y^5",            y,                 x+y**5,       (t, c)),
  ("P=x+(y+x^2)^4, Q=y+x^2",  x+(y+x**2)**4,     y+x**2,       None),
]
for name,P,Q,par in cases:
    j = J(P,Q)
    if par is None:
        # solve fibre param: set s=y+x^2 -> P = x + s^4 = c => x = c-s^4, y = s-(c-s^4)^2
        s = t
        px = c-s**4; py = s-(c-s**4)**2
        par = (px,py)
    fx,fy = par
    Pc = sp.simplify(sp.expand(P.subs({x:fx,y:fy})-c))
    q  = sp.expand(sp.simplify(Q.subs({x:fx,y:fy})))
    dq = sp.simplify(sp.diff(q,t))
    print(f"  {name}: J={j} const={j.is_number}; P|_C-c={Pc}; Q|_C={q}; deg_t={sp.degree(sp.Poly(q,t))}; d/dt={dq}")

print("\n== T2: mutation (J nonvanishing on the fibre but NOT constant) ==")
for name,P,Q,par in [("P=x+y^2, Q=y^2+ (x+y^2)*y", x+y**2, y**2+(x+y**2)*y,(c-t**2,t)),
                     ("P=x, Q=x*y^2+y (c=1)", x, x*y**2+y, (sp.Integer(1), t))]:
    j=J(P,Q); fx,fy=par
    q=sp.expand(sp.simplify(Q.subs({x:fx,y:fy})))
    print(f"  {name}: J={j} const={j.is_number}; Q|_C={q}; deg={sp.degree(sp.Poly(q,t))}; d/dt={sp.simplify(sp.diff(q,t))}")

print("\n== T3: the AMS-free shortcut, stated and checked ==")
print("  Claim: dP^dQ = J dx^dy nowhere 0 and dP|_TC = 0 => dQ|_TC != 0 => Q|_C unramified.")
print("  On C iso A^1 with coordinate t, Q|_C = q(t) with q'(t) never 0 => q' nonzero const => deg q = 1.")
for name,P,Q,par in cases[:4]:
    fx,fy=par
    q=sp.expand(sp.simplify(Q.subs({x:fx,y:fy}))); dq=sp.simplify(sp.diff(q,t))
    # pullback of J along the parametrisation vs derivative data
    print(f"  {name}: q'(t)={dq}  zero-set in C: {sp.solve(sp.Eq(dq,0),t)}")
