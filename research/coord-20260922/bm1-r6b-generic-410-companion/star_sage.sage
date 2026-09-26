# Engine 2 (Sage): independent formulation of the j=1 cap/star data.
# Usage: cd this dir; timeout 120 sage star_sage.sage
from itertools import product as iprod
# (1) c_inf = 2g(J) from the Alexander polynomial of the actual braid closure
B4 = BraidGroup(4); s1, s2, s3 = B4.gens()
for a in (15, 17, 19):
    K = Link((s2*s1*s3*s2)^5 * s1^(a-10))
    Dl = K.alexander_polynomial()
    span = max(Dl.exponents()) - min(Dl.exponents())
    print("a=%d  2g(J)=%d  B=2a-2g=%d" % (a, span, 2*a - span))

# (2) peripheral lattice in (m0, l0): h0=(10,1), hC=(19,2)
h0 = vector(ZZ, [10, 1]); hC = vector(ZZ, [19, 2])
print("det(h0,hC) =", matrix([h0, hC]).det())

def order_in_quotient(vec, gens):
    M = matrix(ZZ, gens)
    Q = (ZZ^2) / M.row_module()
    return Q(vec).additive_order()

def outer_edges(ell, N):
    # every index-(ell*N) sublattice in which hC has order exactly N
    res = set()
    for beta in range(N):
        gens = [ell*h0 + beta*hC, N*hC]
        assert order_in_quotient(hC, gens) == N
        n = order_in_quotient(h0, gens)
        res.add((ell*N) // n) if (ell*N) % n == 0 else None
    return res  # set of admissible q = L/n

# (3) companion pieces from orbifold Euler characteristic (different code path)
def pieces(qset, N, ell):
    L = N*ell; out = []
    for q in qset:
        n = L // q
        for rr in range(0, 40):
            d = q + rr
            for a2, a5 in iprod((0, 1), (0, 1)):
                if (d - a2) % 2 or (d - a5) % 5:
                    continue
                chi_up = 2 - (1 + rr) - QQ(a2)/2 - 4*QQ(a5)/5
                if chi_up + rr != -QQ(3)*d/10 + rr:
                    continue
                D = n*d
                ordinary = (rr == 0)
                ok_old = (not ordinary) or gcd(D, 10) == 1
                ok_new = (not ordinary) or (D % 10 in (1, 9))
                out.append((q, rr, n, L, D, ok_old, ok_new))
    return out

for e in range(2, 10):
    G = gcd(e, 12); N = e // G; A = 12 // G
    found = []
    for k in range(G+1):
        for tt in range(1, G+2):
            for v in (0, 1):
                if 2*(tt-1) + v != G - k or (v == 1 and A % 2 == 0):
                    continue
                for ells in Partitions(G + k, length=tt):
                    opts = [pieces(outer_edges(l, N), N, l) for l in ells]
                    for c in iprod(*opts):
                        if sum(x[4] for x in c) == 2*e and all(x[5] for x in c):
                            found.append((k, tt, v, list(ells), c))
    new = [f for f in found if all(x[6] for x in f[4])]
    print("e=%d (G,N,A)=(%d,%d,%d): old-lemma survivors %d, new-lemma %d" %
          (e, G, N, A, len(found), len(new)))
    for f in found:
        print("    ", f)

# (4) ordinary cyclic D-cover of E(T(2,5)): Delta(mu', h0') and branched homology
R.<x> = ZZ[]
for D in (3, 7, 9, 11, 13, 17, 19):
    lat = matrix(ZZ, [[D, 0], [0, 1]])          # rows: D*m0, l0 (mu->1, l0->0 mod D)
    hprim = vector(ZZ, [10, 1]); k0 = 1
    while not (k0*hprim in lat.row_module()): k0 += 1
    hup = k0*hprim; coords = lat.solve_left(hup)
    dist = abs(matrix([[1, 0], list(coords)]).det())
    H1 = abs(cyclotomic_polynomial(10).resultant(sum(x^i for i in range(D))))
    moser = [abs(10*qq + sg) for qq in range(-3, 4) for sg in (1, -1) if True]
    print("D=%d Delta(mu',h0')=%d |H1 branched|=%d surgery-realisable=%s" %
          (D, dist, H1, D in moser))

# (5) C_* base monodromy for the e=9 survivor: in (3,1), cone (2,2) fpf, out (3,1)
S4 = SymmetricGroup(4)
sols = [(g, c) for g in S4 for c in S4
        if g.cycle_type() == [3, 1] and c.cycle_type() == [2, 2]
        and (g*c).cycle_type() == [3, 1] and PermutationGroup([g, c]).is_transitive()]
print("e=9 C_* base monodromy triples:", len(sols))
