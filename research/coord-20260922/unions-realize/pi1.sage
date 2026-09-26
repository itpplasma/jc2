import sys, time
load('curves.sage')
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement, braid_monodromy
kind = sys.argv[1]
f1, f2, p1, q1 = setup(kind)
t0 = time.time()
bm = braid_monodromy(f1*f2, arrangement=(f1, f2))
print('braid monodromy time', time.time()-t0)
save(bm, 'bm_%s.sobj' % kind)
print(type(bm), len(bm))
for item in bm:
    print(str(item)[:600])
