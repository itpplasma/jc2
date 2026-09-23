r"""Reviewer's own braid-monodromy oracle (no Sage ZvK, no Sirocco).
Curve given by polynomial parametrization x=X(t), y=Y(t); fibre over x
= {Y(t): X(t)=x}. f is monic in y (deg_y = deg X, no vertical asymptote),
so ZvK: pi_1(C^2\C) = <g_1..g_n | g_k = W_k(loop) for every star loop>.
Discriminant: critical values of X plus x-values of double points, the
latter found from the (s,p)=(t1+t2,t1*t2) symmetric elimination.
Output: GAP file with presentation + consistency check (product of star
loops == big circle monodromy, as automorphisms given by word lists)."""
import sys, numpy as np, sympy as sp, mpmath as mp
mp.mp.dps = 30

def freered(w):
    out = []
    for a in w:
        if out and out[-1] == -a: out.pop()
        else: out.append(a)
    return out
def inv(w): return [-a for a in reversed(w)]

def setup(Xe, Ye, t):
    Xp, Yp = sp.Poly(Xe, t), sp.Poly(Ye, t)
    # double points: symmetric elimination in s=t1+t2, p=t1*t2
    t1, t2, s, p = sp.symbols('t1 t2 s p')
    from sympy.polys.polyfuncs import symmetrize
    res = []
    for P in (Xp, Yp):
        G = sp.expand(sp.cancel((P.as_expr().subs(t, t1) - P.as_expr().subs(t, t2)) / (t1 - t2)))
        sym, rem, defs = symmetrize(G, t1, t2, formal=True)
        assert rem == 0
        sub = {defs[0][0]: s, defs[1][0]: p}
        res.append(sp.expand(sym.subs(sub)))
    Gx, Gy = res
    R = sp.resultant(Gx, Gy, p)
    fl = sp.factor_list(sp.Poly(R, s))
    nodes = []
    for fac, m in fl[1]:
        for sv in sp.Poly(fac, s).nroots(n=30, maxsteps=300):
            A_, B_ = (Gx, Gy) if sp.Poly(Gx.subs(s, sv), p).degree() > 0 else (Gy, Gx)
            cands = sp.Poly(A_.subs(s, sv), p).nroots(n=30, maxsteps=300)
            pv = min(cands, key=lambda q: abs(complex(B_.subs({s: sv, p: q}))))
            disc = sv**2 - 4*pv
            a1 = (sv + sp.sqrt(disc))/2; a2 = (sv - sp.sqrt(disc))/2
            if abs(complex(a1 - a2)) < 1e-10: continue
            nodes.append((complex(a1), complex(a2), m))
    return Xp, Yp, nodes

def run(Xe, Ye, t, label, seed=1, verbose=False):
    Xp, Yp, nodes = setup(Xe, Ye, t)
    Xc = np.array([complex(c) for c in Xp.all_coeffs()]); Yc = np.exp(1j*float(__import__("os").environ.get("OMEGA","0.3717")))*np.array([complex(c) for c in Yp.all_coeffs()])  # y -> omega*y, breaks real symmetry
    n = Xp.degree()
    dX = np.polyder(Xc); dY = np.polyder(Yc)
    crit = [r for r in np.roots(dX)]
    # singular point data
    print(f"== {label}: deg_y f = {n}")
    uniq = {}
    for a1, a2, m in nodes:
        xv = np.polyval(Xc, a1); yv = np.polyval(Yc, a1)
        key = (round(xv.real, 6), round(xv.imag, 6), round(yv.real, 6), round(yv.imag, 6))
        cr = np.polyval(dX, a1)*np.polyval(dY, a2) - np.polyval(dY, a1)*np.polyval(dX, a2)
        uniq.setdefault(key, []).append((a1, a2, m, abs(cr)))
    print(f"  double-point t-pairs: {len(nodes)}, distinct image points: {len(uniq)}")
    for k, v in uniq.items():
        print(f"   pt x={complex(k[0],k[1]):.6g} pairs={len(v)} mult={[w[2] for w in v]} |cross|={min(w[3] for w in v):.3e}")
    Delta = sorted({complex(round(z.real, 9), round(z.imag, 9)) for z in
                    [np.polyval(Xc, c) for c in crit] + [np.polyval(Xc, a1) for a1, _, _ in nodes]},
                   key=lambda z: (z.real, z.imag))
    Delta = np.array(Delta)
    print(f"  discriminant points: {len(Delta)}")
    return Xc, Yc, n, Delta

