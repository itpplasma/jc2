# Reviewer's independent Zariski-van Kampen oracle (no Sage, no sirocco): numerical braid monodromy by
# numpy root tracking along star-shaped loops, Hurwitz action on the free group, GAP presentation out.
# Usage: python3 bm_oracle.py CASE OUT.g     (CASE in the dict below). Curves are rational, so a global
# mirror convention error would only produce the complex-conjugate curve, whose complement is homeomorphic.
import sys, os, numpy as np, sympy as sp
VERB = os.environ.get('BMV') == '1'
x, y = sp.symbols('x y')
A, B = sp.Rational(5, 17), sp.Rational(-3, 19)          # reviewer's linear change, not the author's (3/11, 2/13)
if os.environ.get('BMA'): A, B = sp.Rational(os.environ['BMA']), sp.Rational(os.environ['BMB'])
def par(px, py):                                         # implicit equation of a polynomial parametrisation
    s = sp.symbols('s'); return sp.Poly(sp.resultant(px(s) - x, py(s) - y, s), x, y).as_expr()
CASES = {
 'cusp': [x**3 - y**2],
 'A2A4': [par(lambda s: s**2, lambda s: s**3),
          par(lambda s: s**2 - sp.Rational(1, 2), lambda s: s**5 + sp.Rational(1, 3)*s**4 + 2)],
 'A1A3': [par(lambda s: s**2, lambda s: s**3 - s),
          par(lambda s: s**2 - sp.Rational(3, 7), lambda s: s**5 + s**4/3 - 2*s**3 + s + sp.Rational(5, 13))],
 'A2A1A2': [par(lambda s: s**2, lambda s: s**3),
          par(lambda s: s**2 + sp.Rational(1, 9), lambda s: s**5 - s**3 - s**4/4 + sp.Rational(1, 6))],
 'A2A3': [par(lambda s: s**2, lambda s: s**3),
          par(lambda s: s**2 - sp.Rational(1, 2), lambda s: s**5 - 2*s**3 + s + s**4/3 + 2)],
 'A22A1': [par(lambda s: s**2, lambda s: s**3),
          par(lambda s: s**2 - sp.Rational(1, 2), lambda s: s**5 - 5*s**3 + 4*s + s**4/3 + 2)],
 'A1A4': [par(lambda s: s**2, lambda s: s**3 - s),
          par(lambda s: s**2 + sp.Rational(1, 2), lambda s: s**5 + s**4/3 + 2)],
 'A1A1A2': [par(lambda s: s**2, lambda s: s**3 - s),
          par(lambda s: s**2 - sp.Rational(1, 2), lambda s: s**5 - s**3 + s**4/3 + 2)],
 'S3': [par(lambda s: s**2, lambda s: s**3 + s), par(lambda s: s**2 + s, lambda s: s**3)],
}
z = x - sp.Rational(1,3)
CASES['A2A6'] = [y**2-x**3, (y-sp.Rational(2,7)-z**3/5)**2-z**7]
CASES['A1A6'] = [y**2-x*(x-1)**2, (y-sp.Rational(2,7)-z**3/5)**2-z**7]
CASES['parallel'] = [y-x**2, y-x**2-1]

