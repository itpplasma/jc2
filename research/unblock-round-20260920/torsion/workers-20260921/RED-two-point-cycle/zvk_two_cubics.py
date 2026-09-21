#!/usr/bin/env python3
r"""Numerical affine Zariski--van Kampen data for the exact two-point-cycle
control  C_1: y^2 = x^3,   C_2: y^2 = (x+3)(x-3/2)^2   (both Chau type (2,3)).

Finite intersections: (1,1), (1,-1), transverse; I_infinity = 7; C_1 has a
cusp at (0,0), C_2 an ordinary node at (3/2,0) and a vertical tangency at
(-3,0).  Projection (x,y) -> x, no vertical asymptotes (leading y-coefficient
1), branch values x in {-3, 0, 1, 3/2}.  Base fibre x0 = 0.9, global basepoint
R = (x0, 40i); fibre generators g_j = counterclockwise loop from R around the
j-th strand, j = 1..4 with strands ordered
    s1 = +x^{3/2} (C_1, upper), s2 = -(x-3/2)sqrt(x+3) (C_2, upper),
    s3 = -x^{3/2} (C_1, lower), s4 = +(x-3/2)sqrt(x+3) (C_2, lower)
at x0 (values 0.854, 1.185, -0.854, -1.185).

Method.  A loop c(s) = (x(s), y(s)) in A2 \ D is represented by fibre samples
plus a list of bump isotopies phi_k realizing the strand motion of the base
path.  [c] = [Phi_1(ytilde)] where ytilde(s) = Phi_s^{-1} y(s); equivalently
L(s) = (phi_N o ... o phi_{k(s)})(y(s)) is a closed polyline in the fixed
fibre F_{x0} and its crossing word against vertical cuts below the strands
is the element of the free group F_4 = pi_1(F_{x0}, R).  Every word is
printed as a list of signed generator indices and consumed by GAP.
Every strand moves by at most rho/4 per step with rho = 0.45 * (min pairwise
strand distance), so the bumps are homeomorphisms and a tube point at
offset 0.1*mindist*i stays in the translated plateau.
"""
import cmath, math, sys, json

X0 = 0.9
RPT = 40j
OFF = 0.10          # tube offset = OFF * mindist * i

def roots_at(x):
    a = x ** 1.5 if isinstance(x, complex) else complex(x) ** 1.5
    b = (x - 1.5) * cmath.sqrt(x + 3)
    return [a, -b, -a, b]

def match(prev, cand):
    import itertools
    best, bp = None, None
    for p in itertools.permutations(range(4)):
        d = max(abs(prev[i] - cand[p[i]]) for i in range(4))
        if best is None or d < best: best, bp = d, p
    return [cand[bp[i]] for i in range(4)], best

def mindist(pts):
    return min(abs(pts[i] - pts[j]) for i in range(4) for j in range(i + 1, 4))

def psi(r):
    return 1.0 if r <= 0.5 else (2.0 * (1.0 - r) if r < 1.0 else 0.0)

def apply_bump(bump, y):
    c, v, rho = bump
    r = abs(y - c) / rho
    return y + v * psi(r) if r < 1.0 else y

