# Controls: (a) the id-12 points with m=0 or s=0 give a non-reduced F (square of the
# image of the 2:1 even parametrisation), so they are not birational cell members;
# (b) the swapped-projection oracle is not forced to Z: y^2=x^3 gives B_3.
Rxy.<X,Y> = QQ[]
T.<t> = PolynomialRing(Rxy)
def Fat(sv, mv):
    k = 6*sv*(sv^2+mv)
    p = t^4 + (2*mv-2*sv^2)*t^2 + 4*sv*mv*t
    q = t^6 + (4*sv*mv-2*sv^3+k/3)*t^3 + (3*sv^2*mv-3*mv^2-sv*k/2)*t^2 + mv*k*t
    P = p - X
    cols = [[((q*t^j) % P)[i] for i in range(4)] for j in range(4)]
    M = matrix(Rxy, 4, 4, lambda i, j: cols[j][i])
    return (Y*identity_matrix(Rxy, 4) - M).det()
for pt in [(1, 0), (2, 0), (0, 1), (0, -3)]:
    F = Fat(QQ(pt[0]), QQ(pt[1]))
    print("id-12 point", pt, "factorisation of F:", [(f, e) for f, e in F.factor()])
from sage.schemes.curves.zariski_vankampen import fundamental_group
G = fundamental_group((Y^2 - X^3)(Y, X), projective=False)
print("control cusp, swapped:", G, G.abelian_invariants())
