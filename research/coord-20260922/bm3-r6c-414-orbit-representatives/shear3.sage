R.<a,x,y,T> = QQ[]
p = T^4 + 4*T
qa = T^7 - (3*a/10)*T^5 + a*T^3 + (70-6*a)*T
F0 = (p - x).resultant(qa - y, T)   # in QQ[a,x,y]
lam = 1
Fp = F0.subs({x: x + lam*y})   # F'(a,x,y) = F0(a, x+lam*y, y); monic in y? check leading coeff
print("F' degree y:", Fp.degree(y))
D = Fp.polynomial(y).discriminant()   # discriminant wrt y, in QQ[a,x]
print("disc computed, degree in x:", D.degree(x), "degree in a:", D.degree(a))
save(D, "D_shear.sobj")
