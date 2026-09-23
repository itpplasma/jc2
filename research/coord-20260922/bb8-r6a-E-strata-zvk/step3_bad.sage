fac = load('D_factors.sobj'); C = fac[0][0].parent(); s,m,k,X = C.gens()
L = [f for f,e in fac]; lin, quad, f4 = sorted(L, key=lambda f: f.degree(X))
def res(a,b): return a.resultant(b, X)
items = {"disc_quad": quad.discriminant(X), "disc_f4": f4.discriminant(X),
         "res_lin_quad": res(lin,quad), "res_lin_f4": res(lin,f4), "res_quad_f4": res(quad,f4)}
Eparts = {}
for name, g in items.items():
    fg = g.factor()
    Eparts[name] = [(f,e) for f,e in fg]
    print(name, "unit", fg.unit(), [(f.degree(s),f.degree(m),f.degree(k),e) for f,e in fg])
save(Eparts, 'Eparts.sobj')
save(lin, 'lin.sobj')
