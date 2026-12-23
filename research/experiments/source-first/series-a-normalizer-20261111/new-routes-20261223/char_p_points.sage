# Explicit Keller solutions of (III) over GF(p) for (d,p) = (2,7), (3,29), (4,83):
# the points of the Keller ideal of char_p_keller.sage, printed as coefficient lists of U and K.
import sys
def keller_ideal(d, F):
    names = ['u%d' % j for j in range(2, d+1)] + ['k%d' % j for j in range(2, d+1)] + ['t']
    R = PolynomialRing(F, names, order='degrevlex'); g = R.gens()
    us = [F(-3)] + list(g[0:d-1]); ks = [F(-3)] + list(g[d-1:2*d-2]); t = g[-1]
    S = PolynomialRing(R, 'r'); r = S.gen()
    U = 1 + sum(us[j-1]*r**j for j in range(1, d+1)); K = 1 + sum(ks[j-1]*r**j for j in range(1, d+1))
    E = 3*(K**2 - K - r) - 2*U*(r*U - r).derivative()
    return R, d, R.ideal([E[m] for m in range(1, 2*d+1)] + [t*us[d-1] - 1])
for d, p in [(2, 7), (3, 29), (4, 83)]:
    R, d, I = keller_ideal(d, GF(p))
    for pt in I.variety():
        u = [1, -3] + [pt[R('u%d' % j)] for j in range(2, d+1)]
        k = [1, -3] + [pt[R('k%d' % j)] for j in range(2, d+1)]
        print('d=%d p=%d U=%s K=%s' % (d, p, [int(c) for c in u], [int(c) for c in k]))
