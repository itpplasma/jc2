# Topological types of the real solutions. Under Conjecture W with T free of real zeros, a real plane <f, h>
# gives f/h: RP^1 -> RP^1 without real critical points, a covering of degree k = d - 2j, and (Eremenko-Gabrielov
# count) the real planes of a fibre split by j as the ballot numbers binom(d-1, j) - binom(d-1, j-1),
# j = 0..floor((d-1)/2): (1,1,2), (1,2), (1,3,2), (1,4,5) for d = 3..6 with the totals 2, 3, 6, 10.
# Printed for each real solution: the numbers of real zeros of U, K, u(tau), z(tau), of Wr(U,K) and Wr(u,z)
# (real critical points of K/U and psi = z/u), and the degrees of K/U on the real r-line and of psi on the real
# tau-line (signed count of preimages of a generic value).  usage: python3 real_types.py
from wtools import *
from collections import Counter
RR = C.real_field() if hasattr(C, 'real_field') else None
def nreal(p):
    return sum(m for x, m in p.roots() if abs(x.imag()) < C(10) ** (-100) * (1 + abs(x)))
def degree_real(f, h, val=C('0.3712894017')):
    """signed number of real preimages of val under f/h (f, h real polynomials): the topological degree."""
    p = f - val * h
    tot = 0
    for x, m in p.roots():
        if abs(x.imag()) < C(10) ** (-100) * (1 + abs(x)):
            w = wr(h, f)(x.real())        # derivative of f/h has the sign of Wr(h, f) = h f' - h' f
            tot += 1 if w.real() > 0 else -1
    return tot
for d in range(2, 7):
    for sg in '+-':
        types = Counter()
        lines = []
        for o in classes(d)[sg]:
            U, K = o['U'], o['K']
            if max(abs(c.imag()) for c in U.list() + K.list()) > C(10) ** (-100): continue
            u, a = o['u'], o['a']
            key = (nreal(U), nreal(K), nreal(u), nreal(a), nreal(wr(U, K)), nreal(wr(u, a)),
                   abs(degree_real(K, U)), abs(degree_real(a, u)))
            types[key] += 1
        print('d=%d class %s: %d real solutions; types (#real zeros of U, K, u, z, Wr(U,K), Wr(u,z); |deg K/U|, |deg psi|): %s' % (
            d, sg, sum(types.values()), dict(types)))
