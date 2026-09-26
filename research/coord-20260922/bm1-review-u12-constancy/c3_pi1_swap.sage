# pi_1(A^2\C) at a FRESH U12 point with the ORTHOGONAL projection (fibres y=const, the
# degree-6 cover), which is valid for affine ZvK because F is monic in x as well.
# F is built as charpoly(M_q) in Q[x][t]/(p-x) (no resultant).  Usage: PT="s,m" sage ...
import os, time
sv, mv = [QQ(v) for v in os.environ['PT'].split(',')]
mode = os.environ.get('MODE', 'swap')
Rxy.<X,Y> = QQ[]
T.<t> = PolynomialRing(Rxy)
k = 6*sv*(sv^2+mv)
p = t^4 + (2*mv-2*sv^2)*t^2 + 4*sv*mv*t
q = t^6 + (4*sv*mv-2*sv^3+k/3)*t^3 + (3*sv^2*mv-3*mv^2-sv*k/2)*t^2 + mv*k*t
P = p - X
cols = [[((q*t^j) % P)[i] for i in range(4)] for j in range(4)]
M = matrix(Rxy, 4, 4, lambda i, j: cols[j][i])
F = (Y*identity_matrix(Rxy, 4) - M).det()
print("point", (sv, mv, k), "deg_X", F.degree(X), "deg_Y", F.degree(Y),
      "lc_Y", F.polynomial(Y).leading_coefficient(), "lc_X", F.polynomial(X).leading_coefficient())
print("F squarefree (reduced):", F.is_squarefree() if hasattr(F, 'is_squarefree') else len([e for f, e in F.factor() if e > 1]) == 0,
      "factors", [(f.degree(), e) for f, e in F.factor()])
G = F(Y, X) if mode == 'swap' else F      # swap: first variable is now y, fibres in x
from sage.schemes.curves.zariski_vankampen import fundamental_group
t0 = time.time()
Gp = fundamental_group(G, projective=False)
print(mode, "presentation", Gp, "ngens", Gp.ngens(), "nrels", len(Gp.relations()),
      "abelian invariants", Gp.abelian_invariants(), "time %.1fs" % (time.time() - t0))
