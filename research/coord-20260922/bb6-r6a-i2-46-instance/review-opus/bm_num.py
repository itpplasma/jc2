# Reviewer oracle: own numerical braid monodromy (numpy root tracking, no sirocco/Sage),
# own Artin substitution in 4 conventions (twist sign x composition order), GAP Tietze via plain gap.
# usage: python3 bm_num.py NAME "p(t)" "q(t)"   (x-projection of the image curve of t->(p,q))
import os, sys, itertools, cmath, random, subprocess
import numpy as np, sympy as sp
random.seed(1)
t,x,y = sp.symbols('t x y')
name, P, Q = sys.argv[1], sp.sympify(sys.argv[2]), sp.sympify(sys.argv[3])
F = sp.Poly(sp.resultant(P-x, Q-y, t), y)
d = F.degree(); assert F.LC() in (1,-1) or sp.Poly(F.LC(),x).degree()==0, "not monic in y"
coef = [np.array([complex(c) for c in sp.Poly(cf, x).all_coeffs()]) for cf in F.all_coeffs()]
D = sp.discriminant(F.as_expr(), y)
fl = sp.factor_list(sp.Poly(D, x))[1]
roots = []
for f,e in fl:
    roots += [complex(r) for r in sp.Poly(f, x).nroots(n=30)]
print(name, "d=",d, "disc factors (deg,mult):", sorted((sp.Poly(f,x).degree(),e) for f,e in fl), "roots", len(roots))
rot = cmath.exp(0.1234j)
def fib(xv):
    c = [np.polyval(a, xv) for a in coef]
    return np.roots(c) * rot
def match(old, new):
    best = min(itertools.permutations(range(d)), key=lambda pm: sum(abs(old[i]-new[pm[i]]) for i in range(d)))
    return np.array([new[best[i]] for i in range(d)])
def sep(z): return min(abs(z[i]-z[j]) for i in range(d) for j in range(i+1,d))
def order(z): return list(np.argsort(z.real))
def track(path, z0):
    """path: function u in [0,1] -> x. returns braid word (signed 1-based positions) and final strands."""
    u, h, z, word = 0.0, 1e-3, z0, []
    while u < 1.0:
        h = min(h, 1.0-u)
        while True:
            zn = match(z, fib(path(u+h)))
            ok = max(abs(zn-z)) < 0.2*sep(z)
            o0, o1 = order(z), order(zn)
            pos0 = {s:i for i,s in enumerate(o0)}; pos1 = {s:i for i,s in enumerate(o1)}
            moved = [s for s in range(d) if pos0[s] != pos1[s]]
            if ok and (len(moved)==0 or (len(moved)==2 and abs(pos0[moved[0]]-pos0[moved[1]])==1)): break
            h /= 2; assert h > 1e-14, "step underflow"
        if moved:
            a, b = sorted(moved, key=lambda s: pos0[s]); i = pos0[a]      # a left of b before
            zm = (z+zn)/2
            word.append((i+1) if zm[a].imag < zm[b].imag else -(i+1))
        z, u = zn, u+h; h *= 1.5
    return word, z
xs = [r for r in roots]; cen = sum(xs)/len(xs); spread = max(abs(r-cen) for r in xs)+1
def plan(xb):
    out = []
    for r in roots:
        others = [o for o in roots if o != r]
        rho = 0.2*min(abs(r-o) for o in others) if others else 0.5
        u = (r-xb)/abs(r-xb); a = r - rho*u
        for o in others:   # straight segment xb->a must keep distance from every other root
            v = (o-xb); proj = max(0,min(abs(a-xb),(v*u.conjugate()).real))
            rho_o = 0.2*min(abs(o-oo) for oo in roots if oo != o)
            if abs(o-(xb+proj*u)) < 1.5*rho_o: return None
        out.append((r, rho, u, a))
    return out
for attempt in range(2000):
    xb = cen + random.uniform(1.2,4)*spread*cmath.exp(1j*random.uniform(0, 2*cmath.pi))
    pl = plan(xb)
    if pl: break
assert pl, "no admissible base point"
print(" base point", xb, "attempt", attempt)
z0 = fib(xb); z0 = z0[np.argsort(z0.real)]
braids = []
for j,(r,rho,u,a) in enumerate(pl):
    seg = lambda s, a=a: xb + s*(a-xb)
    circ = lambda s, r=r, rho=rho, u=u: r - rho*u*cmath.exp(2j*cmath.pi*s)
    back = lambda s, a=a: a + s*(xb-a)
    w = []; z = z0
    for pth in (seg, circ, back):
        ww, z = track(pth, z); w += ww
    perm_ok = max(min(abs(zz-z0[i]) for zz in z) for i in range(d)) < 1e-6
    braids.append(w); print(" braid", j, "len", len(w), "expsum", sum(1 if a>0 else -1 for a in w), "closed", perm_ok)
print(" expsums sorted:", sorted(sum(1 if a>0 else -1 for a in w) for w in braids))
def phi(a, img):   # substitute through sigma_|a|^sign(a): returns new image list of the generator words
    i = abs(a)-1
    if a > 0: rule = {i: [i+1, i+2, -(i+1)], i+1: [i+1]}
    else:     rule = {i: [i+2], i+1: [-(i+2), i+1, i+2]}
    return rule
def red(w):
    o=[]
    for c in w:
        if o and o[-1]==-c: o.pop()
        else: o.append(c)
    return o
def subst(word, rule):  # apply endomorphism given on generators (1-based letters) to a word
    out=[]
    for c in word:
        g = abs(c)-1
        img = rule.get(g, [g+1])
        out += img if c>0 else [-l for l in reversed(img)]
    return red(out)
def auto(w, sgn, rev):
    imgs = [[g+1] for g in range(d)]
    seq = w if rev else list(reversed(w))
    for a in seq:   # psi := phi_a o psi
        rule = phi(sgn*a, None); imgs = [subst(im, rule) for im in imgs]
    return imgs
def gapword(w): return "*".join(("F.%d" % c) if c>0 else ("F.%d^-1" % -c) for c in w) or "One(F)"
res = {}
for sgn,rev in itertools.product((1,-1),(False,True)):
    rels = []
    for w in braids:
        im = auto(w, sgn, rev)
        rels += [red(im[g] + [-(g+1)]) for g in range(d)]
    rels = [r for r in rels if r]
    g = f"F:=FreeGroup({d});; G:=F/[{','.join(gapword(r) for r in rels)}];; H:=SimplifiedFpGroup(G);;\n"
    g += "Print(Length(GeneratorsOfGroup(H)),\" \",Length(RelatorsOfFpGroup(H)),\" \",AbelianInvariants(G),\" \",Length(GQuotients(G,SymmetricGroup(3))),\" \",Length(GQuotients(G,SymmetricGroup(4))),\"\\n\");\nQUIT;\n"
    open(os.path.join(os.environ.get("SCR","."), "_g_%s.g" % name.replace("/","o")),"w").write(g)
    out = subprocess.run(["gap","-q","-b",os.path.join(os.environ.get("SCR","."), "_g_%s.g" % name.replace("/","o"))],capture_output=True,text=True,timeout=100).stdout.strip().split("\n")[-1]
    print(f" conv sign={sgn:+d} order={'rev' if rev else 'fwd'}: gens rels abinv #S3quot #S4quot = {out}")
