# Archimedean picture of the solutions of (III) of exact degree d <= 6 (points of solutions.py), per sign
# eps = sign of k_d/u_d. Printed: range of g_1 = U'(0) - K'(0) (degree 1: g_1 = h = +-sqrt(3)/2), min |g_1|,
# range of U'(0), the smallest modulus of a zero of U (degree 1: 1/(3(1+h)) = 0.1786 for +, 2.488 for -),
# and the smallest ratio |second smallest zero| / |smallest zero|.
# usage: python3 archimedean.py sol_dir
import sys
from sage.all import load, ComplexField, PolynomialRing
sd = sys.argv[1]
C = ComplexField(300); R = PolynomialRing(C, 'r')
for d in range(1, 7):
    sols = load(sd + '/solutions_d%d.sobj' % d)
    for sgn in ['+', '-']:
        g1s = []; u1s = []; r1 = []; ratio = []
        for U, K in sols:
            if ((K[d] / U[d]).real() > 0) != (sgn == '+'): continue
            g1s.append(complex(U[1] - K[1])); u1s.append(complex(U[1]))
            z = sorted(abs(x) for x, m in R([C(a) for a in U]).roots())
            r1.append(float(z[0]))
            if d > 1: ratio.append(float(z[1] / z[0]))
        print('d=%d %s (%2d sol.): Re g_1 in [%.4f, %.4f], max|Im g_1| %.3f, min|g_1| %.4f; Re U\'(0) in [%.4f, %.4f], max|Im U\'(0)| %.4f; smallest zero of U: |r_1| in [%.4f, %.4f]%s' % (
            d, sgn, len(g1s), min(v.real for v in g1s), max(v.real for v in g1s), max(abs(v.imag) for v in g1s),
            min(abs(v) for v in g1s), min(v.real for v in u1s), max(v.real for v in u1s), max(abs(v.imag) for v in u1s), min(r1), max(r1),
            ('; min |r_2|/|r_1| = %.2f' % min(ratio)) if ratio else ''))
