# Reproduce n = 1, 2, 3 over QQ with independent code, in three forms:
#  A  affine elimination form (lam = 1), unit ideal test over QQ
#  B  weighted-homogeneous form in (b, lam) over QQ: quotient finite-dimensional?
#  C  full system (I)-(II) in the coefficients of U, V, beta over QQ
import sys, time
from sage.all import QQ, GF, PolynomialRing, TermOrder
from common import conditions_beta

def full_system(n, F, delta=None):
    names = ['b%d' % i for i in range(1, n + 1)] + ['u%d' % i for i in range(1, 2 * n + 2)] + ['v%d' % i for i in range(1, 2 * n + 1)]
    S = PolynomialRing(F, names, order='degrevlex'); gd = S.gens_dict()
    T = PolynomialRing(S, 'r'); r = T.gen()
    be = sum(gd['b%d' % i] * r**i for i in range(1, n + 1))
    U = 1 + sum(gd['u%d' % i] * r**i for i in range(1, 2 * n + 2))
    V = 1 + sum(gd['v%d' % i] * r**i for i in range(1, 2 * n + 1))
    e1 = U * V - (1 - be**2 - r * be**4)
    if delta is not None: e1 -= delta(r)
    e2 = 2 * r * U.derivative() - U + 3 * r * V + 6 * r * be**2 + 1
    return S, [c for c in e1.coefficients() + e2.coefficients() if c != 0]

for n in (1, 2, 3):
    t0 = time.time()
    R, w, u, gens = conditions_beta(n, QQ, homog=False)
    G = R.ideal(gens).groebner_basis('libsingular:std')
    tA = time.time() - t0; t0 = time.time()
    Rh, wh, uh, gensh = conditions_beta(n, QQ, homog=True)
    Ih = Rh.ideal(gensh); Gh = Ih.groebner_basis('libsingular:std')
    dimh = Rh.ideal(Gh).dimension(); vd = Rh.ideal(Gh).vector_space_dimension() if dimh == 0 else None
    tB = time.time() - t0; t0 = time.time()
    S, eqs = full_system(n, QQ)
    Gf = S.ideal(eqs).groebner_basis('libsingular:slimgb')
    tC = time.time() - t0
    print('n=%d  A: affine elimination ideal over QQ unit=%s (%.1fs)   B: homogeneous quotient over QQ dim=%s vdim=%s (%.1fs)   C: full system over QQ (%d unknowns, %d eqs) unit=%s (%.1fs)'
          % (n, list(G) == [R(1)], tA, dimh, vd, tB, S.ngens(), len(eqs), list(Gf) == [S(1)], tC))
    sys.stdout.flush()
