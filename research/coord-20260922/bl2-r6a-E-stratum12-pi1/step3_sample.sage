# sample point on stratum id-12: k=6s(s^2+m), s=1,m=1 -> k=12
s0,m0,k0 = QQ(1),QQ(1),QQ(12)
print("check id12:", 6*s0^3+6*s0*m0-k0)  # should be 0
# other artefact factors, nonzero check
print("s:",s0," m:",m0," s^2-4m:",s0^2-4*m0," 2s^2+m:",2*s0^2+m0)

Rt.<t> = QQ[]
p = t^4 + (2*m0-2*s0^2)*t^2 + 4*s0*m0*t
q = t^6 + (4*s0*m0-2*s0^3+k0/3)*t^3 + (3*s0^2*m0-3*m0^2-s0*k0/2)*t^2 + m0*k0*t
print("p =", p)
print("q =", q)

Rxy.<x,y> = QQ[]
Rtxy = PolynomialRing(Rxy,'t')
tt = Rtxy.gen()
Rp = Rtxy(p) - x
Rq = Rtxy(q) - y
F = Rp.resultant(Rq)
print("F =", F)

Rx.<xx> = QQ[]
Ry = PolynomialRing(Rx,'y')
Fy = Ry(F)
print("deg_y F:", Fy.degree())
D = Fy.discriminant()
Dx = Rx(D)
print("D factor:", Dx.factor())
print("deg_x D:", Dx.degree())
