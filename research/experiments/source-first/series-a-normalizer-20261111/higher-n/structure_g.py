# Equation (III) alone:  3 (K^2 - K - lam r) = 2 U (r U - r)',  U(0) = K(0) = 1, deg <= d,  g = U - K.
# Unknowns g_1..g_d (and lam); conditions u_k(g, lam) = 0 for d+1 <= k <= 2d  (weights wt g_j = j, wt lam = 1).
# usage: python3 structure_g.py dmax [p]
import sys, time
from sage.all import QQ, GF, PolynomialRing, binomial, factor, ZZ
from common import conditions_g
dmax = int(sys.argv[1]); p = int(sys.argv[2]) if len(sys.argv) > 2 else 65521
F = GF(p)
for d in range(1, dmax + 1):
    t0 = time.time()
    # affine count (lam = 1)
    R, w, u, gens = conditions_g(d, F, homog=True)
    lam = R.gens()[-1]
    Ra, wa, ua, gensa = conditions_g(d, F, homog=False)
    Ia = Ra.ideal(gensa); Ga = Ia.groebner_basis('libsingular:std'); Ia = Ra.ideal(Ga)
    da = Ia.dimension(); va = Ia.vector_space_dimension() if da == 0 else None
    # leading forms (lam = 0): only the zero solution?
    top = [f.subs({lam: 0}) for f in gens]
    It = R.ideal(top + [lam]); dt = R.ideal(It.groebner_basis('libsingular:std')).dimension()
    # add g_1 = 0 (U - K = O(r^2)) and g_1 = g_2 = 0 (U - K = O(r^3)): homogeneous ideal zero-dimensional?
    res = []
    for lo in (2, 3):
        if d < lo: res.append('-'); continue
        Rl, wl, ul, gl = conditions_g(d, F, homog=True, lo=lo)
        J = Rl.ideal(Rl.ideal(gl).groebner_basis('libsingular:std'))
        dj = J.dimension()
        res.append('dim %d%s' % (dj, (' vdim %d' % J.vector_space_dimension()) if dj == 0 else ''))
    # radical / distinct solutions and whether g_1, g_d vanish somewhere
    g1 = Ra.gens()[0]; gd = Ra.gens()[-1]
    sat1 = Ra.ideal(Ga + [g1]).groebner_basis('libsingular:std'); satd = Ra.ideal(Ga + [gd]).groebner_basis('libsingular:std')
    print('d=%d GF(%d): solutions of (III) with multiplicity %s (C(2d,d)=%d), dim %d; leading forms have only the zero solution: %s; '
          'g_1=0 somewhere: %s; g_d=0 somewhere: %s; hom system with g_1=0: %s; with g_1=g_2=0: %s  (%.1fs)'
          % (d, p, va, binomial(2 * d, d), da, dt == 0, list(sat1) != [Ra(1)], list(satd) != [Ra(1)], res[0], res[1], time.time() - t0))
    sys.stdout.flush()
