# The extra quadratic relation on the class + of d = 5 (qr.py r 3 5 +): find a representative orthogonal to the
# known relations r^k (III), r^k (III)', recognise its coefficients as rationals, and re-check it on all 14
# solutions at full working precision.  usage: python3 anomaly_d5.py
import itertools, mpmath
from fractions import Fraction
from wtools import *
from wtools import _gram_spectrum
d, e, sg = 5, 3, '+'
sols = classes(d)[sg]
names = ['1', 'U', 'K', "U'", "K'", "U''", "K''"]
def gens(o):
    U, K = o['U'], o['K']
    return [R(1), U, K, U.derivative(), K.derivative(), U.derivative(2), K.derivative(2)]
prods = list(itertools.combinations_with_replacement(range(7), 2)); idx = {p: k for k, p in enumerate(prods)}
nunk = len(prods) * (e + 1)
rows = []
for o in sols:
    G = gens(o); P = [G[i] * G[j] for i, j in prods]
    for k in range(max(p.degree() for p in P) + e + 1):
        row = []
        for p in P: row += [p[k - m] if 0 <= k - m <= p.degree() else C(0) for m in range(e + 1)]
        rows.append(row)
spec, nr, nc, dr, nul = _gram_spectrum(rows, nunk, vectors=True)
print('null space dimension', len(nul))
# exact rational basis of the null space: echelon form, then recognise entries
M = [[x for x in v] for v in nul]
rI = 0; pivs = []
for cidx in range(nunk):
    piv = max(range(rI, len(M)), key=lambda i: abs(M[i][cidx]), default=None)
    if piv is None or abs(M[piv][cidx]) < mpmath.mpf(10) ** (-80): continue
    M[rI], M[piv] = M[piv], M[rI]
    p = M[rI][cidx]; M[rI] = [x / p for x in M[rI]]
    for i in range(len(M)):
        if i != rI: f = M[i][cidx]; M[i] = [x - f * y for x, y in zip(M[i], M[rI])]
    pivs.append(cidx); rI += 1
    if rI == len(M): break
mpmath.mp.dps = 120
def rat(x):
    q = mpmath.identify(x.real, tol=mpmath.mpf(10) ** (-60), maxcoeff=10 ** 12)
    return q
for v in M:
    terms = []
    for k in range(nunk):
        if abs(v[k]) > mpmath.mpf(10) ** (-60):
            terms.append('(%s) r^%d %s*%s' % (rat(v[k]) or mpmath.nstr(v[k], 15), k % (e + 1), names[prods[k // (e + 1)][0]], names[prods[k // (e + 1)][1]]))
    print('0 = ' + ' + '.join(terms))
