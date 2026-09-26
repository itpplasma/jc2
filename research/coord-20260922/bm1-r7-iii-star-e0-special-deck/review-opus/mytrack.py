# Reviewer's own braid-monodromy oracle (float, closed-form roots, slit-crossing Hurwitz rules).
# Independent of Sage/sirocco and of conjugate_positive_form: local meridians are read directly as the
# standard (vertical-from-below) loops of the clustered strands at a fibre near each critical value.
# usage: python3 mytrack.py D xb_re xb_im shear   (e0 = sqrt(D)/9 ; projection X = x + shear*y)
import sys, cmath, mpmath
import numpy as np
D = int(sys.argv[1]); xb = complex(float(sys.argv[2]), float(sys.argv[3])); sh = float(sys.argv[4])
e0 = cmath.sqrt(D) / 9
R = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-4
ROT = cmath.exp(0.37j)   # generic rotation of the y-plane (the curve pair is symmetric about Re)

# curves in (X,y) with x = X - sh*y ; f1 = y^2 - x(x+1)^2, f2 = (y-e0)^2 - (x+2/3)^3
def coeffs(X):
    P = np.polynomial.polynomial
    xx = np.array([X, -sh], dtype=complex)            # x as polynomial in y (low->high)
    f1 = P.polysub(np.array([0, 0, 1], dtype=complex), P.polymul(xx, P.polypow(P.polyadd(xx, [1]), 2)))
    f2 = P.polysub(P.polypow(np.array([-e0, 1], dtype=complex), 2), P.polypow(P.polyadd(xx, [2/3]), 3))
    return f1, f2
def roots(X):
    if sh == 0:   # closed form, accurate near the cusp and the node
        s1 = cmath.sqrt(X)*(X+1); s2 = cmath.sqrt((X+2/3)**3)
        return [s1, -s1], [e0+s2, e0-s2]
    f1, f2 = coeffs(X)
    r1 = np.polynomial.polynomial.polyroots(f1); r2 = np.polynomial.polynomial.polyroots(f2)
    return list(r1), list(r2)
def label_roots(X):
    r1, r2 = roots(X)
    return [(y*ROT, 0) for y in r1] + [(y*ROT, 1) for y in r2]     # curve 0 = C1, 1 = C2 (y-plane rotated)

# critical values: discriminant of f1*f2 w.r.t. y, via sympy exact then mpmath roots
import sympy as sp
Xs, ys = sp.symbols('X y')
E0 = sp.sqrt(D) / 9
xs = Xs - sp.Rational(str(sh)) * ys if sh else Xs
F1 = sp.expand(ys**2 - xs*(xs+1)**2); F2 = sp.expand((ys-E0)**2 - (xs+sp.Rational(2,3))**3)
disc = sp.Poly(sp.discriminant(sp.expand(F1*F2), ys), Xs)
fl = sp.factor_list(disc.as_expr(), Xs, extension=sp.sqrt(D))[1]
crit = []
for fac, e in fl:
    pf = sp.Poly(fac, Xs)
    if pf.degree() == 0: continue
    cf = [complex(sp.N(c, 40)) for c in pf.all_coeffs()]
    for z in mpmath.polyroots([mpmath.mpc(c.real, c.imag) for c in cf], maxsteps=400, extraprec=200):
        z = complex(z)
        if all(abs(z - c) > 1e-9 for c in crit): crit.append(z)
print("disc factors (degree, multiplicity):", [(sp.Poly(f, Xs).degree(), e) for f, e in fl])
print("critical values:", [complex(round(c.real, 6), round(c.imag, 6)) for c in crit])

def match(prev, X):
    new = label_roots(X); out = []
    used = set()
    for (y, c) in prev:
        best = min((j for j in range(len(new)) if j not in used and new[j][1] == c), key=lambda j: abs(new[j][0]-y))
        used.add(best); out.append(new[best])
    return out

def order(pts):  # labels sorted by real part
    return sorted(range(len(pts)), key=lambda i: pts[i][0].real)

def red(w):
    out = []
    for t in w:
        if out and out[-1] == -t: out.pop()
        else: out.append(t)
    return out
def inv(w): return [-t for t in reversed(w)]

