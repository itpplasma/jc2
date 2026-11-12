# Reviewer script (independent of the author's modules). See review-proof.md.
import sympy as sp
y, m0, m1, m2, m3, a2, a3, c2, c3, c4 = sp.symbols('y mu0 mu1 mu2 mu3 a2 a3 c2 c3 c4')
q = m3 + c2*y**2 + c3*y**3 + c4*y**4; A = -m3**2/4 + m2*y + a2*y**2 + a3*y**3
p = q/2
F = p**4 - m3*p**3 + m2*y*p**2 - m1*y**2*p + m0*y**3
Fpp = 12*p**2 - 6*m3*p + 2*m2*y
S = sp.expand(2*y*A*sp.diff(A, y) - 3*A**2 + A*Fpp/2 - 3*F)
for k in range(4):
    print(k, sp.factor(S.coeff(y, k)))
print('y^3 after a2 = -3mu1/mu3:', sp.factor(S.coeff(y, 3).subs(a2, -3*m1/m3)))
# linearised operator at L: derivative wrt q vanishes at q = mu3, A = -mu3^2/4 + mu2 y, mu1 = 0
qq, AA = sp.symbols('qq AA')
Sg = 2*y*AA*sp.Symbol('Ap') - 3*AA**2 + AA*(12*(qq/2)**2 - 6*m3*qq/2 + 2*m2*y)/2 - 3*((qq/2)**4 - m3*(qq/2)**3 + m2*y*(qq/2)**2 - m1*y**2*qq/2 + m0*y**3)
print('dS/dq at L:', sp.simplify(sp.diff(Sg, qq).subs({qq: m3, AA: -m3**2/4 + m2*y, m1: 0, m0: 0})))
# rank-1: homogeneous solution coefficients h_k nonzero
cc, dd = sp.symbols('cc dd', positive=True)
h = sp.series(y**3*(cc - dd*y)**sp.Rational(-3, 2), y, 0, 12).removeO()
print('h coefficients:', [sp.simplify(h.coeff(y, k)) for k in range(3, 12)])
