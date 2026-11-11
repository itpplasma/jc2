# Equation (III) alone over QQ: the eliminant of g_1 = U'(0) - K'(0) on the C(2d,d) solutions,
# its factorization over QQ, and the norm N_d = prod over solutions of g_1 (N_d != 0 <=> no solution with U - K = O(r^2)).
# usage: python3 structure_g_norm.py dmax
import sys, time
from sage.all import QQ, PolynomialRing, binomial, factor, matrix, ZZ
from common import conditions_g
dmax = int(sys.argv[1])
for d in range(1, dmax + 1):
    t0 = time.time()
    Ra, wa, ua, gensa = conditions_g(d, QQ, homog=False)
    I = Ra.ideal(gensa); G = I.groebner_basis('libsingular:std'); I = Ra.ideal(G)
    B = I.normal_basis(); nb = len(B)
    idx = {m: i for i, m in enumerate(B)}
    g1 = Ra.gens()[0]
    M = matrix(QQ, nb, nb)
    for i, m in enumerate(B):
        f = I.reduce(g1 * m)
        for c, mon in zip(f.coefficients(), f.monomials()):
            M[i, idx[mon]] = c
    cp = M.charpoly('x')
    N = cp(0) * (-1) ** nb          # = det M = product of g_1 over the solutions
    fac = cp.factor()
    print('d=%d: %d solutions; eliminant of g_1 has degree %d, factor degrees over QQ %s; squarefree: %s' % (d, nb, cp.degree(), sorted([(f.degree(), e) for f, e in fac]), cp.is_squarefree()))
    print('   norm of g_1 = %s' % (factor(N),))
    print('   (%.1fs)' % (time.time() - t0)); sys.stdout.flush()
