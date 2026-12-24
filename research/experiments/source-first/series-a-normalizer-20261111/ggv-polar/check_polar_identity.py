# Checks that GGV (3.8) equals A (4 y A' - 6 A + y J_xx(xi)) = 6 y^3 J(xi), xi = -q1/(2y), J = x^4 y + mu3 x^3 + ... + mu0,
# with A, A', q1, y and the mu_i as independent symbols (3.8 contains no derivative of q1). usage: sage -python check_polar_identity.py
from sage.all import QQ, PolynomialRing, FractionField
R = PolynomialRing(QQ, 'A,Ap,q,y,m0,m1,m2,m3'); A, Ap, q, y, m0, m1, m2, m3 = R.gens()
F = FractionField(R)
lhs = 6*(A - q**2/4 + m3*q/4 - m2*y/6)**2
rhs = 4*y*A*Ap + 6*(m3*q/4 - m2*y/6)**2 - m2*y*q**2 + 3*m1*y**2*q - 6*m0*y**3
x = PolynomialRing(F, 'x').gen()
J = x**4*y + m3*x**3 + m2*x**2 + m1*x + m0
xi = -q/(2*y)
Jxi = J(xi); Jxx = J.derivative().derivative()(xi)
E = A*(4*y*Ap - 6*A + y*Jxx) - 6*y**3*Jxi
print('(3.8) lhs - rhs == -(A (4yA\' - 6A + y J_xx(xi)) - 6 y^3 J(xi)):', F(lhs - rhs) == -E)