def fibre(Xc, Yc, x):
    P = Xc.copy(); P[-1] -= x
    ts = np.roots(P)
    return ts, np.polyval(Yc, ts)

def match(old, new):
    # greedy nearest assignment; returns permuted new aligned with old
    n = len(old); used = [False]*n; out = np.empty(n, complex)
    D = np.abs(old[:, None] - new[None, :])
    order = np.argsort(D.min(axis=1))
    for i in order:
        j = min((j for j in range(n) if not used[j]), key=lambda j: D[i, j])
        used[j] = True; out[i] = new[j]
    return out

def minsep(v):
    n = len(v); return min(abs(v[i]-v[j]) for i in range(n) for j in range(i+1, n))

def track(Xc, Yc, path, W, stats):
    """path: function s in [0,1] -> x. W: list of words indexed by position (0-based)."""
    s = 0.0; ds = 1e-3
    ts, ys = fibre(Xc, Yc, path(0.0))
    while s < 1.0:
        s2 = min(1.0, s + ds)
        tn, yn = fibre(Xc, Yc, path(s2))
        tn = match(ts, tn); yn = np.polyval(Yc, tn)
        mt = np.max(np.abs(tn - ts)); my = np.max(np.abs(yn - ys))
        order_old = list(np.argsort(ys.real)); order_new = list(np.argsort(yn.real))
        ok = mt < 0.2*minsep(ts) and my < 0.2*minsep(ys)
        swaps = []
        if ok and order_old != order_new:
            # accept only a set of disjoint adjacent transpositions (they commute)
            i = 0; cand = list(order_old)
            while i < len(cand) - 1:
                if cand[i] != order_new[i] and cand[i] == order_new[i+1] and cand[i+1] == order_new[i]:
                    swaps.append(i); cand[i], cand[i+1] = cand[i+1], cand[i]; i += 2
                else: i += 1
            ok = cand == order_new
        if not ok:
            ds /= 2; stats['rej'] += 1
            if ds < 1e-13: raise RuntimeError('step underflow at s=%g x=%s mt=%g sept=%g my=%g sepy=%g ys=%s' % (s, path(s), mt, minsep(ts), my, minsep(ys), ys))
            continue
        for i in swaps:
            a = order_old[i]; b = order_old[i+1]  # a left, b right
            d0 = (ys[a]-ys[b]).real; d1 = (yn[a]-yn[b]).real
            lam = d0/(d0-d1)
            ia = ys[a].imag + lam*(yn[a]-ys[a]).imag; ib = ys[b].imag + lam*(yn[b]-ys[b]).imag
            A, B = W[i], W[i+1]
            if ia < ib:   # left strand passes below (in front of base point at -i*inf): positive
                W[i], W[i+1] = freered(inv(A) + B + A), A
                stats['pos'] += 1
            else:
                W[i], W[i+1] = B, freered(B + A + inv(B))
                stats['neg'] += 1
        ts, ys, s = tn, yn, s2
        stats['steps'] += 1
        ds = min(ds*1.5, 0.02)
    return ts, ys

def seg(z0, z1): return lambda s: z0 + s*(z1 - z0)
def circ(c, r, th0): return lambda s: c + r*np.exp(1j*(th0 + 2*np.pi*s))