class Journey:
    """Accumulates bumps along base paths and fibre samples with bump index."""
    def __init__(self):
        self.x = X0; self.strands = roots_at(X0); self.bumps = []; self.samples = []
        self.log = []
    def cur(self): return list(self.strands)
    def base_step(self, xnew):
        """Move base point to xnew (must be a small step); record bumps."""
        cand = roots_at(xnew)
        new, d = match(self.strands, cand)
        md = mindist(self.strands)
        assert d < 0.45 * md / 4 * 1.0001, ("step too large", d, md)
        rho = 0.45 * md
        for j in range(4):
            self.bumps.append((self.strands[j], new[j] - self.strands[j], rho))
        self.strands = new; self.x = xnew
    def base_path(self, xs):
        """xs: callable t->x on [0,1]; adaptive subdivision."""
        t = 0.0
        while t < 1.0:
            dt = min(1.0 - t, 1.0 / 64)
            while True:
                xn = xs(min(t + dt, 1.0))
                cand = roots_at(xn); new, d = match(self.strands, cand)
                md = mindist(self.strands)
                if d < 0.45 * md / 4 * 0.9 and abs(xn - self.x) < 0.2: break
                dt /= 2
                assert dt > 1e-9
            self.base_step(xn); t = min(t + dt, 1.0)
            assert mindist(self.strands) > 0.05, ("strands too close", self.x)
    def add_sample(self, y, k=None):
        self.samples.append((y, len(self.bumps) if k is None else k))
    def tube(self, j, xs, nsub=1):
        """Follow strand j (0-based) with offset OFF*mindist*i along base path xs."""
        t = 0.0
        self.add_sample(self.strands[j] + OFF * mindist(self.strands) * 1j)
        while t < 1.0:
            dt = min(1.0 - t, 1.0 / 64)
            while True:
                xn = xs(min(t + dt, 1.0))
                cand = roots_at(xn); new, d = match(self.strands, cand)
                md = mindist(self.strands)
                if d < 0.45 * md / 4 * 0.9 and abs(xn - self.x) < 0.2: break
                dt /= 2
                assert dt > 1e-9
            self.base_step(xn); t = min(t + dt, 1.0)
            assert mindist(self.strands) > 0.05, ("strands too close", self.x)
            self.add_sample(self.strands[j] + OFF * mindist(self.strands) * 1j)
    def fibre_segment(self, a, b, n=None):
        if n is None: n = max(20, int(abs(b - a) / 0.1) + 1)
        for k in range(n + 1):
            self.add_sample(a + (b - a) * k / n)
    def fibre_circle(self, c, r, n=50, start=None, ccw=True):
        """Loop around c of radius r starting at the point nearest `start`."""
        th0 = (cmath.phase(start - c) if start is not None else math.pi / 2) + 1e-3
        for k in range(n + 1):
            th = th0 + (1 if ccw else -1) * 2 * math.pi * k / n
            self.add_sample(c + r * cmath.exp(1j * th))
    def tube_point(self, j):
        return self.strands[j] + OFF * mindist(self.strands) * 1j
    def push(self, y, k):
        for b in self.bumps[k:]:
            y = apply_bump(b, y)
        return y
    def word(self):
        """Crossing word of the pushed closed polyline (adaptive refinement)."""
        pts = [(self.push(y, k), y, k) for (y, k) in self.samples]
        assert abs(pts[0][0] - RPT) < 1e-9 and abs(pts[-1][0] - RPT) < 1e-9, "not a loop at R"
        cuts = roots_at(X0)
        def refine(p, q, depth=0):
            (Lp, yp, kp), (Lq, yq, kq) = p, q
            dist = min(min(abs(Lp - c), abs(Lq - c)) for c in cuts)
            if abs(Lp - Lq) < 0.25 * dist:
                return [q]
            if kp != kq:
                # tube piece: pushed samples lie on the vertical ray above one puncture
                # (exact translation in the plateau); a chord above the real axis
                # crosses no cut and winds around nothing.
                if abs(Lp - Lq) < 0.6 * dist and min(Lp.imag, Lq.imag) > 1e-6:
                    return [q]
                raise RuntimeError("tube chord not vertical-safe: |dL|=%g dist=%g k=%d,%d" % (abs(Lp - Lq), dist, kp, kq))
            if depth > 60 or abs(yp - yq) < 1e-14:
                raise RuntimeError("pushed tube samples not close: |dL|=%g dist=%g k=%d,%d" % (abs(Lp - Lq), dist, kp, kq))
            ym = (yp + yq) / 2; km = kp
            m = (self.push(ym, km), ym, km)
            return refine(p, m, depth + 1) + refine(m, q, depth + 1)
        out = [pts[0]]
        for i in range(1, len(pts)):
            out += refine(out[-1], pts[i])
        w = []
        for i in range(1, len(out)):
            a, b = out[i - 1][0], out[i][0]
            for j, c in enumerate(cuts):
                if (a.real - c.real) * (b.real - c.real) < 0:
                    t = (c.real - a.real) / (b.real - a.real)
                    yi = a.imag + t * (b.imag - a.imag)
                    if yi < c.imag:
                        w.append(j + 1 if b.real > a.real else -(j + 1))
        # free reduction
        red = []
        for g in w:
            if red and red[-1] == -g: red.pop()
            else: red.append(g)
        return red

# ---- standard pieces ---------------------------------------------------------
def whisker_down(J, ytarget):
    """R -> ytarget in the fibre: horizontal at Im(R), then vertical down."""
    mid = complex(ytarget.real, RPT.imag)
    J.fibre_segment(RPT, mid); J.fibre_segment(mid, ytarget)
def whisker_up(J, ystart):
    mid = complex(ystart.real, RPT.imag)
    J.fibre_segment(ystart, mid); J.fibre_segment(mid, RPT)

def generator_loop(j):
    J = Journey(); s = roots_at(X0)[j]
    top = complex(s.real, RPT.imag); near = s + 0.1j * cmath.exp(1e-3j)
    J.fibre_segment(RPT, top); J.fibre_segment(top, near)
    J.fibre_circle(s, 0.1, start=near, ccw=True)
    J.fibre_segment(near, top); J.fibre_segment(top, RPT)
    return J

def circle_path(center, radius, phi0, phi1):
    return lambda t: center + radius * cmath.exp(1j * (phi0 + (phi1 - phi0) * t))
def seg_path(a, b):
    return lambda t: a + (b - a) * t
def concat(paths):
    n = len(paths)
    def f(t):
        if t >= 1.0: return paths[-1](1.0)
        i = int(t * n); return paths[i](t * n - i)
    return f

if __name__ == "__main__":
    print(json.dumps({"x0": X0, "strands": [str(s) for s in roots_at(X0)]}))
