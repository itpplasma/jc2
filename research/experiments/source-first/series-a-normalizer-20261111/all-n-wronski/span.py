# Linear span of the solutions of one class: rank of the matrix whose rows are the coefficient vectors of
# (u, a) (sigma-line; the sign (u,a) -> (-u,-a) does not change the span) and of (1, U, K) (affine span).
# usage: python3 span.py
from wtools import *
from wtools import _gram_spectrum
for d in range(2, 7):
    for sg in '+-':
        sols = classes(d)[sg]
        rows_ua = [[o['u'][k] for k in range(d + 1)] + [o['a'][k] for k in range(d + 1)] for o in sols]
        rows_UK = [[C(1)] + [o['U'][k] for k in range(1, d + 1)] + [o['K'][k] for k in range(1, d + 1)] for o in sols]
        out = []
        for nm, rows, n in [('(u,a)', rows_ua, 2 * d + 2), ('(1,U,K)', rows_UK, 2 * d + 1)]:
            spec, nr, nc, dr = _gram_spectrum(rows, n)
            k0, nxt = count_null(spec)
            out.append('%s: %d solutions in C^%d, null %d (linear relations), rank %d, next %s' % (nm, len(sols), n, k0, n - k0, nxt))
        print('d=%d class %s: ' % (d, sg) + ' | '.join(out), flush=True)
