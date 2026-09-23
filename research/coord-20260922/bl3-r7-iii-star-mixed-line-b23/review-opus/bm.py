#!/usr/bin/env python3
"""Independent braid-monodromy oracle (reviewer, not sirocco/Sage).
Affine Zariski-van Kampen for f = prod f_i monic in y. Lassos along straight
segments from a base point below all bad x; roots tracked with numpy.roots
and nearest matching, adaptive steps; crossings read off from real-part order.
Convention (derived by hand, review.md s.3): fibre base point at y=-i*inf,
g_k = lasso to the k-th root from the left. Left strand passing BELOW the right
one = ccw half twist: g_i->g_{i+1}, g_{i+1}->g_{i+1} g_i g_{i+1}^-1.
Output: GAP code for F/<g = h(g)>, plus component labels of the generators.
usage: bm.py CASE PARAM...   (see CASES)"""
import sys, numpy as np, sympy as sp
from fractions import Fraction

x, y = sp.symbols('x y')

def cases(name, args):
    q = [sp.Rational(a) for a in args]
    if name == 'mixed':          # b=-2/3 line, e0 = q[0] (+ i*q[1] optional)
        e0 = q[0] + (sp.I*q[1] if len(q) > 1 else 0)
        return [y**2 - x*(x+1)**2, (y-e0)**2 - (x+sp.Rational(2, 3))**3]
    if name == 'mixedsq':        # b=-2/3 line, e0 = sqrt(q[0]) (q<0 gives i*sqrt(-q))
        e0 = sp.sqrt(q[0])
        return [y**2 - x*(x+1)**2, (y-e0)**2 - (x+sp.Rational(2, 3))**3]
    if name == 'nodal':          # N3 normal form, b=q[0], e0=q[1]
        b, e0 = q; c1 = 1 + 3*b/2
        return [y**2 - x*(x+1)**2, (y-e0)**2 - (x-b)*(x-b+c1)**2]
    if name == 'cusp':
        return [y**2 - x**3]
    if name == 'node':
        return [y**2 - x*(x+1)**2]
    raise SystemExit('unknown case')

