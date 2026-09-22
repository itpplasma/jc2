# Cross-check pi_1: two presentations (Zariski-van Kampen raw vs Puiseux-simplified) must agree on
# abelianization and on the number of subgroups of index <= 4 (GAP LowIndexSubgroups).
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group_from_braid_mon
kind = sys.argv[1]
braids = load('bm_%s.sobj' % kind)[0]
for flag in [False, True]:
    G = fundamental_group_from_braid_mon(braids, puiseux=flag, simplified=True)
    Gg = G.gap()
    print('puiseux', flag, 'gens', G.ngens(), 'rels', len(G.relations()), 'H1', Gg.AbelianInvariants(),
          '#subgroups index<=4:', [len([H for H in Gg.LowIndexSubgroupsFpGroup(4) if Gg.Index(H) == i]) for i in [1,2,3,4]])
