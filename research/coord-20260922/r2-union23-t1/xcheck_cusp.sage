# Independent presentation: Sage's own ZvK (puiseux, simplified) from the same braid monodromy.
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group_from_braid_mon
pos = sys.argv[1]
braids = load('bm_%s.sobj' % pos)[0]
G = fundamental_group_from_braid_mon(braids, puiseux=True, simplified=True)
Gg = G.gap(); L = Gg.LowIndexSubgroupsFpGroup(5)
print(pos, 'sage puiseux pres: gens', G.ngens(), 'H1', Gg.AbelianInvariants(),
      'idx<=5', [len([H for H in L if Gg.Index(H) == i]) for i in [1..5]])
