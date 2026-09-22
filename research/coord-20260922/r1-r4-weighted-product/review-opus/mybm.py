# Reviewer's independent Zariski-van Kampen oracle (own numerical braid tracking, NOT sirocco/braid_monodromy).
# Usage: sage -python mybm.py NAME c "p1(t),q1(t);p2(t),q2(t);..."
# Curves Gamma_j = (p_j(t), q_j(t)); implicit F_j(x,y) via resultant. Projection X = y + c*x, fibre coord Y = x.
# Fibre generators: lassos from far below (Im -> -inf), vertical, ordered by Re. Elementary event = swap of the
# Re-order of two adjacent roots; the left point passing BELOW = positive half twist s_k with pushforward
#   x_k -> x_{k+1},  x_{k+1} -> x_{k+1} x_k x_{k+1}^-1   (words read left to right; x_d...x_1 is invariant).
# Relations: h_*(x_i) = x_i for the monodromy h of a straight lasso to every discriminant point.
import sys, time, numpy as np
T0 = time.time()
def tick(m): print('  [%.1fs] %s' % (time.time() - T0, m), file=sys.stderr, flush=True)
from sage.all import *
name = sys.argv[1]; c = QQ(sys.argv[2]); spec = sys.argv[3]
T = PolynomialRing(QQ, 't'); t = T.gen()
R = PolynomialRing(QQ, 'x,y'); x, y = R.gens()
S3 = PolynomialRing(QQ, 'X0,Y0,tt'); X0, Y0, tt = S3.gens()
def implicit(p, q):
    r = (p(tt) - X0).resultant(q(tt) - Y0, tt)
    f = R(r(x, y, 0)); return f / f.lc()
curves = [tuple(sage_eval(s.replace('^','**'), locals={'t': t}) for s in part.split(',')) for part in spec.split(';')]
fs = [implicit(T(p), T(q)) for p, q in curves]
P = PolynomialRing(QQ, 'Xv'); Xv = P.gen(); PY = PolynomialRing(P, 'Yv'); Yv = PY.gen()
gs = []
for f in fs:
    g = PY(f(Yv, Xv - c*Yv))
    assert g.leading_coefficient() in QQ, 'not monic in fibre coordinate'
    gs.append(g / g.leading_coefficient())
G = prod(gs); d = G.degree(); tick('implicit done')
M2 = PolynomialRing(QQ, 'Xm,Ym'); Xm, Ym = M2.gens()
Gm = sum(M2(P(G[i])(Xm)) * Ym**i for i in range(d + 1))
D = P(Gm.resultant(Gm.derivative(Ym), Ym).univariate_polynomial()(Xv) if False else Gm.resultant(Gm.derivative(Ym), Ym).subs(Ym=0).polynomial(Xm).change_ring(QQ)(Xv))
tick('disc done'); Dsf = prod(fa for fa, e in D.factor())
disc = [complex(z) for z in Dsf.roots(ComplexField(300), multiplicities=False)]
assert len(disc) == Dsf.degree(); tick('roots done %d' % len(disc))
cpn = [[complex(a) for a in list(P(G[i]))] for i in range(d, -1, -1)]
def ev(l, xv): return sum(a * xv**k for k, a in enumerate(l))
def roots_at(xv): return np.roots([ev(l, xv) for l in cpn])
gn = [[[complex(a) for a in list(P(g[i]))] for i in range(g.degree() + 1)] for g in gs]
def which_comp(yv, xv):
    vals = [abs(sum(ev(l, xv) * yv**i for i, l in enumerate(g))) for g in gn]
    return int(np.argmin(vals))
def match(old, new):
    # nearest-neighbour bijection; None if ambiguous
    perm = []
    for z in old:
        j = int(np.argmin(np.abs(new - z)))
        perm.append(j)
    if len(set(perm)) != len(old): return None
    return new[perm]
