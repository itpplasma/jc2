# Exact check of the rectification of L for the (6,9) calibration member.
from sympy import symbols, expand, factor, Poly, gcd, diff, discriminant, factor_list, simplify
x, yp, y, s, t, u, G = symbols('x yp y s t u G')
P = s**3 - 2*s; H = 2*s**4 - 6*s**2 + 3
# L = {(P(s), s H(s)^2)};  claimed variable g = x - P(yp - 4x^3 + 4x)
g = x - P.subs(s, yp - 4*x**3 + 4*x)
print("g on L:", expand(g.subs({x: P, yp: s*H**2}, simultaneous=True)))
# inverse automorphism: (G,u) -> x = G + P(u), yp = u + 4x^3 - 4x ; check g(x(G,u),yp(G,u)) = G
X = G + P.subs(s, u); Yp = u + 4*X**3 - 4*X
print("g o inverse - G:", expand(g.subs({x: X, yp: Yp}, simultaneous=True) - G))
print("u o inverse - u:", expand((yp - 4*x**3 + 4*x).subs({x: X, yp: Yp}, simultaneous=True) - u))
g0 = Poly(expand(g.subs(yp, 0)), x)
print("deg g(x,0):", g0.degree(), " factor:", factor(g0.as_expr()))
# roots pattern: g(x,0) = c*(x-P(0))*prod (x-P(s_j))^2 over roots of H
from sympy import resultant
Hx = resultant(H, x - P, s)
print("res_s(H, x-P):", factor(Hx))
print("check g(x,0) = lc * x * res^2 :", expand(g0.as_expr() - g0.LC()*x*Poly(Hx,x).monic().as_expr()**2))
# critical values of g(x,0) other than 0
dg = diff(g0.as_expr(), x); Q = factor_list(dg); print("g'(x,0) factors:", Q)
# nodes of C_1 = {g(x,y^2)=0}: singular points
f = expand(g.subs(yp, y**2)); print("C1 equation total degree:", Poly(f, x, y).total_degree(), "degx", Poly(f,x).degree(), "degy", Poly(f,y).degree())
print("C1 param check:", expand(f.subs({x: P.subs(s,t**2), y: t*H.subs(s,t**2)}, simultaneous=True)))
