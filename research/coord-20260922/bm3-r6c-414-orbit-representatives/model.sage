R.<a,x,y,t> = QQ[]
p = t^4 + 4*t
Polw  = t^2
Polw3 = t^6 + 6*t^3 + 6
Polw5 = t^10 + 10*t^7 + 30*t^4 + 20*t
Polw7 = t^14 + 14*t^11 + 70*t^8 + 140*t^5 + 70*t^2
qa = Polw7 - (Rational(3)/10)*a*Polw5 + a*Polw3 + (70-6*a)*Polw
F0 = (p - x).resultant(qa - y, t)
print("F0 degx,degy:", F0.degree(x), F0.degree(y))
D0 = F0.discriminant(y)
print("D0 deg x:", D0.degree(x), "deg a:", D0.degree(a))
fac = D0.factor()
for f,e in fac:
    print("mult",e,"degx",f.degree(x),"dega",f.degree(a))
save(F0,"F0.sobj")
save(D0,"D0.sobj")
