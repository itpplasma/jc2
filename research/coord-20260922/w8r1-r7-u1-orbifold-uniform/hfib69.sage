# Combinatorial (d+1)-strand model of Gamma for the (6,9) member.
# Coordinates (c,h) = (G,u): L = {c=0} is a section over the h-line, R' = {Y=0} is a
# degree-d=3 multisection (monic in c). Braid monodromy over the h-line (sirocco),
# ZvK assembly and orbifold quotient done here by hand, index-2 kernel in GAP.
from sage.schemes.curves.zariski_vankampen import braid_monodromy
R.<h,c> = QQ[]          # first variable = base (projection), second = fibre coordinate
P = lambda s: s^3 - 2*s
X = c + P(h); Y = h + 4*X^3 - 4*X
print("deg_c Y", Y.degree(c), "lc", Y.coefficient({c:3}))
f = c*Y
res = braid_monodromy(f, arrangement=(c, Y))
bm = res[0]; strands = res[1]
print("number of braids", len(bm)); print("strand->component", strands)
for b in bm: print(" braid", b.Tietze())
n = bm[0].parent().strands(); F = FreeGroup(n)
rels = []
for b in bm:
    for i in range(n):
        w = F.gen(i)
        rels.append(w * b / w)   # beta(w) w^-1
iL = [i for i in strands if strands[i] == 0]; iR = [i for i in strands if strands[i] == 1]
print("L strands", iL, "R' strands", iR)
G0 = F / rels
print("pi1(C2-(LuR')) simplified ngens", G0.simplified().ngens(), "abelian inv", G0.abelian_invariants())
Gam = F / (rels + [F.gen(i)^2 for i in iR])
gG = Gam.gap(); t = libgap.eval("(1,2)"); e = libgap.eval("()")
imgs = [t if i in iR else e for i in range(n)]
hom = libgap.GroupHomomorphismByImages(gG, libgap.eval("Group((1,2))"), gG.GeneratorsOfGroup(), imgs)
K = libgap.Kernel(hom); print("index", libgap.Index(gG, K))
Ks = libgap.SimplifiedFpGroup(libgap.Range(libgap.IsomorphismFpGroup(K)))
print("kernel = pi1(C2-C1): ngens", len(libgap.GeneratorsOfGroup(Ks)), "rels", libgap.RelatorsOfFpGroup(Ks))
print("Gamma abelian invariants", gG.AbelianInvariants())
