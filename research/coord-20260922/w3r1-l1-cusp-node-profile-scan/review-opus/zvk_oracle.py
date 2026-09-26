"""Independent ZvK oracle (reviewer code; no Sage, no resultant).
Strands over x=c are y(t_j), t_j roots of x(t)=c, tracked numerically from the
parametrization. Critical values = roots of disc_y (interpolated numerically
from the strands, mpmath). Lassos along straight rays from a base point below
all critical values. Braid letters from Re-order swaps; sign +1 iff the strand
moving right passes below. Hurwitz action (ccw half twist):
g_i -> g_{i+1}, g_{i+1} -> g_{i+1} g_i g_{i+1}^-1; composition letterwise.
Usage: python3 zvk_oracle.py NAME  -> prints GAP relators to stdout."""
import sys, itertools, numpy as np, mpmath as mp
mp.mp.dps = 150

def curves():
    return {
      'P2_2_1':  ([1,2,0,0],[1,1,0,0,0]),        # x=t^3+2t^2, y=t^4+t^3
      'P2_3_m2': ([1,3,0,0],[1,-2,0,0,0]),
      'P3_2_1':  ([1,2,0,0,0],[1,1,0,0,0,0]),    # x=t^4+2t^3, y=t^5+t^4
      'P3_3_m2': ([1,3,0,0,0],[1,-2,0,0,0,0]),
      'B4':      ([1,0,-3,0],[1,0,-2,0,0]),       # control, known Br_4
      'CUSP':    ([1,0,0],[1,0,0,0]),             # y^2=x^3 control, trefoil
    }

def troots(xc, c):
    p = list(xc); p[-1] = p[-1] - c
    return np.roots(p)

def strands(xc, yc, c):
    t = troots(xc, c); return t, np.polyval(yc, t)

def crit_values(xc, yc):
    n = len(xc) - 1; N = 128; rho = mp.mpf(12)
    vals = []
    for k in range(N):
        c = rho * mp.exp(2j*mp.pi*k/N)
        p = [mp.mpf(v) for v in xc]; p[-1] -= c
        ts = mp.polyroots(p, maxsteps=200, extraprec=200)
        ys = [mp.polyval([mp.mpf(v) for v in yc], tt) for tt in ts]
        d = mp.mpf(1)
        for i in range(n):
            for j in range(i+1, n): d *= (ys[i]-ys[j])**2
        vals.append(d)
    coef = [sum(vals[k]*mp.exp(-2j*mp.pi*k*m/N) for k in range(N))/N/rho**m for m in range(N)]
    deg = max(m for m in range(N) if abs(coef[m]) > mp.mpf(10)**-20 * max(abs(x) for x in coef))
    r = mp.polyroots([coef[m] for m in range(deg, -1, -1)], maxsteps=400, extraprec=400)
    cl = []
    for z in r:
        z = complex(z)
        for q in cl:
            if abs(q[0]-z) < 1e-4: q[1] += 1; break
        else: cl.append([z, 1])
    return deg, cl

def match(prev, new):
    n = len(prev); best = None
    for perm in itertools.permutations(range(n)):
        m = max(abs(new[perm[i]] - prev[i]) for i in range(n))
        if best is None or m < best[0]: best = (m, perm)
    return np.array([new[best[1][i]] for i in range(n)]), best[0]

def track(xc, yc, pts):
    t, y = strands(xc, yc, pts[0]); word = []
    for a, b in zip(pts[:-1], pts[1:]):
        stack = [(a, b)]
        while stack:
            u, v = stack.pop()
            tn = troots(xc, v); tn, disp = match(t, tn)
            sep = min(abs(t[i]-t[j]) for i in range(len(t)) for j in range(i+1, len(t)))
            yn = np.polyval(yc, tn)
            o1, o2 = list(np.argsort(y.real)), list(np.argsort(yn.real))
            swaps, k, good = [], 0, True
            while k < len(o1):
                if o1[k] == o2[k]: k += 1; continue
                if k+1 < len(o1) and o1[k] == o2[k+1] and o1[k+1] == o2[k]:
                    swaps.append(k); k += 2   # disjoint adjacent swaps commute
                else: good = False; break
            ok = disp < 0.2*sep and good
            if not ok:
                if abs(v-u) < 1e-13: raise RuntimeError('cannot resolve step')
                m = (u+v)/2; stack.append((m, v)); stack.append((u, m)); continue
            for i in swaps:
                mover, other = o1[i], o1[i+1]
                im_m = (y[mover].imag + yn[mover].imag)/2; im_o = (y[other].imag + yn[other].imag)/2
                if abs(im_m - im_o) < 1e-9: raise RuntimeError('ambiguous crossing')
                word.append((i+1) if im_m < im_o else -(i+1))
            t, y = tn, yn
    return word

def red(w):
    out = []
    for a in w:
        if out and out[-1] == -a: out.pop()
        else: out.append(a)
    return out

def inv(w): return [-a for a in reversed(w)]

def act(images, L, n):
    i = abs(L)  # 1-based sigma_i on g_i, g_{i+1}
    if L > 0: sub = {i: [i+1], i+1: [i+1, i, -(i+1)]}
    else:     sub = {i+1: [i], i: [-i, i+1, i]}
    def s(a):
        if abs(a) in sub: return sub[a] if a > 0 else inv(sub[-a])
        return [a]
    return [red([b for a in w for b in s(a)]) for w in images]

def presentation(name):
    xc, yc = curves()[name]; n = len(xc) - 1
    deg, cl = crit_values(xc, yc)
    cs = [q[0] for q in cl]
    M = max(abs(c) for c in cs); x0 = 0.1234 - 1j*(M + 1.7)
    dmin = min([abs(p-q) for p in cs for q in cs if p != q] + [1.0])
    def segdist(p, a, b):
        s = np.clip(((p-a)*np.conj(b-a)).real/abs(b-a)**2, 0, 1); return abs(p - (a + s*(b-a)))
    ray = min([segdist(p, x0, q) for q in cs for p in cs if p != q] + [1.0])
    r = 0.25*min(dmin, ray)
    rels = []
    for c in cs:
        u = (c - x0)/abs(c - x0); e = c - r*u
        seg = list(x0 + (e - x0)*np.linspace(0, 1, 400))
        th0 = np.angle(-u); circ = list(c + r*np.exp(1j*(th0 + np.linspace(0, 2*np.pi, 400))))
        w = track(xc, yc, seg + circ[1:] + seg[::-1][1:])
        images = [[j+1] for j in range(n)]
        for L in w: images = act(images, L, n)
        for j in range(n):
            rr = red(images[j] + [-(j+1)])
            if rr: rels.append(rr)
    return n, deg, cl, r, rels

if __name__ == '__main__':
    name = sys.argv[1]; n, deg, cl, r, rels = presentation(name)
    print('#', name, 'strands', n, 'deg disc', deg, 'r', '%.3g' % r,
          'crit(mult):', [('%.4f%+.4fi' % (z.real, z.imag), m) for z, m in cl])
    g = lambda a: ('f.%d' % a) if a > 0 else ('f.%d^-1' % -a)
    print('f:=FreeGroup(%d);; rels:=[%s];;' % (n, ','.join('*'.join(g(a) for a in w) for w in rels)))
