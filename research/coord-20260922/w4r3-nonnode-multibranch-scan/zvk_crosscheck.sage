from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y,t> = QQ[]
S.<X,Y> = QQ[]

def check(X0,Y0,label):
    f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
    g = S(f.subs(x=X,y=Y))
    G = fundamental_group(g, simplified=True, puiseux=True)
    print(label, "pi1 (puiseux=True, independent path):", G, "ab.inv:", G.abelian_invariants())

X0 = t^3-3*t
check(X0, t^4-3*t^2-2*t, "curveB(node+cusp)")
a = QQ(4394)/1029; b = QQ(213)/49
check(X0, t^4+a*t^3+b*t^2, "curveA(tacnode+node)")
