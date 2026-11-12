# Linear-relation test (LR): fixed polynomials c_i(x) of degree <= e with sum_i c_i X_i = 0 for every solution of a
# class. Detects a fixed linear (reflection-)differential system satisfied by the solutions, e.g. a Dunkl-type
# system  D u = alpha u + beta a + gamma ub + delta ab  with fixed coefficients, or a fixed Fuchsian system for (U, K).
#   s1: u, ub, a, ab, Du, Dub, Da, Dab        s2: s1 plus D^2 of each       r1: 1, U, K, U', K', U'', K''
#   m1: ue, uo, ae, ao and their r-derivatives (first and second)
# Printed: relation dimension on class +, class -, union (relations implied by (III) hold on the union).
# usage: python3 lr.py SET e d
import sys, time
from wtools import *
from wtools import _gram_spectrum
name, e, d = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
t0 = time.time()
def gens(o):
    if name in ('s1', 's2'):
        L = [o['u'], o['ub'], o['a'], o['ab']]
        return L + [f.derivative() for f in L] + ([f.derivative(2) for f in L] if name == 's2' else [])
    if name == 'r1':
        U, K = o['U'], o['K']
        return [R(1), U, K, U.derivative(), K.derivative(), U.derivative(2), K.derivative(2)]
    if name == 'm1':
        L = [o['ue'], o['uo'], o['ae'], o['ao']]
        return L + [f.derivative() for f in L] + [f.derivative(2) for f in L]
n = len(gens(classes(d)['+'][0])); nunk = n * (e + 1)
def rows_for(sols):
    rows = []
    for o in sols:
        G = gens(o)
        top = max(g.degree() for g in G) + e
        for k in range(top + 1):
            row = []
            for g in G:
                row += [g[k - m] if 0 <= k - m <= g.degree() else C(0) for m in range(e + 1)]
            rows.append(row)
    return rows
out = {}
for key, sols in [('+', classes(d)['+']), ('-', classes(d)['-']), ('union', classes(d)['+'] + classes(d)['-'])]:
    spec, nr, nc, dropped = _gram_spectrum(rows_for(sols), nunk)
    n0, nxt = count_null(spec); out[key] = (n0, nxt, nr)
print('LR %s e=%d d=%d: %d unknowns; relations on class + %d (rows %d, next %s), class - %d (rows %d, next %s), union %d (rows %d) => specific + %d, - %d; %.0fs' % (
    name, e, d, nunk, out['+'][0], out['+'][2], out['+'][1], out['-'][0], out['-'][2], out['-'][1], out['union'][0], out['union'][2],
    out['+'][0] - out['union'][0], out['-'][0] - out['union'][0], time.time() - t0))
