"""Exact local full-Jacobian checks for G09's named controls.

These computations verify examples only; they do not test arbitrary Keller pairs.
Run with Python 3 and SymPy.
"""
import sympy as sp

s, r, w, a, b, x, y = sp.symbols("s r w a b x y")


def jacobian(f, g, variables):
    return sp.factor(sp.det(sp.Matrix([[sp.diff(f, v) for v in variables],
                                       [sp.diff(g, v) for v in variables]])))


# Identity map: the two target-polar charts are (P,Q)=(w,s^-1), (s^-1,w).
x_hp, y_hp = w, s**-1
x_hq, y_hq = s**-1, w
assert sp.factor(jacobian(x_hp, y_hp, [s, w]) - s**-2) == 0
assert sp.factor(jacobian(x_hq, y_hq, [s, w]) + s**-2) == 0
t_hp = sp.expand(a*x_hp + b*y_hp)
t_hq = sp.expand(a*x_hq + b*y_hq)
assert sp.factor(s*t_hp - (a*w*s + b)) == 0
assert sp.factor(s*t_hq - (a + b*w*s)) == 0
# For ab != 0 both polar valuations give m=1 and target pole order 1.


# Shear (P,Q)=(x+y^2,y): its polynomial inverse is (P-Q^2,Q).
x_hp, y_hp = w - s**-2, s**-1
x_hq, y_hq = s**-1 - w**2, w
assert sp.factor(jacobian(x_hp, y_hp, [s, w]) - s**-2) == 0
assert sp.factor(jacobian(x_hq, y_hq, [s, w]) + s**-2) == 0
t_hp = sp.expand(a*x_hp + b*y_hp)
t_hq = sp.expand(a*x_hq + b*y_hq)
assert sp.factor(s**2*t_hp - (a*w*s**2 - a + b*s)) == 0
assert sp.factor(s*t_hq - (a - a*w**2*s + b*w*s)) == 0
# For a != 0 the pole orders are m=2 on H_P and m=1 on H_Q.


# Twice-blown-up source-boundary valuation: u=1/x=s^2 r, v=y/x-1=s.
x_v, y_v = s**-2/r, (1 + s)*s**-2/r
omega = s**-4*r**-3
assert sp.factor(jacobian(x_v, y_v, [s, r]) - omega) == 0
p_v, q_v = -sp.Rational(1, 2)*r**-2, sp.Rational(1, 3)*s**-3
assert sp.factor(jacobian(p_v, q_v, [s, r]) - omega) == 0
# Express the same exact rational full-Jacobian pair on the original affine chart.
p_xy = -(y - x)**4 / (2*x**2)
q_xy = x**3 / (3*(y - x)**3)
assert sp.factor(jacobian(p_xy, q_xy, [x, y]) - 1) == 0
t_v = sp.expand(a*x_v + b*y_v)
assert sp.factor(s**2*r*t_v - (a + b + b*s)) == 0
# Generic a+b != 0 gives m=2; the cancellation line a+b=0 gives m=1.

print("Exact identities passed for identity, shear, and rational full-J control.")
print("Identity: generic ab!=0 has (m,q)=(1,1) on both polar components.")
print("Shear: generic a!=0 has (m,q)=(2,1) on H_P and (m,p)=(1,1) on H_Q.")
print("Rational control: generic a+b!=0 has m=2, q=3, k=-4, u=-1; all directions have m<=2.")