t = sp.symbols('t')
PARAMS = {
 'A2A6': [(t**2,t**3),(t**2+sp.Rational(1,3),t**7+t**6/5+sp.Rational(2,7))],
 'A1A6': [(t**2,t**3-t),(t**2+sp.Rational(1,3),t**7+t**6/5+sp.Rational(2,7))],
 'cusp': [(t**2,t**3)],
 'parallel': [(t,t**2),(t,t**2+1)],
}
def main(case, out):
    if len(CASES[case]) == 2:
        res = sp.Poly(sp.resultant(CASES[case][0], CASES[case][1], y), x)
        print(case, 'affine mutual x-resultant degree', res.degree(), 'squarefree', sp.gcd(res, res.diff(x)).degree() == 0, flush=True)
    fs = [sp.Poly(sp.expand(f.subs({x: x + A*y, y: y + B*x}, simultaneous=True)), y) for f in CASES[case]]
    for f in fs:
        lc = f.LC(); assert sp.Poly(lc, x).degree() <= 0, 'vertical asymptote'
    comp = [];
    for i, f in enumerate(fs): comp += [i] * f.degree()
    F = sp.Poly(sp.prod([f.as_expr() for f in fs]), y)
    n = F.degree()
    Fx = sp.Poly(F.as_expr(), x, y)
    disc = sp.Poly(sp.discriminant(F.as_expr(), y), x)
    sqf = sp.Poly(sp.quo(disc.as_expr(), sp.gcd(disc.as_expr(), sp.diff(disc.as_expr(), x))), x)
    pts = np.array([complex(r) for r in sqf.nroots(n=30, maxsteps=200)]); print('roots done', len(pts), flush=True)
    coeffs = [[sp.lambdify(x, c, 'numpy') for c in f.all_coeffs()] for f in fs]
    def roots(xv): return np.concatenate([np.roots([complex(c(xv)) for c in fc]) for fc in coeffs])
    if case in PARAMS and os.environ.get('BM_PARAMETER', '1') == '1':
        pc = [[sp.lambdify(x,c,'numpy') for c in sp.Poly(px-A*py-(1-A*B)*x,t).all_coeffs()] for px,py in PARAMS[case]]
        pyf = [sp.lambdify(t,(py-B*px)/(1-A*B),'numpy') for px,py in PARAMS[case]]
        def roots(xv): return np.concatenate([fun(np.roots([complex(c(xv)) for c in cs])) for cs,fun in zip(pc,pyf)])
    m = len(pts); dmin = min(abs(pts[i]-pts[j]) for i in range(m) for j in range(i+1, m))
    r = 0.3 * dmin
    rng = np.random.default_rng(7)
    best = None
    for attempt in range(300):   # base point far below, maximising segment clearance; r is shrunk to it
        x0 = complex(np.mean(pts.real) + rng.uniform(-1, 1)*(1 + np.ptp(pts.real)), pts.imag.min() - 1.0 - np.ptp(pts.real))
        cl = min(abs(x0 + np.clip(((pts[j]-x0)*np.conj(pts[k]-x0)).real/abs(pts[k]-x0)**2, 0, 1)*(pts[k]-x0) - pts[j])
                 for k in range(m) for j in range(m) if j != k) if m > 1 else 1.0
        if best is None or cl > best[0]: best = (cl, x0)
    cl, x0 = best
    if VERB: print('dmin', dmin, 'cl', cl, 'x0', x0, flush=True)
    r = min(r, cl / 3)
    y0 = roots(x0); order = np.argsort(y0.real); y0 = y0[order]
    # component of each base root: evaluate each factor
    fl = [sp.lambdify((x, y), f.as_expr(), 'numpy') for f in fs]
    comp0 = [int(np.argmin([abs(g(x0, yy)) / (1 + abs(yy))**fs[i].degree() for i, g in enumerate(fl)])) for yy in y0]
    rels = []
    for k in range(m):
        u = (pts[k]-x0)/abs(pts[k]-x0); e = pts[k] - r*u
        path = [('seg', x0, e), ('circ', pts[k], e), ('seg', e, x0)]
        word = track(path, y0, roots)
        if VERB: print('loop', k, 'pt', np.round(pts[k], 4), 'braidlen', len(word), flush=True)
        imgs = hurwitz(word, n)
        for j in range(n):
            w = reduce(imgs[j] + [-(j+1)])
            if w: rels.append(w)
    with open(out, 'w') as fh:
        fh.write('F:=FreeGroup(%d);; g:=GeneratorsOfGroup(F);;\n' % n)
        fh.write('rels:=[%s];;\n' % ',\n'.join(gapword(w) for w in rels))
        fh.write('G:=F/rels;;\ncomp:=[%s,%s];;\n' % ([j+1 for j in range(n) if comp0[j] == 0], [j+1 for j in range(n) if comp0[j] == 1]))
    print(case, 'x0', x0, 'strands', n, 'comp', comp0, 'discpts', m, 'r', round(r, 5), 'rels', len(rels), 'maxlen', max(map(len, rels)))
def pos(seg, s):
    kind, a, b = seg
    if kind == 'seg': return a + s*(b-a)
    return a + (b-a)*np.exp(2j*np.pi*s)
def track(path, y0, roots):
    # predictor step; accept only if the matching is a bijection, each root lands near its prediction, and every
    # pair's relative displacement is < 0.3 of its separation (so the straight-line interpolation is a valid homotopy)
    cur = y0.copy(); word = []; n = len(cur)
    for seg in path:
        s = 0.0; h = 1e-3; vel = np.zeros(n, complex)
        while s < 1 - 1e-15:
            h = min(h, 1 - s); new = roots(pos(seg, s+h)); pred = cur + vel*h
            idx = abs(pred[:, None] - new[None, :]).argmin(axis=1)
            dd = abs(cur[:, None] - cur[None, :]); dd[np.diag_indices(n)] = np.inf
            ok = len(set(idx)) == n
            if ok:
                nxt = new[idx]; dl = nxt - cur
                ok = (abs(nxt - pred) < 0.3*dd.min(axis=1)).all() and (abs(dl[:, None] - dl[None, :]) < 0.3*dd).all()
            if not ok:
                h /= 2; assert h > 1e-13, 'step underflow'; continue
            word += crossings(cur, nxt); vel = dl/h; cur = nxt; s += h; h *= 1.4
    assert np.allclose(np.sort_complex(cur), np.sort_complex(y0), atol=1e-8)
    return word
def crossings(a, b):
    # strands move linearly a->b; emit sigma_i^{+-1} for each adjacent swap of real order, in time order
    w = []; n = len(a); ordr = list(np.argsort(a.real)); t = 0.0
    while True:
        best = None
        for p in range(n-1):
            i, j = ordr[p], ordr[p+1]
            da = (b[i]-a[i]).real - (b[j]-a[j]).real
            if da == 0: continue
            tc = (a[j]-a[i]).real / da
            if t < tc <= 1 and (best is None or tc < best[0]): best = (tc, p)
        if best is None: return w
        tc, p = best; i, j = ordr[p], ordr[p+1]
        yi = a[i] + tc*(b[i]-a[i]); yj = a[j] + tc*(b[j]-a[j])
        w.append((p+1) if yi.imag < yj.imag else -(p+1))
        ordr[p], ordr[p+1] = j, i; t = tc
def reduce(w):
    st = []
    for a in w:
        if st and st[-1] == -a: st.pop()
        else: st.append(a)
    return st
def inv(w): return [-a for a in reversed(w)]
def hurwitz(word, n):
    T = [[i+1] for i in range(n)]
    for s in word:
        i = abs(s) - 1
        if s > 0: T[i], T[i+1] = reduce(T[i] + T[i+1] + inv(T[i])), T[i]
        else:     T[i], T[i+1] = T[i+1], reduce(inv(T[i+1]) + T[i] + T[i+1])
    return T
def gapword(w):
    return '*'.join(('g[%d]' % a) if a > 0 else ('g[%d]^-1' % -a) for a in w) or 'One(F)'
if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
