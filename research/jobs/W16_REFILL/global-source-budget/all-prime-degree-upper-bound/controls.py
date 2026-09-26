"""Exact controls for the infinity identity d = sum q f deg(Gamma) + sum F m.
Norm_{L/K}(x) is read off the minimal polynomial of a generic linear x over
C(p,q) (lex Groebner elimination, exact QQ). Pole order at target infinity
= deg(num) - deg(den) of Norm(x) in (p,q); affine poles give sum q f deg Gamma.
"""
from sympy import symbols, groebner, Poly, factor_list, together, fraction, degree, diff, expand
X, Y, z, p, q = symbols('X Y z p q')

def norm_data(P, Q, x):
    G = groebner([P - p, Q - q, z - x], X, Y, z, p, q, order='lex')
    elim = [g for g in G.exprs if not g.has(X) and not g.has(Y)]
    mp = min(elim, key=lambda g: degree(g, z))
    pz = Poly(mp, z)
    mu = pz.degree()
    N = together((-1)**mu * pz.all_coeffs()[-1] / pz.all_coeffs()[0])
    num, den = fraction(N)
    return mu, factor_list(num), factor_list(den), degree(num, p) if False else Poly(num, p, q).total_degree(), Poly(den, p, q).total_degree()

cases = {
 'triangular (X, Y+X^2), Keller r=0': (X, Y + X**2),
 'triangular (X, Y+X^3), Keller r=0': (X, Y + X**3),
 '(X^2, Y^2) J=4XY': (X**2, Y**2),
 '(X, X*Y^2+Y) J=1+2XY, missing prime over p=0': (X, X*Y**2 + Y),
}
for name, (P, Q) in cases.items():
    x = 3*X + 5*Y  # generic enough linear coordinate (checked: deg of restriction)
    d = max(Poly(P, X, Y).total_degree(), Poly(Q, X, Y).total_degree())
    J = expand(diff(P, X)*diff(Q, Y) - diff(P, Y)*diff(Q, X))
    mu, fn, fd, dn, dd = norm_data(P, Q, x)
    print(name, '| J =', J, '| d =', d, 'mu =', mu)
    print('   Norm num', fn, 'den', fd)
    print('   deg Gamma0 =', dn, ' sum q f degGamma =', dd,
          ' pole at inf sum F m =', dn - dd, ' identity d=dd+(dn-dd):', d == dn)
    print('   target d <= mu + sum q f degGamma ?', d <= mu + dd)
