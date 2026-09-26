# Independent group reduction from saved Q3 braids (right Artin action + GAP Todd-Coxeter).
import sys
name=sys.argv[1]
bm=load("bm_%s.sobj"%name); d=4
Fr=FreeGroup(d); rels=[]
for b in bm:
    for i in range(d):
        w=Fr.gen(i)*b  # Sage right Artin action of braids on free group
        rels.append(w*Fr.gen(i)^-1)
G=Fr/rels
gg=G.gap()
idx=gg.Index(gg.Subgroup([gg.GeneratorsOfGroup()[0]]))
ab=G.abelian_invariants()
print(name,"nrels",len(rels),"[G:<x0>] =",idx,"abelian invariants",ab)
