from pathlib import Path
from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon

out = Path('research/coord-20260924/strategy-execution/T04')
R.<x,y> = QQ[]
eps = QQ(1) / 10^10
f = y^3 - x^4
g = y^4 - eps*(x-1)^5
res = f.resultant(g, y)
assert res.degree(x) == 16 and res.gcd(res.derivative(x)) == 1
assert f(x=1,y=0) != 0 and g(x=0,y=0) != 0
F = f*g
disc = F.discriminant(y)
print('epsilon:', eps, flush=True)
print('resultant degree/squarefree:', res.degree(x), res.gcd(res.derivative(x)) == 1, flush=True)
print('discriminant factorization:', disc.factor(), flush=True)
bm = braid_monodromy(F)[0]
save(bm, str(out/'braids.sobj'))
print('braid count:', len(bm), flush=True)
G = fundamental_group_from_braid_mon(bm, projective=False)
save(G, str(out/'group.sobj'))
print('raw group:', G, flush=True)
print('simplified group:', G.simplified(), flush=True)
