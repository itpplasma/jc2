# Reviewer observation beyond the packet: n = 4 with Singular's modular modStd (V eliminated).
# For an inhomogeneous ideal the final test of modStd does not certify "1 in I" on its own,
# so this is modular evidence, not a characteristic-zero result.
# Run: sage review_n4_modstd.sage
import time
n = 4
names = ['be%d' % i for i in range(1, n+1)] + ['u%d' % i for i in range(1, 2*n+2)]
S = PolynomialRing(QQ, names, order='degrevlex'); g = S.gens_dict()
T.<r> = PolynomialRing(S)
be = sum(g['be%d' % i]*r^i for i in range(1, n+1))
U = 1 + sum(g['u%d' % i]*r^i for i in range(1, 2*n+2))
threerV = U - 1 - 2*r*U.derivative() - 6*r*be^2
eqs = (U*threerV - 3*r*(1 - be^2 - r*be^4)).coefficients()
t0 = time.time()
singular.lib('modstd.lib')
G = singular.modStd(singular(S.ideal(eqs)), 1)
print('n=%d modStd: %d unknowns, %d equations, basis = %s, %.1fs' % (n, S.ngens(), len(eqs), str(G).replace('\n', ' '), time.time() - t0))
