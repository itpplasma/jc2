# Independent ZvK oracle (numpy braid tracking + own Artin action, no Sage/sirocco) for
# W = {y^2=x^3} u {(y-1)^2=x^3} (stratum V) or {y^2=x^3} u {y^2=x^3-3x-2} (stratum L), projection to x.
# Writes a GAP file with the presentation <x1..x4 | x_j = beta_k(x_j)> and the meridian lists.
import numpy as np, sys
case = sys.argv[1]
if case == "V":
    polys = lambda x: [np.array([1, 0, -x**3]), np.array([1, -2, 1 - x**3])]
    disc = [0j] + [0.25**(1/3)*np.exp(2j*np.pi*k/3) for k in range(3)]
else:  # L: y^2 = x^3 - 3x - 2 ; C n D : 3x+2=0 ; D singular: x=-1 (node), C cusp x=0; D branch pts x=2,-1
    polys = lambda x: [np.array([1, 0, -x**3]), np.array([1, 0, -(x**3 - 3*x - 2)])]
    disc = [0j, -2/3+0j, 2+0j, -1+0j]
ROT = np.exp(-0.3j)   # order strands along a generic direction (rotated real part)
def roots(x):
    # both factors are monic quadratics y^2 + b y + c: closed-form roots
    rs = []; lab = []
    for j, p in enumerate(polys(x)):
        b, c = p[1], p[2]; sq = np.sqrt(complex(b*b - 4*c))
        rs += [(-b + sq)/2, (-b - sq)/2]; lab += [j, j]
    return np.array(rs)*ROT, lab
xb = complex(0.37, -1.13)
def track(path):
    cur, lab0 = roots(path[0]); word = []
    for x in path[1:]:
        new, _ = roots(x)
        perm = [int(np.argmin(abs(new - c))) for c in cur]
        if len(set(perm)) < len(cur): raise RuntimeError("ambiguous")
        nxt = new[perm]
        o0 = list(np.argsort(cur.real)); o1 = list(np.argsort(nxt.real))
        if o0 != o1:
            # bubble o0 into o1 by adjacent swaps (assume one swap per small step)
            pos1 = {k: i for i, k in enumerate(o1)}
            o = o0[:]; ch = True; nsw = 0; posl = []
            while ch:
                ch = False
                for i in range(len(o)-1):
                    p, q = o[i], o[i+1]
                    if pos1[p] > pos1[q]:
                        sgn = 1 if (cur[p].imag + nxt[p].imag) > (cur[q].imag + nxt[q].imag) else -1
                        word.append((i+1)*sgn); o[i], o[i+1] = q, p; ch = True; nsw += 1; posl.append(i)
            # simultaneous swaps are allowed only on disjoint adjacent pairs (commuting generators)
            if nsw > 1 and (len(set(posl)) < nsw or min(abs(a-b) for a in posl for b in posl if a != b) < 2):
                raise RuntimeError("overlapping swaps; refine")
        cur = nxt
    return word, cur
rs0, lab0 = roots(xb)
order = list(np.argsort(rs0.real)); labs = [lab0[k] for k in order]
print("base fibre labels (0=C,1=D) in real order:", labs)
rad = 0.05
rels = []
for d in disc:
    v = d - xb; e = d - rad*v/abs(v)
    n = 30000
    path = [xb + (e - xb)*t for t in np.linspace(0, 1, n)]
    path += [d - rad*v/abs(v)*np.exp(2j*np.pi*t) for t in np.linspace(0, 1, 8000)]
    path += [e + (xb - e)*t for t in np.linspace(0, 1, n)]
    w, fin = track(path)
    red = []
    for g in w:
        if red and red[-1] == -g: red.pop()
        else: red.append(g)
    closed = max(min(abs(fin - c)) for c in rs0) < 1e-6
    print("loop around", np.round(d, 4), "closed", closed, "braid", red)
    rels.append(red)
# Artin right action, base point y = -i*infinity: sigma_i: x_i -> x_i x_{i+1} x_i^-1, x_{i+1} -> x_i
def act(word, gens):
    g = [list(t) for t in gens]
    def inv(u): return [-a for a in reversed(u)]
    def red(u):
        out = []
        for a in u:
            if out and out[-1] == -a: out.pop()
            else: out.append(a)
        return out
    for s in word:
        i = abs(s) - 1
        a, b = g[i], g[i+1]
        if s > 0: g[i], g[i+1] = red(a + b + inv(a)), a
        else:     g[i], g[i+1] = b, red(inv(b) + a + b)
    return g
def gw(u): return "*".join(("x%d" % abs(a)) + ("^-1" if a < 0 else "") for a in u) or "One(F)"
rl = []
for br in rels:
    img = act(br, [[k+1] for k in range(4)])
    for j in range(4):
        rl.append(gw(img[j]) + "*x%d^-1" % (j+1))
with open("indep_%s.g" % case, "w") as f:
    f.write('F:=FreeGroup("x1","x2","x3","x4");; x1:=F.1;; x2:=F.2;; x3:=F.3;; x4:=F.4;;\n')
    f.write("G:=F/[%s];;\n" % ",".join(rl))
    f.write("mC:=[%s];; mD:=[%s];;\n" % (",".join("x%d" % (k+1) for k in range(4) if labs[k] == 0),
                                         ",".join("x%d" % (k+1) for k in range(4) if labs[k] == 1)))
print("wrote indep_%s.g" % case)
