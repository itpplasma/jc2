# Exact check of the extra relation of section 6 (anomaly_d5.log, last relation) for d = 5: over each Q-irreducible
# factor of the eliminant w_5 of g_1 (msolve parametrization g_exact_d5.out of ../all-n-structure), build U, K in
# the number field, identify the sign class by rho = k_5/u_5 = +-2, and evaluate the relation exactly.
# usage: python3 anomaly_exact.py MSOLVE_DIR
import sys, os, ast, re
from fractions import Fraction
from sage.all import QQ, PolynomialRing, NumberField
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'higher-n'))
from common import series_u
wd = sys.argv[1]; d = 5
data = ast.literal_eval(open(os.path.join(wd, 'g_exact_d5.out')).read().strip().rstrip(':'))
par = data[1]; names = par[3]
P = PolynomialRing(QQ, 'x'); x = P.gen()
w = P(par[5][1][0][1]); wp = P(par[5][1][1][1]); prm = par[5][1][2]
# relation: parse the last line of anomaly_d5.log
line = [l for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'anomaly_d5.log')) if l.startswith('0 =')][-1]
terms = []
for tok in line.strip()[4:].split(' + '):
    coef, pw, prod = tok.rsplit(' ', 2)
    a, b = prod.split('*')
    terms.append((Fraction(coef.replace('(', '').replace(')', '').replace(' ', '')), int(pw[2:]), a, b))
print('relation with %d terms parsed' % len(terms))
for f, mult in w.factor():
    F = NumberField(f, 'z'); z = F.gen()
    val = {'g1': z}
    for nm, (v, c) in zip(names[:-1], prm):
        val[nm] = -P(v[1])(z) / (c * wp(z))
    g = [F(0)] + [val['g%d' % j] for j in range(1, d + 1)]
    u = series_u(g, F(1), 2 * d, F)
    assert all(t == 0 for t in u[d + 1:]), 'not a solution'
    RF = PolynomialRing(F, 'r'); r = RF.gen()
    U = RF(u[:d + 1]); K = RF([u[j] - g[j] for j in range(d + 1)])
    rho = K[d] / U[d]
    X = {'1': RF(1), 'U': U, 'K': K, "U'": U.derivative(), "K'": K.derivative(), "U''": U.derivative(2), "K''": K.derivative(2)}
    tot = sum((QQ(c.numerator) / QQ(c.denominator) * r ** p * X[a] * X[b] for c, p, a, b in terms), RF(0))
    print('factor of degree %d: rho = %s; relation evaluates to %s' % (f.degree(), rho, 'exactly 0' if tot == 0 else 'NONZERO'))
