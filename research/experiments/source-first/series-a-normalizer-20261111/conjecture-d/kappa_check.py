"""Reconstruct the solutions of K^2 - K - r = kappa U (rU - r)' from the msolve
parametrizations written by kappa_family.py, check the residual of the equation at
1000 bits, and print the solutions with the smallest Re Q (Q = k1^2 - 2 kappa u1^2)
and the smallest |g1| sqrt(2 kappa) - 1.
usage: python3 kappa_check.py workdir kappa d
"""
import sys, os, ast
from sage.all import QQ, PolynomialRing, ComplexField, sqrt

wd, kap, d = sys.argv[1], QQ(sys.argv[2]), int(sys.argv[3])
CC = ComplexField(1000)
P = PolynomialRing(QQ, 'x')
tag = 'k%s_%s_d%d' % (kap.numerator(), kap.denominator(), d)
data = ast.literal_eval(open(os.path.join(wd, tag + '.out')).read().strip().rstrip(':'))
par = data[1]
names = par[3]
f = P(par[5][1][0][1]); den = P(par[5][1][1][1])
nums = [(P(n[0][1]), QQ(n[1])) for n in par[5][1][2]]
rows = []
for x, e in f.roots(CC):
    vals = {names[-1]: x}
    for (num, c), nm in zip(nums, names[:-1]):
        vals[nm] = -num(x) / (c * den(x))
    u = [CC(1)] + [vals['u%d' % j] for j in range(1, d + 1)]
    k = [CC(1), 1 + 2 * kap * u[1]] + [vals['k%d' % j] for j in range(2, d + 1)]
    res = 0
    for m in range(1, 2 * d + 1):
        K2 = sum(k[i] * k[m - i] for i in range(max(0, m - d), min(m, d) + 1))
        UW = sum(u[i] * (m - i + 1) * u[m - i] for i in range(max(0, m - d), min(m - 1, d) + 1))
        lhs = K2 - (k[m] if m <= d else 0) - (1 if m == 1 else 0) - kap * UW
        scale = max(abs(K2), abs(kap * UW), 1)
        res = max(res, abs(lhs) / scale)
    g1 = u[1] - k[1]
    Q = k[1] ** 2 - 2 * kap * u[1] ** 2
    cls = 1 if (k[d] / u[d]).real() > 0 else -1
    real = all(abs(z.imag()) < 1e-30 * max(abs(z), 1) for z in u[1:] + k[1:])
    rows.append((Q, g1, cls, real, res, u))
print('kappa=%s d=%d: %d solutions, max relative residual %.1e' % (kap, d, len(rows), max(r[4] for r in rows)))
print('smallest Re Q:')
for Q, g1, cls, real, res, u in sorted(rows, key=lambda t: t[0].real())[:4]:
    print('   class %+d real=%s  Q=%.6e%+.3ei  g1=%.6f%+.3ei  u1=%.6f%+.3ei  |u_d|=%.2e' % (
        cls, real, Q.real(), Q.imag(), g1.real(), g1.imag(), u[1].real(), u[1].imag(), abs(u[d])))
s2k = sqrt(CC(2 * kap))
print('smallest |g1| sqrt(2 kappa) - 1:')
for Q, g1, cls, real, res, u in sorted(rows, key=lambda t: abs(t[1]) * s2k)[:3]:
    print('   class %+d real=%s  margin=%.6e  g1=%.6f%+.3ei  Q=%.4e%+.3ei' % (
        cls, real, abs(g1) * s2k - 1, g1.real(), g1.imag(), Q.real(), Q.imag()))