def monodromy(Xc, Yc, n, Delta, x0):
    loops = []
    args = [np.angle(p - x0) for p in Delta]
    idx = sorted(range(len(Delta)), key=lambda k: args[k])
    for k in idx:
        p = Delta[k]
        others = [abs(p - q) for q in Delta if q != p]
        # distance from other points to the segment x0->p
        u = (p - x0)/abs(p - x0)
        segd = []
        for q in Delta:
            if q == p: continue
            proj = ((q - x0)*np.conj(u)).real
            if 0 < proj < abs(p - x0): segd.append(abs(((q - x0)*np.conj(u)).imag))
        r = 0.3*min(others + [2*sd for sd in segd]) if others else 1.0
        q0 = p + r*(x0 - p)/abs(x0 - p)
        th0 = np.angle(q0 - p)
        loops.append((k, [seg(x0, q0), circ(p, r, th0), seg(q0, x0)], min(segd) if segd else None))
    return loops

def loopW(Xc, Yc, n, pieces, stats):
    W = [[k+1] for k in range(n)]
    for pc in pieces: track(Xc, Yc, pc, W, stats)
    return W

def w2gap(w): return '*'.join(('f.%d' % a) if a > 0 else ('f.%d^-1' % -a) for a in w) or 'One(f)'

def main(Xe, Ye, t, label, gapfile, check=True):
    Xc, Yc, n, Delta = run(Xe, Ye, t, label)
    c = complex(np.mean(Delta.real), np.mean(Delta.imag))
    R0 = 2*max(abs(p - c) for p in Delta) + 1.0
    import os; off = float(os.environ.get("X0OFF", "0.0123"))
    x0 = c - 1j*R0 + off*R0
    stats = {'rej': 0, 'pos': 0, 'neg': 0, 'steps': 0}
    loops = monodromy(Xc, Yc, n, Delta, x0)
    rels = []; allpieces = []
    for k, pieces, sd in loops:
        W = loopW(Xc, Yc, n, pieces, stats)
        allpieces += pieces
        for j in range(n):
            r = freered(W[j] + [-(j+1)])
            if r: rels.append(r)
        print(f"  loop around x={Delta[k]:.6g}: min seg-dist {sd if sd is None else round(sd,4)}, nontrivial rels {sum(1 for j in range(n) if freered(W[j]+[-(j+1)]))}")
    if check:
        Wc = loopW(Xc, Yc, n, allpieces, stats)
        Wb = loopW(Xc, Yc, n, [circ(c, R0, np.angle(x0 - c))], stats)
        print(f"  CONSISTENCY product(star loops) == big circle: {Wc == Wb}  (word lengths {[len(w) for w in Wb]})")
    print(f"  tracking stats {stats}")
    with open(gapfile, 'w') as fh:
        fh.write('f := FreeGroup(%d);;\nrels := [\n' % n)
        fh.write(',\n'.join(w2gap(r) for r in rels))
        fh.write('];;\nG := f/rels;;\n')
    print(f"  wrote {gapfile}: {n} gens, {len(rels)} rels")

if __name__ == '__main__':
    t = sp.symbols('t')
    kind = sys.argv[1]
    if kind == 'P':
        d = int(sys.argv[2]); a = sp.Rational(sys.argv[3]); b = sp.Rational(sys.argv[4])
        Xe = t**d*(t + a); Ye = t**(d+1)*(t + b); label = f'P_{d}(a={a},b={b})'
    elif kind == 'Pswap':   # project to the other coordinate (y), fibre = x-values
        d = int(sys.argv[2]); a = sp.Rational(sys.argv[3]); b = sp.Rational(sys.argv[4])
        Ye = t**d*(t + a); Xe = t**(d+1)*(t + b); label = f'P_{d}(a={a},b={b}) projected to y'
    elif kind == 'Q':   # (t^6, t^5(t^2+g)) : order-5 coordinate of degree 7
        g = sp.Rational(sys.argv[2]); Xe = t**6; Ye = t**5*(t**2 + g); label = f'Q(g={g})'
    elif kind == 'torus':
        p_, q_ = int(sys.argv[2]), int(sys.argv[3]); Xe = t**p_ + 0*t; Ye = t**q_; label = f'torus({p_},{q_})'
    main(Xe, Ye, t, label, sys.argv[-1])
