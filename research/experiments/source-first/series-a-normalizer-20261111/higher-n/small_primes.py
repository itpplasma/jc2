# The full system (I)-(II) in the coefficients of U, V, beta (deg beta <= n, deg U <= 2n+1, deg V <= 2n,
# U(0) = V(0) = 1, beta(0) = 0) modulo small primes p, where the elimination form is not available
# (the recursion divides by 2k-1).  Exact Groebner bases over GF(p) (Singular).
# usage: python3 small_primes.py nmax
import sys
from sage.all import GF, PolynomialRing, primes
nmax = int(sys.argv[1])
def full_system(n, F):
    names = ['b%d' % i for i in range(1, n + 1)] + ['u%d' % i for i in range(1, 2 * n + 2)] + ['v%d' % i for i in range(1, 2 * n + 1)]
    S = PolynomialRing(F, names, order='degrevlex'); gd = S.gens_dict()
    T = PolynomialRing(S, 'r'); r = T.gen()
    be = sum(gd['b%d' % i] * r**i for i in range(1, n + 1))
    U = 1 + sum(gd['u%d' % i] * r**i for i in range(1, 2 * n + 2))
    V = 1 + sum(gd['v%d' % i] * r**i for i in range(1, 2 * n + 1))
    e1 = U * V - (1 - be**2 - r * be**4)
    e2 = 2 * r * U.derivative() - U + 3 * r * V + 6 * r * be**2 + 1
    return S, [c for c in e1.list() + e2.list() if c != 0]
for n in range(1, nmax + 1):
    res = []
    for p in list(primes(2, 8 * n + 4)) + [53, 101]:
        S, eqs = full_system(n, GF(p))
        G = S.ideal(eqs).groebner_basis('libsingular:slimgb')
        res.append((p, 'no solution' if list(G) == [S(1)] else 'solutions (dimension %d)' % S.ideal(G).dimension()))
    print('n=%d: full system modulo p: %s' % (n, '; '.join('p=%d: %s' % x for x in res))); sys.stdout.flush()
