import sympy as sp

t, u, p1, p2, W = sp.symbols('t u p1 p2 W')

# direct forward series Z(t): u/t*(1+p1 t+p2 t^2)^(1/6) = u/t + c1*t^0... already have
f = sp.series((1+p1*t+p2*t**2)**sp.Rational(1,6), t, 0, 3).removeO()
Zt_times_t = sp.expand(u*f)   # = Z*t
# So t*Z(t) = u + (u p1/6) t + u(p2/6-5p1^2/72) t^2 + O(t^3)
print("t*Z(t):", sp.collect(Zt_times_t, t))

# Iterative Lagrange reversion order by order in W=1/Z
# t = v1 W + v2 W^2 + v3 W^3, unknowns solved order by order (NOT simultaneous algebraic system)
v1s, v2s, v3s = sp.symbols('v1s v2s v3s')

# order W^1
v1_val = u
# order W^2: use t approx v1*W, plug into t*Z=u+ (up1/6) t + ... => Z = u/t*(...) ; better use relation derived by hand:
# From t*Z = u + (u p1/6) t + u(p2/6-5p1^2/72) t^2 + O(t^3), divide by Z: t = u/Z + (u p1/6)(t/Z) + u(p2/6-5p1^2/72)(t^2/Z)+...
# substitute t = v1 W + v2 W^2 + v3 W^3 (W=1/Z) order by order
t_expr = v1s*W + v2s*W**2 + v3s*W**3
rhs = u*W + (u*p1/sp.Integer(6))*t_expr*W + u*(p2/sp.Integer(6)-5*p1**2/sp.Integer(72))*t_expr**2*W
rhs_series = sp.series(rhs, W, 0, 4).removeO()
lhs_series = sp.series(t_expr, W, 0, 4).removeO()
diff = sp.expand(lhs_series - rhs_series)
poly = sp.Poly(diff, W)
d = poly.as_dict()
eqs = [sp.Eq(d.get((k,),0),0) for k in [1,2,3]]
sol = sp.solve(eqs, [v1s,v2s,v3s], dict=True)
print("Iterative solution:", sol)
