R.<x,y> = QQ[]
from sage.schemes.curves.zariski_vankampen import braid_monodromy
f1 = y - x^2; f2 = y - x^2 - 1
for name, f in [('para_c0', f1), ('para_c1', f2)]:
    bm = braid_monodromy(f, arrangement=(f,))
    save(bm, 'bm_%s.sobj' % name)
    print(name, 'braids', len(bm[0]), 'strands', bm[3])
