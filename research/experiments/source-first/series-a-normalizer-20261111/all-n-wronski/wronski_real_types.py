# Control for real_types.py: real planes in Wronski fibres of Gr(2, d+1) over random real T of degree 2d-2
# without real zeros (as in ../all-n-structure/wronski_real.py). For each real plane <y, yt>: the covering degree
# |deg(yt/y)| of RP^1 -> RP^1 (no real critical points, so every real element of the plane has this many real
# zeros counted on RP^1) and the number of real zeros of the degree-(d-1) element y and of the degree-d
# element yt.  usage: python3 wronski_real_types.py d seed ntrials
import sys, random
from collections import Counter
from sage.all import QQ, PolynomialRing, ComplexField
d = int(sys.argv[1]); random.seed(int(sys.argv[2])); ntr = int(sys.argv[3])
CF = ComplexField(300)
n = d - 1
names = ['a%d' % i for i in range(n)] + ['b%d' % i for i in range(d + 1) if i != d - 1]
S = PolynomialRing(QQ, names); G = S.gens(); A = G[:n]; B = list(G[n:])
Rx = PolynomialRing(S, 'x'); x = Rx.gen()
Px = PolynomialRing(CF, 'x')
def nreal(p):
    return sum(m for z, m in p.roots() if abs(z.imag()) < 1e-60 * (1 + abs(z)))
def cover_degree(f, h, c=CF('0.4137')):
    p = f - c * h; tot = 0
    for z, m in p.roots():
        if abs(z.imag()) < 1e-60 * (1 + abs(z)):
            w = (h * f.derivative() - h.derivative() * f)(z.real())
            tot += 1 if w.real() > 0 else -1
    if (f - c * h).degree() < max(f.degree(), h.degree()):   # preimage at infinity
        tot += 0
    return abs(tot)
for trial in range(ntr):
    T = Rx(1)
    for k in range(d - 1):
        a = QQ(random.randint(-9, 9)) / 3; b = QQ(random.randint(1, 9)) / 3
        T *= (x - a) ** 2 + b ** 2
    y = x ** n + sum(A[i] * x ** i for i in range(n))
    bl = B[:d - 1] + [0] + B[d - 1:]
    yt = sum(bl[i] * x ** i for i in range(d + 1))
    I = S.ideal((y * yt.derivative() - y.derivative() * yt - T).list())
    V = I.variety(CF)
    types = Counter()
    for p in V:
        if not all(abs(p[g].imag()) < 1e-60 for g in G): continue
        yy = Px([p[A[i]].real() for i in range(n)] + [1])
        yyt = Px([p[bl[i]].real() if bl[i] != 0 else 0 for i in range(d + 1)])
        types[(cover_degree(yyt, yy), nreal(yy), nreal(yyt))] += 1
    bydeg = Counter()
    for (k, a_, b_), c in types.items(): bydeg[k] += c
    print('d=%d trial %d: %d planes, %d real; real planes by covering degree %s; (degree, real zeros of y, of yt): %s' % (
        d, trial, len(V), sum(types.values()), dict(sorted(bydeg.items(), reverse=True)), dict(types)), flush=True)
