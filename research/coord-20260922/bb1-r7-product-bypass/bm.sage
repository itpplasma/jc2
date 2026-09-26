# Braid monodromy (sirocco) for configuration KIND, optionally after the coordinate change (x,y)->(x+c*y, y).
import sys, time
load('curves.sage')
from sage.schemes.curves.zariski_vankampen import braid_monodromy
kind = sys.argv[1]; c = QQ(sys.argv[2]) if len(sys.argv) > 2 else 0
fs, cs = setup(kind)
fs = [f(x + c*y, y) for f in fs]
t0 = time.time()
bm = braid_monodromy(prod(fs), arrangement=tuple(fs))
tag = kind if c == 0 else '%s_c%s' % (kind, str(c).replace('/', 'o'))
save(bm, 'bm_%s.sobj' % tag)
print(tag, 'braids', len(bm[0]), 'strands', bm[3], 'exp sums', sorted(b.exponent_sum() for b in bm[0]),
      'strand->comp', bm[1], '%.1fs' % (time.time() - t0))
