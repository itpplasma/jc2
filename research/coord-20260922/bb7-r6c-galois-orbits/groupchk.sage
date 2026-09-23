# Unsimplified ZvK presentation from saved braids (right Artin action, own code), GAP Todd-Coxeter.
bm=load("bm_Q2.sobj"); d=4
Fr=FreeGroup(d); rels=[]
for b in bm:
    for i in range(d):
        w=Fr.gen(i)*b  # Sage right Artin action of braids on free group
        rels.append(w*Fr.gen(i)^-1)
G=Fr/rels
gg=G.gap(); print("nrels",len(rels)," [G:<x0>] =", gg.Index(gg.Subgroup([gg.GeneratorsOfGroup()[0]])), " abelian inv", G.abelian_invariants())
