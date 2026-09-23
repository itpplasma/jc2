# Reviewer oracle 2: own numerical braid monodromy (numpy root tracking, adaptive steps,
# Hurwitz moves on geometric loops, base far below in the y-line), no sirocco, no Sage.
# Emits a GAP presentation of pi_1(C^2 - {F=0}) (affine ZvK, F monic in y).
# usage: python3 bm_own.py b e0 [shear]   |  python3 bm_own.py cusp   (control y^2=x^3)
import sys, numpy as np
from fractions import Fraction as Fr
import sympy as sp
ROT = np.exp(0.37j)
X, Y = sp.symbols('x y')
if sys.argv[1] == 'cusp':
    F = Y**2 - X**3
else:
    b, e0 = Fr(sys.argv[1]), Fr(sys.argv[2]); eps = Fr(sys.argv[3]) if len(sys.argv) > 3 else Fr(0)
    b, e0, eps = sp.Rational(b.numerator, b.denominator), sp.Rational(e0.numerator, e0.denominator), sp.Rational(eps.numerator, eps.denominator)
    c1 = 1 + sp.Rational(3, 2)*b
    XX = X - eps*Y
    F = sp.expand((Y**2 - XX*(XX+1)**2)*((Y-e0)**2 - (XX-b)*(XX-b+c1)**2))
P = sp.Poly(F, Y); d = P.degree()
lc = P.LC(); assert sp.Poly(lc, X).degree() <= 0, "not monic in y"
coef = [sp.lambdify(X, c/lc, 'numpy') for c in P.all_coeffs()]
D = sp.Poly(sp.discriminant(F, Y), X)
Dsq = sp.Poly(sp.quo(D, sp.gcd(D, D.diff(X))), X)
disc = [complex(r) for r in sp.Poly(Dsq, X).nroots(n=30)]
print("# deg_y", d, "distinct disc roots", len(disc))
def yroots(xv):
    c = np.array([complex(f(xv)) if callable(f) else complex(f) for f in coef]); return np.roots(c)
def track(path):  # path: list of complex x; returns list of crossing events (k, above)
    ev = []; xs = path[0]; ys = yroots(xs); ys = ys[np.argsort((ROT*ys).real)]
    for xe in path[1:]:
        s, h = 0.0, 1.0
        while s < 1.0 - 1e-15:
            h = min(h, 1.0 - s); xn = xs + (xe - xs)*(s + h) / 1.0 if False else None
            xa = path_pt(xs, xe, s + h)
            yn = yroots(xa)
            sep = min(abs(ys[i]-ys[j]) for i in range(d) for j in range(i+1, d))
            # nearest matching
            m = [int(np.argmin(abs(yn - v))) for v in ys]
            if len(set(m)) < d or max(abs(yn[m[i]] - ys[i]) for i in range(d)) > 0.2*sep:
                h /= 2; assert h > 1e-12, "step underflow"; continue
            yn = yn[m]
            # order changes: detect adjacent swaps
            o0 = np.argsort((ROT*ys).real); o1 = np.argsort((ROT*yn).real)
            if not np.array_equal(o0, o1):
                pos0 = {int(o0[i]): i for i in range(d)}; pos1 = {int(o1[i]): i for i in range(d)}
                moved = [i for i in range(d) if pos0[i] != pos1[i]]
                if len(moved) != 2 or abs(pos0[moved[0]] - pos0[moved[1]]) != 1:
                    h /= 2; assert h > 1e-12, "step underflow (multi-swap)"; continue
                a, c = moved if pos0[moved[0]] < pos0[moved[1]] else moved[::-1]  # a was left
                above = (ROT*(ys[a] + yn[a])).imag > (ROT*(ys[c] + yn[c])).imag
                ev.append((pos0[a], bool(above)))
            ys = yn; s += h; h = min(2*h, 1.0)
        xs = xe
    return ev
def path_pt(xs, xe, s): return xs + (xe - xs)*s
roots = disc; spread = max(abs(r - roots[0]) for r in roots) + 1
rho = 0.3*min([abs(r1 - r2) for i, r1 in enumerate(roots) for r2 in roots[i+1:]] + [1.0])
xb = complex(np.mean([r.real for r in roots]), min(r.imag for r in roots) - 2*spread) + 0.137
def hurwitz(A, k, above):  # A: list of words (lists of +-gen), punctures k,k+1 swap
    inv = lambda w: [-g for g in reversed(w)]
    Ak, Ak1 = A[k], A[k+1]
    if above:   # left one passes above: new left = old right, new right = A_{k+1} A_k A_{k+1}^-1
        A[k], A[k+1] = Ak1, Ak1 + Ak + inv(Ak1)
    else:       # left passes below: new right = old left, new left = A_k^-1 A_{k+1} A_k
        A[k], A[k+1] = inv(Ak) + Ak1 + Ak, Ak
rels = []
for r in sorted(roots, key=lambda z: np.angle(z - xb)):
    rj = 0.3*min([abs(r - q) for q in roots if q != r] + [1.0])
    u = (xb - r)/abs(xb - r); p0 = r + rj*u
    circ = [r + rj*u*np.exp(2j*np.pi*k/64) for k in range(65)]
    ev = track([xb, p0] + circ + [xb])
    A = [[i+1] for i in range(d)]
    for k, ab in ev: hurwitz(A, k, ab)
    for i in range(d): rels.append((A[i], i+1))
w = lambda word: "*".join(("f.%d" % g) if g > 0 else ("f.%d^-1" % -g) for g in word) or "One(f)"
print("f := FreeGroup(%d);;" % d)
print("rels := [" + ",\n ".join("%s*f.%d^-1" % (w(a), i) for a, i in rels) + "];;")
print("G := f/rels;; P := PresentationFpGroup(G);; TzGoGo(P);; H := FpGroupPresentation(P);;")
print('Print("abinv ", AbelianInvariants(G), " ngens ", Length(GeneratorsOfGroup(H)), " rels ", RelatorsOfFpGroup(H), "\\n");')
print('Print("LIprofile ", List([1..5], n -> Length(LowIndexSubgroupsFpGroup(G, n))), "\\n");')
