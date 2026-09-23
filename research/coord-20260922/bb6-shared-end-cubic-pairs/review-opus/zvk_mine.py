# Reviewer's own Zariski-van Kampen oracle (no Sage/sirocco). Numerical braid monodromy by numpy root
# tracking on star loops; Hurwitz action derived in review.md s.2; writes a GAP presentation.
# Usage: python3 zvk_mine.py al b c e2 c1 e0 OUT.g   (rationals as p/q strings)
import sys, numpy as np, sympy as sp
x, y = sp.symbols('x y')
P, Q = sp.Rational(-2, 9), sp.Rational(5, 17)   # (x,y) -> (x+P y, y+Q x); differs from the author's (3/11, 2/13)
al, b, c, e2, c1, e0 = [sp.Rational(a) for a in sys.argv[1:7]]
out = sys.argv[7]
f1 = y**2 - x*(x+al)**2
f2 = (y - e2*(x-b) - e0)**2 - (x-b)*(c*(x-b)+c1)**2
sub = {x: x + P*y, y: y + Q*x}
fs = [sp.Poly(sp.expand(f.subs(sub, simultaneous=True)), y) for f in (f1, f2)]
for f in fs:
    assert f.LC().is_number and f.LC() != 0, 'not y-monic'
    assert f.degree() == 3
ctrl = sp.Poly(sp.resultant(f1, f2, y), x)
print('x-resultant (original coords): degree', ctrl.degree(), 'squarefree', sp.gcd(ctrl, ctrl.diff(x)).degree() == 0)
F = sp.Poly(fs[0].as_expr() * fs[1].as_expr(), y)
disc = sp.Poly(sp.discriminant(fs[0].as_expr(), y), x) * sp.Poly(sp.discriminant(fs[1].as_expr(), y), x) \
     * sp.Poly(sp.resultant(fs[0].as_expr(), fs[1].as_expr(), y), x)
disc = sp.Poly(sp.sqf_part(disc.as_expr()), x)
pts = np.array([complex(r) for r in sp.Poly(disc, x).nroots(n=30, maxsteps=200)])
print('discriminant points', len(pts))
coef = [sp.lambdify(x, cf, 'numpy') for cf in F.all_coeffs()]
comp_polys = [[sp.lambdify(x, cf, 'numpy') for cf in f.all_coeffs()] for f in fs]
ZETA = np.exp(0.37j)   # rotated y-frame: order by Re(ZETA*y), base point at Im(ZETA*y) -> -inf
def roots(xv): return ZETA * np.roots([complex(cf(xv)) if callable(cf) else complex(cf) for cf in coef])
def which(xv, r):  # component of a root: smaller |f_i|
    v = [abs(np.polyval([complex(cf(xv)) for cf in cp], r / ZETA)) for cp in comp_polys]
    return 0 if v[0] < v[1] else 1
dmin = min(abs(p - q) for i, p in enumerate(pts) for q in pts[i+1:])
def segdist(p, a, bb):
    t = np.clip(((p - a) * np.conj(bb - a)).real / abs(bb - a)**2, 0, 1); return abs(p - (a + t * (bb - a)))
def clearance(x0): return min(segdist(q, x0, p) for j, p in enumerate(pts) for k, q in enumerate(pts) if k != j)
rng = np.random.default_rng(7)
cands = [complex(np.mean(pts.real) + rng.uniform(-2, 2) * (1 + np.ptp(pts.real)), pts.imag.min() - rng.uniform(0.5, 4))
         for _ in range(400)]
x0 = max(cands, key=clearance)
eps = 0.25 * min(dmin, clearance(x0))
print('base', x0, 'dmin', dmin, 'clearance', clearance(x0), 'eps', eps)
def track(path_fn, r0):
    t, r, word, h = 0.0, r0.copy(), [], 1e-3
    while t < 1 - 1e-15:
        h = min(h, 1 - t)
        rn_all = roots(path_fn(t + h))
        sep = min(abs(a - bb) for i, a in enumerate(r) for bb in r[i+1:])
        idx = [int(np.argmin(abs(rn_all - a))) for a in r]
        rn = rn_all[idx]
        if len(set(idx)) < len(r) or max(abs(rn - r)) > 0.2 * sep:
            h /= 2; assert h > 1e-14, ('track underflow', t, r, sep); continue
        o0, o1 = list(np.argsort(r.real)), list(np.argsort(rn.real))
        if o0 != o1:
            diff = [i for i in range(len(o0)) if o0[i] != o1[i]]
            if not (len(diff) == 2 and diff[1] == diff[0] + 1 and o0[diff[0]] == o1[diff[1]]):
                h /= 2; assert h > 1e-14, ('swap underflow', t, o0, o1, r); continue
            k = diff[0]; a, bb = o0[k], o0[k+1]          # a left, bb right before the swap
            s = (r[a].real - r[bb].real) / ((r[a].real - r[bb].real) - (rn[a].real - rn[bb].real))
            ima = r[a].imag + s * (rn[a].imag - r[a].imag); imb = r[bb].imag + s * (rn[bb].imag - r[bb].imag)
            word.append((k, 1 if ima < imb else -1))    # +1: left strand passes below (CCW half twist)
        t, r = t + h, rn
        h *= 1.5
    return r, word
def act(w, k, sgn):  # apply the half-twist automorphism letterwise to a free-group word (letters +-(i+1))
    g1, g2 = k + 1, k + 2
    if sgn == 1: img = {g1: [g2], g2: [g2, g1, -g2]}
    else: img = {g1: [-g1, g2, g1], g2: [g1]}
    outw = []
    for l in w:
        if abs(l) in img: outw += img[abs(l)] if l > 0 else [-m for m in reversed(img[abs(l)])]
        else: outw.append(l)
    red = []
    for l in outw:
        if red and red[-1] == -l: red.pop()
        else: red.append(l)
    return red
rb = roots(x0); order = list(np.argsort(rb.real)); rb = rb[order]
compb = [which(x0, r) for r in rb]
n = len(rb); rels = []
for p in pts:
    d = p - x0; e = x0 + d * (1 - eps / abs(d))
    def path(t, p=p, e=e):
        if t <= 1/3: return x0 + (e - x0) * 3 * t
        if t <= 2/3: return p + (e - p) * np.exp(2j * np.pi * (3 * t - 1))
        return e + (x0 - e) * (3 * t - 2)
    rend, word = track(path, rb)
    assert max(min(abs(rb - a)) for a in rend) < 1e-6, 'loop did not close'
    for i in range(n):
        w = [i + 1]
        for (k, sgn) in word: w = act(w, k, sgn)
        rel = w + [-(i + 1)]
        red = []
        for l in rel:
            if red and red[-1] == -l: red.pop()
            else: red.append(l)
        if red: rels.append(red)
def gw(w): return '*'.join('f.%d%s' % (abs(l), '' if l > 0 else '^-1') for l in w)
with open(out, 'w') as fh:
    fh.write('f := FreeGroup(%d);;\nG := f / [%s];;\ncomp := [%s, %s];;\n' % (n, ',\n '.join(gw(r) for r in rels),
             [i + 1 for i in range(n) if compb[i] == 0], [i + 1 for i in range(n) if compb[i] == 1]))
print('strands', n, 'components', compb, 'relators', len(rels), '->', out)
