# Reviewer: restrict to id-12 (k=6s(s^2+m)) BEFORE eliminating; F by Groebner elimination (not resultant).
R.<t,x,y,s,m> = PolynomialRing(QQ, order='degrevlex(1),degrevlex(4)')
k = 6*s*(s^2+m)
p = t^4 + (2*m-2*s^2)*t^2 + 4*s*m*t
q = t^6 + (4*s*m-2*s^3+k/3)*t^3 + (3*s^2*m-3*m^2-s*k/2)*t^2 + m*k*t
I = R.ideal([p-x, q-y])
J = I.elimination_ideal([t])
print("elim gens:", len(J.gens()))
F = J.gens()[0]
S.<x,y,s,m> = QQ[]
F = S(F); print("F degs x,y:", F.degree(x), F.degree(y))
Fy = F.polynomial(y); print("lc_y:", Fy.leading_coefficient())
F = F / Fy.leading_coefficient()
T = PolynomialRing(PolynomialRing(QQ,['s','m']), 'x')
D = T(S(F.polynomial(y).discriminant()))
print("deg_x D:", D.degree(), " lc_x D:", D.leading_coefficient().factor())
fs = D.factor()
for f,e in fs: print("exp",e,"deg_x",f.degree()," lc",f.leading_coefficient().factor())
facs = [f for f,e in fs]
bad = []
for f in facs:
    if f.degree() >= 2: bad.append(("disc", f.degree(), f.discriminant().factor()))
for i in range(len(facs)):
    for j in range(i+1, len(facs)):
        bad.append(("res", (facs[i].degree(), facs[j].degree()), facs[i].resultant(facs[j]).factor()))
for b in bad: print(b)
save(D, "D_id12.sobj")
