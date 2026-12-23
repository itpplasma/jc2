# 2-adic position of the Keller points of the family alpha (K^2-K-r) = (2+theta)U^2 - 2U
# (alpha = 2/kappa; (III) is alpha = 3).  In the eps chart of eps_chart.sage, eps = 1/U'(0) = 1 - 4/alpha,
# so alpha is a 2-adic unit iff v_2(1 - eps) = 2.  The 2-adic proof of Conjecture C (Theorem A,
# Propositions D, E of all-n-algebraic) uses only that alpha is a 2-adic unit; if (U2) held for every
# unit alpha, no Keller point could have a unit alpha (Keller: U'(0) = alpha/(alpha-4) is then a unit).
# Prints, for each irreducible factor of the eliminant in eps, the 2-adic valuations of eps and of 1-eps
# (v_2(kappa) = v_2(1 - eps) - 1).  usage: sage keller_alpha_2adic.sage dmax
import sys
def system(d):
    names = ['u%d' % j for j in range(2, d+1)] + ['k%d' % j for j in range(2, d+1)] + ['e']
    R = PolynomialRing(QQ, names, order='lex'); g = R.gens()
    us = [R(1)] + list(g[0:d-1]); ks = [R(1)] + list(g[d-1:2*d-2]); e = g[-1]
    S = PolynomialRing(R, 'r'); r = S.gen()
    U = 1 + sum(us[j-1]*r**j for j in range(1, d+1)); K = 1 + sum(ks[j-1]*r**j for j in range(1, d+1))
    E = 2*(K**2 - K) - 2*e*r - (1 - e)*U*((r*U).derivative() - 1)
    return R, R.ideal([E[m] for m in range(1, 2*d+1) if E[m] != 0])
def slopes(f, p):
    pts = [(i, c.valuation(p)) for i, c in enumerate(f.list()) if c != 0]
    hull = []
    for pt in pts:
        while len(hull) >= 2 and (hull[-1][1]-hull[-2][1])*(pt[0]-hull[-2][0]) >= (pt[1]-hull[-2][1])*(hull[-1][0]-hull[-2][0]): hull.pop()
        hull.append(pt)
    return [(-QQ(b[1]-a[1])/(b[0]-a[0]), b[0]-a[0]) for a, b in zip(hull, hull[1:])]
P = PolynomialRing(QQ, 'x'); x = P.gen()
for d in range(2, int(sys.argv[1]) + 1):
    R, I = system(d); e = R('e')
    f = P(I.elimination_ideal([v for v in R.gens() if v != e]).gens()[0].univariate_polynomial())
    for q, m in f.factor():
        if q.degree() == 1 and q(0) == 0: print('d=%d factor eps (mult %d): degree-1 solution of (A0) at kappa = 1/2' % (d, m)); continue
        print('d=%d factor of degree %d (mult %d): v_2(eps) %s; v_2(1-eps) %s; v_2(alpha) = 2 - v_2(1-eps)' % (d, q.degree(), m, slopes(q, 2), slopes(q(1 - x), 2)))
