# Calibration of the tests in wtools.py: (1) data load and identities for d <= 6; (2) positive controls on an
# actual Wronski fibre of Gr(2,5) (d = 4): test A on the degree-3 elements, test C on the bases, test C on bases
# mixed with junk generators, test HS; (3) the old negative result for y = U (test A) is reproduced.
# Output: entries "null k, next x": k = number of relative Gram eigenvalues below 10^-150 (exact null vectors),
# x = log10 of the next one.  usage: python3 calibrate.py
import random, time
from sage.all import QQ, PolynomialRing
from wtools import *

t0 = time.time()
for d in range(1, 7):
    cl = classes(d)
    print('d=%d: |P+| = %d, |P-| = %d (identities u ab - ub a = 2s, det of the r-matrix = 1 asserted)' % (d, len(cl['+']), len(cl['-'])))
print('load time %.0fs' % (time.time() - t0), flush=True)

# positive control: fibre of the Wronski map over a random T without real zeros, d = 4
random.seed(1)
d = 4; n = d - 1
names = ['a%d' % i for i in range(n)] + ['b%d' % i for i in range(d + 1) if i != d - 1]
Sg = PolynomialRing(QQ, names); G = Sg.gens(); A = G[:n]; B = list(G[n:])
Rx = PolynomialRing(Sg, 'x'); x = Rx.gen()
T = Rx(1)
for k in range(d - 1):
    a = QQ(random.randint(-9, 9)) / 3; b = QQ(random.randint(1, 9)) / 3
    T *= (x - a) ** 2 + b ** 2
y = x ** n + sum(A[i] * x ** i for i in range(n))
bl = B[:d - 1] + [0] + B[d - 1:]
yt = sum(bl[i] * x ** i for i in range(d + 1))
I = Sg.ideal((y * yt.derivative() - y.derivative() * yt - T).list())
pts = I.variety(C)
ys = [R([p[A[i]] for i in range(n)] + [1]) for p in pts]
yts = [R([p[bl[i]] if bl[i] != 0 else 0 for i in range(d + 1)]) for p in pts]
print('control fibre: %d planes' % len(pts))
print('  test A on the degree-3 elements, degT=6:', fmt(test_A(ys, 6)))
print('  test A on the degree-4 elements, degT=6:', fmt(test_A(yts, 6)))
print('  test HS on the degree-3 elements, degA=6, degB=5:', fmt(test_HS(ys, 6, 5)))
gens = [[R(1), r, r ** 2, y1, y2] for y1, y2 in zip(ys, yts)]
print('  test C on <1, r, r^2, y, yt>:', fmtC(test_C(gens, [1, 1, 1, 0, 0], [0] * 5, 6)))
gens = [[R(1), r, y1, y2, y1 ** 2 // r ** 2, (y1 * y2) // r ** 3] for y1, y2 in zip(ys, yts)]
print('  test C on <1, r, y, yt, junk, junk>:', fmtC(test_C(gens, [1, 1, 0, 0, 0, 0], [0] * 6, 8)))
print('  test ric on (y, yt) (negative: a fibre is no Riccati family), degD=0, degABC=2:', fmt(test_ric(list(zip(ys, yts)), 0, 2)))
# positive control for ric: f_c = y + c yt for one fixed plane solves T f'' - T' f' + Q f = 0, so
# T Wr(f, f') = -Q f^2 + T' f f' - T f'^2 with fixed T, Q
fs = [ys[0] + C(c) * yts[0] for c in [0.3, -1.7, 2.2, 0.9, -0.4]]
print('  test ric on (f, f\') for f in one fixed plane, degD=6, degABC=6:', fmt(test_ric([(f, f.derivative()) for f in fs], 6, 6)))
# old negative result
for sg in '+-':
    print('reproduce: d=4 class %s, test A on U, degT=8:' % sg, fmt(test_A([o['U'] for o in classes(4)[sg]], 8)))
print('time %.0fs' % (time.time() - t0))
