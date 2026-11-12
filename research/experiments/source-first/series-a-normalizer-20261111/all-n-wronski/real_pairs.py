# Real necessary condition. Under Conjecture W (T real without real zeros) every real solution gives a real plane
# whose Wronskian has no real zero. For planes <f, h> spanned by two named polynomials (scale-free), count the real
# zeros of Wr(f, h) on every real solution, d = 3..6, both classes. A pair survives only with 0 everywhere.
# usage: python3 real_pairs.py
import itertools
from wtools import *
half = C(1) / 2
def rline(o):
    U, K = o['U'], o['K']; g = U - K
    D = {'U': U, 'K': K, 'S': 2 * K - 1, 'g/r': g // r, 'H': o['H'], "U'": U.derivative(), "K'": K.derivative(),
         "rU'": r * U.derivative(), "rK'": r * K.derivative(), 'V': o['V'], '(U-1)/r': (U - 1) // r, '(K-1)/r': (K - 1) // r,
         'U+K': U + K, 'K-rho U': K - o['rho'] * U, '1': R(1), 'r': r, 'r+1/4': r + C(1) / 4,
         'ue^2': o['ue'] ** 2, 'ae^2': o['ae'] ** 2, 'rho uo^2': (r + C(1) / 4) * o['uo'] ** 2, 'ue ae': o['ue'] * o['ae']}
    return D
def sline(o):
    u, a, ub, ab = o['u'], o['a'], o['ub'], o['ab']
    return {'u': u, 'a': a, 'ub': ub, 'ab': ab, 'u+ub': u + ub, 'u-ub': u - ub, 'a+ab': a + ab, 'a-ab': a - ab,
            "u'": u.derivative(), "a'": a.derivative(), 'u+a': u + a, 'u-a': u - a, 'u+ab': u + ab, 'u-ab': u - ab,
            '(a-u)/tau': (a - u) // (s + half), 'a/(tau-1)': a // (s - half), 's': s, '1': Ts(1)}
def nreal(p):
    cs = p.list(); mx = max([abs(c) for c in cs] + [0])
    if mx == 0: return 99
    while abs(cs[-1]) < C(10) ** (-300) * mx: cs.pop()
    p = p.parent()(cs)
    if p.degree() < 1: return 0
    return sum(m for x, m in p.roots() if abs(x.imag()) < C(10) ** (-100) * (1 + abs(x)))
for line, fn in [('r', rline), ('s', sline)]:
    worst = {}
    nsol = 0
    for d in range(3, 7):
        for sg in '+-':
            for o in classes(d)[sg]:
                if max(abs(c.imag()) for c in o['U'].list() + o['K'].list()) > C(10) ** (-100): continue
                nsol += 1
                D = fn(o)
                for (n1, f), (n2, h) in itertools.combinations(sorted(D.items()), 2):
                    if f.degree() < 1 and h.degree() < 1: continue
                    w = wr(f, h)
                    if max([abs(c) for c in w.list()] + [0]) < C(10) ** (-300) * f.norm(2) * h.norm(2):
                        k = 99            # proportional pair, no plane
                    else:
                        k = nreal(w)
                    worst[(n1, n2)] = max(worst.get((n1, n2), 0), k)
    good = sorted(p for p, k in worst.items() if k == 0)
    print('%s-line: %d pairs tested on %d real solutions (d = 3..6); pairs whose Wronskian never has a real zero: %s' % (
        line, len(worst), nsol, good))
    hist = {}
    for p, k in worst.items(): hist[k] = hist.get(k, 0) + 1
    print('   distribution of the maximal number of real zeros: %s' % dict(sorted(hist.items())))
