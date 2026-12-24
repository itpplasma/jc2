# For P = x^3 y + x^2 p2 + x p1 + p0, Q = x^2 y + x q1 + q0 (p_i, q_i functions of y) and z = x - xi, xi = -q1/(2y):
# the z^0 and z^2 coefficients of [P,Q] = P_x Q_y - P_y Q_x are alpha1 R' and alpha1 + 3 y R' - 2 y alpha1', with
# alpha1 = A/y, A = y p1 - q1 p2 + (3/4) q1^2 (GGV) and R = q0 - q1^2/(4y). usage: sage -python check_polar_expansion.py
from sage.all import var, function, diff, expand, simplify
x, y, z = var('x y z')
p0, p1, p2, q0, q1 = [function(s)(y) for s in ('p0', 'p1', 'p2', 'q0', 'q1')]
P = x**3*y + x**2*p2 + x*p1 + p0
Q = x**2*y + x*q1 + q0
jac = diff(P, x)*diff(Q, y) - diff(P, y)*diff(Q, x)
xi = -q1/(2*y)
jz = expand(jac.subs(x == z + xi))
A = y*p1 - q1*p2 + 3*q1**2/4
a1 = A/y
R = q0 - q1**2/(4*y)
c0 = jz.coefficient(z, 0)
c2 = jz.coefficient(z, 2)
print('z^0 coefficient == alpha1 R\':', bool(simplify(expand(c0 - a1*diff(R, y))) == 0))
print('z^2 coefficient == alpha1 + 3 y R\' - 2 y alpha1\':', bool(simplify(expand(c2 - (a1 + 3*y*diff(R, y) - 2*y*diff(a1, y)))) == 0))
print('z^4 coefficient == y:', bool(simplify(jz.coefficient(z, 4) - y) == 0))
