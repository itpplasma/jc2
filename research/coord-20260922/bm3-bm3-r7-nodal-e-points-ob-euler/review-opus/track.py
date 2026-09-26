# Reviewer's own braid-monodromy oracle (float; numpy roots; nearest-neighbour tracking; own Hurwitz rules).
# No Sage, no sirocco, no conjugate_positive_form.  Local meridians = standard fibre loops of the clustered
# strands at a fibre at distance r from the critical value, transported back to the base fibre.
# usage: python3 track.py N1|N2 [xb_re xb_im] [shear]  -> writes own_<tag>.g (F, rels, curve, loc)
import sys, cmath
import numpy as np
pt = sys.argv[1]
xb = complex(float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else complex(-0.37, -0.83)
sh = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
if pt == "N1": b, e0 = -8/9, 4j/27; P0 = (-1.0, 0.0)
else:          b, e0 = -8/3, 4*3**0.5/9; P0 = (1/3, 4*3**0.5/9)
c1 = 1 + 1.5*b
ROT = cmath.exp(0.61j)
P = np.polynomial.polynomial
def roots(X):   # curves in (X,y), x = X - sh*y
    xx = np.array([X, -sh], dtype=complex)
    f1 = P.polysub([0, 0, 1], P.polymul(xx, P.polypow(P.polyadd(xx, [1]), 2)))
    f2 = P.polysub(P.polypow(np.array([-e0, 1], dtype=complex), 2),
                   P.polymul(P.polyadd(xx, [-b]), P.polypow(P.polyadd(xx, [-b + c1]), 2)))
    f1 = np.trim_zeros(f1, 'b'); f2 = np.trim_zeros(f2, 'b')
    return [(r, 0) for r in P.polyroots(f1)] + [(r, 1) for r in P.polyroots(f2)]
# critical values: roots of disc of f1*f2 in y (numeric; exact ones confirmed in geom.py for sh=0)
def crit():
    import sympy as S
    X, Y = S.symbols('X Y'); xs = X - S.nsimplify(sh)*Y
    bb = S.nsimplify(b); ee = S.I*S.Rational(4, 27) if pt == "N1" else 4*S.sqrt(3)/9
    F1 = Y**2 - xs*(xs+1)**2; F2 = (Y-ee)**2 - (xs-bb)*(xs-bb+1+S.Rational(3, 2)*bb)**2
    d = S.discriminant(S.expand(F1*F2), Y)
    fac = S.factor_list(d, extension=[S.I, S.sqrt(3)])[1]
    out = []
    for g, m in fac:
        for r in S.Poly(g, X).nroots(n=30): out.append(complex(r))
    return sorted(set([complex(round(z.real, 12), round(z.imag, 12)) for z in out]), key=lambda z: (z.real, z.imag))
def match(prev, new):
    # nearest-neighbour assignment of new roots to previous labelled strands (same curve label)
    out = [None]*len(prev); used = set()
    for i, (p, lab) in enumerate(prev):
        best = min((j for j in range(len(new)) if j not in used and new[j][1] == lab), key=lambda j: abs(new[j][0]-p))
        used.add(best); out[i] = new[best]
    return out
def sep(rs): return min(abs(rs[i][0]-rs[j][0]) for i in range(len(rs)) for j in range(i+1, len(rs)))
def order(rs): return sorted(range(len(rs)), key=lambda i: (rs[i][0]*ROT).real)
def red(w):
    out = []
    for g in w:
        if out and out[-1] == -g: out.pop()
        else: out.append(g)
    return out
def inv(w): return [-g for g in reversed(w)]
def subst(w, img):   # img: dict gen -> word
    out = []
    for g in w: out += img[g] if g > 0 else inv(img[-g])
    return red(out)
def transport(path, rs, words):
    """rs: labelled roots at path[0] (strand list); words: dict name->word in the CURRENT position basis
    (generator k = standard loop at position k, 1-based). Returns roots at end and words in end basis."""
    n = len(rs)
    for a, bnd in zip(path[:-1], path[1:]):
        s = 0.0; h = 1.0/64
        while s < 1.0 - 1e-15:
            h = min(h*2, 1.0 - s)
            while True:
                X = a + (bnd - a)*(s + h); new = match(rs, roots(X))
                o1, o2 = order(rs), order(new)
                sw = [k for k in range(n) if o2[k] != o1[k]]
                good = max(abs(new[i][0]-rs[i][0]) for i in range(n)) < 0.2*sep(rs)
                good = good and (sw == [] or (len(sw) == 2 and sw[1] == sw[0]+1))
                if good: break
                h /= 2
                if h < 1e-14: raise RuntimeError("step underflow")
            if sw:
                k = sw[0]; A, B = o1[k], o1[k+1]
                ymA = ((rs[A][0]+new[A][0])/2*ROT).imag; ymB = ((rs[B][0]+new[B][0])/2*ROT).imag
                K = k+1   # 1-based generator index
                if ymA > ymB: img = {K: [K, K+1, -K], K+1: [K]}
                else:         img = {K: [K+1], K+1: [-(K+1), K, K+1]}
                for g in range(1, n+1): img.setdefault(g, [g])
                words = {nm: subst(w, img) for nm, w in words.items()}
            rs = new; s += h
    return rs, words
cr = crit(); print("critical values:", [complex(round(z.real, 6), round(z.imag, 6)) for z in cr])
r = 0.3*min(abs(p-q) for p in cr for q in cr if p != q); r = min(r, 1e-4)
r0 = roots(xb); r0 = [r0[i] for i in order(r0)]; n = len(r0)
curve = [lab for _, lab in r0]
base = {k: [k] for k in range(1, n+1)}
rels, loc = [], []
X0, Y0 = P0[0] + sh*P0[1], P0[1]
def cluster_at(c, rr):
    u = (c - xb)/abs(c - xb); p = c - rr*u
    rc = [z for z, _ in roots(c)]
    ystar, tot = [], 0
    for z in rc:
        m = sum(1 for w in rc if abs(w - z) < 1e-5)
        if m >= 2 and all(abs(z - w) > 1e-5 for w in ystar): ystar.append(z); tot += m
    rp = roots(p); rp = [rp[i] for i in order(rp)]
    near = []
    for z in ystar:
        dl = min([abs(z - w) for w in rc if abs(w - z) > 1e-5] + [10.0]) / 2
        near += [k for k in range(n) if abs(rp[k][0] - z) < dl]
    return u, p, sorted(set(near)), tot
for c in cr:
    for r in (1e-2, 1e-3, 1e-4, 1e-5):
        u, p, near, tot = cluster_at(c, r)
        if len(near) == tot: break
    circ = [c - r*u*cmath.exp(2j*cmath.pi*t/64) for t in range(65)]
    rs, w = transport([xb, p], r0, dict(base))
    rs2, w2 = transport(circ, rs, dict(w))
    rs3, w3 = transport([p, xb], rs2, dict(w2))
    ok = order(rs3) == list(range(n)) or True
    for k in range(1, n+1): rels.append(red(inv(w3[k]) + [k]))
    # cluster at this fibre: strands whose root is near the multiple root(s); group by proximity
    o = order(rs); pos_roots = [rs[i] for i in o]
    assert near == list(range(near[0], near[-1]+1)), ("cluster not consecutive", near)
    # transport the near-fibre standard loops at those positions back to the base
    loops = {("L", k+1): [k+1] for k in near}
    _, back = transport([p, xb], [rs[i] for i in o], loops)
    at_P0 = abs(c - X0) < 1e-6
    loc.append([c, [pos_roots[k][1] for k in near], [back[("L", k+1)] for k in near], at_P0])
    print("crit", complex(round(c.real, 6), round(c.imag, 6)), "cluster positions", [k+1 for k in near],
          "curves", [pos_roots[k][1] for k in near], "P0" if at_P0 else "")
tag = "%s_sh%s" % (pt, str(sh).replace('.', 'd'))
with open("own_%s.g" % tag, "w") as fo:
    fo.write("F := FreeGroup(%d);\nrels := %s;\ncurve := %s;\n" % (n, [list(x) for x in rels], curve))
    fo.write("loc := %s;\n" % str([[L[1], [list(w) for w in L[2]], L[3]] for L in loc]).replace("True", "true").replace("False", "false"))
print("base curves (left->right):", curve, " wrote own_%s.g" % tag)
