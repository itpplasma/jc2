# The linear relations among the coefficients of (u, a) on one class (span.py), reduced to echelon form.
# usage: python3 span_rel.py d sign
import sys, mpmath
from wtools import *
from wtools import _gram_spectrum
d, sg = int(sys.argv[1]), sys.argv[2]
sols = classes(d)[sg]
rows = [[o['u'][k] for k in range(d + 1)] + [o['a'][k] for k in range(d + 1)] for o in sols]
spec, nr, nc, dr, nul = _gram_spectrum(rows, 2 * d + 2, vectors=True)
labels = ['u%d' % k for k in range(d + 1)] + ['a%d' % k for k in range(d + 1)]
M = [[x for x in v] for v in nul]
# echelon from the right (highest coefficients first)
order = list(range(2 * d + 1, -1, -1))
rI = 0
for cidx in order:
    piv = max(range(rI, len(M)), key=lambda i: abs(M[i][cidx]), default=None)
    if piv is None or abs(M[piv][cidx]) < mpmath.mpf(10) ** (-80): continue
    M[rI], M[piv] = M[piv], M[rI]
    p = M[rI][cidx]; M[rI] = [x / p for x in M[rI]]
    for i in range(len(M)):
        if i != rI: f = M[i][cidx]; M[i] = [x - f * y for x, y in zip(M[i], M[rI])]
    rI += 1
    if rI == len(M): break
print('d=%d class %s, rho = k_d/u_d = %s, c = a_d/u_d = %s' % (d, sg, sols[0]['rho'].n(20), (sols[0]['a'][d] / sols[0]['u'][d]).n(20)))
for v in M:
    print('  0 = ' + ' + '.join('(%s) %s' % (mpmath.nstr(v[k], 12), labels[k]) for k in range(2 * d + 2) if abs(v[k]) > mpmath.mpf(10) ** (-60)))
