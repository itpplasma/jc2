load('curves.sage')
R.<x,y> = QQ[]
f1 = y - x^2; f2 = y - x^2 - 1   # same kappa, parallel, disjoint (meet only at infinity)
from sage.schemes.curves.zariski_vankampen import braid_monodromy
bm = braid_monodromy(f1*f2, arrangement=(f1,f2))
save(bm, 'bm_para.sobj')
print('para braids', len(bm[0]), 'strands', bm[3], 'comp', bm[1])
