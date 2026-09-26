import sympy as sp
t,u,x,y,X,Y,Z=sp.symbols('t u x y X Y Z')

def implicit_and_infinity(x_t,y_t,label):
    f = sp.resultant(x-x_t, y-y_t, t)
    f = sp.expand(f)
    p = sp.Poly(f,x,y)
    d = p.total_degree()
    Fh = sp.expand(Z**d * f.subs({x:X/Z, y:Y/Z}))
    Fh_inf = sp.Poly(Fh.subs(Z,0), X, Y)
    Fh_inf = sp.factor(Fh_inf.as_expr())
    print(f"{label}: implicit deg={d}, f={f}")
    print(f"   points at infinity (Fh|Z=0 factored): {Fh_inf}")

print("=== S3 ===")
implicit_and_infinity(t**2, t**3+t, "S3-A (t^2,t^3+t)")
implicit_and_infinity(t**2+t, t**3, "S3-B (t^2+t,t^3)")
print("=== S4 ===")
implicit_and_infinity(t**3-t, t**2, "S4-A (t^3-t,t^2)")
implicit_and_infinity(t**2, t**4-t**2, "S4-B (t^2,t^4-t^2)")
