# pi_1(C^2 \ A) for w4r2 curve A (and B), via sirocco braid monodromy, in two projections
# (x-projection, and after the shear x -> x + 2y). Output: presentation size, abelian or not.
R.<t>=QQ[]
S.<x,y>=QQ[]
import sys
pp=3*t^4-4*t^3-12*t^2
qs={'A': t^5-5/2*t^4-10/3*t^3+5/2*t^2, 'B': t^5-5*t^4+5/3*t^3+15*t^2}
T.<tt,X,Y>=QQ[]
for nm in sys.argv[1:]:
    q=qs[nm]
    f=(pp(tt)-X).resultant(Y-q(tt),tt)
    f=S(f.subs(X=x,Y=y).polynomial(tt)(0)) if False else S(str(f).replace('X','x').replace('Y','y'))
    f=f/ f.content() if hasattr(f,'content') else f
    for sh in (0,2):
        g=f(x+sh*y,y)
        C=Curve(g)
        G=C.fundamental_group()
        Gs=G.simplified()
        ab=Gs.abelian_invariants()
        print(nm,'shear',sh,'deg',g.degree(),'gens',Gs.ngens(),'rels',len(Gs.relations()),'abelian_inv',ab,
              'is_abelian',Gs.is_abelian() if Gs.ngens()<=3 else 'skip', flush=True)
        print('   rels',[str(r) for r in Gs.relations()][:6], flush=True)
