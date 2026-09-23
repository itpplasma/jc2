"""Tube-frame words for the rigid (3,8) A_2+A_8+2node curve, following
research/coord-20260922/r3-tube-generation/words.py's method exactly (reused,
not modified). Curve: p = t^3/3 - t^2/2, q = t^8-6t^7+4/9t^6+71/3t^5-71/4t^4-2/3t^3-7t^2-2.
usage: python3 words38.py j0 variant  -> writes N38_j0_variant.g
"""
import sys, os, numpy as np, sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'r3-tube-generation'))
from tube import *
from present import X0, RHO, xloop_relations, gapword

t = sp.symbols('t')
def P(z): return z**3/sp.Integer(3) - z**2/sp.Integer(2)
def Q(z): return (z**8 - 6*z**7 + sp.Rational(4,9)*z**6 + sp.Rational(71,3)*z**5
                   - sp.Rational(71,4)*z**4 - sp.Rational(2,3)*z**3 - 7*z**2 - 2)

# node x-values found by resultant elimination (nodes4.py), high precision
NODE1 = -0.008173017612776112 + 0j          # t = 1.488940150759876, -0.122914746975436
NODE2 = 0.42483968427944296 + 0j            # t = -0.183012701892219 +- 0.805927448867656j
crit = {
    0.0: ('cusp', 0),
    sp.Rational(-1, 6): ('A8', 1),
    NODE1: ('node', None),
    NODE2: ('node', None),
}
xt, yt = P, Q
f, co = implicit(xt, yt)

def singular_y(c, tt):
    if tt is not None:
        return complex(sp.N(yt(t).subs(t, tt)))
    ts = [complex(r) for r in sp.Poly(sp.expand(xt(t) - complex(c)), t).nroots(n=30)]
    ys = [complex(sp.N(yt(t).subs(t, sp.nsimplify(s, rational=False)))) if False else
          complex(Q(sp.Float(s.real,30) + sp.Float(s.imag,30)*sp.I)) for s in ts]
    best = min(((abs(ys[i] - ys[j]), ys[i]) for i in range(len(ys)) for j in range(i + 1, len(ys))))
    return best[1]

name, j0, variant = 'N38', int(sys.argv[1]), sys.argv[2]
out = []
rels = []
for c in crit:
    for s, w in xloop_relations(co, c):
        rels.append('g%d^-1*%s' % (s + 1, gapword(w)))

def loop_pts(cc, inverse=False):
    u = (X0 - cc) / abs(X0 - cc); p = cc + RHO * u
    sgn = -1 if inverse else 1
    return [p] + [cc + RHO * u * np.exp(sgn * 2j * np.pi * s) for s in np.linspace(0, 1, 60)[1:]] + [X0]

FAR = [-4.0 - 1.5j, -4.0 + 2.5j, 4.0 + 2.5j, 4.0 - 1.5j, X0]

def prefix():
    pts = []
    for tok in variant.split(','):
        if tok == 'direct':
            continue
        if tok == 'far':
            pts += FAR
        elif tok == 'farinv':
            pts += FAR[::-1][1:] + [X0]
        elif tok.startswith('L'):
            inv_ = tok.endswith('i'); ccv = float(tok[1:].rstrip('i'))
            cc = min(crit, key=lambda z: abs(complex(z) - ccv))
            pts += loop_pts(complex(cc), inv_)
    return pts

def whisker_path(c, extra=()):
    cc = complex(c)
    u = (X0 - cc) / abs(X0 - cc); x1 = cc + RHO * u
    pts = prefix()
    for cx, iv in extra:
        pts += loop_pts(complex(cx), iv)
    return pts + [x1]

def find_whisker(c, yc):
    opts = [()] + [((cc, iv),) for cc in crit for iv in (False, True)] + \
           [((c1, i1), (c2, i2)) for c1 in crit for c2 in crit for i1 in (False, True) for i2 in (False, True)]
    for ex in opts:
        T = Tracker(co, X0); T.attach(j0); T.tube(whisker_path(c, ex))
        near = sorted(range(T.d), key=lambda k: abs(T.r[k] - yc))[:2]
        if T.att in near:
            return ex, T, near
    raise RuntimeError('no whisker for %s' % c)

elements = {}
T = Tracker(co, X0); T.attach(j0); T.circle(j0, 1e-4)
elements['m'] = T.W
REPORT = []
for c, (kind, tt) in crit.items():
    yc = singular_y(c, tt)
    ex, T, near = find_whisker(c, yc)
    wh = list(T.W); att = T.att
    tag = 'P%s' % str(c).replace('-', 'm').replace('.', 'd').replace('+', 'p').replace('j', 'i')
    partner = near[0] if near[1] == att else near[1]
    dist = abs(T.r[att] - T.r[partner]); far_ = min([abs(T.r[k] - yc) for k in range(T.d) if k not in near] + [np.inf])
    Ta = Tracker(co, X0); Ta.attach(j0); Ta.tube(whisker_path(c, ex)); Ta.circle(att, 1e-4)
    elements[tag + 'a'] = red(Ta.W + inv(wh))
    Tb = Tracker(co, X0); Tb.attach(j0); Tb.tube(whisker_path(c, ex))
    Tb.fibre([Tb.r[partner] + Tb.delta]); Tb.circle(partner, 1e-4); Tb.fibre([Tb.r[att] + Tb.delta])
    elements[tag + 'b'] = red(Tb.W + inv(wh))
    REPORT.append('%s %s reroot=%s att=%d partner=%d |pair|=%.4f other_root_dist=%.4f' % (tag, kind, ex, att, partner, dist, far_))
    print('#', REPORT[-1])

with open('%s_j%d_%s_r%s.g' % (name, j0, variant, RHO), 'w') as fh:
    d = Tracker(co, X0).d
    fh.write('F := FreeGroup(%s);;\n' % ','.join('"g%d"' % (i + 1) for i in range(d)))
    fh.write(''.join('g%d := F.%d;; ' % (i + 1, i + 1) for i in range(d)) + '\n')
    fh.write('rels := [%s];;\n' % ', '.join(rels))
    for k, w in elements.items():
        fh.write('%s := %s;;\n' % (k, gapword(w)))
print('# wrote', name, j0, variant, {k: len(v) for k, v in elements.items()})
