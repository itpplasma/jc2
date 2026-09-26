"""Compute tube-frame words for B4 / L5 and emit a GAP file.
usage: python3 words.py NAME j0 variant  -> writes NAME_j0_variant.g"""
import sys, numpy as np, sympy as sp
from tube import *
from present import X0, RHO, xloop_relations, gapword
CURVES = {
 'B4': (lambda t: t**3-3*t, lambda t: t**4-2*t**2, {-2: ('cusp', 1), 0: ('node', None), 2: ('cusp', -1)}),
 'S25': (lambda t: t**2, lambda t: t**5-t**3, {0: ('cusp', 0), 1: ('node', None)}),
 'L5': (lambda t: t**3-3*t, lambda t: t**5-sp.Rational(5,2)*t**4+5*t**2-5*t,
        {-2: ('A4', 1), 2: ('A2', -1), 11/8: ('node', None)}),
}
name, j0, variant = sys.argv[1], int(sys.argv[2]), sys.argv[3]
xt, yt, crit = CURVES[name]
f, co = implicit(xt, yt)
t = sp.symbols('t')
def singular_y(c, tt):
    if tt is not None:
        return complex(sp.N(yt(t).subs(t, tt)))
    # node: two parameter values with same image; take y from pairing roots
    ts = [complex(r) for r in sp.Poly(xt(t) - sp.nsimplify(c), t).nroots()]
    ys = [complex(sp.N(yt(t).subs(t, s))) for s in ts]
    best = min(((abs(ys[i]-ys[j]), ys[i]) for i in range(len(ys)) for j in range(i+1, len(ys))))
    return best[1]
out = []
def emit(label, w):
    out.append('%s := %s;' % (label, gapword(w)))
# presentation
rels = []
for c in crit:
    for s, w in xloop_relations(co, c):
        rels.append('g%d^-1*%s' % (s+1, gapword(w)))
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
            inv_ = tok.endswith('i'); cc = float(tok[1:].rstrip('i'))
            cc = min(crit, key=lambda z: abs(z - cc))
            pts += loop_pts(cc, inv_)
    return pts
def whisker_path(c, extra=()):
    u = (X0 - c) / abs(X0 - c); x1 = c + RHO * u
    pts = prefix()
    for cc, iv in extra:
        pts += loop_pts(cc, iv)
    return pts + [x1]
import itertools
def find_whisker(c, yc):
    opts = [()] + [((cc, iv),) for cc in crit for iv in (False, True)] + \
           [((c1, i1), (c2, i2)) for c1 in crit for c2 in crit for i1 in (False, True) for i2 in (False, True)]
    for ex in opts:
        T = Tracker(co, X0); T.attach(j0); T.tube(whisker_path(c, ex))
        near = sorted(range(T.d), key=lambda k: abs(T.r[k] - yc))[:2]
        if T.att in near:
            return ex, T, near
    raise RuntimeError('no whisker')
elements = {}
# tube meridian at base
T = Tracker(co, X0); T.attach(j0); T.circle(j0, 1e-4)
elements['m'] = T.W
REPORT = []
for c, (kind, tt) in crit.items():
    yc = singular_y(c, tt)
    ex, T, near = find_whisker(c, yc)
    wh = list(T.W); att = T.att
    tag = 'P%s' % str(c).replace('-', 'm').replace('.', 'd').replace('/', '_')
    partner = near[0] if near[1] == att else near[1]
    dist = abs(T.r[att] - T.r[partner]); far_ = min([abs(T.r[k] - yc) for k in range(T.d) if k not in near] + [np.inf])
    Ta = Tracker(co, X0); Ta.attach(j0); Ta.tube(whisker_path(c, ex)); Ta.circle(att, 1e-4)
    elements[tag + 'a'] = red(Ta.W + inv(wh))
    Tb = Tracker(co, X0); Tb.attach(j0); Tb.tube(whisker_path(c, ex))
    Tb.fibre([Tb.r[partner] + Tb.delta]); Tb.circle(partner, 1e-4); Tb.fibre([Tb.r[att] + Tb.delta])
    elements[tag + 'b'] = red(Tb.W + inv(wh))
    REPORT.append('%s %s reroot=%s att=%d partner=%d |pair|=%.3f other_root_dist=%.3f' % (tag, kind, ex, att, partner, dist, far_))
    print('#', REPORT[-1])
with open('%s_j%d_%s_r%s.g' % (name, j0, variant, RHO), 'w') as fh:
    fh.write('F := FreeGroup(%d);; AssignGeneratorVariables(F);;\n' % len(co[:-1]) if False else '')
    d = Tracker(co, X0).d
    fh.write('F := FreeGroup(%s);;\n' % ','.join('"g%d"' % (i+1) for i in range(d)))
    fh.write(''.join('g%d := F.%d;; ' % (i+1, i+1) for i in range(d)) + '\n')
    fh.write('rels := [%s];;\n' % ', '.join(rels))
    for k, w in elements.items():
        fh.write('%s := %s;;\n' % (k, gapword(w)))
    fh.write('kinds := rec(%s);;\n' % ', '.join('%s := "%s"' % ('P%s' % str(c).replace('-', 'm').replace('.', 'd'), k) for c, (k, _) in crit.items()))
    fh.write('elts := rec(%s);;\n' % ', '.join('%s := %s' % (k, k) for k in elements))
print('# wrote', name, j0, variant, {k: len(v) for k, v in elements.items()})
