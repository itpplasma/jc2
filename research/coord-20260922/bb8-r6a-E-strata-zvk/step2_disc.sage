B.<s_,m_,k_,x,y,T> = QQ[]
F = load('F_family.sobj')
D = F.discriminant(y)
C.<s,m,k,X> = QQ[]
Dc = C(D.subs(y=0,T=0)(s,m,k,X,0,0))
fac = Dc.factor()
print("unit", fac.unit(), "nfactors", len(fac))
for f,e in fac: print("  exp",e,"deg_x",f.degree(X),"deg_(s,m,k)",[f.degree(v) for v in (s,m,k)], "nterms", len(f.monomials()))
save(fac, 'D_factors.sobj')
