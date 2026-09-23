# Oracle 1 (Python, cellular chain complex) for H_1 of the cusp links.
# Link of the Y-point over a (2,n) cusp with active local pair (a,b) on U sheets
# = U-fold branched cover of S^3 along T(2,n).  Presentation complex of
# <a,b | w_n(a,b) w_n(b,a)^-1> (2-bridge, aspherical, ~ knot complement), lifted
# to the permutation cover; one 2-cell per lift of the relator and one per cycle
# of a (meridian discs of the branched completion).  coker(d2') = H_1 + Z^(U-1).
import sys
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from pairs_py import cyc, mul, supp, fourcycles, cusp_residues, N
def restrict(p, S):
    idx = {x: i for i, x in enumerate(S)}
    return tuple(idx[p[x]] for x in S)
def word(n):
    w1 = [('a' if i % 2 == 0 else 'b') for i in range(n)]
    w2 = [('b' if i % 2 == 0 else 'a') for i in range(n)]
    return [(x, 1) for x in w1] + [(x, -1) for x in reversed(w2)]
def h1(pa, pb, n):
    U = len(pa); P = {'a': pa, 'b': pb}
    inv = {x: tuple(sorted(range(U), key=lambda j: P[x][j])) for x in P}
    col = lambda x, i: (0 if x == 'a' else U) + i
    cols = []
    R = word(n)
    for i in range(U):
        v = [0]*(2*U); cur = i
        for x, e in R:
            if e == 1: v[col(x, cur)] += 1; cur = P[x][cur]
            else: cur = inv[x][cur]; v[col(x, cur)] -= 1
        assert cur == i
        cols.append(v)
    seen = set()
    for i in range(U):
        if i in seen: continue
        v = [0]*(2*U); cur = i
        while True:
            seen.add(cur); v[col('a', cur)] += 1; cur = pa[cur]
            if cur == i: break
        cols.append(v)
    M = Matrix(cols).T
    S = smith_normal_form(M, domain=ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.shape))]
    rank = sum(1 for d in diag if d != 0)
    free = 2*U - rank - (U-1)
    tors = [d for d in diag if d > 1]
    return free, tors
if __name__ == "__main__":
    a = cyc((0, 1, 2, 3)); C4 = fourcycles()
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 45
    out = {}
    for b in C4:
        S = sorted(supp(a) | supp(b))
        if len(S) not in (5, 6): continue
        o, res = cusp_residues(a, b)
        if not res: continue
        pa, pb = restrict(a, S), restrict(b, S)
        for n in range(3, nmax+1, 2):
            if (n % (2*o)) in res:
                free, tors = h1(pa, pb, n)
                out.setdefault((len(S), o, n), set()).add((free, tuple(tors)))
    for k in sorted(out):
        print(f"U={k[0]} ord(ab)={k[1]} n={k[2]}: H1 (free rank, torsion) over all b: {sorted(out[k])}")
