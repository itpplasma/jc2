import sympy as sp
t=sp.symbols('t')

def leading_end(x_t, y_t, label):
    x_t = sp.expand(x_t); y_t = sp.expand(y_t)
    dx = sp.degree(sp.Poly(x_t, t))
    dy = sp.degree(sp.Poly(y_t, t))
    d = max(dx, dy)
    cx = sp.Poly(x_t, t).all_coeffs()[0] if dx==d else 0
    cy = sp.Poly(y_t, t).all_coeffs()[0] if dy==d else 0
    # point at infinity [X:Y:Z] = lim [x/t^d : y/t^d : 1/t^d] as t->oo
    print(f"{label}: x={x_t}, y={y_t}, deg=({dx},{dy}), end=[{cx}:{cy}:0]")
    return (dx,dy,cx,cy)

print("--- S3 = {(t^2,t^3+t),(t^2+t,t^3)} ---")
leading_end(t**2, t**3+t, "S3-A")
leading_end(t**2+t, t**3, "S3-B")

print("--- S4 = {(t^3-t,t^2),(t^2,t^4-t^2)} ---")
leading_end(t**3-t, t**2, "S4-A")
leading_end(t**2, t**4-t**2, "S4-B")
