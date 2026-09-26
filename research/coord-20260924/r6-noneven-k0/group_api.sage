from sage.schemes.curves.zariski_vankampen import fundamental_group_from_braid_mon
G=fundamental_group_from_braid_mon(load('research/coord-20260924/r6-noneven-k0/bm-x-anchor.sobj'),projective=False).simplified()
print('repr',G)
print('gens',G.gens())
print('relations',G.relations())
print('ngens',G.ngens())