class Tracker:
    def __init__(self, X):
        self.X = X; self.pts = label_roots(X)
        self.W = {i: [i+1] for i in range(len(self.pts))}   # label i -> word; generator i+1 = label at base
    def step(self, X1, depth=0):
        new = match(self.pts, X1)
        o0 = order(self.pts); o1 = order(new)
        sep = min(abs(new[i][0]-new[j][0]) for i in range(len(new)) for j in range(i))
        mv = max(abs(new[i][0]-self.pts[i][0]) for i in range(len(new)))
        kk = [k for k in range(len(o0)) if o0[k] != o1[k]]
        single = (len(kk) == 2 and kk[1] == kk[0]+1)
        if (mv > 0.2*sep or (o0 != o1 and not single)) and depth < 45:
            Xm = (self.X + X1)/2
            self.step(Xm, depth+1); self.step(X1, depth+1); return
        if o0 != o1:
            k = [k for k in range(len(o0)) if o0[k] != o1[k]]
            assert len(k) == 2 and k[1] == k[0]+1, (o0, o1, self.X, X1, [p[0] for p in self.pts], [p[0] for p in new])
            L, Rt = o0[k[0]], o0[k[1]]          # left, right before the swap
            dl = self.pts[L][0].real - self.pts[Rt][0].real; dn = new[L][0].real - new[Rt][0].real
            t = dl/(dl-dn)
            imL = self.pts[L][0].imag*(1-t) + new[L][0].imag*t
            imR = self.pts[Rt][0].imag*(1-t) + new[Rt][0].imag*t
            if imR > imL:   # right point passes above left: g'_R = g_L^-1 g_R g_L
                self.W[Rt] = red(inv(self.W[L]) + self.W[Rt] + self.W[L])
            else:           # right point passes below left: g'_L = g_R g_L g_R^-1
                self.W[L] = red(self.W[Rt] + self.W[L] + inv(self.W[Rt]))
        self.pts = new; self.X = X1
    def go(self, path, n=4000):
        for X1 in path: self.step(X1)

def seg(a, b, n=3000): return [a + (b-a)*k/n for k in range(1, n+1)]
def circ(c, start, n=6000):
    r0 = start - c
    return [c + r0*cmath.exp(2j*cmath.pi*k/n) for k in range(1, n+1)]

base = label_roots(xb); o = order(base)
# relabel so that generator j = j-th point from the left at the base fibre
perm = {lab: j for j, lab in enumerate(o)}
print("base strands (left->right) curves:", [base[l][1] for l in o])
out_rels = []; out_loc = []
for c in crit:
    u = (c - xb)/abs(c - xb); xn = c - R*u
    T = Tracker(xb); T.pts = base[:] ; T.W = {i: [perm[i]+1] for i in range(len(base))}
    T.go(seg(xb, xn))
    rc = [p[0] for p in label_roots(c)]  # rotated too
    ystar = [y for y in rc if sum(1 for z in rc if abs(z-y) < 1e-5) >= 2]
    ystar = [y for k, y in enumerate(ystar) if all(abs(y-z) > 1e-5 for z in ystar[:k])]
    assert len(ystar) == 1, ystar
    cl = [i for i in range(4) if abs(T.pts[i][0]-ystar[0]) < 3*R**0.5]
    oc = order(T.pts); posc = sorted(oc.index(i) for i in cl)
    consec = posc == list(range(posc[0], posc[0]+len(posc)))
    loc = [(T.pts[i][1], T.W[i]) for i in sorted(cl, key=lambda i: oc.index(i))]
    Wn = dict(T.W)
    T.go(circ(c, xn)); T.go(seg(xn, xb))
    # relations: final word of each label = standard generator at its final base position
    fin = order(T.pts)
    for pos, lab in enumerate(fin):
        out_rels.append(red(T.W[lab] + [-(pos+1)]))
    print("crit", complex(round(c.real, 5), round(c.imag, 5)), "cluster size", len(cl), "consecutive", consec,
          "local (curve, word):", loc)
    out_loc.append([len(cl), [l[0] for l in loc], [l[1] for l in loc]])
with open(sys.argv[5] if len(sys.argv) > 5 else "my_bm.g", "w") as f:
    f.write("F := FreeGroup(4);\nrels := %s;\ncurve := %s;\nloc := %s;\n" %
            ([r for r in out_rels if r], [base[l][1] for l in o], out_loc))
