# Note 27: the b-direction slice of X^(r,d) through (b_0, p_0) with p_0 = xi^r - 1, b_0 = xi^d + c xi^2, direction m = xi
# is the complement of r affine lines v = A_j + t B_j (punctures linear in t). Check: slopes distinct, no three concurrent.
# Also the d = 1 control (only constant directions): all slopes equal (parallel lines, free group, no contradiction with B_(r+1)).
K = QQbar
def lines(r, d, c):
    S.<xi> = QQ[]; p = xi^r - 1; b0 = xi^d + c*xi^2 if d >= 3 else xi^d; m = xi if d >= 2 else S(1)
    A = -(p.derivative()*b0).integral(); B = -(p.derivative()*m).integral()
    return [(K(B(z)), K(A(z))) for z, _ in p.roots(K)]
for r in range(2, 9):
    for d in range(1, 6):
        c = 3
        pts = lines(r, d, c); slopes = [x for x, y in pts]
        distinct = len(set(slopes)) == r
        conc = any(matrix(K, [[1, pts[i][0], pts[i][1]], [1, pts[j][0], pts[j][1]], [1, pts[k][0], pts[k][1]]]).det() == 0 for i in range(r) for j in range(i+1, r) for k in range(j+1, r))
        print(f"r={r} d={d}: distinct slopes {distinct}, some triple concurrent {conc}  -> general position {distinct and not conc}")
