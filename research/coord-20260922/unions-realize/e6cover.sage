# Independent oracle for H_1 of the cyclic 3-fold cover of the ball branched along the E6 germ
# y^3 = x^4: local group from the braid (s1 s2)^4, kernel of meridian -> Z/3, kill cube of meridian.
from sage.schemes.curves.zariski_vankampen import fundamental_group_from_braid_mon
B = BraidGroup(3); s1, s2 = B.gens()
for name, br, n in [('E6 germ, 3-fold', (s1*s2)^4, 3), ('E6 germ, 2-fold (expect Z/3)', (s1*s2)^4, 2),
                    ('cusp, 2-fold (expect Z/3)', None, 2), ('E6 germ, 4-fold', (s1*s2)^4, 4)]:
    if br is None: br = BraidGroup(2).gen(0)^3
    G = fundamental_group_from_braid_mon([br], puiseux=False, simplified=False)
    Gg = G.gap()
    F = Gg.FreeGroupOfFpGroup(); gens = Gg.GeneratorsOfGroup()
    C = libgap.CyclicGroup(libgap.IsPermGroup, n); c = C.GeneratorsOfGroup()[0]
    hom = Gg.GroupHomomorphismByImages(C, gens, [c]*len(gens))
    K = hom.Kernel()
    iso = K.IsomorphismFpGroup(); Kp = iso.Range()
    rel = [iso.Image(gens[0]**n)]
    Q = Kp.FactorGroupFpGroupByRels(rel)
    print(name, 'H_1 =', Q.AbelianInvariants())
