R.<a,x,y,T> = QQ[]
p = T^4 + 4*T
qa = T^7 - (3*a/10)*T^5 + a*T^3 + (70-6*a)*T
F0 = (p - x).resultant(qa - y, T)
print("F0 degx,degy:", F0.degree(x), F0.degree(y))
lam = 1
Fp = F0.subs({x: x + lam*y})
print("Fp degx,degy:", Fp.degree(x), Fp.degree(y))
D = Fp.discriminant(y)
print("D computed. deg a, deg x:", D.degree(a), D.degree(x))
save(D, "D_shear.sobj")
