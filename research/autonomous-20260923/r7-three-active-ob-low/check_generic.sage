# Independent of vertical-fibre proof: certified generic-projection ZvK.
from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form
R.<X,Y> = QQ[]
x = X-QQ(3)/7*Y
y = Y
fs = [y^2-x*(x+1)^2, (y-1)^2-(x+QQ(2)/3)^3, x+1]
bm,dic,dv,d = braid_monodromy(prod(fs), tuple(fs))
print('degree',d,'vertical',dv,'labels',dic,flush=True)
F=FreeGroup(d)
rels=[]
trip=[]
for k,b in enumerate(bm):
    rels += [g*b/g for g in F.gens()]
    for alpha,gl in conjugate_positive_form(b):
        gamma=prod(gl) if gl else b.parent().one()
        inds=sorted(set(abs(i) for i in alpha.Tietze()))
        u=[F.gen(j)*gamma.inverse() for j in range(min(inds)-1,max(inds)+1)]
        cv=[dic[abs(w.Tietze()[len(w.Tietze())//2])-1] for w in u]
        print('local',k,alpha.Tietze(),cv,[w.Tietze() for w in u],flush=True)
        if len(alpha.Tietze())==6 and sorted(cv)==[0,0,2]:
            trip=[w for w,c in zip(u,cv) if c==0]
assert len(trip)==2
comm=trip[0]*trip[1]/trip[0]/trip[1]
G=F/(rels+[comm])
print('OB COMMUTATOR QUOTIENT',G.simplified(),flush=True)
print('abelian',G.abelian_invariants(),flush=True)
with open('generic_data.txt','w') as f:
    f.write(repr({'labels':dic,'braids':[b.Tietze() for b in bm],'relations':[r.Tietze() for r in rels],'triple':[w.Tietze() for w in trip]}))
