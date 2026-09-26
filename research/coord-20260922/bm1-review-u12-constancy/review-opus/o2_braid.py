# Fresh reviewer oracle 2: own braid monodromy (numpy root tracking, own crossing->Artin word,
# own Artin action on F_d) -> GAP presentation file. No Sage, no sirocco.
# usage: python3 o2_braid.py NAME 'sympy expr in x,y'   (F monic in y)
import sys, numpy as np, sympy as sp
name, expr = sys.argv[1], sys.argv[2]
x, y = sp.symbols('x y')
F = sp.Poly(sp.sympify(expr), y)
d = F.degree(); assert F.LC() == 1
coef = [sp.lambdify(x, c, 'numpy') for c in F.all_coeffs()]
def yroots(xv): return np.roots([complex(c(xv)) if callable(c) else complex(c) for c in coef])
Dx = sp.Poly(sp.discriminant(F.as_expr(), y), x)
rad = sp.Poly(sp.quo(Dx.as_expr(), sp.gcd(Dx.as_expr(), Dx.diff(x).as_expr())), x)
crit = np.roots([complex(c) for c in rad.all_coeffs()])
n = len(crit); print(name, "deg_y", d, "deg_x D", Dx.degree(), "distinct crit", n)
dmin = min(abs(a-b) for i, a in enumerate(crit) for b in crit[i+1:]) if n > 1 else 1.0
r = 0.2*dmin
span = max(abs(crit - crit.mean())) + 1
def ray_ok(xb):
    for j, cj in enumerate(crit):
        for kk, ck in enumerate(crit):
            if kk == j: continue
            v = cj - xb; u = np.real((ck-xb)*np.conj(v))/abs(v)**2
            u = min(max(u, 0), 1)
            if abs(xb + u*v - ck) < 1.3*r: return False
    return True
rng = np.random.default_rng(7)
for _ in range(2000):
    xb = crit.mean() + span*(1.5+4*rng.random())*np.exp(2j*np.pi*rng.random())
    if ray_ok(xb): break
else: sys.exit("no good base point")
def loop(cj):
    v = (xb - cj)/abs(xb - cj); e = cj + r*v
    seg = [xb + (e-xb)*u for u in np.linspace(0, 1, 400)]
    th0 = np.angle(v); circ = [cj + r*np.exp(1j*(th0 + 2*np.pi*u)) for u in np.linspace(0, 1, 400)]
    return seg + circ + seg[::-1]
def track(path):
    cur = yroots(path[0]); order0 = np.argsort(cur.real); cur = cur[order0]
    word = []; pts = [cur.copy()]
    for a, b in zip(path[:-1], path[1:]):
        todo = [(a, b)]
        while todo:
            a0, b0 = todo.pop(0)
            new = yroots(b0)
            sep = min(abs(u-v) for i, u in enumerate(cur) for v in cur[i+1:])
            perm = []; used = set()
            for u in cur:
                j = min((j for j in range(d) if j not in used), key=lambda j: abs(new[j]-u)); used.add(j); perm.append(j)
            nxt = new[perm]
            ok = max(abs(nxt-cur)) < 0.2*sep
            o1 = list(np.argsort(cur.real)); o2 = list(np.argsort(nxt.real))
            nsw = sum(1 for i in range(d) if o1[i] != o2[i])
            if not ok or nsw > 2:
                mid = (a0+b0)/2; todo[:0] = [(a0, mid), (mid, b0)]; continue
            if nsw == 2:
                i = [i for i in range(d) if o1[i] != o2[i]][0]
                A, B = o1[i], o1[i+1]            # A left of B before the step
                assert o2[i] == B and o2[i+1] == A
                word.append((i+1) * (1 if (cur[A].imag+nxt[A].imag) < (cur[B].imag+nxt[B].imag) else -1))
            cur = nxt
    # the loop returns each root set to the base fibre; check closure
    assert max(min(abs(u - v) for v in pts[0]) for u in cur) < 1e-6
    return word
def act(g, w):     # Artin action of sigma_{|w|}^{sign}, on words (lists of +-gen)
    i = abs(w); out = []
    for a in g:
        b, sgn = abs(a), (1 if a > 0 else -1)
        if w > 0: img = {i: [i, i+1, -i], i+1: [i]}.get(b, [b])
        else:     img = {i: [i+1], i+1: [-(i+1), i, i+1]}.get(b, [b])
        if sgn < 0: img = [-z for z in img[::-1]]
        out += img
    red = []
    for z in out:
        if red and red[-1] == -z: red.pop()
        else: red.append(z)
    return red
rels = []; lens = []
for cj in crit:
    w = track(loop(cj)); lens.append((len(w), sum(1 if z > 0 else -1 for z in w)))
    for gi in range(1, d+1):
        g = [gi]
        for z in w: g = act(g, z)
        rels.append(g + [-gi])
print("braid lengths, exponent sums:", lens)
def gw(r): return "*".join(("f.%d" % z) if z > 0 else ("f.%d^-1" % -z) for z in r) or "One(f)"
with open(name + ".g", "w") as fh:
    fh.write("f:=FreeGroup(%d);; rels:=[%s];;\n" % (d, ",".join(gw(r) for r in rels if r)))
    fh.write("G:=f/rels;; P:=PresentationFpGroup(G,0);; TzGoGo(P);; H:=FpGroupPresentation(P);;\n")
    fh.write('Print("%s gens ", Length(GeneratorsOfGroup(H)), " rels ", RelatorsOfFpGroup(H), " abinv ", AbelianInvariants(G), "\\n");\n' % name)
    fh.write('if Length(GeneratorsOfGroup(H))=2 then Print("  B3 test (xyx=yxy after TzGoGo): ", RelatorsOfFpGroup(H), "\\n"); fi;\nQUIT;\n')
