#!/usr/bin/env sage
"""Exact identity and mutation controls for the monomial-J survivors."""
from sage.all import QQ, PolynomialRing

R = PolynomialRing(QQ, names=("Z", "u", "a", "eps"))
Z, u, a, eps = R.gens()

def jac(F, G):
    return F.derivative(Z)*G.derivative(u)-F.derivative(u)*G.derivative(Z)

# Nonconstant-leading (4,6): a4=u^2, b6=u^3.
A46 = u**2*(Z**4+a*Z)
B46 = u**3*(Z**6+QQ(3)/2*a*Z**3+QQ(3)/8*a**2)
assert jac(A46, B46) == QQ(9)/8*a**3*u**4
D46 = A46**3-B46**2
rel46 = (3*a**8*u**12 + 64*a**6*B46*u**9
         -384*a**4*D46*u**6 - 4096*D46**2)
assert rel46 == 0
# The coefficient 3a^2/8 is load-bearing: mutate it and a Z^3 term returns.
B46mut = u**3*(Z**6+QQ(3)/2*a*Z**3+(QQ(3)/8+eps)*a**2)
assert jac(A46, B46mut).coefficient({Z: 3}) == 12*eps*a**2*u**4
# Moving the leading-factor zero away from the chart divisor destroys monomiality
# in the same common-content family.
h = u+1
A46shift = h**2*(Z**4+a*Z)
B46shift = h**3*(Z**6+QQ(3)/2*a*Z**3+QQ(3)/8*a**2)
assert jac(A46shift, B46shift) == QQ(9)/8*a**3*h**4
assert len(jac(A46shift, B46shift).dict()) > 1

# The h=u scan also prints a distinct r=1 witness family.  It is not a
# translate of the separated-content family, so certify it separately.
for sign in (QQ(1), QQ(-1)):
    A46second = u**2*Z**4 + sign*u*Z
    B46second = (u**3*Z**6 + QQ(3)/2*sign*u**2*Z**3
                 + QQ(3)/8*u)
    assert jac(A46second, B46second) == QQ(3)/8*sign*u
    E46second = B46second**2-A46second**3
    rel46second = (3*u**4 + 64*B46second*u**3
                   + 384*E46second*u**2 - 4096*E46second**2)
    assert rel46second == 0

# Constant-leading (4,10): use the polynomial automorphism coordinates
# H=Z^2+u, C=H^2+Z, for which J(C,H)=1.
H = Z**2+u
C = H**2+Z
assert jac(C, H) == 1
A410 = C
B410 = QQ(1)/2*H**2-C**2*H+QQ(2)/3*C*H**3-QQ(1)/5*H**5
assert A410.degree(Z) == 4 and B410.degree(Z) == 10
assert jac(A410, B410) == u
relH410 = 6*H**5-20*A410*H**3-15*H**2+30*A410**2*H+30*B410
assert relH410 == 0
assert u == H-(A410-H**2)**2
B410mut = B410+eps*H**5
assert jac(A410, B410mut) == u+5*eps*H**4

# Constant-leading (6,8), in the same (C,H) coordinates.
A68 = C*H
B68 = (2*C**2+8*C*H**2-H**4+4*H)/9
assert A68.degree(Z) == 6 and B68.degree(Z) == 8
assert jac(A68, B68) == QQ(4)/9*u
relH68 = H**6-(8*A68+4)*H**3+9*B68*H**2-2*A68**2
assert relH68 == 0
assert u == 3*H+6*A68*H-QQ(3)/2*H**4-QQ(9)/2*B68
B68mut = B68+eps*C**2
assert jac(A68, B68mut) == QQ(4)/9*u-2*eps*C**2

print("PASS nonconstant (4,6): two witness families, monic u-relations, mutations")
print("PASS constant (4,10): J=u, monic H-relation, u in QQ[A,H], mutation")
print("PASS constant (6,8): J=4u/9, monic H-relation, u in QQ[A,B,H], mutation")
