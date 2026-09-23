import time
B.<s_,m_,k_,x,y,T> = QQ[]
F = load('F_family.sobj')
print("lc_y:", F.coefficient({y:4}))
t0=time.time(); D = F.discriminant(y); print("disc", time.time()-t0, "deg_x", D.degree(x))
C.<s,m,k,X> = QQ[]
Dc = C(D.subs(y=0,T=0)(s,m,k,X,0,0))
t0=time.time(); fac = Dc.factor(); print("factor", time.time()-t0, "unit", fac.unit())
for f,e in fac: print("  exp",e,"deg_x",f.degree(X),"deg_(s,m,k)",[f.degree(v) for v in (s,m,k)], "nterms", len(f.monomials()), (str(f) if len(f.monomials())<14 else ""))
save(fac, 'D_factors.sobj')
