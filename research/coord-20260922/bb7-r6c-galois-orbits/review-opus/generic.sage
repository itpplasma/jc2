# Bookkeeping: distinct discriminant roots at random rational a (generic count) vs 11 at Q2 roots.
R.<T,x,y>=QQ[]; S.<xx,yy>=QQ[]; U.<u>=QQ[]
for av in [QQ(17)/5, QQ(-7)/3, QQ(41)/9]:
    q=(T^14+14*T^11+70*T^8+140*T^5+70*T^2)+(-3*av/10)*(T^10+10*T^7+30*T^4+20*T)+av*(T^6+6*T^3+6)+(70-6*av)*T^2
    F=S((T^4+4*T-x).resultant(q-y,T).subs(T=0)(0,xx,yy))
    D=U(F.polynomial(yy).discriminant().list())
    print(av, "deg",D.degree()," pattern",sorted([(g.degree(),e) for g,e in D.squarefree_decomposition()]))
