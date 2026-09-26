# Independent check (sympy, different code path from Singular Groebner): explicit
# polynomial curve with NN splice weights (2,3),(2,3) at infinity.
from sympy import sqrt, symbols, expand, Poly, degree, gcd, resultant, factor, simplify, solve
t,u,v,w = symbols('t u v w')
a = sqrt(2)
X = t**6 + 2*a*t**2              # deg 6  (NN's y)
Y = t**9 + 3*a*t**5 + 3*t        # deg 9  (NN's x)
Rr = lambda z: z**3 + 2*a*z
Pp = lambda z: z**3 + 2*a*z
print("Y^2-R(X) =", expand(Y**2 - Rr(X)))
f = expand(Pp(v**2 - Rr(u)) - u)
print("f(X,Y) =", expand(f.subs({u:X, v:Y})))
print("deg_v f, deg_u f, total:", degree(f,v), degree(f,u), Poly(f,u,v).total_degree())
# approximate cube root of f (monic in v, deg 6) : monic g of v-degree 2 with deg_v(f-g^3)<4
c1,c0 = symbols('c1 c0')
g = v**2 + c1*v + c0
lead = Poly(f, v).LC()
r = Poly(expand(f - lead*g**3), v)
eqs = [r.coeff_monomial(v**5), r.coeff_monomial(v**4)]
sol = solve(eqs, [c1, c0], dict=True)
print("approx root sols:", sol)
for s_ in sol:
    gg = expand(g.subs(s_))
    val = expand(gg.subs({u:X, v:Y}))
    print("approx root:", gg, " value on curve:", val, " t-degree:", degree(val, t))
# injectivity / nodes: t1 != t2 same image
