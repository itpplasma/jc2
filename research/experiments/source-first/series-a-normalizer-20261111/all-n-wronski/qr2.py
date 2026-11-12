# Quadratic-relation test, class-specific version. Relations sum_{i<=j} c_ij(x) X_i X_j = 0 with fixed polynomial
# coefficients of degree <= e (x the variable of the generators). Consequences of (III) hold on both sign
# classes; a Wronski plane with a class-dependent Wronskian T_(d,+-) gives a relation on one class only.
# Printed: dimension of the relation space on class +, on class -, on the union; "specific" = class - union.
# Generator sets:
#   r1: 1, U, K, U', K', U'', K''            r2: 1, U, K, U', K', V, V'          r3: 1, U, K, U', K', (U-1)/r, (K-1)/r
#   s1: 1, u, ub, a, ab and their s-derivatives D (odd generators pair only with odd ones)
#   s2: s1 plus second derivatives          m1: 1, ue, uo, ae, ao and their r-derivatives (r-line, matrix entries)
# usage: python3 qr2.py SET e d
import sys, itertools, time
from wtools import *
from wtools import _gram_spectrum

name, e, d = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
t0 = time.time()
def gens(o):
    U, K = o['U'], o['K']
    if name == 'r1': return [R(1), U, K, U.derivative(), K.derivative(), U.derivative(2), K.derivative(2)], [0] * 7
    if name == 'r2': return [R(1), U, K, U.derivative(), K.derivative(), o['V'], o['V'].derivative()], [0] * 7
    if name == 'r3': return [R(1), U, K, U.derivative(), K.derivative(), (U - 1) // r, (K - 1) // r], [0] * 7
    if name in ('s1', 's2'):
        L = [o['u'], o['ub'], o['a'], o['ab']]
        L = L + [f.derivative() for f in L] + ([f.derivative(2) for f in L] if name == 's2' else [])
        return [Ts(1)] + L, [0] + [1] * len(L)
    if name == 'm1':
        L = [o['ue'], o['uo'], o['ae'], o['ao']]
        L = L + [f.derivative() for f in L]
        return [R(1)] + L, [0] + [1] * len(L)
G0, par = gens(classes(d)['+'][0])
prods = [(i, j) for i, j in itertools.combinations_with_replacement(range(len(G0)), 2) if par[i] == par[j]]
nunk = len(prods) * (e + 1)
def rows_for(sols):
    rows = []
    for o in sols:
        G, _ = gens(o)
        P = [G[i] * G[j] for i, j in prods]
        top = max(p.degree() for p in P) + e
        for k in range(top + 1):
            row = []
            for p in P:
                row += [p[k - m] if 0 <= k - m <= p.degree() else C(0) for m in range(e + 1)]
            rows.append(row)
    return rows
out = {}
for key, sols in [('+', classes(d)['+']), ('-', classes(d)['-']), ('union', classes(d)['+'] + classes(d)['-'])]:
    rows = rows_for(sols)
    spec, nr, nc, dropped = _gram_spectrum(rows, nunk)
    n0, nxt = count_null(spec)
    out[key] = (n0, nxt, nr)
print('QR2 %s e=%d d=%d: %d products x %d = %d unknowns; relations on class + %d (rows %d, next %s), class - %d (rows %d, next %s), '
      'union %d (rows %d, next %s) => class-specific: + %d, - %d; %.0fs' % (
      name, e, d, len(prods), e + 1, nunk, out['+'][0], out['+'][2], out['+'][1], out['-'][0], out['-'][2], out['-'][1],
      out['union'][0], out['union'][2], out['union'][1], out['+'][0] - out['union'][0], out['-'][0] - out['union'][0], time.time() - t0))
