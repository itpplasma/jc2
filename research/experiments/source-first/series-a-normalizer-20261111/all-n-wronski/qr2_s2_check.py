# The 12 class-specific relations of qr2.py s2 (e = 2, d = 6) are X_i * L0, i = 1..12, where X_i runs over the odd
# generators and L0 = E(c u - a) - E(c ub - ab), E = s^2 D^2 - 3 s D + 3, c = rho (lr_show.log: deg(c u - a) <= d-2,
# so E kills the odd part of c u - a). Check: L0 = 0 on the class, and the 12 products are linearly independent on
# the other class (hence modulo all relations of the union).  usage: python3 qr2_s2_check.py
from wtools import *
from wtools import _gram_spectrum
d = 6
def L0(o, c):
    f = c * o['u'] - o['a']; fb = c * o['ub'] - o['ab']
    E = lambda g: s ** 2 * g.derivative(2) - 3 * s * g.derivative() + 3 * g
    return E(f) - E(fb)
def X(o):
    L = [o['u'], o['ub'], o['a'], o['ab']]
    return L + [g.derivative() for g in L] + [g.derivative(2) for g in L]
for sg, other in [('+', '-'), ('-', '+')]:
    c = classes(d)[sg][0]['rho']
    res = max(L0(o, c).norm(2) / o['u'].norm(2) for o in classes(d)[sg])
    rows = []
    for o in classes(d)[other]:
        P = [x * L0(o, c) for x in X(o)]
        for k in range(max(p.degree() for p in P) + 1):
            rows.append([p[k] for p in P])
    spec, nr, nc, dr = _gram_spectrum(rows, 12)
    print('class %s: max relative norm of L0 on the class %.1e; the 12 products X_i L0 on class %s: %d null vectors (next %s)' % (
        sg, float(res), other, count_null(spec)[0], count_null(spec)[1]))
