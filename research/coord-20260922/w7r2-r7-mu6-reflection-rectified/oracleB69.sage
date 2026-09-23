# Oracle B: pi_1 of C^2 minus (L u R') in rectified coordinates (G,u), L={G=0}, R'={Y=0};
# then orbifold relation r^2 and the index-2 kernel = pi_1(C^2 minus C_1).  Plus a second ZvK projection of C_1.
from sage.schemes.curves.zariski_vankampen import fundamental_group, fundamental_group_arrangement
R.<G,u> = QQ[]
P = lambda s: s^3 - 2*s
X = G + P(u); Y = u + 4*X^3 - 4*X        # y' in coordinates (G,u)
res = fundamental_group_arrangement([Y, G], projective=False, vertical=True)
Gp, dic = res[0], res[1]
print("pi1(C2 - (R' u L)): ngens", Gp.ngens(), "abelian inv", Gp.abelian_invariants())
print("meridian dict", dic)
print("relations", Gp.relations())
F = Gp.free_group(); x0,x1,x2 = F.gens()
assert str(dic[1][0]) == "x2" and str(dic[0][3]) == "x0" and str(dic[0][4]) == "x1"
H = F / (list(Gp.relations()) + [x0^2])
gH = H.gap(); c = libgap.eval("(1,2)")
hom = libgap.GroupHomomorphismByImages(gH, libgap.eval("Group((1,2))"), gH.GeneratorsOfGroup(), [c, c, libgap.eval("()")])
K = libgap.Kernel(hom); print("index", libgap.Index(gH, K))
iso = libgap.IsomorphismFpGroup(K); Kf = libgap.Range(iso)
Ks = libgap.SimplifiedFpGroup(Kf)
print("kernel simplified: ngens", len(libgap.GeneratorsOfGroup(Ks)), "rels", len(libgap.RelatorsOfFpGroup(Ks)))
print("kernel abelian invariants", libgap.AbelianInvariants(Ks))
print("kernel rels", libgap.RelatorsOfFpGroup(Ks))
print("pi1(C2-(R'uL)) simplified gens", Gp.simplified().ngens(), "rels", Gp.simplified().relations()[:6])
# second projection of C_1 (swap roles of x and y)
S.<a,b> = QQ[]
f = (lambda x, yy: x - P(yy^2 - 4*x^3 + 4*x))(b, a)   # curve with coordinates swapped
G2 = fundamental_group(f, projective=False)
print("C_1 swapped projection: ngens", G2.ngens(), "rels", G2.relations())
