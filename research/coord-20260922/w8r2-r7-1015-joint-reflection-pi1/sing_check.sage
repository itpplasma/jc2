p = 32003
Fp = GF(p)
S.<u,x,y> = PolynomialRing(Fp)
Xc = [1, -3, 0, 2, -1, 1]
Hc = [3, 1, -2, 0, 1, -1, 0, 1]
Xp = sum(Xc[i]*u^(2*i) for i in range(6))
Hp = sum(Hc[i]*u^(2*i) for i in range(8))
f1 = x - Xp
f2 = y - u*Hp
g = f1.resultant(f2, u)   # element of Fp[x,y] (as elt of S with u gone)

Rxy.<X,Y> = PolynomialRing(Fp)
phi = S.hom([0, X, Y])  # u irrelevant since g has no u
gxy = phi(g)
gx = gxy.derivative(X)
gy = gxy.derivative(Y)
print("deg g:", gxy.degree(), gxy.degree(X), gxy.degree(Y))

# singular locus: g=gx=gy=0. Eliminate Y via resultants, count roots, then back-solve.
res1 = gxy.resultant(gx, Y)
res2 = gxy.resultant(gy, Y)
h = gcd(res1, res2)
print("deg h (candidate X-values, gcd of two resultants):", h.degree())
print(factor(h))
