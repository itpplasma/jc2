# Oracle for the Oka-Sakamoto applicability bridge (review-opus, 2026-09-23).
# Route 1: Sage/SIROCCO fundamental group of the affine union; GAP counts surjections onto S_3 (nonabelian witness).
# Route 2 (independent): hand braid-monodromy presentation <a,b | (ab)^k=(ba)^k> (T(2,2k) link group),
#   brute-force homs to S_3 in pure Python permutations.
from itertools import product
from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y> = QQ[]
cases = [("line+cubic tangent (y, y-x^3)", y*(y-x^3), 3),
         ("line+parabola tangent (y, y-x^2)", y*(y-x^2), 2),
         ("line+parabola transverse (y, y-x^2+1)", y*(y-x^2+1), None),
         ("two lines (y, y-x)", y*(y-x), None)]
def affine_points(f1, f2):
    res = f1.resultant(f2, y).univariate_polynomial()
    return res.degree(), len(res.roots(QQbar))
for name, f, k in cases:
    f1, f2 = [g for g, e in f.factor()]
    d = f1.degree()*f2.degree()
    tot, dist = affine_points(f1, f2)
    G = fundamental_group(f, projective=False)
    Gg = G.gap()
    ab = G.abelian_invariants()  # IsAbelian on an infinite fp group need not terminate
    nhom = len(libgap.GQuotients(Gg, libgap.SymmetricGroup(3)))
    print(name, "| d1d2 =", d, "| affine mult-total =", tot, "distinct =", dist,
          "| OkaSakamoto hyp:", dist == d, "| H1 invariants:", ab, "| surjections onto S3 (up to Aut):", nhom, "|", G, flush=True)
# Route 2
def comp(p, q): return tuple(p[q[i]] for i in range(3))
def inv(p):
    r = [0]*3
    for i, v in enumerate(p): r[v] = i
    return tuple(r)
from itertools import permutations
S3 = list(permutations(range(3)))
def power(p, n):
    r = (0, 1, 2)
    for _ in range(n): r = comp(r, p)
    return r
for k in (1, 2, 3):
    nonab = 0
    for a, b in product(S3, S3):
        if power(comp(a, b), k) == power(comp(b, a), k) and comp(a, b) != comp(b, a):
            nonab += 1
    print("route2 k=%d: nonabelian (a,b) pairs in S3 satisfying (ab)^k=(ba)^k: %d" % (k, nonab))
print("DONE")
