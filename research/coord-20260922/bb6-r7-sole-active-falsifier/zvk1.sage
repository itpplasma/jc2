from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y> = QQ[]

def report(name, f, proj):
    G = fundamental_group(f, puiseux=False, projective=False)
    Gs = G.simplified()
    print(name, "proj", proj, "ngens", Gs.ngens(), "nrels", len(Gs.relations()))
    print(" relations:", Gs.relations())

f1 = y^2 - x^3          # B1: (2,3) cusp cubic
report("B1", f1, "x")
f1b = x^2 - y^3
report("B1swap", f1b, "y-as-x")

f2 = y^2 - x^5          # B2: (2,5) cusp quintic
report("B2", f2, "x")
