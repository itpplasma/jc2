# bb7: r=3 samples with cusps + nodes; print unsimplified ZvK presentation (gens = fiber meridians).
from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y> = QQ[]
S.<t,X,Y> = QQ[]
def implicit(p,q):
    r = (X-p).resultant(Y-q, t)
    return R(r.subs(X=x,Y=y)).factor()[0][0]
cases = [("A", t^3-3*t, t^4-4*t), ("B", t^3-3*t, t^5-5*t), ("C", t^3-3*t, t^4+2*t^2-8*t)]
for name,p,q in cases:
    f = implicit(p,q)
    G = fundamental_group(f, puiseux=False, projective=False)
    Gs = G.simplified()
    print(name, "p=",p,"q=",q,"degy",f.degree(y),"ab",Gs.abelian_invariants(),"simp ngens",Gs.ngens())
    if Gs.ngens()>1:
        print("  RAW gens", G.ngens(), "rels", [r.Tietze() for r in G.relations()])
