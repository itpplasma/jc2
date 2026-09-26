# Fresh reviewer oracle 1 (sympy only; no Sage/Singular): id-12 F=Res_t(p-x,q-y), D=disc_y F,
# factor; bad locus from disc_x of the squarefree x-part (constant lc), and non-birational lines.
from sympy import symbols, resultant, discriminant, factor_list, Poly, expand, Rational, sqf_part, prod
s, m, x, y, t = symbols('s m x y t')
k = 6*s*(s**2+m)
p = t**4 + (2*m-2*s**2)*t**2 + 4*s*m*t
q = t**6 + (4*s*m-2*s**3+k/3)*t**3 + (3*s**2*m-3*m**2-s*k/2)*t**2 + m*k*t
assert expand(p.diff(t) - 4*(t**2-s*t+m)*(t+s)) == 0
assert expand(q.diff(t) - (t**2-s*t+m)*(6*t**3+6*s*t**2+(6*s**2-6*m)*t+k)) == 0
F = expand(resultant(p - x, q - y, t))
PF = Poly(F, y)
print("deg_y F", PF.degree(), "lc_y", PF.LC(), " deg_x F", Poly(F, x).degree(), "lc_x", Poly(F, x).LC())
D = discriminant(PF).as_expr()
c, fl = factor_list(expand(D))
print("unit", c)
xp = []
for f, e in fl:
    dx = Poly(f, x).degree()
    print("  exp", e, "deg_x", dx, "lc_x", Poly(f, x).LC() if dx > 0 else f)
    if dx > 0: xp.append(f)
print("deg_x D", Poly(D, x).degree(), "lc_x D factored", factor_list(Poly(D, x).LC()))
R = expand(prod(xp))
B = discriminant(Poly(R, x)).as_expr()
cb, fb = factor_list(B)
print("disc_x(rad) factors:", [(f, e) for f, e in fb])
# non-birational test: m=0 and s=0 on id-12
for sub in ({m: 0}, {s: 0}):
    ps, qs = expand(p.subs(sub)), expand(q.subs(sub))
    print(sub, "p(-t)-p(t)", expand(ps.subs(t, -t) - ps), " q(-t)-q(t)", expand(qs.subs(t, -t) - qs))
F10 = expand(F.subs({s: 1, m: 0}))
print("F at (1,0):", factor_list(F10))
