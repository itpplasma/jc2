R.<x,y> = QQ[]
from sage.schemes.curves.zariski_vankampen import braid_monodromy
f1 = y; f2 = y - x^2
for name, f in [('tac_c0', f1), ('tac_c1', f2)]:
    bm = braid_monodromy(f, arrangement=(f,))
    save(bm, 'bm_%s.sobj' % name)
    print(name, 'braids', len(bm[0]), 'strands', bm[3])
