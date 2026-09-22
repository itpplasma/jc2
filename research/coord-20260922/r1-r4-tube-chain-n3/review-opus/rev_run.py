import sys, json, numpy as np
sys.path.insert(0, '.')
from rev_oracle import Curve, H0
from fractions import Fraction as Fr
def realstrands(C, x):
    x = np.atleast_1d(x); th = np.arccos(x / 2)
    T = np.sort(np.stack([2 * np.cos((th + 2 * np.pi * k) / 3) for k in range(3)], -1), -1)
    Y = C.Y(T).real; return Y[0] if Y.shape[0] == 1 else Y
def lemma2_picture(C, n=20000):
    xs = np.linspace(-1.95, 1.95, n)   # ends: pair gap ~ sigma^(2k+1) below float noise
    Ys = realstrands(C, xs)
    s21, s23 = np.sign(Ys[:, 1] - Ys[:, 0]), np.sign(Ys[:, 1] - Ys[:, 2])
    no2 = len(set(s21)) == 1 and len(set(s23)) == 1
    middle = s21[0] != s23[0]
    d13 = Ys[:, 0] - Ys[:, 2]; idx = np.where(np.sign(d13[:-1]) != np.sign(d13[1:]))[0]
    nodes = []
    for i in idx:
        a, b = xs[i], xs[i + 1]
        for _ in range(60):
            m = (a + b) / 2; f = lambda x: realstrands(C, x)[0] - realstrands(C, x)[2]
            a, b = (a, m) if np.sign(f(a)) != np.sign(f(m)) else (m, b)
        nodes.append((a + b) / 2)
    j0 = int(np.argsort(np.argsort(realstrands(C, (max(nodes) + 2) / 2 if nodes else 0.5)))[1])
    return no2, middle, sorted(nodes), j0
def real_paths(nodes, sides, turns=1):
    top = max(nodes) if nodes else -2.0
    x0 = (top + 2) / 2 if nodes else 0.5
    eps = min(1e-2, (2 - top) / 4, (min(nodes) + 2) / 4 if nodes else 1)
    pm = [x0, 2 - eps]
    pp = [x0]; r = min([0.02] + [abs(a - b) / 3 for a in nodes for b in nodes if a != b])
    for xn, sd in zip(sorted(nodes, reverse=True), sides):
        th = np.linspace(0, np.pi * turns, 64 * turns)
        pp += list(xn + r * np.exp(1j * sd * th))   # from xn+r around to xn-r
    pp.append(-2 + eps)
    return x0, [(-1.0, [complex(z) for z in pm]), (1.0, [complex(z) for z in pp])]
MODELS = {
 '(1,1)B4': ([1, 0, -2, 0, 0], None), '(1,0)': ([2, -4, 3], None), '(0,1)M01': ([1, 2, 1], None),
 '(1,1)': ([-2, Fr(1, 3), 4, -1, -5], (1, 1, 5)), '(2,0)': ([Fr(-1, 3), Fr(4, 9), -2, 4, -1], None),
 '(2,1)': ([Fr(-2, 5), 1, -1, -2, 5, 1], None),
 '(2,2)': ([Fr(-1, 2), Fr(-1, 9), Fr(21, 10), Fr(2, 3), -1, -1, -4, -1], (2, 2, 8)),
 '(3,0)': ([5, Fr(-35, 2), Fr(56, 3), -5, -1, 1], (3, 0, 7)),
 '(3,1)': ([Fr(-8, 21), Fr(70, 27), Fr(-8, 3), Fr(-44, 9), 4, 2, 4, 5], (3, 1, 8)),
 'L5(2,1)': ([1, Fr(-5, 2), 0, 5, -5, 0], None)}
KER = {}
for line in open('kernel.out'):
    key, val = line.split(') ', 1); KER[tuple(int(v) for v in key.strip('(').split(','))] = [complex(a, b) for a, b in json.loads(val)]
for name, (q, stab) in MODELS.items():
    C = Curve([float(c) for c in q]); no2, mid, nodes, J0 = lemma2_picture(C)
    sides = [(-1) ** i for i in range(len(nodes))]
    x0, paths = real_paths(nodes, sides)
    res, info = H0(C, x0, paths, J0)
    print(name, flush=True, *[]) if False else print(name, 'strand2 never crosses', no2, 'middle', mid, 'real 1-3 nodes', ['%.4f' % z for z in nodes],
          'odd' if len(nodes) % 2 else 'even', '| H0=F3', res and res[0], res and res[1])
    if nodes:   # dirty control: 3 half-turns at the first detour
        _, pd = real_paths(nodes, sides, turns=3); r3, _ = H0(C, x0, pd, J0)
        print('   dirty control e=3: H0=F3', r3 and r3[0], r3 and r3[1])
    if stab:
        h = np.array(KER[stab]); qm = np.concatenate([np.zeros(len(h) - len(q)), np.array([float(c) for c in q])])
        for e in (1e-3, 1e-2):
            Ce = Curve(qm + e * h); re_, inf = H0(Ce, x0, paths, J0)
            print('   stabilized deg %d eps %g: H0=F3' % (len(h) - 1, e), re_ and re_[0], re_ and re_[1], [i.split(' events')[0] for i in inf])
