R.<s,m,k> = QQ[]
Rt = PolynomialRing(R, 't')
t = Rt.gen()
p = t^4 + (2*m-2*s^2)*t^2 + 4*s*m*t
q = t^6 + (4*s*m-2*s^3+k/3)*t^3 + (3*s^2*m-3*m^2-s*k/2)*t^2 + m*k*t

Rxy = PolynomialRing(R, ['x','y'])
x,y = Rxy.gens()
Rtxy = PolynomialRing(Rxy, 't')
tt = Rtxy.gen()
Rp = Rtxy(p) - x
Rq = Rtxy(q) - y
F = Rp.resultant(Rq)   # in Rxy
print("F parent:", F.parent())
Fpoly = PolynomialRing(Rxy.base_ring().fraction_field() if False else R, ['x','y'])  # unused
Fy = PolynomialRing(PolynomialRing(R,'x'),'y')(F)  # coerce via x,y order
print("deg_y F:", Fy.degree())
lcy = Fy.leading_coefficient()
print("lc_y(F):", lcy)
D = Fy.discriminant()
Rx = PolynomialRing(R,'x')
Dx = Rx(D)
print("deg_x disc_y F:", Dx.degree())
Dfact = Dx.factor()
for fac, e in Dfact:
    print("exp", e, "deg_x", fac.degree(), "poly:", fac)