def track(path, npts=400):
    # path: function s in [0,1] -> complex X. Returns list of signed Artin letters (+-k, 1-based).
    s = 0.0; cur = np.array(sorted(roots_at(path(0.0)), key=lambda z: z.real)); ds = 1.0 / npts; word = []
    while s < 1.0 - 1e-15:
        h = min(ds, 1.0 - s)
        while True:
            new = roots_at(path(s + h)); m = match(cur, new)
            sep = min(abs(cur[i] - cur[j]) for i in range(d) for j in range(i+1, d))
            ok = m is not None and np.max(np.abs(m - cur)) < 0.2 * sep
            if ok:
                # order change: allow at most one adjacent swap per step
                oldord = list(np.argsort(cur.real)); neword = list(np.argsort(m.real))
                if oldord == neword: swaps = []
                else:
                    diff = [k for k in range(d) if oldord[k] != neword[k]]
                    ks = diff[0::2]
                    # accept only disjoint adjacent transpositions (these commute as braids); prefer one per step
                    if all(diff[2*i+1] == diff[2*i] + 1 and oldord[diff[2*i]] == neword[diff[2*i+1]]
                           and oldord[diff[2*i+1]] == neword[diff[2*i]] for i in range(len(ks))) \
                       and len(diff) % 2 == 0 and (len(ks) == 1 or h < 1e-7):
                        swaps = ks
                    else: ok = False
            if ok: break
            h /= 2
            assert h > 1e-12, 'step underflow'
        for k in swaps:
            a = oldord[k]; b = oldord[k+1]          # a left, b right before the step
            ra0, rb0, ra1, rb1 = cur[a], cur[b], m[a], m[b]
            lam = (rb0.real - ra0.real) / ((ra1.real - ra0.real) - (rb1.real - rb0.real))
            ia = ra0.imag + lam * (ra1.imag - ra0.imag); ib = rb0.imag + lam * (rb1.imag - rb0.imag)
            word.append((k + 1) if ia < ib else -(k + 1))
        # keep root identities, relabel by position later only through the word
        cur = m; s += h
    return word
# ---- loops: base point far below, straight lasso to each discriminant point, ccw circle
set_random_seed(1); rng = np.random.default_rng(7)
arr = np.array(disc)
mind = min([abs(a - b) for i, a in enumerate(disc) for b in disc[i+1:]] + [1.0])
rad = 0.1 * mind
for attempt in range(2000):
    ang = rng.uniform(0, 2 * np.pi); sp = max(np.max(np.abs(arr - arr.mean())), 0.5)
    base = complex(arr.mean() + 1.5 * sp * np.exp(1j * ang))
    good = True
    for p in disc:
        for q in disc:
            if p == q: continue
            # distance from q to segment base -> p
            v = p - base; u = ((q - base) * v.conjugate()).real / abs(v)**2
            u = min(max(u, 0), 1)
            if abs(base + u * v - q) < 1.05 * rad: good = False
    if good: break
assert good
r0 = np.array(sorted(roots_at(base), key=lambda z: z.real))
assert min(abs(r0[i+1].real - r0[i].real) for i in range(d - 1)) > 1e-6
comp = [which_comp(z, base) + 1 for z in r0]
def loop_paths(p):
    # three pieces tracked separately (so no step can jump over the circle): in-segment, ccw circle, out-segment
    v = p - base; e = v / abs(v); q0 = p - rad * e
    return [lambda s: base + (q0 - base) * s, lambda s: p + (q0 - p) * np.exp(2j * np.pi * s),
            lambda s: q0 + (base - q0) * s]
def track_loop(p):
    # roots re-sorted by Re at each piece junction are the same set, identities irrelevant: the word only depends
    # on Re-order swaps, and piece boundaries share the same X.
    w = []
    for pc in loop_paths(p): w += track(pc)
    return w
def red(w):
    out = []
    for a in w:
        if out and out[-1] == -a: out.pop()
        else: out.append(a)
    return out
def inv(w): return [-a for a in reversed(w)]
def subst(w, imgs):
    out = []
    for a in w: out.extend(imgs[a-1] if a > 0 else inv(imgs[-a-1]))
    return red(out)
def elem(sk):
    k = abs(sk); imgs = [[i+1] for i in range(d)]
    if sk > 0: imgs[k-1] = [k+1]; imgs[k] = [k+1, k, -(k+1)]
    else: imgs[k-1] = [-k, k+1, k]; imgs[k] = [k]
    return imgs
rels = []; braids = []
for p in disc:
    w = track_loop(p); braids.append(w); tick('loop')
    imgs = [[i+1] for i in range(d)]
    for sk in w: imgs = [subst(I, elem(sk)) for I in imgs]
    for i in range(d):
        r = red(imgs[i] + [-(i+1)])
        if r: rels.append(r)
print(name, 'strands', d, 'disc pts', len(disc), 'exp sums', sorted(sum(1 if a > 0 else -1 for a in w) for w in braids),
      'comp', comp, 'rels', len(rels))
def gw(r): return '*'.join(('f.%d' % a) if a > 0 else ('f.%d^-1' % (-a)) for a in r)
with open('R_%s.g' % name, 'w') as fh:
    fh.write('f := FreeGroup(%d);;\nrels := [%s];;\nG := f/rels;;\n' % (d, ',\n'.join(gw(r) for r in rels)))
    fh.write('comp := %s;;\n' % comp)
