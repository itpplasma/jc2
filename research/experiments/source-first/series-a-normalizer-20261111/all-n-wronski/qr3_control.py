# Positive control for qr3.py: the real planes <y, yt> of one Wronski fibre of Gr(2, 7) (d = 6, T real without real
# zeros, seed 7 as in wronski_real_types_ms.py), coordinates from msolve at 2048 bits. Generators
# X = 1, y, yt, y', yt', y'', yt'' with the coefficient bounds of qr3.py; the relations Wr(y, yt) = T and its
# derivative must appear (NEW >= 1; no "known" relations here).  usage: python3 qr3_control.py SCRATCHDIR [e]
import sys, random, subprocess, os, re, itertools
from sage.all import QQ, PolynomialRing
from wtools import *
from wtools import _gram_spectrum
sd = sys.argv[1]; e = int(sys.argv[2]) if len(sys.argv) > 2 else 2
d = 6; n = d - 1; random.seed(7)
names = ['a%d' % i for i in range(n)] + ['b%d' % i for i in range(d + 1) if i != d - 1]
S = PolynomialRing(QQ, names); G = S.gens(); A = G[:n]; B = list(G[n:])
Rx = PolynomialRing(S, 'x'); x = Rx.gen()
T = Rx(1)
for k in range(d - 1):
    a = QQ(random.randint(-9, 9)) / 3; b = QQ(random.randint(1, 9)) / 3
    T *= (x - a) ** 2 + b ** 2
y = x ** n + sum(A[i] * x ** i for i in range(n)); bl = B[:d - 1] + [0] + B[d - 1:]
yt = sum(bl[i] * x ** i for i in range(d + 1))
eqs = [q for q in (y * yt.derivative() - y.derivative() * yt - T).list() if q != 0]
fin = os.path.join(sd, 'qr3ctl.ms'); fout = fin.replace('.ms', '.out')
with open(fin, 'w') as fh:
    fh.write(','.join(names) + '\n0\n' + ',\n'.join(str(q).replace(' ', '') for q in eqs) + '\n')
subprocess.run(['msolve', '-f', fin, '-o', fout, '-t', '4', '-p', '2048'], check=True)
txt = re.sub(r'(-?\d+) / 2\^(\d+)', r'QQ(\1)/QQ(2)**\2', open(fout).read().strip().rstrip(':'))
data = eval(txt, {'QQ': QQ, '__builtins__': {}})       # msolve output, generated locally
planes = []
for sol in data[1][1]:
    v = {nm: C((QQ(iv[0]) + QQ(iv[1])) / 2) for nm, iv in zip(names, sol)}
    planes.append((R([v['a%d' % i] for i in range(n)] + [1]), R([v[str(bl[i])] if bl[i] != 0 else 0 for i in range(d + 1)])))
print('control: %d real planes' % len(planes))
gens = lambda p: [R(1), p[0], p[1], p[0].derivative(), p[1].derivative(), p[0].derivative(2), p[1].derivative(2)]
prods = list(itertools.combinations_with_replacement(range(7), 2))
bound = lambda i, j: 2 * d if (i, j) == (0, 0) else (d + e if i == 0 else e)
nunk = sum(bound(*p) + 1 for p in prods)
rows = []
for p in planes:
    Gp = gens(p); P = [Gp[i] * Gp[j] for i, j in prods]
    top = max(P[k].degree() + bound(*prods[k]) for k in range(len(prods)))
    for kk in range(top + 1):
        row = []
        for k, q in enumerate(P):
            row += [q[kk - m] if 0 <= kk - m <= q.degree() else C(0) for m in range(bound(*prods[k]) + 1)]
        rows.append(row)
spec, nr, nc, dr = _gram_spectrum(rows, nunk)
print('QR3 control e=%d: %d unknowns, %d rows; null %d, next %s' % (e, nunk, nr, count_null(spec)[0], count_null(spec)[1]))
# negative control: the same polynomials with yt taken from the next plane (no Wronskian relation)
planes2 = [(planes[i][0], planes[(i + 1) % len(planes)][1]) for i in range(len(planes))]
rows = []
for p in planes2:
    Gp = gens(p); P = [Gp[i] * Gp[j] for i, j in prods]
    top = max(P[k].degree() + bound(*prods[k]) for k in range(len(prods)))
    for kk in range(top + 1):
        row = []
        for k, q in enumerate(P):
            row += [q[kk - m] if 0 <= kk - m <= q.degree() else C(0) for m in range(bound(*prods[k]) + 1)]
        rows.append(row)
spec, nr, nc, dr = _gram_spectrum(rows, nunk)
print('QR3 scrambled control e=%d: null %d, next %s (the difference to the line above counts the Wronskian relations)' % (e, count_null(spec)[0], count_null(spec)[1]))
