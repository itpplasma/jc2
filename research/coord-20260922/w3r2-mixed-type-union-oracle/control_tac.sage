# Positive control: tacnode y=0 u y=x^2, must give NONABELIAN group (S_3 quotient).
load('curves.sage')
CONFIGS['tac'] = None
R.<x,y> = QQ[]
f1 = y; f2 = y - x^2
from sage.schemes.curves.zariski_vankampen import braid_monodromy
bm = braid_monodromy(f1*f2, arrangement=(f1,f2))
save(bm, 'bm_tac.sobj')
print('tac braids', len(bm[0]), 'strands', bm[3], 'comp', bm[1])
