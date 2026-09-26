# Reviewer oracle 2: own braid monodromy (numpy path tracking, no Sage/sirocco), then
# Zariski-van Kampen relators x_j = beta(x_j) written as a GAP program.
# Usage: python3 bm_own.py CURVE SWAP   CURVE in {main, control, cusp, parab}; SWAP 0 (x-proj) or 1
import sys, itertools, random
import numpy as np
from sympy import symbols, Rational, resultant, Poly, sqf_part, nroots, discriminant, factor_list
t, T, x, y = symbols('t T x y')
curves = {'main': (t**4+4*t, t**10+10*t**7-Rational(10,3)*t**6+30*t**4-20*t**3+20*t**2+20*t),
          'control': (t**2, t**4+t**3), 'cusp': (t**2, t**3), 'parab': (t, t**2)}
name, swap = sys.argv[1], int(sys.argv[2])
p, q = curves[name]
F = resultant(p.subs(t, T) - x, q.subs(t, T) - y, T)
if swap: F = F.subs({x: y, y: x}, simultaneous=True)
Fy = Poly(F, y); n = Fy.degree(); lc = Fy.LC()
assert Poly(lc, x).degree() <= 0, "not monic in fibre variable"
coef = [Poly(c/lc, x) for c in Fy.all_coeffs()]            # highest y-power first
cnum = [np.array([complex(a) for a in c.all_coeffs()]) for c in coef]
def fib(xv): return np.roots([np.polyval(c, xv) for c in cnum])
D = sqf_part(Poly(discriminant(Fy.as_expr(), y), x))
disc = [complex(r) for r in nroots(D.as_expr(), n=30, maxsteps=200)]
print(name, "swap", swap, "strands", n, "distinct disc points", len(disc), " disc sqf deg", D.degree())
print("disc", [complex(round(d.real,4),round(d.imag,4)) for d in disc]); dmin = min([abs(a-b) for a, b in itertools.combinations(disc, 2)] + [1.0])
random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 7)
R0 = max(abs(d) for d in disc) + 2.0; print("dmin", dmin)
rad = 0.3*dmin
def seg_dist(a, b, c):
    ab = b-a; s = max(0, min(1, ((c-a)*ab.conjugate()).real/abs(ab)**2)); return abs(a+s*ab-c)
def good(b0):
    for k, d in enumerate(disc):
        e = d + rad*(b0-d)/abs(b0-d)
        for j, d2 in enumerate(disc):
            if j != k and seg_dist(b0, e, d2) <= 1.5*rad: return False
    return True
for trial in range(1000):
    b0 = complex(random.uniform(-R0, R0), random.uniform(-R0, R0))
    if min(abs(b0-d) for d in disc) < 3*rad: continue
    if good(b0): break
else: raise SystemExit("no base point")
print("base point", b0, "rad", rad)
def track(path):
    """path: callable s in [0,1] -> x. returns braid word (list of +-i) and final roots"""
    s, h = 0.0, 1e-3; r = fib(path(0.0)); r = r[np.lexsort((r.imag, r.real))]; start = r.copy(); word = []
    while s < 1.0:
        h = min(h, 1.0 - s)
        rn = fib(path(s+h))
        # match by assignment
        best = None
        cost = np.abs(r[:, None] - rn[None, :])
        perm = [int(np.argmin(cost[i])) for i in range(n)]
        sep = min(abs(a-b) for a, b in itertools.combinations(r, 2))
        if len(set(perm)) < n or cost[range(n), perm].max() > 0.2*sep:
            h /= 2; assert h > 1e-12, "step underflow"; continue
        rn = rn[perm]
        # crossing events of real parts under linear interpolation
        ev = []
        for i, j in itertools.combinations(range(n), 2):
            d0, d1 = r[i].real-r[j].real, rn[i].real-rn[j].real
            if d0*d1 < 0: ev.append((d0/(d0-d1), i, j))
        ev.sort(); ok = True
        order = sorted(range(n), key=lambda k: r[k].real); wtmp = []
        for tau, i, j in ev:
            pi, pj = order.index(i), order.index(j)
            if abs(pi-pj) != 1: ok = False; break
            lft, rgt = (i, j) if pi < pj else (j, i)
            zl = r[lft] + tau*(rn[lft]-r[lft]); zr = r[rgt] + tau*(rn[rgt]-r[rgt])
            wtmp.append((min(pi, pj)+1) * (1 if zl.imag > zr.imag else -1))
            order[pi], order[pj] = order[pj], order[pi]
        if not ok or (len(ev) > 1 and h > 1e-9 and len(set(e[0] for e in ev)) < len(ev)):
            h /= 2; continue
        word += wtmp; r = rn; s += h; h = min(h*1.5, 2e-3)
    return word, start, r
words = []
for k, d in enumerate(disc):
    e = d + rad*(b0-d)/abs(b0-d); th0 = np.angle(e-d)
    w1, st, en = track(lambda s: b0 + s*(e-b0))
    w2, _, _ = track(lambda s: d + rad*np.exp(1j*(th0 + 2*np.pi*s)))
    w = w1 + w2 + [-a for a in reversed(w1)]
    words.append(w)
    print("loop", k, "d=%.4f%+.4fi" % (d.real, d.imag), "circle word", w2, "expsum", sum(np.sign(w2)))
print("total expsum", sum(int(sum(np.sign(w))) for w in words))
# Artin right action and GAP program
def red(w):
    o = []
    for a in w:
        if o and o[-1] == -a: o.pop()
        else: o.append(a)
    return o
def inv(w): return [-a for a in reversed(w)]
def act(im, s):
    i = abs(s)-1; new = list(im)
    if s > 0: new[i] = red(im[i]+im[i+1]+inv(im[i])); new[i+1] = im[i]
    else: new[i] = im[i+1]; new[i+1] = red(inv(im[i+1])+im[i]+im[i+1])
    return new
rels = []
for w in words:
    im = [[k+1] for k in range(n)]
    for s_ in w: im = act(im, s_)
    for k in range(n):
        r_ = red(im[k] + [-(k+1)])
        if r_: rels.append(r_)
def gw(w): return "*".join(("f.%d" % a) if a > 0 else ("f.%d^-1" % -a) for a in w)
out = "f := FreeGroup(%d);;\nG := f / [%s];;\nH := SimplifiedFpGroup(G);;\n" % (n, ",\n".join(gw(r_) for r_ in rels))
out += 'Print("gens ", Length(GeneratorsOfGroup(H)), " rels ", RelatorsOfFpGroup(H), " ab ", AbelianInvariants(G), "\\n");\nQUIT;\n'
open("gap_%s_%d.g" % (name, swap), "w").write(out)
print("relators", len(rels), "-> gap_%s_%d.g" % (name, swap))
