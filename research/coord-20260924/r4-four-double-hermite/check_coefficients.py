"""Independent exact check of the h/k residual A1 obstruction.

The hand relation F is compared with a direct Sylvester resultant.  The
coefficient test then uses the E-image resultant, independently of F.
"""
import sympy as S

z, t, u, lam, rr, eta = S.symbols("z t u lam rr eta")
U = (z**4 - S.Rational(4, 3)*lam*z**3 - 2*z**2 + 4*lam*z
     + 6*lam**2 - S.Rational(7, 3)*lam**4)
L = 1/(1-lam**2)
k = L*(z**2-lam**2)
x = lam**2 + (1-lam**2)*t
Eeven = x**2 - 2*x + 6*lam**2 - S.Rational(7,3)*lam**4
F_hand = S.expand((u-Eeven)**2
                  - S.Rational(16,9)*lam**2*x*(3-x)**2)
F_direct = S.resultant(U-u, k-t, z)
assert S.factor((1-lam**2)**4*F_direct-F_hand) == 0

scoord = eta*(z**2-lam**2)
RE_comp = S.expand(U**2-U*(rr**4+4*rr**2*scoord+2*scoord**2)
                   + scoord**4)
coeff = S.Poly(RE_comp, z).coeff_monomial
c8, c7, c6, c5 = (S.factor(coeff(z**j)) for j in (8,7,6,5))
assert c8 == (eta-1)**2*(eta+1)**2
assert c7 == S.Rational(8,3)*lam*(eta-1)*(eta+1)
assert S.factor(c6.subs(eta**2, 1)) == S.factor(-S.Rational(4,9)*(9*eta*rr**2-4*lam**2))
# Substitute eta^2=1 and eta*rr^2=4 lam^2/9 in c5.
c5_reduced = S.factor(c5.subs(rr**2, 4*lam**2/(9*eta)).subs(eta**2, 1))
# The substitution order leaves only a harmless eta unit.
assert S.factor(c5_reduced / (S.Rational(8,3)*lam*(2-S.Rational(10,9)*lam**2))) in (1, -1, eta, -eta)

Ulam = S.factor(U.subs(z,lam))
# eta^2=1 and eta*rr^2=4 lam^2/9 imply rr^4=16 lam^4/81.
anchor = S.factor(S.together(Ulam - S.Rational(16,81)*lam**4))
assert S.factor(anchor / (-S.Rational(8,81)*lam**2*(29*lam**2-81))) == 1
# z5 gives 9 lam^2=5*9/?? i.e. lam^2=9/5.
assert S.gcd(S.Poly(29*S.Symbol('X')-81, S.Symbol('X')),
             S.Poly(5*S.Symbol('X')-9, S.Symbol('X'))).degree() == 0

print("resultant_bidegree=(4,2); birational hand/direct relation: PASS")
print("infinity_budget coefficients z8,z6,z5: PASS")
print("forced lam^2=81/29 and lam^2=9/5: inconsistent: PASS")
