# All solutions of exact degree d (d <= 6) of (III) 3 (K^2 - K - r) = 2 U (r U - r)', U(0) = K(0) = 1,
# numerically to high precision, from the msolve rational parametrizations (variable x = g_1, g = U - K).
# Writes solutions_d{d}.sobj (list of (Ucoeffs, Kcoeffs) over ComplexField(prec)) into the scratch dir
# and prints the residual of (III) on every solution.
# usage: sage -python solutions.py dmax msolve_dir out_dir [prec]
import sys, os, ast
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'higher-n'))
from sage.all import QQ, PolynomialRing, ComplexField, save
from common import series_u

dmax = int(sys.argv[1]); wd = sys.argv[2]; od = sys.argv[3]
prec = int(sys.argv[4]) if len(sys.argv) > 4 else 400
CC = ComplexField(prec)
P = PolynomialRing(QQ, 'x'); x = P.gen()
for d in range(1, dmax + 1):
    data = ast.literal_eval(open(os.path.join(wd, 'g_exact_d%d.out' % d)).read().strip().rstrip(':'))
    par = data[1]; names = par[3]; w = P(par[5][1][0][1]); wp = P(par[5][1][1][1]); prm = par[5][1][2]
    roots = [z for z, m in w.roots(CC)]
    assert len(roots) == w.degree()
    sols = []
    worst = CC(0).real()
    for z in roots:
        val = {'g1': z}
        for nm, (v, c) in zip(names[:-1], prm):
            val[nm] = -P(v[1])(z) / (c * wp(z))
        g = [CC(0)] + [val['g%d' % j] for j in range(1, d + 1)]
        u = series_u(g, CC(1), 2 * d, CC)
        U = u[:d + 1]; K = [U[j] - g[j] for j in range(d + 1)]
        tail = max(abs(t) for t in u[d + 1:])
        # residual of (III) directly
        R = PolynomialRing(CC, 'r'); r = R.gen()
        Up = R(U); Kp = R(K)
        res = 3 * (Kp**2 - Kp - r) - 2 * Up * (r * Up - r).derivative()
        e = max([abs(c) for c in res.list()] + [tail]) / max(abs(c) for c in Up.list())
        worst = max(worst, e)
        sols.append((U, K))
    save(sols, os.path.join(od, 'solutions_d%d.sobj' % d))
    print('d=%d: %d solutions, log10 of worst relative residual of (III) and of the series tail: %.1f' % (d, len(sols), float(worst.log(10)) if worst != 0 else -9999))
