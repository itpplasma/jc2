from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y>=QQ[]
T.<X,Y,s>=QQ[]
for nm,Yp in [('B4',s^4-2*s^2),('L5',s^5-5/2*s^4+5*s^2-5*s)]:
    f=R((s^3-3*s-X).resultant(Yp-Y,s).subs(X=x,Y=y))
    G=fundamental_group(f)
    L=libgap.LowIndexSubgroupsFpGroup(G.gap(),6)
    c={}
    for U in L:
        i=int(libgap.Index(G.gap(),U)); c[i]=c.get(i,0)+1
    print(nm,G.relations(),sorted(c.items()))
