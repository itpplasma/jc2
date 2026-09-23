# Exact checks for the (2,3) vs (4,6) checkpoint of (Gen).
# C = {y^2 = x^3}; K'_(a,b) = (a + s^2, b + 2 s^3), the reduced cone of D=(t^4, 2t^6+t^ee), kappa_D=4 != 1.
from sympy import symbols, expand, discriminant, Poly, factor, solve, LC, degree
s, a, b, z, A, B = symbols('s a b z A B')
h = expand((b + 2*s**3)**2 - (a + s**2)**3)
print("h(s) =", Poly(h, s).as_expr())
print("deg_s h =", degree(h, s), " lc =", LC(Poly(h, s)))
d = factor(discriminant(h, s))
print("disc_s h(a,b) =", d)
d1 = factor(discriminant(h.subs(b, 1), s))
print("disc at b=1, as poly in a:", d1)
for av in [0, 1, -1, 2]:
    print(" a =", av, " disc =", d1.subs(a, av), " vertex on C?", (1 - av**3) == 0)
# S_3 cover of C^2 minus C: u^3 - 3xu + 2y (disc = 108(x^3-y^2)). Pull back to K'_(0,1):
cub = expand(z**3 - 3*(0 + s**2)*z + 2*(1 + 2*s**3))
print("pullback cubic:", cub, " disc_z =", factor(discriminant(cub, z)))
# a root in C(s) must be a polynomial of degree <= 1 (degree balance); solve z = A s + B
eqs = Poly(expand(cub.subs(z, A*s + B)), s).all_coeffs()
print("polynomial-root system solutions:", solve(eqs, [A, B], dict=True))
