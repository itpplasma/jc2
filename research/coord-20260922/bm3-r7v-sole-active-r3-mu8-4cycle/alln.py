# All-n step for the U=5 cusp (S_5, n = 5+10m).  The lifted Fox matrix D_n
# (links_py.h1 before Smith form) is affine in m, because rho(ab) has order 5
# and the Fox derivative of (ab)^k is (1+v+...+v^(k-1)) d(ab), k=2+5m.
# Hence D_n mod p depends only on m mod p.  We check affinity (D_25-D_15 =
# D_15-D_5) and ranks: rank_F2 = 4 at m=0,1 and rank_F3 = 6 at m=0,1,2.
# rank_F3 = 6 = U+1 (the maximum) gives rank_Q = 6, so H_1 is finite for all
# m; then dim H_1 (x) F_2 = U+1-rank_F2 = 2, so H_1 is NOT cyclic for all m.
from sympy import Matrix, GF
from pairs_py import cyc, supp, fourcycles, cusp_residues
from links_py import restrict, word
def fox(pa, pb, n):
    U = len(pa); P = {'a': pa, 'b': pb}
    inv = {x: tuple(sorted(range(U), key=lambda j: P[x][j])) for x in P}
    col = lambda x, i: (0 if x == 'a' else U) + i
    cols = []
    for i in range(U):
        v = [0]*(2*U); cur = i
        for x, e in word(n):
            if e == 1: v[col(x, cur)] += 1; cur = P[x][cur]
            else: cur = inv[x][cur]; v[col(x, cur)] -= 1
        cols.append(v)
    seen = set()
    for i in range(U):
        if i in seen: continue
        v = [0]*(2*U); cur = i
        while True:
            seen.add(cur); v[col('a', cur)] += 1; cur = pa[cur]
            if cur == i: break
        cols.append(v)
    return Matrix(cols).T
def rank_mod(M, p):
    A = [[int(x) % p for x in row] for row in M.tolist()]
    r = 0; rows, cols = len(A), len(A[0])
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i][c]), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        iv = pow(A[r][c], -1, p)
        A[r] = [(x*iv) % p for x in A[r]]
        for i in range(rows):
            if i != r and A[i][c]:
                f = A[i][c]; A[i] = [(x - f*y) % p for x, y in zip(A[i], A[r])]
        r += 1
    return r
a = cyc((0, 1, 2, 3)); ok = 0; tot = 0
for b in fourcycles():
    S = sorted(supp(a) | supp(b))
    if len(S) != 5 or not cusp_residues(a, b)[1]: continue
    tot += 1
    pa, pb = restrict(a, S), restrict(b, S)
    D5, D15, D25 = fox(pa, pb, 5), fox(pa, pb, 15), fox(pa, pb, 25)
    aff = (D25 - D15) == (D15 - D5)
    r2 = [rank_mod(D5, 2), rank_mod(D15, 2)]
    r3 = [rank_mod(D5, 3), rank_mod(D15, 3), rank_mod(D25, 3)]
    if aff and r2 == [4, 4] and r3 == [6, 6, 6]: ok += 1
    else: print("FAIL", b, aff, r2, r3)
print(f"U=5 cusp pairs: {tot}; affine in m, rank_F2=4 (m=0,1), rank_F3=6 (m=0,1,2): {ok}")
