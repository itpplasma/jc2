# p-adic valuations (p = 2, 3) of all coefficients g_j of g = U - K on the solutions of (III) of exact degree d.
# Uses the msolve parametrizations written by structure_g_exact.py (workdir/g_exact_d*.out):
# g_j = -v_j(x) / (c_j w'(x)) with w(x) = 0, x = g_1.   usage: python3 structure_g_padic.py dmax workdir [dmin]
import sys, os, ast
from sage.all import QQ, PolynomialRing
from structure_g_exact import newton_slopes
from common import conditions_g
dmax = int(sys.argv[1]); wd = sys.argv[2]; dmin = int(sys.argv[3]) if len(sys.argv) > 3 else 1
P = PolynomialRing(QQ, 'x'); x = P.gen()
B = PolynomialRing(QQ, 2, ['x', 'y']); bx, by = B.gens()
for d in range(dmin, dmax + 1):
    out = os.path.join(wd, 'g_exact_d%d.out' % d)
    if not os.path.exists(out): print('d=%d: no parametrization file' % d); continue
    data = ast.literal_eval(open(out).read().strip().rstrip(':'))
    par = data[1]; names = par[3]; w = P(par[5][1][0][1]); wp = P(par[5][1][1][1]); prm = par[5][1][2]
    assert wp == w.derivative()
    # sign convention check: all conditions vanish modulo w after substituting g_j = -v_j/(c_j w')
    inv = wp.inverse_mod(w)
    val = {'g1': x}
    for nm, (v, c) in zip(names[:-1], prm):
        val[nm] = (-P(v[1]) * inv / c) % w
    R, wts, ua, gens = conditions_g(d, QQ, homog=False)
    ok = all(f(*[val['g%d' % j] for j in range(1, d + 1)]) % w == 0 for f in gens)
    print('d=%d: %d solutions of exact degree d; all conditions vanish on the parametrization (exact check mod w): %s' % (d, w.degree(), ok))
    # coefficients of U and of K = U - g as elements of QQ[x]/(w); valuations of their values via the characteristic polynomial
    from sage.all import matrix
    def charpoly_mod_w(a):
        n = w.degree(); M = matrix(QQ, n, n)
        for i in range(n):
            c = ((a * x**i) % w).list(); c += [0] * (n - len(c)); M[i] = c
        return M.charpoly('y')
    gv = [val['g%d' % j] for j in range(1, d + 1)]
    for k in range(1, d + 1):
        uk = ua[k](*gv) % w
        Eu = charpoly_mod_w(uk); Ek = charpoly_mod_w((uk - gv[k - 1]) % w)
        print('   u_%d: 2-adic valuations %s;   K-coefficient k_%d: %s' % (k, newton_slopes(Eu, 2), k, newton_slopes(Ek, 2)))
    for j in range(1, d + 1):
        if j == 1: E = w
        else:
            v, c = prm[names.index('g%d' % j)]
            E = (c * wp(bx) * by + P(v[1])(bx)).resultant(w(bx), bx)      # polynomial in y whose roots are the values of g_j
            E = E.univariate_polynomial()
        print('   g_%d: 2-adic valuations (valuation, count) %s;  3-adic %s' % (j, newton_slopes(E, 2), newton_slopes(E, 3)))
    sys.stdout.flush()
