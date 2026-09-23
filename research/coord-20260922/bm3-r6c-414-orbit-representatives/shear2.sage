R.<a,x,y,T> = QQ[]
p = T^4 + 4*T
qa = T^7 - (3*a/10)*T^5 + a*T^3 + (70-6*a)*T
F0 = (p - x).resultant(qa - y, T)
Rxp.<xp> = PolynomialRing(QQ['a'])
# shear: x = xp + lam*y, lam=1 (generic constant)
lam = 1
Ra.<a2,xp2,y2> = QQ[]
F0a = F0.change_ring(Ra) if False else None
