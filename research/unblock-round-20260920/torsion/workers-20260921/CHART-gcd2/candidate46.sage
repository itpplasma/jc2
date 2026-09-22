# candidate46.sage -- explicit (4,6) pair found by t4_reduced.sage (m=3 component), full verification:
#   J(A,B) in C[u]\{0}?  Res_Z(A-X,B-Y): u-degree and leading coefficient (finiteness test);
#   discriminant leading coefficient (Lemma D); Puiseux root data.
from sage.all import *
R = PolynomialRing(QQ, ['Z', 'u', 'X', 'Y']); Z, u, X, Y = R.gens()
lam = QQ(1); c2 = QQ(0); c3 = 2 * lam**2; c1 = QQ(0); c5 = QQ(0)
q = u**4 - 2 * lam * u
a1 = -lam * u**3
r = lam * u**5 - 2 * lam**2 * u**2 - QQ(2) / 3 * c2
G = Z**2 + q
L = a1 * Z + r
A = G**2 + L
# B = [A^{3/2}]_+ + c3 [A^{3/4}]_+ + c2 G   (formulas from 02-result.md section 2)
B = G**3 + QQ(3) / 2 * G * L + QQ(3) / 8 * a1**2 + c3 * (Z**3 + QQ(3) / 2 * q * Z + QQ(3) / 4 * a1) + c2 * G
J = A.derivative(Z) * B.derivative(u) - A.derivative(u) * B.derivative(Z)
print("A =", A)
print("B =", B)
print("J(A,B) =", factor(J), "   Z-degree:", J.degree(Z))
# resultant
S = PolynomialRing(PolynomialRing(QQ, ['u', 'X', 'Y']), 'Zz'); Zz = S.gen()
# build polynomials in Zz with coefficients in QQ[u,X,Y]
T = PolynomialRing(QQ, ['u', 'X', 'Y']); uu, XX, YY = T.gens()
def toS(F):
    F = R(F)
    return sum(S(T(F.coefficient({Z: k}).subs({u: uu, X: XX, Y: YY}))) * Zz**k for k in range(F.degree(Z) + 1))
res = toS(A - X).resultant(toS(B - Y))
res = T(res)
du = res.degree(uu)
lead = res.coefficient({uu: du})
print("Res_Z(A-X,B-Y): u-degree", du, " leading u-coefficient:", lead)
print("=> finite (u integral over C[A,B]) iff this leading coefficient is a nonzero constant:", lead.degree() == 0)
# discriminant of A - X in Z
disc = toS(A - X).discriminant()
disc = T(disc)
dd = disc.degree(uu)
print("Disc_Z(A-X): u-degree", dd, " leading u-coefficient:", disc.coefficient({uu: dd}))
# generic fibre count of the map (number of solutions of A=X0, B=Y0 for random X0,Y0) via resultant degree in u
X0, Y0 = QQ(3), QQ(-7)
res0 = res.subs({XX: X0, YY: Y0})
print("degree in u of Res at (X0,Y0)=(3,-7):", res0.degree(uu), "(generic fibre size if finite)")
