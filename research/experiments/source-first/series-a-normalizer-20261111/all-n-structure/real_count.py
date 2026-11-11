# Number of real solutions of (III) of exact degree d (d <= 6), per sign eps = sign of k_d/u_d,
# from the high-precision points of solutions.py; compared with 2*binomial(d-1, floor((d-1)/2)).
# usage: python3 real_count.py sol_dir
import sys
from sage.all import load, binomial, PolynomialRing, ComplexField
sd = sys.argv[1]
for d in range(1, 7):
    sols = load(sd + '/solutions_d%d.sobj' % d)
    cnt = {'+': 0, '-': 0}; tot = {'+': 0, '-': 0}; minim = None
    for U, K in sols:
        s = '+' if (K[d] / U[d]).real() > 0 else '-'
        tot[s] += 1
        im = max(abs(a.imag()) for a in U + K)
        if im < 1e-200: cnt[s] += 1
        else: minim = im if minim is None else min(minim, im)
    print('d=%d: real solutions %d (sign +: %d of %d, sign -: %d of %d); 2*binom(d-1, floor((d-1)/2)) = %d; smallest max|Im coeff| among non-real: %s' % (
        d, cnt['+'] + cnt['-'], cnt['+'], tot['+'], cnt['-'], tot['-'], 2 * binomial(d - 1, (d - 1) // 2), ('%.2e' % float(minim)) if minim else '-'))
