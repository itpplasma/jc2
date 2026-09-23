R.<t,x,y> = PolynomialRing(QQ, order='lex')
Xc = [1, -3, 0, 2, -1, 1]
Hc = [3, 1, -2, 0, 1, -1, 0, 1]
Xp = sum(Xc[i]*t^(2*i) for i in range(6))
Hp = sum(Hc[i]*t^(2*i) for i in range(8))
f1 = x - Xp
f2 = y - t*Hp
I = R.ideal([f1,f2])
g = f1.resultant(f2, t)
print("g total degree:", g.degree())
print("g degree in x:", g.degree(x))
print("g degree in y:", g.degree(y))
gy = g.polynomial(R.gen(2))  # dummy
save(g, "g1015.sobj")
print(g)
