# family46.sage -- the t=4, m=3 family of (4,6) pairs: symbolic checks of the theorem's formulas
#   rho = -4 K3' - K1 a2'  (expansion criterion), deg rho = (m+3)w - 1 = 11, deg_u Res = 3(m+2)w = 30,
#   deg_u Disc = (m+6)w = 18, root-cluster data nu = ((m+2)/4)w = 5/2; and the monomial-J test on the family.
from sage.all import *
P = PolynomialRing(QQ, ['lam', 'c2']); lam, c2 = P.gens()
R = PolynomialRing(P, ['Z', 'u']); Z, u = R.gens()
c3 = 2 * lam**2; c1 = P(0); c5 = P(0)
q = u**4 - 2 * lam * u
a1 = -lam * u**3
r = lam * u**5 - 2 * lam**2 * u**2 - QQ(2) / 3 * c2
G = Z**2 + q; L = a1 * Z + r
A = G**2 + L
B = G**3 + QQ(3) / 2 * G * L + QQ(3) / 8 * a1**2 + c3 * (Z**3 + QQ(3) / 2 * q * Z + QQ(3) / 4 * a1) + c2 * G
J = A.derivative(Z) * B.derivative(u) - A.derivative(u) * B.derivative(Z)
assert J.degree(Z) == 0
Ju = R(J)
print("J(A,B) =", factor(Ju))
Pu = PolynomialRing(P, 'uu'); uu = Pu.gen()
def U(F):   # element of R with Z-degree 0 -> Pu
    return sum(Pu(F.coefficient({Z: 0, u: k})) * uu**k for k in range(F.degree(u) + 1))
qq, aa, rr = U(q), U(a1), U(r)
K1 = QQ(5)/16*qq**3*c5 + QQ(5)/32*aa**2*c5 + QQ(5)/8*qq*rr*c5 + QQ(3)/8*qq**2*c3 + QQ(3)/4*aa*rr + QQ(3)/4*rr*c3 + QQ(1)/2*aa*c2 + QQ(1)/2*qq*c1
K3 = -QQ(5)/128*qq**4*c5 - QQ(15)/64*qq*aa**2*c5 - QQ(5)/32*qq**2*rr*c5 - QQ(1)/16*qq**3*c3 - QQ(1)/16*aa**3 \
     - QQ(3)/4*qq*aa*rr + QQ(5)/32*rr**2*c5 - QQ(3)/32*aa**2*c3 - QQ(3)/8*qq*rr*c3 - QQ(1)/2*qq*aa*c2 - QQ(1)/8*qq**2*c1 + QQ(1)/4*rr*c1
a2 = 2 * qq
rho_formula = -4 * K3.derivative() - K1 * a2.derivative()
print("K1 (must be constant):", K1)
print("rho = -4 K3' - K1 a2' equals J:", rho_formula == U(Ju), "   -4 K3' alone equals J:", -4 * K3.derivative() == U(Ju))
print("deg rho =", U(Ju).degree(), " (m+3)w-1 with m=3,w=2 =", (3 + 3) * 2 - 1)
# monomial test: which coefficients of J vanish for which (lam, c2)?
coeffs = U(Ju).list()
print("J coefficients (index: value):")
for k, cf in enumerate(coeffs):
    if cf != 0:
        print("   u^%d: %s" % (k, factor(cf)))
nz = [cf for cf in coeffs if cf != 0]
I = P.ideal([cf for cf in coeffs[:-1] if cf != 0])   # all but the top coefficient vanish
print("monomial J possible with lam != 0 ? ", P(1) not in I.saturation(P.ideal([lam]))[0])
