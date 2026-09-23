R.<a,x,y,T> = QQ[]
p = T^4 + 4*T
qa = T^7 - (3*a/10)*T^5 + a*T^3 + (70-6*a)*T
F0 = (p - x).resultant(qa - y, T)
D0 = F0.discriminant(y)
print("D0 deg x:", D0.degree(x), "deg a:", D0.degree(a))
fac = D0.factor()
for f,e in fac:
    print(e, f.degree(x), f.degree(a))
