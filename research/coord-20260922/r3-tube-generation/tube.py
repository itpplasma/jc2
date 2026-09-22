"""Tube-frame words in a self-made Zariski-van Kampen frame.

Projection (x,y) -> x, fibre base point y = +i*infinity (far above all roots).
Fibre basis e_j at x: straight vertical arm from +i*inf down to root j, ccw circle, back.
Tracking rule (derived in proof.md section 3): whenever Re(a-b) changes sign while
Im a < Im b (a below b), with a a root or the moving point and b a root:
  moving point a passes under root b left->right:  W <- W * B[b];  right->left: W * B[b]^-1
  root a passes under root b left->right:  B[a] <- B[b]^-1 B[a] B[b]; right->left: B[b] B[a] B[b]^-1
B[k] = current arm-meridian of root k written in the START basis; W = word of the path so far.
Words: lists of nonzero ints, +-(k+1).
"""
import numpy as np
import sympy as sp

def red(w):
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return out

def inv(w):
    return [-a for a in reversed(w)]

def implicit(xt, yt):
    t, x, y = sp.symbols('t x y')
    f = sp.resultant(sp.expand(x - xt(t)), sp.expand(y - yt(t)), t)
    f = sp.Poly(sp.expand(f), y)
    coeffs = [sp.lambdify(x, c, 'numpy') for c in f.all_coeffs()]
    lead = f.all_coeffs()[0]
    assert sp.Poly(lead, x).degree() == 0, "projection not proper"
    return f, coeffs

class Tracker:
    def __init__(self, coeffs, x0, delta=None):
        if delta is None:
            import os
            delta = float(os.environ.get("DELTA", "1e-4")) * (1 + 0.37j)
        self.coeffs = coeffs
        self.delta = delta
        self.x = complex(x0)
        r = self.roots(self.x)
        order = sorted(range(len(r)), key=lambda i: (r[i].real, r[i].imag))
        self.r = r[order]  # label k = k-th root by real part at x0
        self.d = len(r)
        self.B = [[k + 1] for k in range(self.d)]
        self.W = []
        self.att = None  # attached root label for tube mode
        self.y = None

    def roots(self, x):
        c = np.array([complex(f(x)) if callable(f) else complex(f) for f in self.coeffs])
        return np.roots(c)

    def match(self, new):
        # nearest assignment; returns reordered new roots
        d = self.d
        used, out = set(), np.zeros(d, complex)
        for k in range(d):
            dist = [abs(new[i] - self.r[k]) if i not in used else np.inf for i in range(d)]
            i = int(np.argmin(dist)); used.add(i); out[k] = new[i]
        return out

    def _events(self, r0, r1, y0, y1):
        ev = []
        d = self.d
        pts0 = list(r0) + [y0]; pts1 = list(r1) + [y1]
        n = d + 1
        for a in range(n):
            for b in range(d):
                if a == b or (a < d and a > b and False):
                    continue
                if a == d and self.att == b:
                    continue
                if a < d and b < a:
                    continue  # handle root pairs once (a<b), decide lower later
                da0 = pts0[a] - pts0[b]; da1 = pts1[a] - pts1[b]
                if (da0.real > 0) != (da1.real > 0):
                    tau = da0.real / (da0.real - da1.real)
                    z = da0 + tau * (da1 - da0)  # relative position at crossing
                    ev.append((tau, a, b, da1.real > 0, z.imag))
        ev.sort()
        for tau, a, b, l2r, im in ev:
            if a == d:  # moving point relative to root b
                if im < 0:
                    self.W = red(self.W + (self.B[b] if l2r else inv(self.B[b])))
            else:  # roots a<b; lower one gets conjugated by the upper one
                if im < 0:
                    lo, up, lr = a, b, l2r
                else:
                    lo, up, lr = b, a, not l2r
                Bu = self.B[up]
                self.B[lo] = red(inv(Bu) + self.B[lo] + Bu) if lr else red(Bu + self.B[lo] + inv(Bu))

    def _ok(self, r0, r1, y0, y1):
        d = self.d
        p0 = list(r0) + [y0]; p1 = list(r1) + [y1]
        for a in range(d + 1):
            for b in range(d):
                if a == b or (a == d and self.att == b):
                    continue
                if abs((p1[a] - p1[b]) - (p0[a] - p0[b])) > 0.2 * abs(p0[a] - p0[b]):
                    return False
        return True

    def step_to(self, x1, yfun, depth=0):
        """legacy: linear in x (used by tube/xloop)."""
        x0 = self.x
        self.move(lambda s: (x0 + s * (x1 - x0), yfun), 0.0, 1.0)

    def move(self, path, s0, s1, depth=0):
        """path(s) -> (x, yfun(x, roots)); advance from s0 to s1 with bisection."""
        x1, yfun = path(s1)
        new = self.match(self.roots(x1))
        y1 = yfun(x1, new)
        bad = max(abs(new - self.r)) > 0.2 * self.minsep() or not self._ok(self.r, new, self.y, y1)
        if bad and depth < 60:
            sm = 0.5 * (s0 + s1)
            self.move(path, s0, sm, depth + 1)
            self.move(path, sm, s1, depth + 1)
            return
        if bad:
            raise RuntimeError("step refinement failed at x=%s y=%s" % (x1, y1))
        self._events(self.r, new, self.y, y1)
        self.r, self.x, self.y = new, x1, y1

    def minsep(self):
        r = self.r; d = self.d
        return min(abs(r[i] - r[j]) for i in range(d) for j in range(i + 1, d))

    # ---- moves ----
    def attach(self, k):
        self.att = k
        self.y = self.r[k] + self.delta

    def tube(self, xpts, n=200):
        k = self.att
        for xa in xpts:
            xs = np.linspace(self.x, xa, n)[1:]
            for xx in xs:
                self.step_to(xx, lambda X, R: R[k] + self.delta)

    def fibre(self, ypts, n=200):
        # x fixed; point moves along polyline ypts (absolute), roots fixed
        self.att = None
        for ya in ypts:
            y0, xx = self.y, self.x
            self.move(lambda s: (xx, lambda X, R: y0 + s * (ya - y0)), 0.0, 1.0)

    def circle(self, k, rad, n=400):
        # ccw circle around root k starting and ending at r_k + rad*delta_dir
        c = self.r[k]; start = self.y - c
        self.att = None
        xx = self.x
        for q in range(8):
            self.move(lambda s: (xx, lambda X, R: c + start * np.exp(2j * np.pi * s)), q / 8, (q + 1) / 8)

    def xloop(self, xpts, n=200):
        # move x along polyline with the point parked far away (no point events)
        self.att = None
        if self.y is None:
            self.y = 1e6j
        for xa in xpts:
            for xx in np.linspace(self.x, xa, n)[1:]:
                self.step_to(xx, lambda X, R: 1e6j)
