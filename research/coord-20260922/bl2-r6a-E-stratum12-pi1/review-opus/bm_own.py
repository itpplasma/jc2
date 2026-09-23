# Reviewer oracle 2: own numerical braid monodromy + Hurwitz action (no sirocco, no Sage ZvK).
# Rotated order key Re(z*y); basepoint at Im(z*y) -> -inf. Swap rules are mutually inverse; a
# global convention error yields the opposite/conjugate group, isomorphic for a real curve.
import numpy as np, cmath
ZETA = cmath.exp(1j*0.4137)
def red(w):
    o = []
    for c in w:
        if o and o[-1] == -c: o.pop()
        else: o.append(c)
    return o
def inv(w): return [-c for c in reversed(w)]
def match(old, new):
    out, used = [], set()
    for y in old:
        d = [abs(y-z) if j not in used else 1e300 for j,z in enumerate(new)]
        j = int(np.argmin(d)); used.add(j); out.append(new[j])
    return out
def order(ys): return sorted(range(len(ys)), key=lambda i: (ZETA*ys[i]).real)
def minsep(ys):
    return min(abs(ys[i]-ys[j]) for i in range(len(ys)) for j in range(i))
def track(fibre, pts, imgs, ys, stats):
    # follow x along the polyline pts; update ys (labelled) and imgs (by position)
    for x0, x1 in zip(pts[:-1], pts[1:]):
        s, h = 0.0, 1.0/64
        while s < 1.0 - 1e-15:
            h = min(h, 1.0 - s)
            new = match(ys, fibre(x0 + (s+h)*(x1-x0)))
            mv = max(abs(a-b) for a,b in zip(ys,new))
            o0, o1 = order(ys), order(new)
            diff = [k for k in range(len(o0)) if o0[k] != o1[k]]
            if mv > 0.2*minsep(ys) or len(diff) > 2:
                h /= 2; assert h > 1e-14, "step underflow"; continue
            if diff:
                k = diff[0]; A, B = o0[k], o0[k+1]
                assert diff == [k, k+1] and o1[k] == B and o1[k+1] == A
                kA0, kB0 = (ZETA*ys[A]).real, (ZETA*ys[B]).real
                kA1, kB1 = (ZETA*new[A]).real, (ZETA*new[B]).real
                lam = (kB0-kA0)/((kB0-kA0)-(kB1-kA1))
                iA = (ZETA*(ys[A] + lam*(new[A]-ys[A]))).imag
                iB = (ZETA*(ys[B] + lam*(new[B]-ys[B]))).imag
                a, b = imgs[k], imgs[k+1]
                if iA < iB: imgs[k], imgs[k+1] = red(inv(a)+b+a), a
                else:       imgs[k], imgs[k+1] = b, red(b+a+inv(b))
                stats['swaps'] += 1
            ys[:] = new; s += h; h *= 1.5
def monodromy(fibre, xb, P, r):
    rels, stats = [], {'swaps': 0}
    y0 = sorted(fibre(xb), key=lambda y: (ZETA*y).real)
    n = len(y0)
    for p in P:
        u = (p - xb)/abs(p - xb); st = p - r*u
        circ = [p - r*u*cmath.exp(2j*cmath.pi*k/64) for k in range(65)]
        pts = [xb, st] + circ[1:] + [xb]
        ys = list(y0); imgs = [[k+1] for k in range(n)]
        track(fibre, pts, imgs, ys, stats)
        assert max(abs(a-b) for a,b in zip(sorted(ys,key=lambda y:(ZETA*y).real), y0)) < 1e-8
        for k in range(n):
            w = red(imgs[k] + [-(k+1)])
            if w: rels.append(w)
    return n, rels, stats
def check_paths(xb, P, r):
    # each segment xb->p must stay > 1.5r away from every other point
    for p in P:
        for q in P:
            if q is p: continue
            d = p - xb; tt = max(0, min(1, ((q-xb)*d.conjugate()).real/abs(d)**2))
            assert abs(xb + tt*d - q) > 1.5*r, ("path too close", p, q)
