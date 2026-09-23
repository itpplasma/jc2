# Independent oracle: own numeric braid monodromy (numpy root tracking) + Zariski-van Kampen
# for C^2 \ {f0*f1=0}; no Sage/sirocco.  Output: GAP presentation file + meridian labels.
import sys, numpy as np, sympy as sp
x, y, t = sp.symbols('x y t')
choice = int(sys.argv[1])
a1, p, q, b1 = {1: (1, -5, 4, 1), 2: (2, -13, 36, -1)}[choice]
f0 = y**2 - x**3
g = (x - a1)**2 + p*(x - a1) + q
f1 = sp.expand((y - b1)**2 - (x - a1)*g**2)
# check implicitization against the parametrization (independent of Sage resultant)
assert sp.expand(f1.subs({x: t**2 + a1, y: t**5 + p*t**3 + q*t + b1})) == 0
assert sp.Poly(f1, y).degree() == 2 and sp.Poly(f1, y).LC() == 1  # monic in y: proper projection
W = sp.expand(f0*f1)
import os
if os.environ.get('WTEST'): W = sp.expand(sp.sympify(os.environ['WTEST']))
PW = sp.Poly(W, y); coeffs = [sp.lambdify(x, c, 'numpy') for c in PW.all_coeffs()]
disc = sp.Poly(sp.discriminant(W, y), x)
sqf = sp.Poly(sp.sqf_part(disc.as_expr()), x)
D = np.array([complex(r) for r in sp.Poly(sqf, x).nroots(n=30, maxsteps=200)])
print("discriminant points:", len(D))
def roots(xv):
    return np.roots([complex(c(xv)) if callable(c) else complex(c) for c in coeffs])
def comp(yv, xv):  # which component a fiber point lies on
    return 0 if abs(yv**2 - xv**3) < abs((yv - b1)**2 - (xv - a1)*complex(g.subs(x, xv))**2) else 1

def match(cur, new):
    perm = []; used = set()
    for c in cur:
        j = min((k for k in range(len(new)) if k not in used), key=lambda k: abs(new[k] - c))
        used.add(j); perm.append(new[j])
    return np.array(perm)
def sep(r): return min(abs(r[i] - r[j]) for i in range(len(r)) for j in range(i))
def crossings(cur, new, word):
    pos = list(np.argsort(cur.real)); mid = (cur + new)/2; changed = True
    while changed:
        changed = False
        for i in range(len(pos) - 1):
            a, b = pos[i], pos[i + 1]
            if new[a].real > new[b].real:
                word.append((i + 1) if mid[b].imag > mid[a].imag else -(i + 1))
                pos[i], pos[i + 1] = b, a; changed = True
def track(zfun):  # zfun: s in [0,1] -> x; adaptive steps, returns braid word
    s = 0.0; cur = roots(zfun(0.0)); word = []; h = 1e-3
    while s < 1.0:
        h = min(h, 1.0 - s)
        new = match(cur, roots(zfun(s + h)))
        if np.max(np.abs(new - cur)) > 0.2*sep(cur):
            h /= 2; assert h > 1e-12, "step underflow"; continue
        crossings(cur, new, word); cur = new; s += h; h *= 1.5
    return word
rads = [0.4*min([abs(D[i] - D[j]) for j in range(len(D)) if j != i] + [1.0]) for i in range(len(D))]
def ok(xb):
    for i, d in enumerate(D):
        for j, (e, re_) in enumerate(zip(D, rads)):
            if j == i: continue
            s = np.clip(((e - xb)*np.conj(d - xb)).real/abs(d - xb)**2, 0, 1)
            if abs(xb + s*(d - xb) - e) <= 0.25*re_: return False
    return True
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
for _ in range(20000):
    xb = complex(D.real.mean() + rng.uniform(-8, 8), D.imag.min() - rng.uniform(1, 12))
    if ok(xb): break
else: raise SystemExit("no base point")
print("base point", xb)
braids = []
for d, r in zip(D, rads):
    u = (d - xb)/abs(d - xb); start = d - r*u
    w1 = track(lambda s_: xb + (start - xb)*s_)
    w2 = track(lambda s_: d - r*u*np.exp(2j*np.pi*s_))
    braids.append((w1, w2))
r0 = roots(xb); lab = [comp(v, xb) for v in r0[np.argsort(r0.real)]]
print("fiber labels left->right (0=Gamma0,1=Gamma1):", lab)
# free-group action: words as lists of signed ints (generator k = +-(k)), right action by sigma_i
def red(w):
    out = []
    for z in w:
        if out and out[-1] == -z: out.pop()
        else: out.append(z)
    return out
def inv(w): return [-z for z in reversed(w)]
def act(gens, s):  # gens: images of g1..gn as words; apply sigma_s (s>0) or inverse
    i = abs(s) - 1; G = gens[:]
    a, b = gens[i], gens[i + 1]
    if s > 0: G[i], G[i + 1] = red(a + b + inv(a)), a
    else:     G[i], G[i + 1] = b, red(inv(b) + a + b)
    return G
n = sp.Poly(W, y).degree(); rels = []
for (w1, w2) in braids:
    full = w1 + w2 + [-z for z in reversed(w1)]
    G = [[k + 1] for k in range(n)]
    for s in full: G = act(G, s)
    for k in range(n): rels.append(red(G[k] + [-(k + 1)]))
def gw(w): return "*".join(("f.%d" % z) if z > 0 else ("f.%d^-1" % -z) for z in w) or "One(f)"
with open(sys.argv[2], "w") as fh:
    fh.write("f:=FreeGroup(%d);;\nrels:=[%s];;\nG:=f/rels;;\nlab:=%s;;\n" % (n, ",".join(gw(r) for r in rels if r), lab))
print("wrote", sys.argv[2], "relations", sum(1 for r in rels if r))
