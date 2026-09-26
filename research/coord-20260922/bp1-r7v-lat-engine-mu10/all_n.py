"""Exhaustive seven-sheet finite certificate; see proof.md for all-n reduction."""
from sympy import Matrix
from lat_common import supp, cusp_residues, word, h1
from route_python_census import cyc, fivecycles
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
a = cyc(7, (0, 1, 2, 3, 4))
count = 0
for b in sorted(fivecycles(7)):
    if len(supp(a) | supp(b)) != 7:
        continue
    o, residues = cusp_residues(a, b)
    if not residues:
        continue
    assert (o, residues) == (7, [7]), (b, o, residues)
    matrices = [fox(a, b, 7 + 14*m) for m in range(3)]
    assert matrices[2] - matrices[1] == matrices[1] - matrices[0]
    assert [rank_mod(M, 2) for M in matrices[:2]] == [6, 6]
    assert [rank_mod(M, 3) for M in matrices] == [8, 8, 8]
    assert h1(a, b, 7) == (0, [2, 2])
    count += 1
assert count == 20, count
print(f"PASS: all {count} seven-sheet pairs; residues [7] mod14; rank F2=6 for m=0,1; rank F3=8 for m=0,1,2; H1(n=7)=(Z/2)^2")
