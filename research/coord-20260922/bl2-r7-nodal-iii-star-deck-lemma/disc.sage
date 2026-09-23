# Bad x-set of the x-projection for nodal III* (al=1): P = x(x+1)(x-b)(x-b+c1)*M(x), M = mutual-point x-polynomial.
# Delta = parameters where the bad set has fewer distinct points (generic: 7 if e0!=0, 5 if e0=0).
R.<b,e0,x>=PolynomialRing(QQ)
c1=1+3*b/2; F1=x*(x+1)^2; F2=(x-b)*(x-b+c1)^2
S.<y>=PolynomialRing(R)
res=(y^2-F1).resultant((y-e0)^2-F2)
print("Res_y = ", factor(res))
M=res  # mutual-point polynomial in x (with multiplicity)
lin=[x,x+1,x-b,x-b+c1]
P=prod(lin)*M.radical() if False else None
Mr=R(M)
facs=[f for f,_ in factor(Mr)]
print("Res factors in x:",[ (f.degree(x)) for f in facs])
allf=lin+facs
D=[]
for i,f in enumerate(allf):
    if f.degree(x)>1: D.append(("disc",i,factor(f.discriminant(x))))
    for g in allf[i+1:]:
        D.append(("res",i,factor(f.resultant(g,x))))
for d in D: print(d)
print("e0=0 line:")
for d in D: print(d[0],d[1],factor(d[2].subs(e0=0)) if d[2].subs(e0=0)!=0 else 0)
