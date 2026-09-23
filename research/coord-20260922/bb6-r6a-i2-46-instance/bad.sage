# Explicit bad set E in (s,m,k)-space: degree drop or root collision of D(s,m,k,.) = disc_y F.
import time
fac = load('D_factors.sobj'); C = fac[0][0].parent(); s,m,k,X = C.gens()
L = [f for f,e in fac]; lin, quad, f4 = sorted(L, key=lambda f: f.degree(X))
print("lc_X:", [f.coefficient({X:f.degree(X)}) for f in (lin,quad,f4)])
def res(a,b): return a.resultant(b, X)
items = {"disc_quad": quad.discriminant(X), "disc_f4": f4.discriminant(X),
         "res_lin_quad": res(lin,quad), "res_lin_f4": res(lin,f4), "res_quad_f4": res(quad,f4)}
Eparts = []
for name, g in items.items():
    t0=time.time(); fg = g.factor()
    print(name, "%.1fs"%(time.time()-t0), [(f.degree(s),f.degree(m),f.degree(k),e, str(f) if len(f.monomials())<8 else "nterms%d"%len(f.monomials())) for f,e in fg])
    Eparts += [f for f,e in fg]
Ered = list(set(Eparts)); save(Ered, 'E_factors.sobj'); print("distinct E factors:", len(Ered))
