# Branch curve S_G2, singular locus, local data. Usage: timeout 120 python3 g2_branch.py
from sympy import symbols, factor, diff, solve, discriminant, degree, Poly, simplify, resultant, groebner

x, s, t = symbols('x s t')
f = 16*s**2*t**4 + 8*s*t**2*x**3 - s + x**6
print("f =", f)
print("deg_x f =", degree(f, x))
print("factor f:", factor(f))

# discriminant of f wrt x -> branch curve candidate (times possible extraneous factors)
D = factor(discriminant(f, x))
print("disc_x f =", D)

# Singular locus of the surface V(f) subset C^3_{x,s,t}
fx, fs, ft = diff(f, x), diff(f, s), diff(f, t)
sing = solve([f, fx, fs, ft], [x, s, t], dict=True)
print("Sing V(f) (affine):", sing)

# Singular points of the plane curve {D=0} in (s,t)
Dp = D
# strip constant/units
import sympy as sp
Dexpr = sp.factor(Dp)
print("D factors:", sp.factor_list(Dp))
