from sage.libs.gap.libgap import libgap as gap
gap.Read('q1-marked.g')
G=gap.G
iso=gap.IsomorphismSimplifiedFpGroup(G)
print('MAP',[str(gap.Image(iso,a)) for a in gap.GeneratorsOfGroup(G)])
F=FreeGroup(3,names='a,b,c'); a,b,c=F.gens(); d=b^-1*a*b
rr=[F(list(r.LetterRepAssocWord())) for r in []]
orig=FreeGroup(4)
rels=[orig(list(r.LetterRepAssocWord())) for r in gap.RelatorsOfFpGroup(G)]
for i,r in enumerate(rels):
    z=r([a,b,c,d]); print(i+1,str(z))
for i,r in enumerate(rels):
    z=r([a,a,c,a]); print('AB',i+1,str(z))
import json
with open('relators.json','w') as f: json.dump([[int(a) for a in r.Tietze()] for r in rels],f)
