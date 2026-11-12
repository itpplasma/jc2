# Same control as wronski_real_types.py, for d = 6, with msolve (real solutions only, isolating boxes).
# For each real plane: covering degree of yt/y on RP^1 and the real zeros of y, yt (from box midpoints, then
# Newton-free evaluation at 200 digits). usage: python3 wronski_real_types_ms.py d seed ntrials SCRATCHDIR
import sys, random, subprocess, os, ast
from collections import Counter
from sage.all import QQ, PolynomialRing, ComplexField, RealField
d = int(sys.argv[1]); random.seed(int(sys.argv[2])); ntr = int(sys.argv[3]); sd = sys.argv[4]
n = d - 1
names = ['a%d' % i for i in range(n)] + ['b%d' % i for i in range(d + 1) if i != d - 1]
S = PolynomialRing(QQ, names); G = S.gens(); A = G[:n]; B = list(G[n:])
Rx = PolynomialRing(S, 'x'); x = Rx.gen()
RF = RealField(400); CF = ComplexField(400); Px = PolynomialRing(CF, 'x')
def nreal(p):
    return sum(m for z, m in p.roots() if abs(z.imag()) < 1e-60 * (1 + abs(z)))
def cover_degree(f, h, c=CF('0.4137')):
    tot = 0
    for z, m in (f - c * h).roots():
        if abs(z.imag()) < 1e-60 * (1 + abs(z)):
            w = (h * f.derivative() - h.derivative() * f)(z.real())
            tot += 1 if w.real() > 0 else -1
    return abs(tot)
for trial in range(ntr):
    T = Rx(1)
    for k in range(d - 1):
        a = QQ(random.randint(-9, 9)) / 3; b = QQ(random.randint(1, 9)) / 3
        T *= (x - a) ** 2 + b ** 2
    y = x ** n + sum(A[i] * x ** i for i in range(n))
    bl = B[:d - 1] + [0] + B[d - 1:]
    yt = sum(bl[i] * x ** i for i in range(d + 1))
    eqs = [e for e in (y * yt.derivative() - y.derivative() * yt - T).list() if e != 0]
    fin = os.path.join(sd, 'wr_d%d_t%d.ms' % (d, trial)); fout = fin.replace('.ms', '.out')
    with open(fin, 'w') as fh:
        fh.write(','.join(names) + '\n0\n' + ',\n'.join(str(e).replace(' ', '') for e in eqs) + '\n')
    subprocess.run(['msolve', '-f', fin, '-o', fout, '-t', '4', '-p', '128'], check=True)
    import re
    txt = open(fout).read().strip().rstrip(':')
    txt = re.sub(r'(-?\d+) / 2\^(\d+)', r'QQ(\1)/QQ(2)**\2', txt)
    data = eval(txt, {'QQ': QQ, '__builtins__': {}})     # msolve output, generated locally
    sols = data[1][1] if data[0] == 0 else []
    types = Counter()
    for sol in sols:
        vals = {nm: (QQ(iv[0]) + QQ(iv[1])) / 2 for nm, iv in zip(names, sol)}
        yy = Px([RF(vals['a%d' % i]) for i in range(n)] + [1])
        yyt = Px([RF(vals[str(bl[i])]) if bl[i] != 0 else 0 for i in range(d + 1)])
        types[(cover_degree(yyt, yy), nreal(yy), nreal(yyt))] += 1
    bydeg = Counter()
    for (k, a_, b_), c in types.items(): bydeg[k] += c
    print('d=%d trial %d: %d real planes; by covering degree %s; (degree, real zeros of y, of yt): %s' % (
        d, trial, sum(types.values()), dict(sorted(bydeg.items(), reverse=True)), dict(types)), flush=True)