def main():
    fs = cases(sys.argv[1], sys.argv[2:])
    f = sp.expand(sp.prod(fs))
    P = sp.Poly(f, y)
    assert P.LC() == 1, 'not monic in y'
    coeffs = [sp.lambdify(x, c, 'numpy') for c in P.all_coeffs()]
    n = P.degree()
    bad = sp.Poly(sp.discriminant(f, y), x)
    sqf = sp.Poly(sp.quo(bad.as_expr(), sp.gcd(bad.as_expr(), sp.diff(bad.as_expr(), x))), x)
    B = np.array([complex(r) for r in sp.Poly(sqf, x).nroots(n=30, maxsteps=200)])
    dmin = min(abs(a-b) for i, a in enumerate(B) for b in B[i+1:]) if len(B) > 1 else 1.0
    r = min(0.25*dmin, 0.1)
    def clearance(x0):
        m = np.inf
        for j, p in enumerate(B):
            for k, q in enumerate(B):
                if k != j:
                    s = np.clip(((q-x0)*np.conj(p-x0)).real/abs(p-x0)**2, 0, 1)
                    m = min(m, abs(x0 + s*(p-x0) - q))
        return m
    cands = [complex(np.mean(B.real) + dx, min(B.imag) - dy) for dx in np.linspace(-3, 3, 61)
             for dy in (1.0, 2.0, 3.0)]
    x0 = max(cands, key=clearance)
    r = min(r, 0.3*clearance(x0))
    W = np.exp(0.3137j); DL = 0.0731
    def roots(xv):
        c = [complex(cf(xv)) if callable(cf) else complex(cf) for cf in coeffs]
        return (np.roots(c) + DL*xv)*W   # plane automorphism y->y+DL*x, fibre rotation W:
                                          # break the y->-y symmetry (simultaneous swaps)
    def match(prev, new):
        out = np.empty_like(prev); used = set()
        for i, p in enumerate(prev):
            j = min((k for k in range(len(new)) if k not in used), key=lambda k: abs(new[k]-p))
            used.add(j); out[i] = new[j]
        return out
    def sep(z):
        return min(abs(a-b) for i, a in enumerate(z) for b in z[i+1:])
    def track(path_pts, z):
        """follow roots along polyline; return list of crossings (i, sign)."""
        word = []
        for a, b in zip(path_pts[:-1], path_pts[1:]):
            t, h = 0.0, 0.02
            while t < 1.0 - 1e-15:
                h = min(h, 1.0 - t)
                xn = a + (b-a)*(t+h)
                zn = match(z, roots(xn))
                mv = max(abs(zn - z)); s = min(sep(z), sep(zn))
                oz, on = np.argsort(z.real), np.argsort(zn.real)
                pz = np.empty(n, int); pz[oz] = np.arange(n)
                pn = np.empty(n, int); pn[on] = np.arange(n)
                chg = [k for k in range(n) if pz[k] != pn[k]]
                # admissible step: changed strands form disjoint adjacent swaps
                pairs = []
                okp = True
                for k in chg:
                    k2 = [m for m in chg if pz[m] == pn[k] and pn[m] == pz[k]]
                    if len(k2) != 1 or abs(pz[k] - pn[k]) != 1:
                        okp = False; break
                    if pz[k] < pz[k2[0]]:
                        pairs.append((k, k2[0]))
                if mv > 0.2*s or not okp or (chg and h > 1e-9 and mv > 0.05*s):
                    h /= 2; assert h > 1e-14, 'step underflow'; continue
                for k1, k2 in sorted(pairs, key=lambda pr: pz[pr[0]]):   # commuting swaps
                    d0 = z[k1].real - z[k2].real; d1 = zn[k1].real - zn[k2].real
                    lam = d0/(d0-d1)
                    im1 = z[k1].imag + lam*(zn[k1].imag - z[k1].imag)
                    im2 = z[k2].imag + lam*(zn[k2].imag - z[k2].imag)
                    assert abs(im1-im2) > 0.3*s, 'ambiguous crossing'
                    word.append((pz[k1] + 1, +1 if im1 < im2 else -1))
                z = zn; t += h; h *= 1.5
        return word, z
    z0 = roots(x0)
    assert min(abs(np.diff(np.sort(z0.real)))) > 1e-3
    order = sorted(range(len(B)), key=lambda j: np.angle(B[j]-x0))
    rels, info = [], []
    for j in order:
        p = B[j]; u = (p - x0)/abs(p - x0)
        for k, q in enumerate(B):
            if k != j:   # segment x0 -> p-r*u must stay away from other bad points
                s = np.clip(((q-x0)*np.conj(p-x0)).real/abs(p-x0)**2, 0, 1)
                assert abs(x0 + s*(p-x0) - q) > 1.5*r, 'segment too close'
        start = p - r*u
        circ = [p - r*u*np.exp(2j*np.pi*k/64) for k in range(65)]
        path = [x0, start] + circ[1:] + [x0]
        w, z1 = track(path, z0.copy())
        info.append((complex(np.round(p, 6)), w))
        rels.append(w)
    # component labels of base-fibre positions
    ordz = np.argsort(z0.real)
    labels = []
    for pos in range(n):
        yv = z0[ordz[pos]]/W - DL*x0
        vals = [abs(complex(sp.N(fi.subs({x: x0, y: yv})))) for fi in fs]
        labels.append(int(np.argmin(vals)))
    print('# x0 =', x0, ' r =', r, ' bad =', [complex(np.round(b, 5)) for b in B])
    for p, w in info:
        print('# loop', p, 'braid', ''.join(('s%d' % i) if sg > 0 else ('S%d' % i) for i, sg in w))
    print('# labels (component of g1..g%d):' % n, [l+1 for l in labels])
    print('F := FreeGroup(%d);; g := GeneratorsOfGroup(F);;' % n)
    print('rels := [];;')
    for w in rels:
        img = ['g[%d]' % (k+1) for k in range(n)]   # images as GAP expressions
        print('img := ShallowCopy(g);;')
        for i, sg in w:
            a, b = i-1, i
            if sg > 0:
                print('img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..%d]}, [g[%d], g[%d]*g[%d]*g[%d]^-1], g{[%d..%d]})));;'
                      % (a, b+1, b+1, a+1, b+1, b+2, n))
            else:
                print('img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..%d]}, [g[%d]^-1*g[%d]*g[%d], g[%d]], g{[%d..%d]})));;'
                      % (a, a+1, b+1, a+1, a+1, b+2, n))
        print('Append(rels, List([1..%d], k -> g[k]^-1*img[k]));;' % n)
    print('G := F/rels;; lab := %s;;' % str([l+1 for l in labels]))

main()
