# fg_check.sage "p" "q": independent oracle, Sage's own zariski_vankampen.fundamental_group of the
# reduced equation Res_t(p-x,q-y) (affine complement), printed with its abelian invariants.
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group
S.<t> = QQ[]
p = S(sage_eval(sys.argv[1], locals={'t': t})); q = S(sage_eval(sys.argv[2], locals={'t': t}))
T.<tt, x, y> = QQ[]
F = (p(tt) - x).resultant(q(tt) - y, tt)
R2.<X, Y> = QQ[]
F = R2(F(0, X + int(sys.argv[3]) * Y, Y)) if len(sys.argv) > 3 else R2(F(0, X, Y))
G = fundamental_group(F)
print(G, G.abelian_invariants())
